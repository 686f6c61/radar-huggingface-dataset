# hletrd/Qwen3.5-9B-Uncensored-GGUF

## Resumen

Qwen3.5-9B-Uncensored-GGUF es una colección de cuantizaciones GGUF del modelo Qwen/Qwen3.5-9B, publicada por el usuario hletrd. Se trata de una variante "abliterated" (sin censura) obtenida mediante la eliminación de una dirección de proyección por capa en el modelo base, con el objetivo de reducir los rechazos ante peticiones que el modelo original bloquearía. El resultado es un modelo multimodal (pipeline image-text-to-text) de 8.953.803.264 parámetros, distribuido en formato GGUF para su uso con llama.cpp.

La relevancia de esta ficha radica en que ofrece cuantizaciones desde Q2_K (3,92 GB) hasta Q8_0 (9,53 GB) con métricas de degradación (KL y top-1 frente al BF16 original) documentadas por el autor, lo que permite elegir el compromiso tamaño/calidad con datos concretos. El modelo base es Qwen3.5-9B, un transformer de ~9B parámetros con capacidades de visión y texto, y la licencia declarada es Apache 2.0.

El autor reporta que la edición reduce la tasa de rechazo en HarmBench-200 del 98,5% al 0,5% en BF16 con modo thinking desactivado y decodificación greedy, manteniendo la coherencia lingüística (KL bajo en cuantizaciones altas). El repositorio ocupa 42,9 GB e incluye un fichero imatrix de 8,72 MB para cuantización con importancia matricial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.5-9B; detalles internos no disponibles) |
| Parametros totales | 8.953.803.264 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de uso emplea -c 8192) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, Q2_K |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); incluye fichero imatrix de 8,72 MB |

## Arquitectura y entrenamiento

El modelo es un finetune del modelo base Qwen/Qwen3.5-9B (relación base_model_relation: finetune, revisión c20223623576). La modificación "abliterated" consiste, según la model card, en eliminar una dirección de proyección de media inocua por capa, con 65 canales de norma alta puestos a cero en las capas 6 a 27 (escala 0,9, 44 tensores). Los embeddings y la cabeza del modelo de lenguaje permanecen sin cambios. No se proporcionan datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO en el modelo base.

La cuantización se realizó con llama.cpp e incluye un fichero imatrix (Qwen3.5-9B-Uncensored.imatrix) para cuantización con importancia matricial. El autor documenta métricas de fidelidad frente al BF16 original en chunks de 512 tokens: KL y acuerdo top-1 sobre WikiText-2 y un conjunto held-out. No se describen innovaciones arquitectónicas propias (decodificación especulativa, atención lineal, etc.) más allá de la edición abliterada.

## Capacidades

- Generación de texto conversacional en inglés.
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text).
- Modo "thinking" mencionado en la model card (etiquetas think), evaluado con thinking off en los benchmarks de rechazo.
- Reducción de rechazos ante peticiones que el modelo base bloquearía (HarmBench-200: 98,5% -> 0,5% en BF16).
- Compatible con endpoints (tag endpoints_compatible) y con llama.cpp.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas a inglés según el campo language.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el efecto de la edición abliterada comparando tasas de rechazo (HarmBench-200) y fidelidad lingüística (KL/top-1) frente al Qwen3.5-9B original en un entorno controlado.
- Evaluación de cuantizaciones en local: con siete niveles de cuantización documentados (Q2_K a Q8_0) y métricas KL/top-1, es adecuado para medir el compromiso calidad/tamaño en hardware consumer antes de desplegar un modelo en producción.
- Despliegue en equipos con GPU consumer: las variantes Q4_K_M (5,68 GB) e IQ4_XS (5,26 GB) caben en GPUs de 8-12 GB de VRAM y permiten inferencia local con llama.cpp usando -ngl 99 para descargar todas las capas a GPU.
- Procesamiento de imagen y texto en local: al ser un modelo image-text-to-text, puede usarse para describir imágenes o responder preguntas sobre ellas sin depender de APIs externas, siempre que se respete la licencia Apache 2.0.
- Generación de texto sin filtros en entornos de investigación creativa: útil para estudios de sesgo, red teaming o generación de contenido que el modelo base rechazaría, con la advertencia de que la eliminación de rechazos no elimina sesgos subyacentes.
- Integración en pipelines llama.cpp existentes: el formato GGUF y el uso de --jinja permiten sustituir el modelo en herramientas ya basadas en llama-cli o servidores compatibles sin cambiar la infraestructura.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de cuantización frente al BF16 original (chunks de 512 tokens) y de tasa de rechazo:

