# ming0531/ForceEdit-FLUX1-Kontext-dev

## Resumen

ForceEdit-FLUX1-Kontext-dev es un adaptador LoRA de rango 16 desarrollado por ming0531 que se aplica sobre el modelo base black-forest-labs/FLUX.1-Kontext-dev para habilitar edición de imágenes multi-turno de larga duración. El adaptador implementa la técnica Debiased Self-Forcing (DSF) descrita en el artículo arXiv 2612.16323, cuyo objetivo es escalar la edición iterativa de imágenes hasta 1.000 turnos sin degradación acumulativa de la fidelidad visual.

El problema que resuelve es la deriva progresiva que sufren los modelos de edición de imagen cuando se encadenan muchas instrucciones sucesivas: cada paso reintroduce el resultado anterior, acumulando artefactos y pérdida de detalle. ForceEdit mitiga este efecto mediante un esquema de anclaje (PABConfig con lambda_anchor) que controla cuánta información del estado original se preserva en cada turno, con modos de paso en píxel o en latente.

El adaptador es compatible con Revelio Kontext (chih-hao-lin/revelio-kontext-dev) y se compone de forma ortogonal con él, permitiendo combinar ambas técnicas. Con solo 50 MB de pesos y licencia Apache 2.0, se integra linealmente en los pesos del modelo base sin coste adicional en tiempo de ejecución, lo que lo hace atractivo para pipelines de edición iterativa en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA de rango 16 sobre FLUX.1-Kontext-dev (rectified flow transformer) |
| Parametros totales | No disponible (adaptador de 50 MB; el modelo base FLUX.1-Kontext-dev tiene 12.000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se fusiona en pesos del modelo base; la cuantización depende de FLUX.1-Kontext-dev) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (vía diffusers); el adaptador se fusiona linealmente en el modelo base |

## Arquitectura y entrenamiento

ForceEdit es un adaptador LoRA de rango 16 que se fusiona linealmente en los pesos de FLUX.1-Kontext-dev, un transformer de rectified flow especializado en edición de imagen condicionada por texto. La innovación principal es el esquema Debiased Self-Forcing (DSF), que entrena el adaptador para mantener la coherencia a lo largo de cadenas de edición extensas corrigiendo el sesgo acumulativo que introduce el auto-condicionamiento iterativo.

El adaptador incorpora un mecanismo de anclaje configurable mediante PABConfig, con un parámetro lambda_anchor (por ejemplo 0.90) que regula la preservación del estado original, y dos modos de paso: píxel y latente. La composición con Revelio Kontext se realiza a través de la clase ForceEditRevelioKontextSession, que fusiona primero ForceEdit y después adjunta los pesos de Revelio, permitiendo combinar ambas estrategias de edición. No se especifican en la información disponible el número de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Edición de imágenes multi-turno: encadena instrucciones sucesivas sobre una misma imagen manteniendo coherencia hasta 1.000 turnos según el artículo.
- Edición basada en instrucciones en lenguaje natural (añadir, eliminar o modificar objetos).
- Preservación de contenido no editado mediante el mecanismo de anclaje PABConfig.
- Composición con Revelio Kontext para combinar estrategias de edición.
- Dos modos de paso configurables: píxel y latente.
- Fusión lineal en el modelo base sin sobrecoste en inferencia.
- Compatibilidad con la librería diffusers.

## Casos de uso

- Edición iterativa de producto en comercio electrónico: aplicar cadenas largas de ajustes (cambiar fondo, iluminación, eliminar elementos) sobre fotos de catálogo sin que la imagen se degrade, gracias al anclaje que preserva el estado original.
- Postproducción fotográfica asistida: un fotógrafo aplica decenas de instrucciones sucesivas sobre una toma y el adaptador evita la acumulación de artefactos que aparecería con el modelo base sin adaptar.
- Generación de variaciones controladas en diseño gráfico: modificar progresivamente un mockup manteniendo la identidad visual del original entre pasos.
- Creación de datasets sintéticos editados: producir pares imagen-edición de forma encadenada para entrenar otros modelos, con el modo latente para mayor eficiencia.
- Prototipado rápido en estudios de diseño: explorar alternativas visuales mediante instrucciones conversacionales sin regenerar la imagen desde cero en cada paso.
- Integración en pipelines de diffusers: incorporar el adaptador en flujos automatizados de edición por lotes, aprovechando la fusión lineal sin coste en tiempo de ejecución.
- Investigación en edición multi-turno: usar el adaptador como referencia reproducible del método DSF para comparar con otras técnicas de edición iterativa.

