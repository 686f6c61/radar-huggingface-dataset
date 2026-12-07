# 5CD-AI/Vintern-3B-R-beta

## Resumen

Vintern-3B-R-beta es un modelo de lenguaje multimodal (image-text-to-text) desarrollado por 5CD-AI, orientado a razonamiento visual complejo con capacidades de cadena de pensamiento (chain-of-thought) estructurada. Se construye mediante fine-tuning de Qwen/Qwen2.5-3B-Instruct y emplea la arquitectura InternVL para la integración de visión y lenguaje, con un total de 3.712.637.952 parámetros. El modelo se posiciona como la versión "base" de razonamiento previa a un refuerzo posterior mediante RL.

El modelo aborda el problema del razonamiento multimodal de varios pasos sobre imágenes, descomponiendo cada paso en sub-pasos estructurados mediante etiquetas específicas (SUMMARY, CAPTION, FIND_CANDIDATES_REASONING, TOP3_CANDIDATES, REASONING, COUNTER_ARGUMENTS). Está especialmente optimizado para documentos estructurados complejos y preguntas que requieren análisis detallado de contenido visual, con foco en vietnamita, aunque también soporta inglés y chino.

Es relevante ahora porque representa un intento de trasladar el paradigma de razonamiento tipo o1 a modelos multimodales de tamaño reducido (3B), entrenado sobre el dataset LLaVA-CoT-o1-Instruct del mismo autor, uno de los datasets más populares de 2024. Su licencia es restrictiva (Qwen Research License, no comercial) y está condicionada adicionalmente por los términos de HANDS-VNOnDB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | InternVL (transformer multimodal, vision encoder + LLM decoder), fine-tune de Qwen2.5-3B-Instruct |
| Parámetros totales | 3.712.637.952 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas en la información disponible) |
| Idiomas soportados | vietnamita (vi), inglés (en), chino (zh) |
| Licencia | Qwen Research License (no comercial desde noviembre de 2026) + condiciones HANDS-VNOnDB |
| Formato de pesos | safetensors |
| Pipeline | image-text-to-text |
| Librería | transformers (custom_code, internvl_chat) |
| Tamaño del repositorio | 7,4 GB |
| Dataset de entrenamiento | 5CD-AI/LLaVA-CoT-o1-Instruct (y datos derivados de HANDS-VNOnDB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura InternVL, que combina un codificador visual con un decoder de lenguaje basado en Qwen2.5-3B-Instruct. La integración multimodal se realiza mediante proyección de las representaciones visuales al espacio del modelo de lenguaje, siguiendo el esquema internvl_chat. El fine-tuning parte de Qwen2.5-3B-Instruct, un transformer decoder-only de 3B parámetros, sobre el que se añaden capacidades de percepción visual y razonamiento estructurado.

El entrenamiento se realizó sobre el dataset LLaVA-CoT-o1-Instruct, creado por el mismo autor, que proporciona ejemplos de razonamiento multimodal estructurado en pasos (summary, caption, razonamiento de candidatos, top-3 candidatos, razonamiento principal y contraargumentos). Adicionalmente, el modelo incorpora datos derivados de la base de datos HANDS-VNOnDB (a través de imágenes UIT-HWDB incluidas en Viet-Handwriting-gemini-VQA), lo que explica las restricciones de uso no comercial. La model card indica que esta es la versión base antes de un refuerzo posterior mediante RL, por lo que el alineamiento por preferencias (RLHF/DPO) no se ha aplicado todavía de forma declarada.

## Capacidades

- Razonamiento visual de varios pasos sobre imágenes, con descomposición explícita en sub-pasos estructurados.
- Generación de texto y razonamiento multimodal (image-text-to-text).
- Reconocimiento y análisis de documentos estructurados complejos (menús, tablas, formularios).
- OCR en vietnamita, con rendimiento algo inferior en textos borrosos o poco nítidos según la model card.
- Respuesta a preguntas complejas basadas en imágenes, incluyendo comparación de datos extraídos.
- Generación de contraargumentos y razonamiento tipo "counter-arguments" dentro del flujo estructurado.
- Soporte multilingüe limitado a vietnamita, inglés y chino.
- Capacidad de cadena de pensamiento estructurada mediante etiquetas de razonamiento (SUMMARY, CAPTION, REASONING, etc.).
- No se documenta soporte explícito de tool calling / function calling en la información disponible.
- No se documenta soporte de agentes multi-paso más allá del razonamiento interno estructurado.
- No se documentan capacidades de audio ni visión en vídeo.

## Casos de uso

- Análisis de menús y cartas de restaurantes: el modelo puede extraer precios de todos los platos de una imagen de menú, compararlos y determinar el más caro o el más barato, como demuestra el ejemplo de la model card con un menú vietnamita.
- Digitalización de documentos estructurados: extracción de tablas, formularios y listados con razonamiento sobre los datos, adecuado para documentos con estructura compleja donde un OCR simple no basta.
- Atención al cliente con soporte visual: gestión de consultas multi-turno donde el usuario envía capturas de facturas, tickets o productos y el modelo razona sobre ellos en vietnamita, inglés o chino.
- Verificación y auditoría de documentos: el modo de contraargumentos permite revisar datos extraídos y señalar posibles inconsistencias o supuestos, útil en procesos de control de calidad documental.
- Educación y tutoría: resolución razonada de problemas a partir de imágenes (por ejemplo, ejercicios o menús con precios), explicando cada paso del razonamiento.
- Investigación en razonamiento multimodal: como modelo base de 3B para experimentar con cadenas de pensamiento estructuradas antes de aplicar RL, adecuado para laboratorios con recursos limitados.
- Procesamiento de escritura manuscrita vietnamita: aunque con limitaciones en textos borrosos, puede emplearse en tareas de reconocimiento y razonamiento sobre documentos manuscritos del dominio vietnamita.

## Benchmarks y rendimiento

La model card menciona que Vintern-3B-R-beta supera a versiones anteriores en varios benchmarks, pero los resultados se presentan únicamente como imagen (PNG) sin valores numéricos en el texto disponible. No se han publicado resultados de benchmarks en formato numérico en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp16/bf16): aproximadamente 7,5-8 GB solo para los pesos, más overhead de activaciones y del codificador visual; en la práctica, unos 10-12 GB.
- Cuantización a 8 bits: aproximadamente 4-5 GB de pesos, viable en GPUs consumer de gama alta.
- Cuantización a 4 bits: aproximadamente 2-3 GB de pesos, aunque no se publican pesos GGUF/AWQ oficiales en la información disponible.
- GPU recomendadas: A100 o H100 para producción en fp16; RTX 4090, RTX 3090 o RTX 4080 para inferencia en fp16 o 8 bits.
- Cabe en GPU consumer: sí, en RTX 3090/4090 (24 GB) con holgura en fp16, y en GPUs de 12-16 GB con cuantización.
- Opciones de despliegue: transformers con internvl_chat (custom_code); vLLM, llama.cpp, Ollama o TGI no están confirmados en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| Vintern-3B-R-beta | 3,7B | no disponible | vi, en, zh | Qwen Research (no comercial) | Razonamiento multimodal estructurado |
| Vintern-1B-v3_5 (mismo autor) | ~1B | no disponible | vi, en, zh | no disponible en esta ficha | OCR vietnamita rápido y fiable |
| Qwen2.5-3B-Instruct (base) | 3B | no disponible | multilingüe | Qwen Research | LLM de texto, sin visión |