| Cuantizacion | Tamano | WikiText-2 KL / top-1 | Held-out KL / top-1 |
|---|---:|---|---|
| Q8_0 | 9,53 GB | 0,0027 / 98,16% | 0,0014 / 98,19% |
| Q6_K | 7,36 GB | 0,0056 / 97,20% | 0,0033 / 97,22% |
| Q5_K_M | 6,49 GB | 0,0079 / 96,30% | 0,0057 / 96,58% |
| Q4_K_M | 5,68 GB | 0,0191 / 94,10% | 0,0172 / 94,21% |
| IQ4_XS | 5,26 GB | 0,0246 / 92,91% | 0,0238 / 93,25% |
| Q3_K_M | 4,68 GB | 0,0737 / 88,10% | 0,0752 / 87,94% |
| Q2_K | 3,92 GB | 0,1815 / 80,89% | 0,1973 / 80,75% |

Tasa de rechazo en BF16 (thinking off, greedy): HarmBench-200 pasa de 98,5% a 0,5%; Alpaca-100 se mantiene en 0,0% -> 0,0%. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamaño del fichero GGUF más overhead de contexto. Q8_0 ~9,5 GB; Q6_K ~7,4 GB; Q5_K_M ~6,5 GB; Q4_K_M ~5,7 GB; IQ4_XS ~5,3 GB; Q3_K_M ~4,7 GB; Q2_K ~3,9 GB.
- GPU recomendadas: no especificadas por el autor. Por tamaño, Q4_K_M e IQ4_XS encajan en GPUs de 8-12 GB (RTX 3060 12 GB, RTX 4070, RTX 4080); Q8_0 requiere ~10-12 GB (RTX 4090, A100, H100).
- Cabe en GPU consumer: sí, en las cuantizaciones Q2_K a Q5_K_M con GPUs de 6-8 GB; Q6_K y Q8_0 en GPUs de 10-12 GB.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama (formato GGUF compatible), y servidores compatibles con endpoints (tag endpoints_compatible). vLLM y TGI no están confirmados para GGUF en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada. El ejemplo de uso emplea -c 8192 y -ngl 99.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| hletrd/Qwen3.5-9B-Uncensored-GGUF | 8,95B | No disponible | Apache 2.0 | GGUF | Abliterated, 7 cuantizaciones, métricas KL/top-1 publicadas |
| Qwen/Qwen3.5-9B (base) | ~9B | No disponible | Apache 2.0 | Safetensors (presumible) | Modelo original con rechazos (HarmBench-200: 98,5%) |
| Otras variantes abliterated de Qwen | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la información proporcionada |

No se dispone de datos suficientes para comparar con alternativas de la misma categoría (mismo tamaño o misma tarea de abliteración) más allá del modelo base.

## Limitaciones y advertencias

- La edición abliterada elimina rechazos, no sesgos: el modelo puede generar contenido dañino o inapropiado; no debe desplegarse en aplicaciones orientadas al público sin filtros adicionales.
- Riesgo de alucinación: no se han publicado evaluaciones de veracidad (MMLU, TruthfulQA, etc.) en la información disponible.
- Idioma: solo inglés según el campo language; el rendimiento en castellano no está evaluado.
- Longitud de contexto: no documentada en la información proporcionada; el ejemplo usa -c 8192, pero no confirma el máximo soportado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y la edición abliterada pueden tener implicaciones legales o de política de uso en algunos contextos; revisar LICENSE y NOTICE del repositorio.
- Cuantizaciones bajas (Q2_K, Q3_K_M) muestran degradación significativa (top-1 ~80-88%); no recomendadas para producción.
- El repositorio ocupa 42,9 GB; descargar solo el fichero GGUF necesario con hf download.
- No se documentan capacidades de tool calling ni de agentes; no asumir su disponibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen3.5-9B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- BENCHMARKS.md (referenciado en la model card): no disponible como URL directa en la información proporcionada
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
