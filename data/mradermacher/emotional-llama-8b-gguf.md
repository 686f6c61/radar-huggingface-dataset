# mradermacher/Emotional-llama-8B-GGUF

## Resumen
Emotional-llama-8B-GGUF es la versión cuantizada en formato GGUF del modelo OEvortex/Emotional-llama-8B, un modelo conversacional de 8.030.277.632 parámetros derivado de la familia Llama 3. La cuantización la publica mradermacher, autor especializado en conversiones GGUF para llama.cpp y entornos de inferencia local.

El paquete ofrece 12 variantes estáticas en el rango de Q2_K (3,3 GB) a f16 (16,2 GB), lo que permite ejecutar el modelo en GPU de consumo e incluso en CPU, cubriendo necesidades desde entornos con VRAM limitada hasta ejecuciones sin pérdida apreciable de calidad.

El modelo base está licenciado bajo llama3, por lo que su despliegue comercial requiere cumplir con las restricciones de la licencia Llama 3. Esto no es un modelo nuevo desde el punto de vista arquitectónico; su valor está en la capa de cuantización estándar GGUF que facilita su uso en herramientas como llama.cpp, Ollama o LM Studio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de Llama 3; el paquete solo indica conversacional y base_model OEvortex/Emotional-llama-8B) |
| Parámetros totales | 8.030.277.632 |
| Parámetros activos | no disponible (no es un MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (inglés) |
| Licencia | llama3 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
El paquete GGUF no documenta cambios arquitectónicos propios. El modelo base OEvortex/Emotional-llama-8B es un modelo conversacional derivado de Llama 3 de ~8.030 millones de parámetros, con una sola matriz de pesos (no MoE) y licencia llama3. El ajuste fino se orienta a conversación con carga emocional, según indicaciones de la ficha de origen, pero la tarjeta no detalla la composición del dataset, el número de tokens de entrenamiento ni si se emplearon técnicas RLHF, DPO o SFT específicas.

La cuantización realizada por mradermacher utiliza cuantización estática (quantize_version 2, output_tensor_quantised 1, convert_type hf). No se han publicado cuantizaciones con imatrix ponderado para este modelo en el momento de la ficha, y la propia tarjeta indica que podrían no aparecer.

## Capacidades
- Generación de texto conversacional en inglés, orientada a diálogo con matiz emocional.
- Ajuste fino de estilo emocional y empático en las respuestas (según la denominación del modelo base).
- Instrucciones conversacionales multi-turno (la ficha del paquete indica parámetro "conversational").
- Compatible con endpoints de inferencia (tag endpoints_compatible).
- Soporte de ejecución local mediante llama.cpp y runtimes compatibles con GGUF.
- Capacidades de razonamiento avanzado, código, matemáticas, visión o tool calling: no disponible en la información proporcionada.
- Multilingüismo: limitado a inglés según la etiqueta language.

## Casos de uso
- Chat empático en aplicaciones locales: el modelo puede gestionar conversaciones en inglés con tono emocional usando cuantizaciones Q4_K_M (5,0 GB) en GPU de consumo, adecuado para prototipos de asistentes personales.
- Desarrollo de bots conversacionales en inglés: la versión Q4_K_S (4,8 GB) permite desplegar en una RTX 3060 o superior con latencia aceptable por respuesta.
- Investigación sobre estilos conversacionales: útil para comparar respuestas empáticas frente a modelos base Llama 3 sin ajuste emocional.
- Evaluación de la cuantización en calidad conversacional: las distintas variantes Q permiten medir cómo afecta la compresión a la generación en un mismo caso de uso.
- Prototipado de asistentes en entornos sin GPU dedicada: la variante Q2_K (3,3 GB) o Q3_K_S (3,8 GB) puede ejecutarse en CPU con llama.cpp para pruebas offline.
- Integración en pipelines de inferencia con endpoints compatibles: el tag endpoints_compatible facilita servir el modelo a través de servidores con API tipo OpenAI.
- Aplicaciones educativas en inglés: análisis de respuestas emocionales y generación guiada con un modelo de 8B ejecutable en un portátil con GPU de 8-12 GB.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- Inferencia en CPU: viable con Q2_K (3,3 GB) y Q3_K_S (3,8 GB); rendimiento y latencia dependen del número de núcleos y de la RAM disponible (no disponible).
- VRAM estimada en GPU para Q4_K_M (5,0 GB) y Q4_K_S (4,8 GB): en torno a 5-6 GB añadiendo overhead de contexto; apto para RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090.
- Q5_K_M (5,8 GB) y Q6_K (6,7 GB): cómodas en GPUs de 8-12 GB o superiores; Q6_K también en RTX 4090 con margen amplio.
- Q8_0 (8,6 GB): requiere GPU de 10-12 GB o superiores, o descarga parcial a CPU; en Apple Silicon puede funcionar con 16 GB de memoria unificada.
- f16 (16,2 GB): pensado para GPUs de 16 GB o más (A4000, RTX 4080 16 GB, A100 40 GB, H100 80 GB); "overkill" según la propia tarjeta.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, servidores compatibles con GGUF; para endpoints HTTP, runtimes con soporte de endpoints compatibles.
- Throughput y latencia: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Emotional-llama-8B-GGUF (este) | 8.030.277.632 | no disponible | GGUF (12 cuants) | llama3 | Hugging Face, 451 descargas, 0 likes |
| OEvortex/Emotional-llama-8B (base) | 8.030.277.632 | no disponible | safetensors (previsible) | llama3 | Hugging Face |
| Llama 3 8B instruct | ~8B | no disponible | varios | llama3 | ampliamente disponible |

## Limitaciones y advertencias
- Licencia llama3: el uso comercial está sujeto a los términos de la Llama 3 Community License; revisar obligaciones antes de producción.
- Solo inglés: no hay soporte documentado de otros idiomas como el español.
- La tarjeta no documenta la longitud de contexto, sesgos, datos de entrenamiento ni resultados de evaluación; los riesgos de alucinación no están caracterizados formalmente.
- Las cuantizaciones Q2_K, Q3_K_S y Q3_K_M tienen pérdida notable de calidad; la propia tarjeta marca Q3_K_M como "lower quality".
- No hay cuantizaciones imatrix ponderadas para este modelo en el momento de la ficha.
- El paquete declara pipeline y detalles de arquitectura como no disponibles; no debe asumirse soporte de tool calling, visión ni capacidades de agente sin verificarlas.
- El tamaño del repo (71,8 GB) incluye todas las variantes GGUF; para descarga hay que seleccionar un único fichero según requisitos de hardware.

## Enlaces
- Página del modelo en Hugging Face: https://huggingface.co/mradermacher/Emotional-llama-8B-GGUF
- Vista de descargas: https://hf.tst.eu/model#Emotional-llama-8B-GGUF
- Modelo base: https://huggingface.co/OEvortex/Emotional-llama-8B
- Peticiones de cuantización: https://huggingface.co/mradermacher/model_requests
- Guía de uso GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del cuantizador: https://www.nethype.de/
