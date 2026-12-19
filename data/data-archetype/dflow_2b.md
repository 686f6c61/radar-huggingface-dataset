# data-archetype/dflow_2b

## Resumen

dflow_2b es un modelo de generación de texto a imagen (text-to-image) de 2.133.866.592 parámetros, desarrollado por el autor independiente data-archetype y publicado bajo licencia Apache 2.0. Se trata de un modelo entrenado desde cero en una única GPU, mayoritariamente sobre fotografías y arte clásico, que emplea una arquitectura de flow matching con un denoiser de 2B parámetros y un codificador de texto derivado de google/t5gemma-2-270m-270m.

El modelo acepta tanto captions en lenguaje natural como captions con layout en formato JSON, con un esquema cercano al de MOSS-Image (los layouts de MOSS-Image se convierten internamente). El paquete incluye los pesos en safetensors, el código de inferencia en Python (librería `dflow`), nodos para ComfyUI y workflows de ejemplo, además de un autoencoder propio llamado dinac3_96 que se descarga automáticamente en el primer uso.

Su relevancia radica en ser un modelo de difusión/flow matching de escala 2B entrenado de forma independiente y con licencia permisiva, con soporte nativo para ComfyUI y Apple Silicon, lo que lo hace accesible para experimentación y despliegue local sin depender de modelos propietarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow matching con denoiser de 2B parámetros; codificador de texto T5Gemma 2 270M; autoencoder propio dinac3_96 |
| Parametros totales | 2.133.866.592 (denoiser); el codificador de texto es google/t5gemma-2-270m-270m |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (pesos int8 de los bloques de imagen, inferencia opcional); bfloat16 como precisión principal |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 para el modelo; el codificador de texto T5Gemma 2 270M se distribuye bajo Gemma Terms of Use |
| Formato de pesos | safetensors (`model.safetensors` y `model_int8.safetensors`) |

## Arquitectura y entrenamiento

dflow_2b es un modelo de generación de imágenes basado en flow matching, con un denoiser de 2.133.866.592 parámetros que constituye el núcleo del modelo. El condicionamiento textual se realiza mediante la parte utilizada de google/t5gemma-2-270m-270m, un codificador de texto de 270M parámetros. La decodificación de latentes a píxeles corre a cargo de dinac3_96, un autoencoder propio del autor que se descarga automáticamente en el primer uso.

El entrenamiento se realizó desde cero en una única GPU, mayoritariamente sobre fotografías y arte clásico, según indica la model card. No se especifican el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. El informe técnico (TECHNICAL_REPORT.md) cubre la arquitectura y el entrenamiento en detalle, pero esos datos no están disponibles en la información proporcionada. El repositorio incluye además código de entrenamiento de referencia para fine-tuning y LoRAs (TRAINING.md).

## Capacidades

- Generación de texto a imagen (pipeline `text-to-image`) a partir de captions en lenguaje natural.
- Generación condicionada por layout en formato JSON, con un esquema cercano al de MOSS-Image; los layouts de MOSS-Image se convierten internamente.
- Especialización en fotografía y arte clásico, según la composición declarada del entrenamiento.
- Inferencia en precisión bfloat16 y opción de inferencia int8 para los bloques de imagen.
- Integración con ComfyUI mediante nodos personalizados y workflows de ejemplo incluidos en el repositorio.
- Uso desde Python mediante la librería `dflow` (`DFlowPipeline`, `GenerationSettings`), con soporte de semillas y metadatos PNG.
- Compilación con `torch.compile` para acelerar la generación.
- Soporte de Apple Silicon Mac (PyTorch 2.14 o posterior, 16 GB de memoria o más).
- No dispone de capacidades de tool calling, agentes, razonamiento multi-paso ni procesamiento de audio o visión como entrada.

## Casos de uso

- Generación de fotografías fotorrealistas: el modelo está entrenado mayoritariamente sobre fotografías, por lo que es adecuado para producir retratos de estudio, paisajes, escenas urbanas y naturalezas muertas a partir de captions descriptivos, como se muestra en la galería del repositorio.
- Diseño gráfico con layout controlado: gracias al soporte de captions JSON con layout, se pueden generar carteles, pósters y composiciones con posiciones y jerarquías definidas, como el ejemplo de póster de festival de jazz de la galería.
- Creación de arte clásico y pintura: el entrenamiento sobre arte clásico permite generar paisajes al óleo y obras de estilo pictórico, útil para ilustración editorial o prototipado de conceptos artísticos.
- Integración en pipelines de ComfyUI: el repositorio funciona como carpeta de nodos personalizados de ComfyUI, con workflows de ejemplo incluidos en el navegador de plantillas, lo que permite incorporar el modelo a flujos de trabajo existentes de generación de imagen.
- Fine-tuning y adaptación con LoRAs: el paquete incluye código de entrenamiento de referencia para fine-tuning y LoRAs, lo que permite adaptar el modelo a dominios o estilos concretos con recursos modestos.
- Prototipado local en estaciones de trabajo: con unos 9 GB de VRAM en GPU NVIDIA con soporte bfloat16 o 16 GB de memoria en Apple Silicon, el modelo se puede ejecutar en equipos de desarrollo sin infraestructura de servidor.
- Generación de imágenes en producción con cuantización int8: los pesos int8 de los bloques de imagen permiten reducir el consumo de memoria en despliegues donde la VRAM es limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de rendimiento declarados son de inferencia: una imagen de 832×1216 tarda aproximadamente 13 segundos en una RTX 4090 tras la compilación inicial de `torch.compile` (la primera imagen añade entre 30 y 45 segundos de compilación). En un Apple Silicon M5, una imagen de 832×1216 tarda unos minutos.

