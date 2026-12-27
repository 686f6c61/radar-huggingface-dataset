# mradermacher/gemma-4-31B-it-uncensored-heretic-i1-GGUF

## Resumen
`mradermacher/gemma-4-31B-it-uncensored-heretic-i1-GGUF` es una colección de cuantizaciones GGUF de tercera generación (formato i1, basadas en matrices de importancia) generadas por mradermacher a partir del modelo `llmfan46/gemma-4-31B-it-uncensored-heretic-v1`, una variante «abliterated» (censura eliminada) del Gemma 4 31B instruction-tuned de Google. El modelo cuenta con 30.697.345.596 parámetros según los metadatos del Hub y conserva la naturaleza multimodal de la familia Gemma 4: el propio README indica que se trata de un modelo de visión cuyos ficheros mmproj, si existen, se alojan en el repositorio estático asociado.

El propósito de esta variante es ofrecer un Gemma 4 31B sin los filtros de rechazo típicos del modelo alineado, manteniendo el formato de conversación y la arquitectura originales, pero redistribuido en decenas de ficheros GGUF con niveles de cuantización desde IQ1_S (7,3 GB) hasta Q6_K. El repositorio, de 334,8 GB, agrupa todos los pesos cuantizados en un único paquete para facilitar el despliegue en `llama.cpp`, Ollama u otros motores compatibles con GGUF.

Es relevante ahora porque combina tres factores poco habituales: un modelo base instructivo de última generación (Gemma 4), una modificación de alineación que amplía el espacio de respuestas permitidas y un conjunto muy granular de cuantizaciones i1 (imatrix) que permite ejecutar el modelo en hardware muy diverso, desde GPUs consumer de gama alta hasta entornos con VRAM limitada si se acepta la pérdida de calidad asociada a cuantizaciones de 1 a 3 bits.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gemma 4; el repositorio solo indica que es un modelo GGUF de visión derivado de `llmfan46/gemma-4-31B-it-uncensored-heretic-v1`) |
| Parámetros totales | 30.697.345.596 (metadatos Hub) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | i1 (imatrix): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M (y Q6_K anunciado en los tags del README) |
| Idiomas soportados | inglés (según metadatos; el README declara `language: en`) |
| Licencia | apache-2.0 en metadatos, con `license_link` apuntando a la licencia de Gemma 4 de Google |
| Formato de pesos | GGUF (cuantizado, con fichero imatrix adicional para crear cuantizaciones propias); el modelo base está en formato Hugging Face/transformers |
| Tamaño del repositorio | 334,8 GB |
| Modelo base | `llmfan46/gemma-4-31B-it-uncensored-heretic-v1` |
| Versión de cuantización | quantize_version 2, output_tensor_quantised 1, convert_type hf (según comentarios del README) |
| Descargas / likes | 38.976 descargas, 7 likes |

## Arquitectura y entrenamiento
No se dispone de información detallada en el repositorio sobre la arquitectura interna del modelo base (número de capas, dimensión del modelo, mecanismo de atención, longitud de contexto nativa, etc.). Los metadatos indican que se trata de Gemma 4 31B instruction-tuned, lo que implica la arquitectura transformer estándar de la familia Gemma, y que la variante ha sido sometida a un proceso de «abliteration» (eliminación de la censura mediante intervención sobre los pesos, típicamente por ortonormalización de direcciones de rechazo) para producir el modelo `gemma-4-31B-it-uncensored-heretic-v1`. No hay datos del número de tokens de entrenamiento, composición del dataset ni si se aplicó RLHF o DPO distinto del proceso de alineación original de Gemma 4.