La comparación con modelos multimodales de tamaño similar (por ejemplo, InternVL2-2B o Qwen2-VL-2B) no está disponible en la información proporcionada. La model card únicamente contrasta con Vintern-1B-v3_5, indicando que este último es más rápido y fiable para OCR vietnamita simple, mientras que Vintern-3B-R-beta es superior para preguntas complejas y documentos estructurados.

## Limitaciones y advertencias

- Licencia no comercial: desde noviembre de 2026 el modelo se distribuye bajo Qwen Research License, solo para uso no comercial, pese a haber estado listado previamente como MIT.
- Restricción adicional por datos de entrenamiento: el uso está sujeto a las condiciones de HANDS-VNOnDB, que también limitan a fines no comerciales.
- El OCR en textos borrosos o poco nítidos puede verse afectado negativamente debido al enfoque del entrenamiento en razonamiento.
- Es una versión "beta" y base, previa al refuerzo mediante RL, por lo que su alineamiento y robustez pueden ser inferiores a versiones finales.
- Riesgo de alucinación en la extracción de datos de imágenes, mitigado parcialmente por el flujo de contraargumentos pero no eliminado.
- Cobertura lingüística limitada a vietnamita, inglés y chino; no se garantiza un rendimiento adecuado en castellano.
- Longitud de contexto no documentada, lo que dificulta planificar su uso en documentos muy extensos.
- No se documentan capacidades de tool calling ni de agentes, lo que limita su integración en pipelines automatizados complejos.
- El repositorio incluye código personalizado (custom_code, internvl_chat), lo que puede requerir versiones específicas de transformers y complicar el despliegue estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/5CD-AI/Vintern-3B-R-beta
- Dataset LLaVA-CoT-o1-Instruct: https://huggingface.co/datasets/5CD-AI/LLaVA-CoT-o1-Instruct
- Modelo base Qwen2.5-3B-Instruct: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Vintern-1B-v3_5 (modelo hermano): https://huggingface.co/5CD-AI/Vintern-1B-v3_5
- Condiciones de uso de HANDS-VNOnDB: https://zenodo.org/records/23864366
- Paper de referencia (arXiv:2408.12480): https://arxiv.org/abs/2408.12480
- Licencia Qwen Research (archivo LICENSE en el repo): https://huggingface.co/5CD-AI/Vintern-3B-R-beta/blob/main/LICENSE