## Requisitos de hardware

- VRAM estimada: aproximadamente 9 GB de VRAM libre en GPU NVIDIA con soporte bfloat16 para inferencia en bfloat16; existe una variante int8 de los bloques de imagen para reducir el consumo.
- GPU recomendadas: NVIDIA con soporte bfloat16; el autor reporta unos 13 segundos por imagen de 832×1216 en una RTX 4090 tras la compilación.
- Apple Silicon: Mac con PyTorch 2.14 o posterior y 16 GB de memoria o más; una imagen de 832×1216 tarda unos minutos en un M5.
- Cabe en GPU de consumo: sí, en tarjetas NVIDIA con al menos 9 GB de VRAM libre y soporte bfloat16.
- Opciones de despliegue: paquete Python `dflow` (inferencia y entrenamiento de referencia), nodos personalizados de ComfyUI con workflows de ejemplo, e inferencia int8 opcional. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: alrededor de 13 segundos por imagen de 832×1216 en RTX 4090 tras la compilación inicial; primera imagen con 30-45 segundos adicionales de compilación con `torch.compile`.
- Requisitos de software: Python 3.12 o posterior, PyTorch 2.13 con CUDA (o PyTorch 2.14 o posterior en Apple Silicon); en Windows, la compilación en GPU NVIDIA requiere el paquete `triton-windows`.
- Tamaño del repositorio: 56.0 GB (incluye pesos, código, nodos de ComfyUI y galería de imágenes; la descarga puede excluir `assets/*`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dflow_2b | 2.133.866.592 (denoiser) | no disponible | no disponible (13 s/imagen 832×1216 en RTX 4090) | Apache 2.0 (codificador T5Gemma bajo Gemma Terms of Use) | Hugging Face, ComfyUI, Python |
| MOSS-Image | no disponible | no disponible | no disponible | no disponible | GitHub (OpenMOSS); su formato de layout es referencia para dflow_2b |
| google/t5gemma-2-270m-270m | 270M (codificador de texto) | no disponible | no disponible | Gemma Terms of Use | Hugging Face; usado como codificador de texto por dflow_2b |

No se dispone de datos suficientes en la información proporcionada para comparar dflow_2b con otros modelos de texto a imagen de escala similar (por ejemplo, modelos de difusión de 2B parámetros de otros autores), ya que no se han publicado benchmarks ni se han listado alternativas comparables.

## Limitaciones y advertencias

- Sesgos conocidos: el entrenamiento se realizó mayoritariamente sobre fotografías y arte clásico, lo que puede sesgar el estilo y el contenido hacia esos dominios y limitar la fidelidad en otros estilos (ilustración moderna, anime, etc.).
- Riesgo de alucinación: como todo modelo generativo de imagen, puede producir detalles inconsistentes con el prompt, especialmente en escenas complejas o con múltiples objetos.
- Limitaciones de contexto o idioma: no se especifican idiomas soportados; el codificador de texto es T5Gemma 2 270M, pero no hay datos sobre cobertura multilingüe.
- Restricciones de licencia: el modelo se publica bajo Apache 2.0, pero el codificador de texto T5Gemma 2 270M se distribuye bajo Gemma Terms of Use, por lo que el uso comercial debe cumplir ambas licencias.
- Caveats para producción: el modelo fue entrenado desde cero en una única GPU, por lo que su calidad y cobertura pueden ser inferiores a las de modelos entrenados a mayor escala; no se han publicado benchmarks que permitan evaluar su rendimiento frente a alternativas.
- Requisitos de compilación: la generación usa `torch.compile`, lo que añade 30-45 segundos de compilación en la primera imagen; en Windows con GPU NVIDIA es necesario instalar `triton-windows`.
- Tamaño del repositorio: 56.0 GB, lo que puede ser un inconveniente en entornos con espacio limitado; se recomienda excluir `assets/*` en la descarga.
- El autoencoder dinac3_96 se descarga automáticamente en el primer uso, lo que requiere conexión a red en el primer arranque.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/data-archetype/dflow_2b
- Autoencoder dinac3_96: https://huggingface.co/data-archetype/dinac3_96
- Codificador de texto base (T5Gemma 2 270M): https://huggingface.co/google/t5gemma-2-270m-270m
- Galería de ejemplos: https://huggingface.co/data-archetype/dflow_2b/blob/main/GALLERY.md
- Manual: https://huggingface.co/data-archetype/dflow_2b/blob/main/MANUAL.md
- Informe técnico: https://huggingface.co/data-archetype/dflow_2b/blob/main/TECHNICAL_REPORT.md
- Notas de versión: https://huggingface.co/data-archetype/dflow_2b/blob/main/RELEASES.md
- Guía de entrenamiento: https://huggingface.co/data-archetype/dflow_2b/blob/main/TRAINING.md
- MOSS-Image (referencia del formato de layout): https://github.com/OpenMOSS/MOSS-Image
