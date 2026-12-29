# meetara-lab/meetara-medgemma-1.5-4b-it-gguf

## Resumen

meeTARA MedGemma 1.5 4B IT GGUF es un empaquetado en formato GGUF del modelo multimodal `google/medgemma-1.5-4b-it`, una versión especializada en dominio médico construida por Google sobre la arquitectura Gemma 3. El repositorio lo publica el laboratorio meeTARA y ofrece un artefacto de texto cuantizado en Q4_K_M junto con un proyector de visión emparejado (`mmproj`) para inferencia local con llama.cpp. El pipeline declarado es `image-text-to-text`: el modelo acepta texto e imágenes y genera respuestas conversacionales en inglés.

El modelo base cuenta con 3.880.263.168 parámetros y está orientado a tareas de investigación y desarrollo en salud: interpretación de imágenes médicas, resumen de informes clínicos y respuesta a preguntas sobre contenido sanitario. La relevancia del empaquetado reside en que permite ejecutar este modelo médico en hardware de consumo mediante cuantización de 4 bits, sin requerir GPUs de centro de datos. El tamaño total del repositorio es de 3,3 GB.

Es importante señalar que meeTARA no declara fine-tuning propio ni cambios de arquitectura: el valor añadido es exclusivamente el empaquetado, la verificación mediante checksums SHA-256 y la integración con llama.cpp. La licencia no es Apache-2.0, sino los Health AI Developer Foundations Terms of Use de Google, con restricciones específicas para uso sanitario.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Gemma 3 (transformer multimodal con proyector de visión) |
| Parámetros totales | 3.880.263.168 (aproximadamente 3,88 B) |
| Parámetros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | Q4_K_M (artefacto publicado); el proyector de visión se distribuye como GGUF independiente |
| Idiomas soportados | inglés (en) |
| Licencia | Health AI Developer Foundations Terms of Use (licencia `other`, no Apache-2.0) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Gemma 3, un transformer multimodal que combina un modelo de lenguaje con un proyector de visión para procesar entradas de imagen y texto. En este repositorio el modelo se distribuye en dos artefactos: los pesos del modelo de texto en Q4_K_M (`meetara-medgemma-1.5-4b-it-Q4_K_M.gguf`) y el proyector multimodal (`meetara-vl-medgemma-1.5-4b-it.gguf`), necesario únicamente para inferencia con imágenes. El proyector no es un modelo de lenguaje autónomo.

No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO en el modelo base. La model card indica explícitamente que no hay fine-tuning por parte de meeTARA ni cambios de arquitectura: el trabajo consiste en la cuantización y el empaquetado. Se advierte de que la cuantización puede alterar la precisión, la calibración, el comportamiento de seguridad y el estilo de las respuestas, por lo que recomienda validar los artefactos frente a los pesos BF16/FP16 originales de Google.

## Capacidades

- Generación de texto conversacional en inglés con modo multi-turno (`-cnv` en llama.cpp).
- Comprensión de imágenes médicas y descripción de contenido visual (image-text-to-text).
- Razonamiento y respuesta a preguntas sobre contenido clínico y sanitario.
- Soporte de inferencia multimodal mediante `llama-mtmd-cli` con el proyector de visión emparejado.
- Capacidad de expresar incertidumbre en las respuestas (el ejemplo de la model card solicita explícitamente indicar la incertidumbre).
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes o modo de razonamiento extendido.

## Casos de uso

- Descripción asistida de imágenes médicas: usar `llama-mtmd-cli` con el proyector de visión para generar descripciones estructuradas de radiografías o fotografías clínicas, con indicación explícita de incertidumbre, como apoyo a la revisión por personal cualificado.
- Investigación en visión por computador médica: servir como modelo base cuantizado para experimentos de evaluación de robustez, comparación de cuantizaciones o estudio de sesgos en entornos de laboratorio con recursos limitados.
- Prototipado de asistentes clínicos en local: desplegar el modelo en estaciones de trabajo sin conexión a la nube para pruebas de concepto de resumen de notas clínicas, siempre con revisión humana y cumplimiento de la normativa de privacidad.
- Educación y formación sanitaria: generar explicaciones de conceptos médicos o casos de estudio en inglés para materiales formativos, aprovechando su entrenamiento en dominio sanitario.
- Evaluación de cuantización: comparar el rendimiento del Q4_K_M frente a los pesos BF16/FP16 del modelo base en tareas de texto e imagen, tal como sugiere la propia model card.
- Integración en pipelines de investigación reproducibles: el repositorio incluye `SHA256SUMS.txt` y `provenance.json`, lo que facilita la verificación de integridad en entornos de investigación con requisitos de trazabilidad.
- Chat multimodal de bajo coste: ejecutar en una GPU de consumo un modelo médico conversacional que acepta imágenes, para demos y validaciones internas sin infraestructura de centro de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni métricas específicas de tareas médicas o de visión, y recomienda validar los artefactos cuantizados frente a los pesos originales del modelo base.

