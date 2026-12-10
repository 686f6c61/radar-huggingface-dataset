# amd/FLUX.1-schnell_io32_amdgpu

## Resumen

FLUX.1-schnell_io32_amdgpu es una conversión a ONNX del modelo de generación de imágenes FLUX.1-schnell de Black Forest Labs, optimizada por AMD para su ejecución en GPUs Radeon mediante el runtime AMICA y la librería OnnxStack. El modelo original es un transformer de difusión de tipo flow matching que genera imágenes a partir de texto en tan solo 1 a 4 pasos de inferencia, lo que lo convierte en una opción muy adecuada para despliegues con requisitos de latencia estrictos. Esta variante mantiene la licencia Apache 2.0 del original y añade una interfaz de entrada y salida en fp32 (`_io32`) que convierte internamente a fp16, facilitando la integración con pipelines existentes.

El repo incluye dos variantes de pesos del transformer: una en FP16 de 23,8 GB y otra cuantizada en FP8 (E4M3) con escalas por tensor de 15,2 GB. La variante FP8 mantiene en FP16 las capas sensibles (embeddings de tiempo y texto, y las capas de modulación `norm*.linear`) y cuantiza 418 matrices MatMul/Gemm, lo que permite reducir el peso del modelo sin degradar en exceso la calidad. En GPUs Radeon con núcleos matriciales FP8 (gfx12), AMICA fusiona la desquantización en un GEMM FP8 x FP8 con escalado dinámico por token de las activaciones (W8A8).

La relevancia actual de esta ficha radica en que permite ejecutar un modelo de difusión de última generación en hardware AMD consumer y profesional, un ecosistema tradicionalmente menos cubierto que el de NVIDIA. El modelo se distribuye como repo de 42,2 GB con pesos en formato ONNX, y está pensado para usarse con la aplicación Amuse o con OnnxStack en C#.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión (flow matching) para text-to-image, exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen; sin ventana de contexto de texto) |
| Tipos de cuantizacion | FP16 (transformer completo) y FP8 E4M3 con escala por tensor (W8A8 en hardware gfx12) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (transformer FP16 y FP8; text encoders, VAE, tokenizers y scheduler compartidos) |

## Arquitectura y entrenamiento

El modelo subyacente es FLUX.1-schnell, un transformer de difusión basado en flow matching entrenado por Black Forest Labs para generar imágenes en pocos pasos (1 a 4). Esta conversión de AMD no reentrena el modelo: exporta el grafo a ONNX y ofrece dos variantes de pesos del transformer. La variante FP16 pesa 23,8 GB. La variante FP8 (`transformer/fp8-w8a8/`) almacena 418 matrices MatMul/Gemm como `float8e4m3fn` con una escala fp16 por tensor calculada como `absmax / 448` y un nodo `DequantizeLinear` asociado; las 89 matrices sensibles (embeddings de tiempo y texto, y las capas de modulación `norm*.linear`) permanecen en FP16. El grafo FP8 es idéntico al grafo FP16 `_io32` más esos 418 nodos de desquantización, sin cambios en los cinco Casts de frontera.

