# adpretko/celerity-504m-8k-103b-rd0p4

## Resumen
Celerity 504M 8K (variante rd0p4) es un modelo de lenguaje de 504 millones de parámetros desarrollado y publicado por el usuario adpretko en Hugging Face. Corresponde al experimento `cp_504_msl8k_103b/rd_0.4_cbcore2.6.0`, entrenado sobre un dataset de 103.000 millones de tokens con una longitud máxima de secuencia de 8.192 tokens (8K) y un valor de RD de 0,4. El identificador sugiere una arquitectura propia llamada Celerity con contexto de 8K y configuración de investigación.

El modelo se distribuye en formato bfloat16 para inferencia y requiere `trust_remote_code=True` para cargarse, lo que implica que su implementación depende de código personalizado incluido en el repositorio. El repositorio ocupa 1,0 GB, coherente con un modelo de ~504M parámetros en bfloat16 (aproximadamente 1 GB de pesos). No se dispone de información pública sobre licencia, idiomas soportados, benchmarks ni pipeline de uso.

Es relevante como ejemplo de publicación de checkpoints de investigación en modelos de tamaño medio (rango 500M) con contexto extendido de 8K, un formato habitual para experimentación académica con arquitecturas custom y datasets corregidos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (implementación custom "celerity", según tags) |
| Parámetros totales | 504M (según nombre del modelo) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (8K, según nombre) |
| Tipos de cuantización | No disponible (checkpoint en bfloat16) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | bfloat16 (custom, probablemente PyTorch; repo de 1,0 GB) |

## Arquitectura y entrenamiento
El modelo emplea una arquitectura Transformer denominada "celerity" en el tag del repositorio, con 504 millones de parámetros y una ventana de contexto de 8K. El nombre del experimento (`cp_504_msl8k_103b/rd_0.4_cbcore2.6.0`) indica una longitud máxima de secuencia de 8K (`msl8k`), un dataset de 103.000 millones de tokens (`103b`), un parámetro RD de 0,4 (`rd_0.4`) que la model card describe como el valor usado en entrenamiento, y valores ILD que corresponden a probabilidades máximas de dropout.

Se trata de un checkpoint final (`checkpoint_18608.mdl`) convertido a bfloat16 para inferencia mediante la revisión del convertidor `0e3d5d375695293479df9d2a3717f05f71a345b4`. La model card indica que los detalles de procedencia están en `training_provenance.json`. No se especifica si hubo RLHF, DPO u otras etapas de alineamiento, ni la composición del dataset de entrenamiento.

## Capacidades
- Generación de texto autoregresiva en el rango de 504M parámetros.
- Contexto de 8.192 tokens, apto para tareas con contexto medio.
- Carga mediante `trust_remote_code=True` con código personalizado del repositorio (requiere `model.eval()` para inferencia).
- No disponible: soporte de tool calling, capacidades de agente, visión, audio, modo de razonamiento o capacidades multilingües verificadas.

## Casos de uso
- Investigación sobre arquitecturas Transformer custom: el modelo sirve como checkpoint de referencia reproducible (`checkpoint_18608.mdl`) para validar el comportamiento de la arquitectura Celerity a 504M y 8K de contexto.
- Experimentos académicos de escalado a 500M: utilizable como línea base en estudios comparativos de modelos pequeños con datasets de 100.000 millones de tokens.
- Generación de texto en entornos con recursos limitados: con 1,0 GB de pesos en bfloat16 cabe fácilmente en GPU de consumo para pruebas de generación.
- Estudio de decodificación y sampling: modelo de tamaño manejable para analizar el impacto de RD e ILD en la calidad de generación.
- Prototipado en notebooks: su tamaño permite iteración rápida en entornos de desarrollo sin infraestructura de gran escala.
- Evaluación interna de mitigación de sesgos y toxicidad: los checkpoints de investigación de código abierto suelen usarse para análisis reproducible de riesgos, aunque la licencia y los datos del modelo no están documentados.
- Fine-tuning ligero: base candidata para ajuste con LoRA/QLoRA en tareas concretas, dado el bajo coste computacional de un modelo de 504M.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: ~1 GB en bfloat16; ~0,3-0,5 GB en cuantizaciones de 4 bits (no publicadas).
- GPU recomendadas: cualquier GPU con ≥2 GB de VRAM para inferencia en bfloat16 (RTX 3050, RTX 3060, T4).
- Cabe en GPU de consumo en cuantización y bfloat16.
- Opciones de despliegue: requiere `trust_remote_code=True`; no consta soporte verificado de vLLM, llama.cpp, Ollama o TGI (no hay pesos GGUF publicados).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Celerity 504M 8K (este) | 504M | 8K | No disponible | Hugging Face (custom code) |
| Qwen2.5-0.5B | 494M | 32K | Apache-2.0 | Hugging Face, vLLM, llama.cpp, Ollama |
| SmolLM2-360M | 360M | 8K | Apache-2.0 | Hugging Face, GGUF, llama.cpp |
| TinyLlama-1.1B | 1.1B | 2K | Apache-2.0 | Hugging Face, GGUF, llama.cpp |

Nota: los modelos comparables disponen de licencias claras, soporte en ecosistemas de inferencia estándar y documentación de benchmarks; Celerity carece de dichos datos.

## Limitaciones y advertencias
- Licencia no disponible: se desconoce si el uso comercial está permitido. No debe usarse en producción sin aclarar la licencia.
- Idiomas no documentados: no hay información sobre cobertura lingüística.
- Riesgo de alucinación: inherente a modelos generativos de este tamaño; sin benchmarks ni evaluaciones de seguridad publicadas.
- Requiere `trust_remote_code=True`, lo que ejecuta código arbitrario del repositorio; verificar auditoría del código antes de cargarlo.
- Modelo experimental de investigación: sin documentación de dataset, sesgos ni etapas de alineamiento (RLHF/DPO).
- Sin cuantizaciones GGUF publicadas: la integración en ecosistemas estándar de inferencia no está garantizada.
- Sin benchmark ni evaluación pública de rendimiento verificable.

## Enlaces
- Hugging Face: https://huggingface.co/adpretko/celerity-504m-8k-103b-rd0p4
- Repositorio de código / archivos de procedencia: `training_provenance.json` dentro del repositorio de Hugging Face.
- Paper, blog, demo: no disponibles.
