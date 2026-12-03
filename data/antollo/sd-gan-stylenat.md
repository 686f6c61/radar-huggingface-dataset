# Antollo/sd-gan-stylenat

## Resumen

SD-GAN StyleNAT es un conjunto de checkpoints preentrenados del generador StyleNAT sobre el dataset FFHQ a resolución 256x256, publicados por Antoni Nowinowski (usuario Antollo) junto al artículo *Self-Distilling Generative Adversarial Networks*. El repositorio contiene dos variantes: una línea base StyleNAT estándar y una variante con autodestilación (SD) que incorpora una pérdida LPIPS sobre la salida del propio generador. No se trata de un modelo de lenguaje ni de un modelo multimodal, sino de una GAN para generación incondicional de caras.

El interés técnico del checkpoint reside en la mejora de la diversidad de las muestras: la variante SD empeora ligeramente el FID (2,27 frente a 2,17) pero reduce notablemente el rFID (4,223 frente a 6,307), una métrica de recuperación que penaliza la falta de cobertura del modo de la distribución real. Es, por tanto, un recurso útil para investigar el equilibrio fidelidad-diversidad en GANs y para reproducir los resultados de la Tabla 1 del paper.

El modelo se distribuye en formato PyTorch (`.pt`) y requiere clonar el repositorio de GitHub con submódulos para su evaluación. La licencia es MIT y el pipeline declarado en Hugging Face es `unconditional-image-generation`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GAN con generador StyleNAT (red de atención por vecindad de estilo, variante de StyleGAN con atención) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo generativo de imágenes, sin contexto textual) |
| Tipos de cuantizacion | no disponible (checkpoints en punto flotante PyTorch) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | MIT |
| Formato de pesos | `.pt` (PyTorch) |
| Resolucion de entrenamiento | 256x256 |
| Dataset | FFHQ |
| Variantes incluidas | `ffhq256-baseline.pt` (StyleNAT), `ffhq256-sd.pt` (StyleNAT + SD con pérdida LPIPS, alpha = 0.25) |
| Pipeline declarado | unconditional-image-generation |

## Arquitectura y entrenamiento

El generador es StyleNAT, una arquitectura derivada de la familia StyleGAN en la que los bloques de síntesis incorporan mecanismos de atención por vecindad (neighbourhood attention). Se entrena de forma adversarial clásica sobre FFHQ a 256x256; el paper reporta métricas con el generador EMA y 50.000 muestras, promediando rFID sobre 5 ejecuciones.

La innovación del trabajo es la autodestilación: la variante SD añade una señal de destilación sobre la propia salida del generador, con un peso alpha = 0,25 y una pérdida LPIPS. Según la model card, esta señal no requiere un profesor externo ni datos etiquetados adicionales, y su efecto medible es un aumento de recall y una fuerte reducción de rFID a costa de un FID ligeramente superior. No se especifican en la información proporcionada el número de iteraciones de entrenamiento, el tamaño del lote ni la composición exacta del dataset más allá de FFHQ.

## Capacidades

- Generación incondicional de imágenes de caras a 256x256 píxeles (no acepta prompts de texto ni imágenes de entrada).
- Dos modos de muestreo según checkpoint: línea base (mayor fidelidad, FID 2,17) y autodestilado (mayor cobertura, rFID 4,223).
- Generación de muestras diversas mediante truncamiento del espacio latente (el truncamiento no se documenta explícitamente en la model card, pero es estándar en StyleGAN/StyleNAT).
- Evaluación reproducible de FID, rFID, precision y recall mediante los scripts del repositorio.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo thinking, visión, audio ni entrada multimodal.

## Casos de uso

