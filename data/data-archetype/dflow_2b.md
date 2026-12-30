# data-archetype/dflow_2b

## Resumen
dflow_2b es un modelo indie de generacion de imagenes a partir de texto (text-to-image) desarrollado por data-archetype, entrenado desde cero en una unica GPU y con entrenamiento centrado mayoritariamente en fotografias y arte clasico. El modelo se distribuye como un paquete completo que incluye los pesos del denoiser (2.133.866.592 parametros), el codigo de inferencia en Python, nodos para ComfyUI y flujos de trabajo de ejemplo.

A diferencia de los grandes modelos de difusion comerciales, dflow_2b emplea una formulacion de flow matching sobre un denoiser de 2B parametros, con un codificador de texto basado en google/t5gemma-2-270m-270m. Acepta tanto leyendas de texto ordinarias como leyendas con disposicion en JSON (formato cercano al de MOSS-Image), lo que permite controlar la composicion espacial de la imagen. Se publica bajo licencia Apache 2.0 y es relevante ahora por su enfoque de entrenamiento accesible (una sola GPU) y por su integracion directa en ComfyUI, lo que facilita su uso en flujos de trabajo de generacion de imagenes en produccion.

El autoencoder utilizado (dinac3_96) es propio del autor y se descarga automaticamente en el primer uso. Los pesos del codificador de texto se rigen por los Gemma Terms of Use, mientras que el resto del modelo se publica bajo Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Denoiser de flow matching (text-to-image) con codificador de texto T5Gemma 2 270M; autoencoder propio dinac3_96 |
| Parametros totales | 2.133.866.592 (denoiser) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat16 por defecto; int8 opcional para los bloques de imagen (model_int8.safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (pesos del codificador de texto bajo Gemma Terms of Use) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
dflow_2b es un modelo de generacion de imagenes mediante flow matching, con un denoiser de 2,13 mil millones de parametros. El codificador de texto es la parte utilizada de google/t5gemma-2-270m-270m, un modelo de la familia T5Gemma de 270M parametros. El autoencoder (dinac3_96) es propiedad del autor del modelo y se descarga de forma automatica en el primer uso. Para el entrenamiento se dispone de codigo de referencia para ajuste fino y LoRAs incluido en el paquete `dflow/`.

El modelo se entreno desde cero en una unica GPU, principalmente con fotografias y arte clasico. No se dispone en la informacion proporcionada del numero de tokens de entrenamiento, la composicion exacta del dataset ni de si se aplico RLHF o DPO. El informe tecnico referenciado por el autor (TECHNICAL_REPORT.md) cubre la arquitectura y el entrenamiento, pero su contenido no esta disponible en los datos proporcionados. Una caracteristica tecnica destacable es la aceptacion de leyendas de disposicion en JSON (formato cercano a MOSS-Image, con conversion interna de layouts de MOSS-Image), lo que permite un control estructurado de la composicion. La generacion se compila con `torch.compile`, lo que anade entre 30 y 45 segundos a la primera imagen.

## Capacidades
- Generacion de imagenes a partir de texto en formato de leyenda ordinaria.
- Generacion controlada por disposicion mediante leyendas JSON (formato tipo MOSS-Image), con conversion interna de layouts de MOSS-Image.
- Estilo orientado a fotografia y arte clasico, segun el entrenamiento declarado.
- Inferencia en precision bfloat16 e inferencia int8 opcional para los bloques de imagen.
- Integracion con ComfyUI mediante nodos personalizados y flujos de trabajo de ejemplo incluidos en el repositorio.
- Paquete de inferencia en Python (`dflow`) con opciones de generacion configurables (GenerationSettings).
- Codigo de referencia para ajuste fino y entrenamiento de LoRAs.
- Soporte de muestreadores estocasticos (con correccion del inyector de ruido en la version 1.12).
- No se documentan capacidades de tool calling, agentes, vision, audio ni razonamiento multi-paso, dado que es un modelo de generacion de imagenes.

## Casos de uso
- Generacion de imagenes fotorrealistas para prototipado rapido: con leyendas de texto ordinarias se pueden crear imagenes de prueba para maquetas o presentaciones, aprovechando que la inferencia en una RTX 4090 tarda unos 13 segundos por imagen de 832x1216.
- Control de composicion en diseno grafico: mediante leyendas JSON de disposicion (formato MOSS-Image) se puede especificar la ubicacion de elementos, lo que resulta util para carteles o composiciones donde importa la posicion de texto e imagenes.
- Produccion artistico en ComfyUI: el repositorio funciona como carpeta de nodos personalizados; se descarga en `custom_nodes`, se instalan los requisitos y se carga el flujo `dflow_2b/example_workflows/dflow_default.json` para integrar el modelo en pipelines visuales.
- Ajuste fino y personalizacion con LoRAs: el paquete incluye codigo de referencia de entrenamiento, lo que permite adaptar el modelo a estilos o dominios concretos con recursos moderados (el modelo se entreno en una sola GPU).
- Creacion de fondos y arte clasico para aplicaciones: al estar entrenado mayoritariamente en fotografias y arte clasico, es adecuado para generar fondos, paisajes o retratos en estilo tradicional (la galeria muestra ejemplos de paisajes al oleo, retratos de estudio y paisajes con cielos).
- Despliegue local en equipos Apple Silicon: en un Mac con Apple Silicon (PyTorch 2.14 o posterior y 16 GB de memoria o mas) se puede generar una imagen de 832x1216 en unos minutos (por ejemplo, en un M5), lo que permite uso sin GPU NVIDIA.
- Generacion de imagenes en pipelines de investigacion: el codigo en Python (`DFlowPipeline`) permite integrar el modelo en scripts para experimentacion con flow matching y comparativas de muestreo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 9 GB de VRAM libre para inferencia en bfloat16 en una GPU NVIDIA con soporte de bfloat16. La inferencia int8 opcional reduce los requisitos para los bloques de imagen.
- GPU recomendadas: NVIDIA con soporte de bfloat16 (la informacion cita una RTX 4090 con unos 13 segundos por imagen de 832x1216 tras compilacion inicial). No se detallan recomendaciones para A100 o H100.
- Cabe en GPU de consumo: si, en el rango de las GPU NVIDIA de gama alta con unos 9 GB de VRAM libre; tambien en Apple Silicon con 16 GB de memoria o mas (una imagen de 832x1216 tarda unos minutos en un M5).
- Opciones de despliegue: paquete Python `dflow` (DFlowPipeline), nodos para ComfyUI y flujos de ejemplo. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusion/flow matching).
- Latencia y throughput estimados: primera imagen con 30 a 45 segundos adicionales por compilacion con `torch.compile`; despues, unos 13 segundos por imagen de 832x1216 en una RTX 4090. En Windows, la compilacion en GPU NVIDIA requiere el paquete `triton-windows`. Requisitos de software: Python 3.12 o posterior y PyTorch 2.13 con CUDA (o PyTorch 2.14 en Apple Silicon).

