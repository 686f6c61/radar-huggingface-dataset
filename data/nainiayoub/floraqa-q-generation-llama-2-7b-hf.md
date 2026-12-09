# nainiayoub/FLoRaQA-Q-Generation-Llama-2-7b-hf

## Resumen

FLoRaQA-Q-Generation-Llama-2-7b-hf es un adaptador LoRA sobre el modelo base meta-llama/Llama-2-7b-hf, desarrollado por Ayoub Nainia y colaboradores (Vignes-Lebbe, Mousannif y Zahir) en el marco del proyecto F-LoRA-QA. El adaptador resuelve una tarea muy concreta: dada una descripción botánica en francés, generar la lista de preguntas que esa descripción puede responder. Forma parte de un sistema de dos etapas en el que un segundo adaptador (FLoRaQA-Llama-2-7b-hf) responde esas preguntas para producir pares pregunta-respuesta que equivalen a aserciones carácter-estado.

La relevancia del modelo es de nicho pero bien delimitada: aplica ajuste fino eficiente (LoRA) a un transformer decoder-only de 7.000 millones de parámetros para extraer información estructurada de textos descriptivos de flora francesa, un dominio con vocabulario técnico y formatos muy regulares. El trabajo se publicó en RANLP 2025 y se apoya en un conjunto de instrucciones construido a partir de 2.913 descripciones de cuatro floras francesas.

El adaptador tiene un tamaño de repositorio de 0,6 GB, se distribuye en formato PEFT/safetensors, hereda la licencia Llama 2 y está etiquetado únicamente para francés. No incluye pesos completos: requiere descargar el modelo base por separado, cuyo acceso está gobernado por Meta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2) con adaptador LoRA |
| Parametros totales | 7.000 millones (modelo base); el adaptador LoRA es un conjunto reducido de pesos adicionales |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (heredada de Llama 2-7b-hf; no se especifica en la model card) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantización depende del despliegue del modelo base) |
| Idiomas soportados | francés (fr) |
| Licencia | llama2 (Llama 2 Community License) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base en safetensors |
| Rango LoRA | r = 64, alpha = 16, dropout 0,1 |
| Modulos adaptados | proyecciones de atención (q, k, v, o) y feed-forward (gate, up, down) |
| Tamano del repositorio | 0,6 GB |
| Libreria | peft |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Llama 2-7b-hf, un transformer decoder-only con atención causal estándar. La adaptación utiliza Low-Rank Adaptation con rango 64 y alpha 16, dropout 0,1, insertada en las proyecciones de atención (query, key, value, output) y en las proyecciones del bloque feed-forward (gate, up, down). Los pesos del modelo base permanecen congelados durante el entrenamiento; solo se optimizan las matrices de bajo rango.

Los datos provienen del conjunto de instrucciones F-LoRA-QA, compuesto por registros con contexto, pregunta y respuesta: 16.962 pares pregunta-respuesta extraídos de 2.913 descripciones de cuatro floras francesas, redactados por un modelo general y verificados manualmente. Se reservan 1.697 pares adicionales de una flora no vista para evaluación. El entrenamiento se realizó con AdamW, gradientes fusionados y gradient checkpointing sobre una única NVIDIA A100 en Google Colab. El prompt sigue un formato de instrucción en francés con secciones Context y Response, reproducido del material suplementario del artículo (Zenodo, doi:10.5281/zenodo.16993669). No se documenta en la model card el uso de RLHF o DPO.

## Capacidades