El trabajo específico de este repositorio es exclusivamente la cuantización con matrices de importancia (imatrix) en formato i1. El fichero imatrix (0,1 GB) permite generar cuantizaciones propias; el resto de ficheros GGUF cubren desde calidad casi experimental (IQ1_S, 7,3 GB, «para los desesperados») hasta cuantizaciones de alta calidad (Q5_K_M, 21,9 GB). El README advierte explícitamente de que las cuantizaciones IQ son preferibles a las no-IQ de tamaño similar y marca varias como de calidad baja (Q2_K_S, Q2_K, IQ3_XXS). Al ser un modelo de visión, los ficheros mmproj se ubican en el repositorio estático `mradermacher/gemma-4-31B-it-uncensored-heretic-GGUF`, no en este.

## Capacidades
- Generación de texto conversacional en inglés, con la capacidad instructiva heredada de Gemma 4 31B `-it`.
- Capacidad multimodal de visión (el README califica el modelo como «vision model»); requiere los ficheros mmproj del repositorio estático para el proyector visual.
- Etiquetas del repositorio (`heretic`, `uncensored`, `decensored`, `abliterated`, `ara`) indican un ajuste orientado a reducir los rechazos del modelo alineado original, ampliando el rango de temas tratados sin aplicar el filtrado estándar.
- Uso como endpoint compatible con API de chat (`endpoints_compatible` en los tags) y pipeline conversacional.
- No se documentan capacidades específicas de tool calling, function calling, agentes o razonamiento multi-paso en la información disponible; habría que asumir las del modelo base Gemma 4 31B `-it`, pero no están verificadas en este repositorio.
- Capacidades multilingües no documentadas: la ficha del Hub indica únicamente inglés (`en`).

## Casos de uso
- Investigación en seguridad de LLM y estudios de alineación: el modelo permite analizar cómo cambia el comportamiento de Gemma 4 31B tras la abliteración, comparando tasas de rechazo y estilos de respuesta frente al modelo original en entornos controlados.
- Generación creativa y escritura de ficción sin filtrado: el modelo conserva la capacidad conversacional de Gemma 4 31B `-it` pero sin las negativas habituales, lo que lo hace útil para proyectos de narrativa, roleplay o guiones donde el modelo alineado rechazaba peticiones legítimas.
- Despliegue local en GPU consumer: la cuantización i1-Q4_K_M (18,8 GB) o Q4_K_S (17,9 GB) permite ejecutar el modelo en tarjetas con 24 GB de VRAM (RTX 3090, RTX 4090) mediante `llama.cpp` u Ollama, algo imposible con el modelo en `fp16` (unos 61 GB de pesos).
- Análisis de documentos e imágenes en local: al ser un modelo de visión y estar cuantizado en GGUF, puede usarse con `llama.cpp` para tareas de descripción de imágenes, extracción de información de capturas o soporte a pipelines de OCR sin depender de servicios en la nube.
- Evaluación comparativa de cuantizaciones: la gran cantidad de niveles i1 desde IQ1_S a Q5_K_M permite estudiar la degradación de calidad por bit y elegir el mejor compromiso tamaño/calidad para un hardware concreto.
- Prototipos de asistentes conversacionales en inglés con requisitos de contenido amplios: chats de atención técnica o de ocio que requieran tratar temas sensibles sin las restricciones del modelo original, siempre con las salvaguardas adecuadas a nivel de aplicación.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente igual al tamaño del fichero GGUF más una reserva para el contexto y el KV cache. Como referencia: IQ1_S (7,3 GB) cabe en GPUs de 8-10 GB; IQ3_S (13,9 GB) o Q3_K_M (15,4 GB) caben en 16 GB; Q4_K_M (18,8 GB) cabe en 24 GB con margen para contexto moderado.
- El modelo en precisión completa requeriría unos 61 GB en fp16 y más de 120 GB en fp32, fuera del alcance de GPUs consumer.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o RTX 4090 24 GB para cuantizaciones Q4/Q5; en 16 GB (RTX 4060 Ti 16 GB, A4000) funcionan con holgura IQ3/Q3; en 12 GB solo cuantizaciones IQ2 o inferiores con pérdida notable de calidad.
- Cabe en GPU consumer: sí, desde 12 GB con cuantizaciones bajas y desde 24 GB con Q4_K_M/Q5_K_S.
- Opciones de despliegue: `llama.cpp`, Ollama, LM Studio, kobold.cpp y servidores basados en ggml; para el modelo sin cuantizar, transformers con vLLM o TGI.
- Latencia y throughput: no disponibles; no se han publicado mediciones en el repositorio.
- Tamaño total del repositorio: 334,8 GB; conviene descargar solo los ficheros GGUF necesarios y, para visión, el mmproj del repositorio estático.

