# ming0531/ForceEdit

## Resumen

ForceEdit es un conjunto de adaptadores LoRA para edición de imágenes multi-turno basados en instrucciones, desarrollado por el autor independiente ming0531. El problema que aborda es la degradación acumulativa que sufren los editores de imagen de flujo rectificado cuando se encadenan muchas ediciones sucesivas sobre una misma imagen: deriva de color progresiva y colapso visual. La propuesta desacopla el sesgo del estado mediante una técnica denominada Debiased Self-Forcing (DSF), que permite escalar hasta 1.000 turnos de edición con memoria O(1), sin preentrenamiento en vídeo ni crecimiento de las cachés KV.

El repositorio no contiene un modelo completo, sino pesos LoRA de rango 16 que se fusionan directamente sobre los pesos base de cuatro backbones distintos: FLUX.2-klein-4B, FLUX.2-klein-9B, Qwen-Image-Edit-2511 y SenseNova-U1.5-8B-MoT. Cada LoRA se entrena en menos de 1,5 horas de GPU por backbone y sin pares de edición supervisados. Se complementa con un complemento de inferencia llamado Progressive Anchor Blending (PAB), que no añade tokens adicionales.

La relevancia actual del proyecto reside en que ataca un fallo práctico de los pipelines de edición iterativa en producción, y lo hace con un coste de entrenamiento muy bajo y sin sobrecoste en inferencia tras fusionar los pesos. El tamaño del repositorio es de 0,4 GB y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA de rango 16 sobre backbones de flujo rectificado (MMDiT latente, MMDiT de doble codificador y MoT unificado sin VAE, segun el backbone) |
| Parametros totales | No disponible como modelo unico; el LoRA por backbone ocupa entre 46 MB y 194 MB |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de imagen; el contexto se mide en turnos de edicion, hasta 1.000) |
| Tipos de cuantizacion | No disponible; los backbones FLUX.2-klein disponen de variantes fp8 |
| Idiomas soportados | No disponible (las instrucciones de edicion se heredan del backbone) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (pytorch_lora_weights.safetensors) |

## Arquitectura y entrenamiento

ForceEdit no es una red neuronal completa, sino un adaptador de bajo rango que se inyecta en editores de imagen basados en flujo rectificado. Los backbones cubiertos son de naturaleza diversa: FLUX.2-klein-4B y FLUX.2-klein-9B emplean MMDiT latente con destilación a 4 pasos; Qwen-Image-Edit-2511 usa un MMDiT de 20B con doble codificador y un Lightning de 4 pasos; y SenseNova-U1.5-8B-MoT es un transformer unificado sin VAE que opera a 8 pasos. El LoRA tiene rango 16 y se entrena con la técnica Debiased Self-Forcing, que separa la acumulación de sesgo de la representación del estado para evitar la deriva de color y el colapso visual en cadenas largas de ediciones.

El entrenamiento no requiere pares de imagen editada objetivo y consume menos de 1,5 horas de GPU por backbone. Una vez entrenado, el LoRA se fusiona en los pesos base, de modo que el coste de inferencia es idéntico al del modelo original. El complemento Progressive Anchor Blending (PAB) se aplica en tiempo de inferencia sin añadir tokens ni modificar la caché KV, y es compatible de forma inmediata con los modelos de edición de Black Forest Labs, incluidos los que aún no tienen LoRA DSF publicado.

## Capacidades

- Edición de imágenes guiada por instrucciones en lenguaje natural sobre una imagen de entrada (pipeline image-to-image).
- Edición multi-turno sostenida hasta 1.000 turnos consecutivos sin crecimiento de memoria ni de caché KV.
- Mitigación de la deriva de color y del colapso visual acumulativos en cadenas largas de edición.
- Compatibilidad con cuatro backbones distintos: FLUX.2-klein-4B, FLUX.2-klein-9B, Qwen-Image-Edit-2511 y SenseNova-U1.5-8B-MoT.
- Modo de inferencia rápida (4 pasos en los backbones FLUX y Qwen; 8 pasos en SenseNova).
- Fusión del adaptador en los pesos base, con sobrecoste de inferencia nulo.
- Aplicación de PAB como complemento sin entrenamiento adicional en modelos de edición de flujo rectificado.
- No se documentan capacidades de tool calling, agentes, visión general, audio ni razonamiento textual, por tratarse de un modelo de edición de imagen.

## Casos de uso

- Edición iterativa de producto en comercio electrónico: un operador aplica decenas de ajustes sucesivos (fondo, iluminación, encuadre, color) sobre la misma fotografía sin que la imagen derive hacia tonos incorrectos, gracias a la escala a 1.000 turnos con memoria constante.
- Postproducción fotográfica por lotes: integración del LoRA fusionado en un pipeline de diffusers para aplicar cadenas largas de retoques guiados por texto sobre catálogos completos, con coste de inferencia igual al del modelo base.
- Herramientas de diseño asistido: un editor gráfico expone un historial de ediciones conversacionales donde el usuario refina la imagen paso a paso y el modelo mantiene la coherencia de color y estructura a lo largo de la sesión.
- Restauración y mejora progresiva de imágenes: aplicación secuencial de correcciones (ruido, nitidez, contraste, color) sin acumulación de artefactos, adecuado para archivos históricos o material de baja calidad.
- Generación de variaciones controladas en publicidad: partiendo de una imagen base, el modelo aplica cambios de estilo y composición en múltiples turnos manteniendo la identidad visual de la marca.
- Investigación en edición de imagen multi-turno: el repositorio sirve como referencia reproducible para comparar técnicas de mitigación de sesgo (DSF frente a enfoques con caché KV creciente) sobre backbones de flujo rectificado.
- Integración en plataformas de edición sin servidor: al fusionar el LoRA en el backbone, el despliegue no requiere infraestructura adicional más allá de la del modelo base, lo que simplifica el escalado.