## Comparativa con modelos similares
No se dispone en la informacion proporcionada de datos de modelos comparables (parametros, contexto, rendimiento, licencia y disponibilidad de alternativas de la misma categoria). Por tanto, la comparativa se considera no disponible.

## Limitaciones y advertencias
- Sesgos conocidos: el modelo se entreno mayoritariamente con fotografias y arte clasico; no se documenta que ocurre con otros dominios y es previsible un rendimiento inferior fuera de esos estilos.
- Riesgo de alucinacion: al ser un modelo de generacion de imagenes, puede producir detalles inexactos o incoherentes respecto a la leyenda; no se aportan metricas de fidelidad en la informacion disponible.
- Limitaciones de contexto o idioma: los idiomas soportados figuran como no disponibles; no se indica la longitud de contexto del codificador de texto.
- Restricciones de licencia: los pesos del modelo se publican bajo Apache 2.0, pero la carpeta `text_encoder/` contiene la parte de T5Gemma 2 270M bajo los Gemma Terms of Use, por lo que su uso comercial debe respetar esas condiciones adicionales.
- Caveat de version: la version 1.12 incluye una correccion del muestreador (los muestreadores estocasticos usan ruido inyectado independiente del ruido inicial); los pesos no cambian, pero las semillas estocasticas existentes producen una salida distinta.
- Caveat de compilacion: la primera generacion tarda entre 30 y 45 segundos extra por `torch.compile`; en Windows, la compilacion con GPU NVIDIA requiere `triton-windows`.
- Caveat de recursos: el repositorio ocupa 56,2 GB en total; conviene usar `--exclude "assets/*"` al descargar para omitir las imagenes de la galeria, que los nodos no necesitan.
- Requisitos de entorno estrictos: Python 3.12 o posterior y PyTorch 2.13 con CUDA (o 2.14 en Apple Silicon).

## Enlaces
- Hugging Face: https://huggingface.co/data-archetype/dflow_2b
- Galeria de ejemplos: https://huggingface.co/data-archetype/dflow_2b/blob/main/GALLERY.md
- Manual: https://huggingface.co/data-archetype/dflow_2b/blob/main/MANUAL.md
- Informe tecnico: https://huggingface.co/data-archetype/dflow_2b/blob/main/TECHNICAL_REPORT.md
- Notas de version: https://huggingface.co/data-archetype/dflow_2b/blob/main/RELEASES.md
- Codigo de entrenamiento: https://huggingface.co/data-archetype/dflow_2b/blob/main/TRAINING.md
- Autoencoder dinac3_96: https://huggingface.co/data-archetype/dinac3_96
- Codificador de texto base: https://huggingface.co/google/t5gemma-2-270m-270m
- MOSS-Image (formato de layouts): https://github.com/OpenMOSS/MOSS-Image
