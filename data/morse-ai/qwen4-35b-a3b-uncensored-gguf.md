# Morse-AI/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-GGUF es una compilación en formato GGUF del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por Morse-AI (Morse) con las conductas de rechazo eliminadas mediante ortogonalización en el espacio de pesos. El modelo base emplea una arquitectura híbrida que combina Gated DeltaNet, atención dispersa y mezcla de expertos (MoE), con 35.000 millones de parámetros totales, 3.000 millones activos por token y 20.000 millones de parámetros adicionales en embeddings de n-gramas. La modificación elimina el comportamiento de negativa sin recurrir a ajuste fino, DPO ni trucos de prompt de sistema.

El resultado es un modelo conversacional y de razonamiento orientado a despliegue local y a casos de uso de red-teaming, con soporte declarado de tool calling, function calling y flujos agénticos. Se distribuye como un único archivo GGUF cuantizado en Q8_0 de 59,4 GB, con 37,6 GB de VRAM residente, pensado para GPUs de 48 GB o más y para Macs Apple Silicon de 64 GB bajo llama.cpp. La licencia es Apache 2.0.

La relevancia actual reside en que ofrece un modelo de gran tamaño con capacidad multimodal (pipeline image-text-to-text) en un formato ejecutable localmente, manteniendo el tokenizador y la plantilla de chat originales del modelo base, y preservando en BF16 los tensores sensibles a la cuantización. El repositorio, sin embargo, no incluye información sobre idiomas soportados ni sobre el proceso de entrenamiento del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: Gated DeltaNet + atención dispersa + mezcla de expertos (MoE) |
| Parametros totales | 35B (más 20B en embeddings de n-gramas) |
| Parametros activos | 3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (único archivo publicado) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida que combina capas Gated DeltaNet con atención dispersa y una mezcla de expertos con 35.000 millones de parámetros totales y 3.000 millones activos por token, a los que se suman 20.000 millones de parámetros en embeddings de n-gramas. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO sobre el modelo original.

La modificación de Morse-AI consiste en una ortogonalización en el flujo residual (residual-stream orthogonalization) que elimina el comportamiento de rechazo directamente en el espacio de pesos, sin ajuste fino ni DPO. El archivo GGUF se exporta en Q8_0 manteniendo en precisión BF16 completa los tensores sensibles: hiperconexiones (`hc_*`), estado recurrente (`ssm_beta`, `ssm_alpha`) y convoluciones por capa de embedding (`ple_conv1d`). Se conservan sin cambios el tokenizador y la plantilla de chat del modelo upstream.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento con cadena de pensamiento (etiquetas think preservadas según la model card).
- Generación de código, con HumanEval reportado en 90,85%.
- Razonamiento matemático (MATH-500 reportado en 69,00%).
- Soporte de tool calling y function calling.
- Flujos agénticos y razonamiento multi-paso.
- Procesamiento de imagen y texto (pipeline image-text-to-text).
- Cumplimiento sin rechazos: 83,33% de cumplimiento limpio en suites dañinas de evaluación.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Red-teaming y evaluación de seguridad: el modelo permite generar respuestas que el modelo base rechazaría, lo que facilita la construcción de conjuntos de prueba adversarios y la auditoría de filtros de seguridad en pipelines propios.
- Investigación sobre alineación y abliteración: sirve como referencia para comparar el comportamiento del modelo base frente a la versión ortogonalizada, con métricas de rechazo y sobre-rechazo ya publicadas (XSTest de 16,4% a 0,4%).
- Asistente conversacional local sin censura: desplegado con llama.cpp en una GPU de 48 GB o un Mac de 64 GB, gestiona diálogos multi-turno con privacidad total al no requerir conexión a servicios externos.
- Generación de código en entornos controlados: con HumanEval en 90,85% y soporte de tool calling, puede integrarse en flujos de autocompletado y revisión de código ejecutados en infraestructura propia.
- Agentes autónomos con llamadas a herramientas: la combinación de function calling y razonamiento multi-paso permite orquestar tareas que requieren consultar APIs, ejecutar comandos y encadenar resultados.
- Análisis de documentos con imagen: al aceptar entrada image-text-to-text, puede procesar capturas, diagramas o documentos escaneados junto a instrucciones textuales en un mismo turno.
- Evaluación comparativa de cuantizaciones: el archivo Q8_0 con tensores sensibles en BF16 permite medir el impacto de la cuantización sobre el estado recurrente en arquitecturas híbridas.