## Comparativa con modelos similares
| Modelo | Parámetros | Cuantización | Licencia | Notas |
|---|---|---|---|---|
| `mradermacher/gemma-4-31B-it-uncensored-heretic-i1-GGUF` | 30,7 mil millones | GGUF i1, de IQ1_S a Q6_K | apache-2.0 (metadatos) con licencia Gemma 4 | GGUF dinámico con imatrix; modelo de visión |
| `mradermacher/gemma-4-31B-it-uncensored-heretic-GGUF` | 30,7 mil millones | GGUF estático | apache-2.0 (metadatos) | Repositorio hermano con cuantizaciones estáticas y ficheros mmproj |
| `llmfan46/gemma-4-31B-it-uncensored-heretic-v1` | 30,7 mil millones | Safetensors (transformers) | apache-2.0 (metadatos) | Modelo base del que derivan las cuantizaciones |
| Gemma 4 31B-it original | 31 mil millones aprox. | No disponible en la información | Licencia Gemma 4 | Modelo alineado original de Google; no se dispone de datos de comparación directa |

No se dispone de benchmarks comparativos publicados que permitan contrastar rendimiento, contexto o calidad entre estas variantes.

## Limitaciones y advertencias
- El modelo ha sido «abliterated»: se ha eliminado total o parcialmente el mecanismo de rechazo. Puede generar contenido sensible, inapropiado o inseguro y no debe ponerse en producción expuesto directamente a usuarios sin filtros adicionales.
- Riesgo de alucinación: al ser un modelo cuantizado y con la alineación modificada, la tasa de alucinaciones puede ser igual o superior a la del modelo original; no hay mediciones publicadas.
- Las cuantizaciones de baja precisión (IQ1_S, IQ1_M, IQ2_XXS, Q2_K_S) degradan notablemente la calidad; el propio README las desaconseja salvo en situaciones de recursos muy limitados.
- El repositorio declara `license: apache-2.0` en crudo, pero el campo `license_link` apunta a la licencia de Gemma 4 de Google (`https://ai.google.dev/gemma/docs/gemma_4_license`), que puede imponer restricciones adicionales al uso comercial. Es necesario revisar la licencia completa antes de un uso en producción.
- Idioma: la ficha del Hub indica solo inglés; no hay garantía de rendimiento en castellano ni en otros idiomas.
- Capacidad de contexto: no disponible; no se ha documentado la longitud de contexto nativa ni si la cuantización la mantiene.
- No hay datos de benchmarks, latencia ni throughput publicados; cualquier estimación de rendimiento es extrapolada.
- El tamaño de 334,8 GB del repositorio puede llevar a descargas incompletas o a fallos de almacenamiento en entornos con espacio limitado; descargar selectivamente.
- Para visión es necesario obtener los ficheros mmproj del repositorio estático, no de este.

## Enlaces
- Hugging Face: https://huggingface.co/mradermacher/gemma-4-31B-it-uncensored-heretic-i1-GGUF
- Página de descarga conveniente: https://hf.tst.eu/model#gemma-4-31B-it-uncensored-heretic-i1-GGUF
- Repositorio estático (cuantizaciones y mmproj): https://huggingface.co/mradermacher/gemma-4-31B-it-uncensored-heretic-GGUF
- Modelo base: https://huggingface.co/llmfan46/gemma-4-31B-it-uncensored-heretic-v1
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Guía de uso de GGUF (referencia en el README): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