## Benchmarks y rendimiento

Resultados publicados en la model card para FLUX.1-Kontext-dev con recodificación en píxel:

| Metodo | LME-15 LPIPS ↓ | LME-15 PSNR ↑ | T200 LPIPS ↓ | T200 CLIP-I ↑ | T200 DINO ↓ | VLM Qual / Pres ↑ |
|---|---:|---:|---:|---:|---:|---:|
| Vanilla | 0.1834 | 20.69 | 0.6769 | 0.3974 | 0.9986 | — |
| Emu Edit | — | — | 0.3513 | 0.8352 | — | 3.00 / — |
| VAE-LFA | — | — | 0.8074 | 0.4750 | — | 1.00 / — |
| FreqEdit | — | — | 0.6456 | 0.3667 | — | 1.25 / — |
| ForceEdit | 0.1570 | 26.91 | 0.3415 | 0.8676 | 0.3382 | 5.00 / 4.00 |

ForceEdit supera a todas las alternativas comparadas en LPIPS, PSNR, CLIP-I y DINO en la prueba de 200 turnos, y obtiene la mejor puntuación de calidad y preservación según el evaluador VLM.

## Requisitos de hardware

- El adaptador pesa 50 MB y se fusiona en el modelo base; los requisitos de VRAM vienen determinados por FLUX.1-Kontext-dev (12.000 millones de parámetros).
- Inferencia del modelo base en precisión completa requiere GPUs de gama alta (A100, H100); con cuantización puede reducirse el consumo.
- En GPUs de consumo como la RTX 4090 es posible ejecutar FLUX.1-Kontext-dev con cuantizaciones y optimizaciones de memoria, aunque no se especifican cifras exactas en la información disponible.
- Despliegue mediante la librería diffusers, tal como indica la model card; no se mencionan otros backends (vLLM, llama.cpp, Ollama, TGI).
- No se publican datos de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Compatibilidad |
|---|---|---|---|---|---|
| ForceEdit-FLUX1-Kontext-dev | LoRA rango 16 sobre FLUX.1-Kontext-dev | 50 MB (adaptador) | No disponible | Apache 2.0 | diffusers, Revelio |
| Revelio Kontext | Adaptador sobre FLUX.1-Kontext-dev | No disponible | No disponible | No disponible | Componible con ForceEdit |
| Emu Edit | Modelo de edición por instrucciones | No disponible | No disponible | No disponible | Referencia en benchmarks |
| FreqEdit | Método de edición | No disponible | No disponible | No disponible | Referencia en benchmarks |

## Limitaciones y advertencias

- El adaptador depende del modelo base FLUX.1-Kontext-dev; sus limitaciones (sesgos del dataset de entrenamiento, restricciones de la licencia del base) se heredan.
- No se especifican sesgos conocidos ni evaluación de sesgos en la información disponible.
- Riesgo de alucinación visual: el modelo puede introducir o eliminar elementos no solicitados en cadenas largas, aunque el anclaje lo mitiga.
- El rendimiento reportado se obtiene con recodificación en píxel; el modo latente puede comportarse de forma distinta y no se detalla su evaluación.
- La composición con Revelio requiere descargar pesos de terceros desde su repositorio oficial, con las condiciones que allí se establezcan.
- Licencia Apache 2.0 para el adaptador, pero el uso comercial debe verificar también la licencia del modelo base FLUX.1-Kontext-dev.
- El repositorio tiene pocas descargas (77) y ningún like en el momento de la consulta; no hay validación comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/ming0531/ForceEdit-FLUX1-Kontext-dev
- Artículo arXiv: https://arxiv.org/abs/2612.16323
- Página del proyecto: https://ming053l.github.io/ForceEdit/
- Demo en Spaces: https://huggingface.co/spaces/ming0531/ForceEdit
- Colección HF: https://huggingface.co/collections/ming0531/forceedit-6b1a75d1be8386b11617dc6f
- Código en GitHub: https://github.com/ming053l/ForceEdit
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.1-Kontext-dev
- Revelio Kontext: https://huggingface.co/chih-hao-lin/revelio-kontext-dev
