# GrillingWithJorge/Qwen3.6-35B-A3B-oQ3.5h-fp16-mtp

## Resumen

Qwen3.6-35B-A3B-oQ3.5h-fp16-mtp es una cuantización mixta del modelo Qwen3.6-35B-A3B, publicada por el usuario GrillingWithJorge en Hugging Face. El checkpoint original pertenece a la familia Qwen3.5/3.6 de Alibaba, con arquitectura MoE (mezcla de expertos) y capacidades multimodales, tal como se deduce de la presencia de un módulo de visión en el checkpoint. Esta versión concreta no es un modelo nuevo, sino un artefacto de pesos cuantizados en formato MLX para su ejecución en hardware Apple Silicon.

La cuantización se ha realizado con oQ (oMLX v0.8.4), una herramienta de cuantización de precisión mixta que asigna distintos niveles de bits por tensor según su sensibilidad. El checkpoint resultante ocupa 19,7 GB en disco y contiene 6.438 millones de parámetros lógicos distribuidos entre el modelo de lenguaje (5.147 M), el módulo de visión (447 M) y una cabeza MTP (Multi-Token Prediction) de 845 M. El promedio efectivo es de 24,402 bits por peso, un valor alto para una cuantización etiquetada como "3-bit", lo que refleja que buena parte del almacenamiento se dedica a tensores en FP32/U32 (posiblemente escalas, biases y metadatos de cuantización).

Es relevante para desarrolladores que trabajan en Mac con MLX y quieren ejecutar localmente un modelo MoE multimodal con capacidad de predicción multi-token, sin depender de GPUs NVIDIA. No obstante, la información pública es muy escasa: la model card solo documenta la distribución de bits y el desglose de almacenamiento, sin datos de entrenamiento, benchmarks ni licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen3_5_moe) con módulo de visión y cabeza MTP; transformer con mezcla de expertos |
| Parametros totales | 6.438.385.392 (6,438 B) según safetensors |
| Parametros activos | no disponible (el nombre sugiere ~3B activos, pero no se confirma en la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ precisión mixta: affine 4-bit g64, 6-bit g64, 8-bit g64, 8-bit g128, FP16, FP32, U32; promedio 24,402 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX), cuantización oQ |
| Tamano del repo | 19,7 GB (18,290 GiB de pesos) |
| Libreria | mlx |
| Fecha de creacion | 2026-11-29 |
| Ultima actualizacion | 2026-12-11 |

## Arquitectura y entrenamiento

El checkpoint corresponde a un modelo de la familia Qwen3.5/3.6 con arquitectura de mezcla de expertos (MoE), según la etiqueta `qwen3_5_moe`. El desglose de almacenamiento confirma tres componentes: un modelo de lenguaje de 5.147 M de parámetros lógicos, un módulo de visión de 447 M y una cabeza MTP (Multi-Token Prediction) de 845 M. La presencia de MTP indica que el modelo incorpora decodificación especulativa nativa, una técnica que predice varios tokens por paso para acelerar la inferencia.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. La model card se limita a documentar el proceso de cuantización con oMLX v0.8.4 y la distribución de bits por tensor. La cuantización mixta asigna 4-bit (grupo 64) al 12,9% de los pesos, 6-bit (grupo 64) al 7,9%, 8-bit al 7,9%, FP16 al 1,0%, y el resto se almacena en FP32/U32 (70,2% combinado), lo que explica el elevado promedio de 24,4 bits/peso.

## Capacidades

- Generación de texto y razonamiento: el modelo base Qwen3.6 está diseñado para tareas de razonamiento, aunque no se detallan capacidades específicas en la información disponible.
- Procesamiento de visión: el checkpoint incluye un módulo de visión de 447 M de parámetros, lo que indica soporte multimodal (imagen + texto).
- Predicción multi-token (MTP): la cabeza MTP de 845 M permite decodificación especulativa, acelerando la generación.
- Soporte de tool calling / function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingües: no disponible.
- Modo thinking: no disponible.

## Casos de uso

- Inferencia local en Mac con MLX: el formato safetensors MLX y la cuantización mixta permiten ejecutar el modelo en Apple Silicon con memoria unificada, aprovechando la cabeza MTP para acelerar la generación.
- Prototipado multimodal en local: el módulo de visión permite experimentar con tareas imagen-texto sin depender de servicios en la nube, útil para investigadores que trabajan en entornos aislados.
- Evaluación de cuantizaciones: sirve como referencia para comparar la calidad de oQ frente a otras técnicas de cuantización (GGUF, AWQ, GPTQ) en un MoE multimodal.
- Generación de texto asistida por decodificación especulativa: la cabeza MTP permite medir el impacto de la predicción multi-token en latencia y throughput sobre hardware Apple.
- Desarrollo de pipelines de inferencia con MLX: integración en aplicaciones macOS/iOS que requieran un modelo MoE multimodal local con pesos ya cuantizados.
- Investigación sobre eficiencia de MoE: el checkpoint permite estudiar el comportamiento de un MoE con expertos cuantizados a distintos niveles de bits en tareas de lenguaje y visión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~19,7 GB de pesos en disco; en ejecución se requiere memoria adicional para activaciones y caché KV, por lo que se recomienda al menos 32 GB de memoria unificada.
- GPU recomendadas: hardware Apple Silicon con MLX (series M1/M2/M3/M4 Pro, Max o Ultra). No es compatible con CUDA de forma nativa.
- ¿Cabe en consumer GPU? No aplica en el sentido tradicional; en Apple Silicon, un Mac con 32 GB o más de memoria unificada puede ejecutarlo.
- Opciones de despliegue: MLX (librería `mlx`), oMLX. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-oQ3.5h-fp16-mtp | 6,438 B (lógicos) | no disponible | no disponible | safetensors MLX | Cuantización oQ mixta, MTP, visión |
| Qwen3.6-35B-A3B (original) | ~35 B totales, ~3 B activos (según nombre) | no disponible | no disponible | safetensors | Modelo base sin cuantizar |
| Otras cuantizaciones GGUF del mismo modelo | no disponible | no disponible | no disponible | GGUF | No verificadas en la información |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, riesgo de alucinación ni limitaciones de contexto o idioma.
- La licencia no está disponible, por lo que no se puede confirmar si el uso comercial está permitido. Se recomienda consultar la licencia del modelo base Qwen3.6 antes de usarlo en producción.
- El checkpoint es una cuantización de terceros (usuario GrillingWithJorge), no una publicación oficial de Alibaba; la calidad de la cuantización puede diferir del modelo original.
- El promedio de 24,4 bits/peso es engañoso respecto a la etiqueta "3-bit": la mayor parte del almacenamiento corresponde a tensores FP32/U32, probablemente metadatos de cuantización, lo que infla el tamaño del repo.
- Solo es compatible con MLX (Apple Silicon); no se puede usar con CUDA, llama.cpp ni otras herramientas estándar sin conversión.
- El número de descargas (38) y likes (0) es muy bajo, lo que sugiere poca validación comunitaria.
- No hay información sobre el contexto máximo soportado, lo que impide planificar su uso en tareas de contexto largo.

## Enlaces

- Hugging Face: https://huggingface.co/GrillingWithJorge/Qwen3.6-35B-A3B-oQ3.5h-fp16-mtp
- oQ / oMLX (herramienta de cuantización): https://github.com/jundot/omlx
- Modelo base Qwen3.6-35B-A3B: no disponible en la información proporcionada.