- Reproducción de resultados de investigación: cargar los checkpoints en `checkpoints/stylenat` y ejecutar los scripts de `scripts/eval/README.md` para verificar los valores de FID y rFID de la Tabla 1 del paper.
- Estudio del equilibrio fidelidad-diversidad: comparar las dos variantes con las mismas semillas latentes para aislar el efecto de la pérdida de autodestilización sobre precision y recall.
- Generación de datos sintéticos de caras para tareas de aumento de datos en visión por computador, usando la variante SD cuando prime la cobertura de la distribución.
- Línea base para experimentos de destilación en GANs: el checkpoint SD sirve como referencia para probar otras señales de destilación o distintos valores de alpha.
- Docencia y divulgación sobre GANs: el par de checkpoints permite ilustrar de forma cuantitativa el compromiso entre FID y rFID en un mismo modelo y dataset.
- Análisis de sesgos en generadores de caras: FFHQ tiene una distribución demográfica concreta, y estos checkpoints permiten medir la cobertura de atributos mediante las métricas de precision y recall.
- Integración en pipelines de investigación con PyTorch: al ser pesos `.pt` con licencia MIT, se pueden incorporar en cuadernos y scripts propios sin restricciones de uso comercial.

## Benchmarks y rendimiento

Datos de la Tabla 1 del paper (generador EMA, 50.000 muestras, rFID promediado sobre 5 ejecuciones):

| Checkpoint | Dataset | Variante | FID ↓ | rFID ↓ | Precision ↑ | Recall ↑ |
|---|---|---|---|---|---|---|
| `ffhq256-baseline.pt` | FFHQ 256² | StyleNAT | 2,17 | 6,307 ± 0,554 | 0,698 | 0,383 |
| `ffhq256-sd.pt` | FFHQ 256² | StyleNAT + SD (LPIPS) | 2,27 | 4,223 ± 0,699 | 0,676 | 0,367 |

No se han publicado en la información disponible resultados comparativos con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; para una GAN StyleNAT a 256x256 se espera un consumo moderado, pero no se confirma en la documentación.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; el repositorio requiere clonar con submódulos y configurar un entorno de evaluación, sin requisitos publicados.
- Opciones de despliegue: inferencia nativa en PyTorch mediante el repositorio `Antollo/sd-gan`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a modelos de lenguaje).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Resolución | Dataset | FID | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SD-GAN StyleNAT (baseline) | GAN StyleNAT | 256² | FFHQ | 2,17 | MIT | Hugging Face |
| SD-GAN StyleNAT (SD, LPIPS) | GAN StyleNAT + autodestilación | 256² | FFHQ | 2,27 | MIT | Hugging Face |
| StyleGAN2 (referencia de la familia) | GAN | 256² | FFHQ | no disponible en la información | no disponible | no disponible |

No se dispone de datos comparativos adicionales en la información proporcionada.

## Limitaciones y advertencias

- Modelo exclusivamente incondicional: no acepta prompts de texto ni imágenes de referencia, por lo que no sirve para generación guiada.
- Entrenado únicamente sobre FFHQ, un dataset de caras con sesgos demográficos conocidos; las muestras heredarán esos sesgos y la cobertura de atributos es limitada (recall de 0,367-0,383).
- Resolución fija de 256x256; no se documenta soporte para otras resoluciones.
- El checkpoint SD mejora rFID pero empeora FID y precision, por lo que no es una mejora uniforme.
- No hay información sobre cuantización ni despliegue optimizado; la inferencia requiere el entorno del repositorio.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantías sobre el contenido generado ni sobre el cumplimiento normativo en aplicaciones de síntesis de caras.
- No se han publicado datos de latencia, throughput ni requisitos de VRAM, lo que dificulta planificar un despliegue en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Antollo/sd-gan-stylenat
- Paper (arXiv): https://arxiv.org/abs/2605.08577
- DOI: https://doi.org/10.48550/arXiv.2605.08577
- Página del proyecto: https://antollo.github.io/sd-gan
- Repositorio GitHub: https://github.com/Antollo/sd-gan
- Scripts de evaluación: https://github.com/Antollo/sd-gan/blob/master/scripts/eval/README.md