## Requisitos de hardware

- VRAM estimada: con pesos Q4_K_M de aproximadamente 3,88 B parámetros, el artefacto de texto ocupa del orden de 2-3 GB; el proyector de visión añade espacio adicional. El repositorio completo pesa 3,3 GB.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, debería caber en GPUs de consumo con 6-8 GB de VRAM o más, aunque no se confirma en la documentación.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño de los artefactos, pero no se especifican modelos concretos.
- Opciones de despliegue: llama.cpp (runtime principal declarado), con `llama-cli` para texto y `llama-mtmd-cli` para multimodal. El tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia, aunque no se detalla.
- Latencia y throughput: no disponible. La model card muestra un ejemplo con `-n 1024 -t 6` (6 hilos), sin cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| meeTARA MedGemma 1.5 4B IT GGUF | ~3,88 B | no disponible | texto + imagen | HAI-DEF Terms of Use | GGUF en Hugging Face (llama.cpp) |
| google/medgemma-1.5-4b-it (base) | ~3,88 B | no disponible | texto + imagen | HAI-DEF Terms of Use | Pesos originales en Hugging Face |
| meeTARA MedGemma 2 E4B IT GGUF | no disponible | no disponible | texto + imagen | no disponible | GGUF en Hugging Face (llama.cpp) |
| meeTARA Gemma 4 E4B | no disponible | no disponible | no disponible | no disponible | GGUF en Hugging Face (llama.cpp) |

Los modelos comparables listados son del mismo autor (meeTARA) y de la misma familia (Gemma/MedGemma). No se dispone de datos de rendimiento para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- Modelo de investigación y desarrollo: no sustituye el juicio clínico, el diagnóstico, el manejo de pacientes ni software médico regulado. No usar sus salidas para decisiones de diagnóstico o tratamiento sin revisión clínica independiente y cualificada.
- Riesgo de alucinación: como modelo de lenguaje, puede generar contenido plausible pero incorrecto; la model card recomienda pedir explícitamente que indique incertidumbre.
- La cuantización Q4_K_M puede degradar precisión, calibración, comportamiento de seguridad y estilo de salida; debe evaluarse de forma independiente frente al modelo base BF16/FP16.
- El rendimiento en visión y texto puede variar según modalidad, tipo de dato, prompt y población.
- Idioma: solo inglés; no se documenta soporte multilingüe.
- Licencia restrictiva: se rige por los Health AI Developer Foundations Terms of Use, no por Apache-2.0; la redistribución debe incluir el aviso HAI-DEF y respetar sus restricciones.
- Obligaciones de privacidad: deben preservarse los requisitos aplicables de privacidad médica, consentimiento y gobernanza de datos.
- El proyector de visión no funciona como modelo de lenguaje independiente y requiere un runtime de llama.cpp con soporte para la arquitectura Gemma y proyectores multimodales.
- No se han documentado capacidades de tool calling ni de agentes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/meetara-lab/meetara-medgemma-1.5-4b-it-gguf
- Modelo base (Google): https://huggingface.co/google/medgemma-1.5-4b-it
- Modelos Gemma en Hugging Face: https://huggingface.co/models?search=gemma
- meeTARA MedGemma 2 E4B IT GGUF: https://huggingface.co/meetara-lab/meetara-medgemma-2-e4b-it-gguf
- meeTARA Gemma 4 E2B: https://huggingface.co/meetara-lab/meetara-gemma4-e2b-it-gguf
- meeTARA Gemma 4 E4B: https://huggingface.co/meetara-lab/meetara-gemma4-e4b-it-gguf
- meeTARA EmbeddingGemma 2: https://huggingface.co/meetara-lab/meetara-embeddinggemma-2-gguf
- meeTARA EmbeddingGemma for Biomedicine: https://huggingface.co/meetara-lab/meetara-embeddinggemma-biomed-gguf
- Aplicación meeTARA (GitHub): https://github.com/rbasina/meetara
- Space meeTARA: https://huggingface.co/spaces/meetara-lab/meetara
- Términos HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Runtime llama.cpp: https://github.com/ggml-org/llama.cpp
- Informe técnico MedGemma 1.5 (referencia citada en la model card): arXiv:2604.05081