## Benchmarks y rendimiento

Los datos publicados en la model card corresponden a la métrica LME-15 (15 turnos de edición) sobre cada backbone, comparando el modelo base con el LoRA ForceEdit aplicado.

| Backbone | Pasos | Tamano LoRA | Escala rec. | PSNR LME-15 (base → ForceEdit) | LPIPS LME-15 (base → ForceEdit) |
|---|---|---:|---:|---|---|
| FLUX.2-klein-4B | 4 | 46 MB | 0,75 | 41,31 (+13,30) | 0,0038 (-88 %) |
| FLUX.2-klein-9B | 4 | 83 MB | 0,75 | 41,76 (+12,69) | 0,0029 (-90 %) |
| Qwen-Image-Edit-2511 | 4 | 90 MB | 0,75 | 32,87 (+9,30) | 0,0546 (-70 %) |
| SenseNova-U1.5-8B-MoT | 8 | 194 MB | 1,00 | 43,82 (+14,35) | 0,0051 (-90 %) |

No se han publicado en la informacion disponible resultados de benchmarks estandar de edicion de imagen (por ejemplo, MMLU, HumanEval o GSM8K no aplican a este tipo de modelo) ni comparaciones con otros adaptadores de edicion multi-turno.

## Requisitos de hardware

- El LoRA en si ocupa entre 46 MB y 194 MB, por lo que su carga es despreciable frente al backbone.
- La VRAM necesaria viene determinada por el backbone elegido, no por ForceEdit: FLUX.2-klein-4B es el mas ligero y cabe en GPU de consumo de gama alta (por ejemplo, RTX 4090 con 24 GB) en bf16; FLUX.2-klein-9B requiere al menos 24 GB o variantes fp8; Qwen-Image-Edit-2511 (20B) y SenseNova-U1.5-8B-MoT exigen GPU de datacenter como A100 o H100 para inferencia comoda en precision completa.
- Tras la fusion del LoRA, el coste de inferencia es identico al del modelo base, sin latencia adicional por el adaptador.
- Despliegue mediante la libreria diffusers (Flux2KleinPipeline y pipelines equivalentes de cada backbone); el paquete forceedit del repositorio GitHub anade el complemento PAB.
- No se proporcionan datos de latencia ni throughput medidos en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / turnos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ForceEdit (este repo) | LoRA de edicion multi-turno | Rango 16; 46-194 MB por adaptador | Hasta 1.000 turnos, memoria O(1) | Apache 2.0 | Pesos publicados en HF |
| FLUX.1-Kontext-dev | Editor de imagen completo | 12B | Edicion multi-turno sin garantia de escala; deriva acumulativa | No disponible en la informacion | HF, ampliamente descargado |
| Qwen-Image-Edit-2511 | Editor de imagen completo | 20B (MMDiT doble codificador) | Edicion multi-turno; sin mitigacion de sesgo documentada | No disponible en la informacion | HF, como backbone de ForceEdit |
| FLUX.2-klein-4B / 9B | Editores destilados a 4 pasos | 4B / 9B | Edicion multi-turno; deriva acumulativa sin ForceEdit | No disponible en la informacion | HF, con variantes fp8 |

La comparativa se limita a los backbones y modelos de edicion citados en la model card; no se dispone de datos de rendimiento de terceros para establecer una comparacion cuantitativa homogenea.

## Limitaciones y advertencias

- ForceEdit es un adaptador, no un modelo autonomo: requiere descargar y ejecutar el backbone correspondiente, con los requisitos de hardware y licencia de este.
- Los resultados de PSNR y LPIPS proceden de la propia model card y no se han verificado de forma independiente en la informacion disponible.
- La escala recomendada del LoRA varia segun el backbone (0,75 en FLUX y Qwen; 1,00 en SenseNova); usar otro valor puede degradar la calidad.
- No se documentan sesgos demograficos, culturales o de estilo del adaptador; al heredar el comportamiento del backbone, los sesgos de este se mantienen.
- Riesgo de alucinacion visual: como todo editor generativo, puede introducir elementos no solicitados o alterar contenido no instruido, especialmente en cadenas muy largas.
- No hay informacion sobre el rendimiento con idiomas distintos del ingles en las instrucciones de edicion.
- La licencia Apache 2.0 cubre los pesos LoRA, pero el uso comercial del backbone queda sujeto a la licencia de cada modelo base (FLUX, Qwen, SenseNova), que no se detalla en la informacion disponible.
- El proyecto es muy reciente (creado en diciembre de 2026) y sin descargas ni valoraciones en Hugging Face, por lo que carece de validacion de la comunidad.
- El repositorio solo publica LoRA para cuatro backbones; otros modelos de edicion de Black Forest Labs figuran como pendientes o planificados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ming0531/ForceEdit
- Pagina del proyecto: https://ming053l.github.io/ForceEdit/
- Codigo en GitHub: https://github.com/ming053l/ForceEdit
- Backbone FLUX.2-klein-4B: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Backbone FLUX.2-klein-9B: https://huggingface.co/black-forest-labs/FLUX.2-klein-9B
- Backbone Qwen-Image-Edit-2511: https://huggingface.co/Qwen/Qwen-Image-Edit-2511
- Backbone SenseNova-U1.5-8B-MoT: https://huggingface.co/sensenova/SenseNova-U1.5-8B-MoT
