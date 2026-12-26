# meetara-lab/meetara-medgemma-1.5-4b-it-gguf

## Resumen

meeTARA MedGemma 1.5 4B IT GGUF es un empaquetado en formato GGUF (cuantización Q4_K_M) del modelo médico multimodal google/medgemma-1.5-4b-it, publicado por meetara-lab (meeTARA Lab). No se anuncia ningún ajuste fino ni cambio de arquitectura propio: el repositorio redistribuye los pesos cuantizados del modelo base de Google junto con un proyector de visión emparejado, listo para inferencia local con llama.cpp.

El modelo resuelve el problema de ejecutar un modelo visión-lenguaje especializado en dominio médico en hardware modesto, sin depender de GPUs de centro de datos ni de servicios en la nube. Incluye un artefacto de texto Q4_K_M y un proyector multimodal (meetara-vl-medgemma-1.5-4b-it.gguf) que habilita la entrada de imagen junto con texto; el proyector no es un modelo de lenguaje autónomo.

Su relevancia actual radica en la combinación de un modelo médico de Google con empaquetado reproducible (checksums SHA-256 y fichero de procedencia) y soporte de llama.cpp, lo que facilita evaluaciones locales y prototipos de aplicaciones clínicas de investigación. Con 3.880.263.168 parámetros y licencia Health AI Developer Foundations, el uso está restringido a investigación y desarrollo, no a diagnóstico clínico sin revisión cualificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 3 (transformer multimodal visión-lenguaje) |
| Parametros totales | 3.880.263.168 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (unico formato publicado en este repositorio) |
| Idiomas soportados | en (ingles) |
| Licencia | health-ai-developer-foundations (Health AI Developer Foundations Terms of Use; etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (llama.cpp) |

| Otro dato | Valor |
|---|---|
| Modelo base | google/medgemma-1.5-4b-it |
| Libreria | llama.cpp |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 3,3 GB |
| Ficheros | meetara-medgemma-1.5-4b-it-Q4_K_M.gguf, meetara-vl-medgemma-1.5-4b-it.gguf, README.md, SHA256SUMS.txt, provenance.json, HAI-DEF-MedGemma-NOTICE.txt |
| Descargas | 1113 |
| Likes | 0 |
| Fecha de creacion | 2026-09-13 |
| Ultima actualizacion | 2026-12-22 |

## Arquitectura y entrenamiento

La arquitectura corresponde a Gemma 3, según declara la model card del empaquetado, aplicada al modelo base google/medgemma-1.5-4b-it. Se trata de un modelo transformer multimodal de tipo visión-lenguaje, con aproximadamente 3,88 mil millones de parámetros totales y sin mezcla de expertos (no es MoE). El repositorio incluye dos artefactos: el modelo de texto cuantizado en Q4_K_M y un proyector de visión emparejado que actúa como puente entre la imagen y el modelo de lenguaje; el proyector solo es necesario para inferencia multimodal y no funciona de forma independiente.

No se proporciona en la información disponible el número de tokens de entrenamiento, la composición del dataset médico, ni si hubo etapas de RLHF, DPO o ajuste por instrucciones en el modelo base. El empaquetado no reclama ajuste fino ni modificación arquitectónica por parte de meeTARA; únicamente cuantización y redistribución. La model card advierte explícitamente de que la cuantización puede alterar la precisión, la calibración, el comportamiento de seguridad y el estilo de salida respecto a los pesos BF16/FP16 originales, y recomienda validar la calidad frente a los pesos upstream.

## Capacidades

- Generación de texto en inglés con orientación a dominio médico: preguntas clínicas, resúmenes y explicaciones.
- Inferencia multimodal imagen-texto: descripción e interpretación de imágenes médicas junto a instrucciones en texto, mediante el proyector de visión y llama-mtmd-cli.
- Conversación multiturno (modo -cnv de llama-cli) y estilo instructivo, dado el sufijo IT del modelo base.
- Modo de razonamiento con etiquetas think en el modelo base, según la etiqueta "gemma3" y la naturaleza instructiva del modelo.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card (language: en).
- Capacidades especiales: entrada de imagen médica con proyector emparejado; no se documentan audio, vídeo ni otras modalidades.

## Casos de uso

- Investigación médica en local: prototipado de sistemas de descripción de imágenes médicas con llama-mtmd-cli en estaciones de trabajo con GPU consumer, aprovechando el proyector de visión para validar casos de estudio sin enviar datos a la nube.
- Asistencia en documentación clínica de investigación: resumen y estructuración de notas o informes médicos de texto con el artefacto Q4_K_M, verificando las salidas con revisión cualificada antes de cualquier uso.
- Educación médica y formación: generación de explicaciones y preguntas de repaso sobre imágenes y textos médicos en entornos de aula o laboratorio, con la advertencia de que el modelo no sustituye juicio clínico profesional.
- Evaluación comparativa de cuantizaciones: uso del Q4_K_M y sus checksums SHA-256 para medir en laboratorio la pérdida de precisión respecto a los pesos BF16/FP16 de Google en tareas médicas de texto e imagen.
- Integración en pipelines de investigación con llama.cpp: despliegue en servidores modestos para tareas por lotes de análisis de texto e imagen médica, con el proyector cargado solo en los lotes que requieran multimodalidad.
- Prototipos de triaje o preanálisis no regulatorios: clasificación preliminar de casos de estudio en proyectos de I+D, siempre con revisión clínica independiente y cumplimiento de requisitos de privacidad y consentimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al informe técnico upstream (MedGemma 1.5 Technical Report, arXiv:2604.05081) y recomienda evaluar los artefactos cuantizados de forma separada del modelo original.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 3,3 GB en disco con Q4_K_M; la inferencia de texto puede ejecutarse en GPU con aproximadamente 4-5 GB de VRAM efectiva (pesos más caché KV), y el modo multimodal añade el proyector de visión, por lo que conviene reservar margen adicional.
- GPU recomendadas: cualquier GPU consumer con al menos 6-8 GB de VRAM (por ejemplo, RTX 3060, RTX 4060 Ti, RTX 4070 o superiores); en centros de datos, A100, H100 o L40S sobran para este tamaño, aunque el modelo no está pensado para ese despliegue.
- Cabe en GPU consumer: sí, en tarjetas de 6-8 GB en adelante con Q4_K_M; también es viable en CPU con llama.cpp, aunque con mayor latencia.
- Opciones de despliegue: llama.cpp (llama-cli para texto, llama-mtmd-cli para multimodal); no se documentan otras opciones (vLLM, Ollama, TGI) en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| meetara-medgemma-1.5-4b-it-gguf (este) | 3.880.263.168 | no disponible | GGUF Q4_K_M + proyector | health-ai-developer-foundations | Hugging Face, llama.cpp |
| google/medgemma-1.5-4b-it (base) | no disponible (modelo upstream) | no disponible | pesos originales (BF16/FP16) | health-ai-developer-foundations | Hugging Face |
| meetara-medgemma-2-e4b-it-gguf (misma familia) | no disponible | no disponible | GGUF | no disponible | Hugging Face |
| meetara-gemma4-e2b-it-gguf / e4b (misma familia, no médicos) | no disponible | no disponible | GGUF | no disponible | Hugging Face |

No se dispone de datos de benchmarks ni de contexto para realizar una comparativa cuantitativa con alternativas como modelos médicos de otros fabricantes; la información disponible solo cubre la familia meeTARA y el modelo base de Google.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; el modelo base es de dominio médico y solo en inglés, lo que puede introducir sesgos de población y de idioma.
- Riesgo de alucinación: relevante en un modelo médico; la model card exige revisión clínica cualificada independiente y prohíbe usar las salidas para diagnóstico o tratamiento sin ella.
- Limitaciones de contexto e idioma: solo inglés (language: en) y longitud de contexto no documentada en el empaquetado.
- Restricciones de licencia: licencia Health AI Developer Foundations Terms of Use, no Apache-2.0; el aviso HAI-DEF y las restricciones de uso deben acompañar cualquier redistribución, y este empaquetado no reemplaza los términos upstream.
- Caveat de cuantización: Q4_K_M puede cambiar precisión, calibración, comportamiento de seguridad y estilo de salida; debe evaluarse por separado frente a los pesos BF16/FP16 originales.
- El proyector de visión no es un modelo de lenguaje independiente y requiere una versión reciente de llama.cpp con soporte de Gemma y del proyector multimodal.
- No es un dispositivo médico regulado ni software médico certificado; no sustituye el juicio clínico, el diagnóstico ni la gestión de pacientes.
- Cumplimiento obligatorio de privacidad médica, consentimiento y gobernanza de datos en cualquier uso con datos reales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/meetara-lab/meetara-medgemma-1.5-4b-it-gguf
- Modelo base de Google: https://huggingface.co/google/medgemma-1.5-4b-it
- Términos de licencia HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Informe técnico MedGemma 1.5: https://arxiv.org/abs/2604.05081
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Aplicación meeTARA: https://github.com/rbasina/meetara
- Space meeTARA: https://huggingface.co/spaces/meetara-lab/meetara
- meeTARA MedGemma 2: https://huggingface.co/meetara-lab/meetara-medgemma-2-e4b-it-gguf
- meeTARA Gemma 4 E2B: https://huggingface.co/meetara-lab/meetara-gemma4-e2b-it-gguf
- meeTARA Gemma 4 E4B: https://huggingface.co/meetara-lab/meetara-gemma4-e4b-it-gguf
- meeTARA EmbeddingGemma 2: https://huggingface.co/meetara-lab/meetara-embeddinggemma-2-gguf
- meeTARA EmbeddingGemma for Biomedicine: https://huggingface.co/meetara-lab/meetara-embeddinggemma-biomed-gguf
- Modelos Gemma en Hugging Face: https://huggingface.co/models?search=gemma