La interfaz `_io32` significa que la entrada del modelo es fp32, se convierte internamente a fp16, se ejecutan las operaciones en fp16 y la salida final se escribe en fp32. La variante `_io16` equivalente (entrada y salida fp16) está disponible en `amd/FLUX.1-schnell_io16_amdgpu`. En runtimes sin soporte nativo de FP8, los nodos `DequantizeLinear` se ejecutan y el cómputo se realiza en fp16 (cuantización solo de pesos, con pesos más pequeños). En GPUs Radeon con núcleos matriciales FP8 (gfx12), AMICA fusiona la desquantización en un GEMM FP8 x FP8 con escalado dinámico por token de las activaciones, es decir, W8A8.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generación de imágenes a partir de prompts de texto (text-to-image).
- Generación en pocos pasos: el modelo original FLUX.1-schnell está diseñado para 1 a 4 pasos de inferencia, lo que reduce la latencia frente a modelos de difusión de 20 a 50 pasos.
- Control de la generación mediante `InferenceSteps`, `GuidanceScale` y selección de scheduler (por ejemplo, `FlowMatchEulerDiscrete`).
- Ejecución en GPUs AMD Radeon mediante el runtime AMICA y en otros runtimes ONNX (con o sin soporte FP8).
- Integración con la aplicación Amuse GUI y con la librería OnnxStack (C#).
- Compatibilidad con el ecosistema diffusers a través de `FluxPipeline`.
- Soporte de cuantización FP8 con escalas por tensor para reducir el peso del transformer.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo thinking, ya que es un modelo de generación de imágenes.

## Casos de uso

- Generación de imágenes en producción sobre GPUs AMD Radeon: el modelo se puede desplegar con AMICA u OnnxStack para servir imágenes a partir de prompts, aprovechando la variante FP8 para reducir el uso de VRAM en GPUs con núcleos matriciales FP8 (gfx12).
- Prototipado rápido de conceptos visuales: con 1 a 4 pasos de inferencia, es adecuado para iterar sobre prompts en herramientas de diseño y generar borradores de imágenes en segundos.
- Aplicaciones de escritorio con Amuse: la model card indica explícitamente el uso de la aplicación Amuse GUI con el modelo `_io32`, lo que facilita el despliegue local en estaciones de trabajo con GPU AMD.
- Integración en pipelines .NET/C#: mediante OnnxStack, el modelo se puede incorporar en aplicaciones empresariales existentes en C# que necesiten generar imágenes bajo demanda.
- Generación de imágenes por lotes en servidores con GPUs AMD: la variante FP8 reduce el peso del transformer de 23,8 GB a 15,2 GB, lo que permite alojar el modelo en GPUs con menos memoria o ejecutar más instancias por GPU.
- Evaluación comparativa de hardware AMD frente a NVIDIA: al ser una conversión oficial de AMD, sirve para medir el rendimiento de FLUX.1-schnell en Radeon AI PRO R9700 y otras GPUs con soporte AMICA.
- Investigación en cuantización de modelos de difusión: la separación entre pesos cuantizados (418 matrices) y pesos sensibles en FP16 (89 matrices) es un caso de estudio práctico de cuantización selectiva.

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados en la información disponible corresponden a la variante `_io16` medida en una Radeon AI PRO R9700 a 1024x1024:

| Metrica | FP16 | FP8 (W8A8) |
|---|---|---|
| Tiempo de inferencia (Radeon AI PRO R9700, 1024x1024) | 3938 ms | 2918 ms |
| SSIM frente a FP16 (media sobre 5 semillas) | referencia | 0,87 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que se trata de un modelo de generación de imágenes y no de lenguaje.

## Requisitos de hardware

- VRAM estimada: el transformer FP16 ocupa 23,8 GB y el FP8 15,2 GB; a ello hay que sumar los text encoders, el VAE y el resto de componentes del pipeline, por lo que se recomienda al menos 24 GB de VRAM para FP16 y alrededor de 16 GB para FP8.
- GPU recomendadas: Radeon AI PRO R9700 (medida en la model card) y otras GPUs AMD Radeon con soporte AMICA; las GPUs con núcleos matriciales FP8 (gfx12) son las que aprovechan la ruta W8A8.
- GPU consumer: cabe en GPUs consumer de gama alta con 24 GB o más de VRAM en FP16, y en GPUs con 16 GB o más en FP8; no se especifican modelos concretos en la información disponible.
- Opciones de despliegue: aplicación Amuse GUI, OnnxStack (C#) y runtimes ONNX genéricos; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 2918 ms por imagen en FP8 y 3938 ms en FP16 sobre Radeon AI PRO R9700 a 1024x1024 (medidos con el grafo `_io16`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FLUX.1-schnell_io32_amdgpu (este) | no disponible | no aplica | 2918 ms FP8 / 3938 ms FP16 en R9700 a 1024x1024 | Apache 2.0 | Hugging Face (amd) |
| FLUX.1-schnell (original) | no disponible | no aplica | no disponible en la informacion | Apache 2.0 | Hugging Face (black-forest-labs) |
| FLUX.1-schnell_io16_amdgpu | no disponible | no aplica | mismos pesos FP8 que la variante `_io32` | Apache 2.0 | Hugging Face (amd) |

No se dispone de datos de benchmarks comparativos con otros modelos de generación de imágenes en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; al ser un modelo text-to-image, puede reflejar sesgos presentes en sus datos de entrenamiento originales.
- Riesgo de alucinación visual: como todo modelo generativo de imágenes, puede producir resultados incoherentes o no fieles al prompt, especialmente con prompts ambiguos.
- Limitaciones de idioma: no se especifican los idiomas soportados; los prompts en castellano pueden funcionar peor que en inglés si el modelo original está optimizado para este último.
- Restricciones de licencia: la licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base FLUX.1-schnell de Black Forest Labs.
- Caveat de producción: la variante FP8 tiene una calidad ligeramente inferior a FP16 (SSIM medio de 0,87 sobre 5 semillas), por lo que en aplicaciones donde la fidelidad visual sea crítica se recomienda FP16.
- Dependencia de hardware: el máximo rendimiento FP8 (W8A8) requiere GPUs Radeon con núcleos matriciales FP8 (gfx12) y el runtime AMICA; en otros runtimes solo se obtiene cuantización de pesos.
- Madurez del ecosistema: con 15 descargas y 5 likes, el modelo tiene una adopción muy baja, lo que limita la disponibilidad de documentación, ejemplos y soporte comunitario.
- Tamaño del repo: 42,2 GB, lo que exige espacio en disco considerable y una descarga lenta en conexiones limitadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/amd/FLUX.1-schnell_io32_amdgpu
- Modelo original: https://huggingface.co/black-forest-labs/FLUX.1-schnell
- Variante `_io16`: https://huggingface.co/amd/FLUX.1-schnell_io16_amdgpu
- Aplicación Amuse GUI: https://www.amuse-ai.com/
- OnnxStack (repositorio): https://github.com/TensorStack-AI/OnnxStack