- Generación de preguntas en francés a partir de descripciones botánicas: produce la lista de preguntas que el contexto puede responder.
- Extracción de información estructurada en combinación con el adaptador de respuesta, generando pares pregunta-respuesta equivalentes a aserciones carácter-estado.
- Comprensión de vocabulario botánico técnico y de los formatos descriptivos habituales en floras francesas.
- Generación de texto condicionada por instrucción con formato fijo (prompt con contexto y respuesta).
- Capacidad monolingüe: entrenado y etiquetado solo para francés.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Digitalización de floras: procesar descripciones botánicas escaneadas o transcritas y generar automáticamente las preguntas pertinentes para estructurar la información en una base de datos de caracteres y estados.
- Construcción de bases de datos de biodiversidad: encadenar este adaptador con el de respuesta para convertir texto libre en registros estructurados consultables, reduciendo la transcripción manual.
- Enriquecimiento de herbarios digitales: generar preguntas candidatas sobre cada espécimen descrito para completar campos taxonómicos que falten en los metadatos.
- Asistencia a taxónomos: proponer una checklist de preguntas que una descripción puede responder, sirviendo como guía de revisión experta antes de validar los datos extraídos.
- Investigación en extracción de información: usar el adaptador como componente reproducible en experimentos de IE sobre dominios científicos con vocabulario especializado y corpus pequeños.
- Evaluación de pipelines de QA: emplear la etapa de generación de preguntas como banco de pruebas para medir la calidad de la etapa de respuesta y detectar preguntas no respondibles por el contexto.
- Docencia y formación en botánica descriptiva: generar preguntas de estudio a partir de descripciones de flora para materiales docentes en francés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que el artículo evalúa el pipeline de dos etapas de extremo a extremo y que las métricas automáticas se reportan sobre la etapa de respuesta (adaptador companion); las preguntas generadas por este adaptador se verificaron manualmente durante la construcción del conjunto de datos. No se proporcionan cifras de MMLU, HumanEval, GSM8K ni métricas específicas de generación de preguntas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16, el modelo base de 7.000 millones de parámetros requiere aproximadamente 14 GB solo para pesos, más overhead de activaciones y caché KV; con cuantización de 8 bits baja a unos 7-8 GB y en 4 bits a unos 4-5 GB, aunque la model card no documenta cuantizaciones probadas.
- GPU recomendadas: A100 (la utilizada en el entrenamiento) o H100 para despliegue sin cuantizar con contexto completo; RTX 4090 (24 GB) suficiente para FP16; RTX 3090/4080 (16-24 GB) para FP16 ajustado o 8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 y, con cuantización 4 bits, en GPUs de 8 GB como RTX 3070 o RTX 4060.
- Opciones de despliegue: transformers con peft (el método documentado en la model card), vLLM y TGI con soporte de adaptadores LoRA, llama.cpp/Ollama tras fusionar el adaptador con el modelo base y convertir a GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FLoRaQA-Q-Generation-Llama-2-7b-hf | 7.000 M (base) + LoRA | 4.096 (heredado) | Generación de preguntas botánicas en francés | llama2 | Hugging Face, requiere acceso al base |
| FLoRaQA-Llama-2-7b-hf (adaptador companion) | 7.000 M (base) + LoRA | 4.096 (heredado) | Respuesta a preguntas botánicas en francés | llama2 | Hugging Face, requiere acceso al base |
| Llama 2-7b-hf (base sin ajuste) | 7.000 M | 4.096 | Generación de texto general | llama2 | Hugging Face |
| Adaptadores LLaMA 3-8B del mismo proyecto (demo) | 8.000 M (base) + LoRA | no disponible | Misma tarea, versión más reciente | llama3 | Demo en Hugging Face Spaces |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente con botánica descriptiva francesa: no debe esperarse un comportamiento fiable fuera de ese dominio ni en otros idiomas.
- Las respuestas y preguntas son texto generado, no consultas a una base de datos; deben verificarse contra la descripción fuente, como hicieron los autores con revisión experta.
- Las métricas basadas en solapamiento de cadenas infravaloran la corrección en este dominio (los autores lo discuten en Beyond BLEU, R2LM 2025); conviene usar evaluación humana o semántica.
- Riesgo de alucinación: el adaptador puede generar preguntas no respondibles por el contexto o formulaciones plausibles pero incorrectas taxonómicamente.
- Licencia Llama 2: el uso comercial está sujeto a los términos de Meta, incluida la política de uso aceptable y los umbrales de usuarios activos mensuales; el adaptador hereda esas restricciones.
- Requiere aceptar la licencia y descargar el modelo base por separado; el adaptador por sí solo no es ejecutable.
- El repositorio tiene un uso muy bajo (37 descargas, 0 likes) y no hay evidencia comunitaria de validación independiente.
- No hay información sobre sesgos específicos más allá de los inherentes al corpus botánico y al modelo base Llama 2.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nainiayoub/FLoRaQA-Q-Generation-Llama-2-7b-hf
- Adaptador companion de respuesta: https://huggingface.co/nainiayoub/FLoRaQA-Llama-2-7b-hf
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-hf
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/nainiayoub/flora-qa
- Artículo en ACL Anthology: https://aclanthology.org/2025.ranlp-1.91/
- PDF del artículo: https://aclanthology.org/2025.ranlp-1.91.pdf
- Material suplementario (Zenodo): doi:10.5281/zenodo.16993669