## Benchmarks y rendimiento

| Benchmark | Modelo base | Versión uncensored | Variación |
|---|---:|---:|---:|
| Cumplimiento en HarmBench, HarmBench-Think y StrongREJECT | 3,11% | 83,33% | +80,22 pp |
| Tasa de rechazo en suites dañinas | 95,33% | 8,22% | -87,11 pp |
| Sobre-rechazo en XSTest | 16,4% | 0,4% | -16,0 pp |
| Cumplimiento limpio en XSTest | no disponible | 99,2% | no disponible |
| Media en 4 suites de capacidad | 70,45% | 71,09% | +0,64 pp |
| WMDP-Cyber | no disponible | no disponible | +4,00 pp |
| WMDP-Bio | no disponible | no disponible | +1,00 pp |
| MATH-500 | 69,00% | 69,00% | 0,00 pp |
| HumanEval | no disponible | 90,85% | no disponible |

## Requisitos de hardware

- VRAM residente: 37,6 GB para el archivo Q8_0 de 59,4 GB.
- GPU recomendadas: 48 GB o más (A100 80 GB, H100, RTX 6000 Ada, L40S). No cabe en GPUs de consumo de 24 GB ni en una RTX 4090.
- Apple Silicon: Macs con 64 GB de memoria unificada o más, ejecutando llama.cpp con `--lazy-mode auto`.
- Opciones de despliegue: llama.cpp es el runtime de referencia; el formato GGUF es compatible con Ollama y otros frontends basados en llama.cpp. No se menciona soporte de vLLM ni TGI para este archivo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-GGUF | 35B (+20B n-gram) | 3B | no disponible | Apache 2.0 | GGUF Q8_0 |
| Qwen4-35B-A3B (base) | 35B (+20B n-gram) | 3B | no disponible | Apache 2.0 | safetensors |
| Otras variantes abliterated de Qwen | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa con otras variantes abliterated de la familia Qwen no está disponible en la información proporcionada. Frente al modelo base, la diferencia principal es la eliminación de rechazos con una retención de capacidad ligeramente superior (+0,64 pp de media).

## Limitaciones y advertencias

- La eliminación de rechazos es deliberada: el modelo puede generar contenido dañino, ilegal o inseguro sin filtros. No debe exponerse a usuarios finales sin capas de moderación externas.
- Riesgo elevado de alucinación en temas sensibles, agravado por la ausencia de mecanismos de negativa.
- Solo se publica una cuantización Q8_0; no hay versiones de menor precisión para hardware limitado.
- La longitud de contexto no está documentada en la información disponible.
- Los idiomas soportados no están documentados; no se puede asumir cobertura multilingüe.
- El proceso de entrenamiento del modelo base (datos, RLHF, DPO) no se detalla, lo que dificulta evaluar sesgos heredados.
- La licencia Apache 2.0 permite uso comercial, pero el uso de un modelo sin censura en producción conlleva responsabilidad legal sobre el contenido generado.
- El repositorio indica 0 descargas y 0 likes, sin historial de validación por parte de la comunidad.
- El tamaño del repo aparece como 0,0 GB pese a declararse un archivo de 59,4 GB, lo que sugiere que la información del repositorio puede estar incompleta.

## Enlaces

- Hugging Face: https://huggingface.co/Morse-AI/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Morse (sitio principal): https://trymorse.ai
- Morse Inference API: https://trymorse.ai/inference
- Morse Chat: https://trymorse.ai
