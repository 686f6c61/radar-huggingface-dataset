# FujiwaraAyumu/qwen3.5-0.8b-llm2026-plan-a1

## Resumen

qwen3.5-0.8b-llm2026-plan-a1 es un ajuste fino supervisado (SFT) del modelo Qwen/Qwen3.5-0.8B, desarrollado por el usuario FujiwaraAyumu como proyecto final del curso «LLM講座2 2026». No es un modelo generativo de propósito general: se trata de un componente especializado de un pipeline RAG sobre Wikipedia en japonés, entrenado para descomponer una pregunta compleja en dos subconsultas de búsqueda y emitirlas como JSON. Su función concreta es leer únicamente el enunciado de la pregunta y producir un primer query (first_query) y una plantilla de segundo query (second_template) en la que el objeto intermedio se sustituye por la cadena reservada __BRIDGE__.

El modelo cuenta con 873.438.784 parámetros reales (según los pesos en safetensors) y se distribuye bajo licencia Apache-2.0, con un tamaño de repositorio de 3,5 GB. Está etiquetado exclusivamente para japonés (ja) y su uso previsto es el de un módulo de reescritura de consultas dentro de un sistema de recuperación multi-hop; el autor indica explícitamente que la salida se emplea solo para la búsqueda y no para generar respuestas.

La relevancia de esta ficha es acotada: se trata de un artefacto de investigación educativa, con 25 descargas y ningún «like» en el momento de la consulta, publicado el 23 de noviembre de 2026. Resulta útil como ejemplo de ajuste fino selectivo de capas para una tarea de descomposición de consultas, pero no debe evaluarse como un LLM conversacional al uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5); se ajustan 24 capas y la normalización final |
| Parametros totales | 873.438.784 |
| Parametros activos | no disponible (no se describe como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors) |
| Idiomas soportados | japonés (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B (revisión 2fc06364715b967f1860aea9cf38778875588b17, Apache-2.0), un transformer decoder-only de la familia Qwen3.5. El ajuste no introduce cambios estructurales: el autor conserva config, tokenizer y chat template originales, así como las partes de imagen, las embeddings de vocabulario (compartidas con la capa de salida) y los pesos de MTP. El entrenamiento es un SFT completo sobre los 24 bloques del modelo más la normalización final, sin LoRA. El autor indica que esta versión corresponde al checkpoint final (actualización 32 de 32).

Los datos de entrenamiento se construyeron de forma mecánica a partir de tres fuentes: cl-nagoya/auto-wiki-qa (CC BY-SA 4.0), combinado con relaciones extraídas por patrones de texto fijos sobre la colección de chunks de Wikipedia japonesa para formar preguntas multi-hop; una segunda variante que empareja preguntas de auto-wiki-qa sustituyendo el nombre del artículo intermedio por un placeholder; y JEMHopQA (CC BY-SA 4.0), del que se tomaron preguntas composicionales del split de entrenamiento cuyos dos hechos derivados enlazan de una única manera. La entrada es solo el enunciado de la pregunta y la salida es el JSON con las dos subconsultas. Hiperparámetros: 512 filas, learning rate 1e-05, 1 época, actualización cada 16 filas, pérdida calculada únicamente sobre la parte de salida. No se emplearon ejemplos fijos ni respuestas escritas a mano.

## Capacidades

- Descomposición de consultas multi-hop: dado un enunciado en japonés, emite un JSON con first_query y second_template.
- Uso de la cadena reservada __BRIDGE__ como marcador del objeto intermedio en la segunda consulta.
- Generación de salida estructurada en JSON, adecuada para consumo programático directo.
- Especialización en preguntas encadenadas sobre entidades de Wikipedia japonesa.
- No cubre generación de respuestas finales: el autor restringe su uso a la fase de recuperación.
- Soporte de tool calling, agentes, visión, audio o modo de razonamiento extendido: no disponible en la información proporcionada.

## Casos de uso

- Reescritura de consultas en un RAG sobre Wikipedia japonesa: el modelo recibe la pregunta del usuario y devuelve las dos subconsultas que el recuperador lanzará secuencialmente, resolviendo la dependencia entre la entidad inicial y la intermedia.
- Recuperación multi-hop en bases documentales encadenadas: la plantilla con __BRIDGE__ permite al orquestador sustituir el resultado de la primera búsqueda por la entidad intermedia y lanzar la segunda consulta sin reformular manualmente.
- Enrutado previo a un generador de respuestas: al aislar la fase de descomposición en un modelo de 0,87B parámetros, el sistema puede reservar el modelo grande únicamente para la síntesis final, reduciendo coste por consulta.
- Evaluación de pipelines de recuperación: sirve como componente controlado para medir la calidad de la descomposición con independencia del generador, útil en experimentación académica.
- Prototipado docente: ejemplo reproducible de SFT selectivo de capas sobre un modelo pequeño para una tarea estrecha, reutilizable en cursos de LLM.
- Procesamiento por lotes de preguntas históricas o FAQs: al ser determinista en formato (JSON) y de tamaño reducido, permite preprocesar grandes volúmenes de preguntas para construir índices de consultas expandidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 1,7-1,8 GB solo para pesos (873M parámetros), más overhead de activaciones y KV cache.
- VRAM estimada en cuantización de 8 bits: en torno a 0,9-1 GB; en 4 bits, en torno a 0,5-0,6 GB (estimaciones a partir del número de parámetros; el autor no publica cuantizaciones).
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM debería acomodar el modelo en fp16 para secuencias cortas; A100/H100 no son necesarias para esta carga.
- Cabe en GPU consumer: sí, previsiblemente en tarjetas tipo RTX 3060, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: al publicarse solo safetensors, requiere transformers o un servidor compatible (vLLM, TGI); no se proporcionan pesos GGUF para llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3.5-0.8b-llm2026-plan-a1 | 873.438.784 | no disponible | Descomposición de consultas RAG (ja) | Apache-2.0 | Hugging Face, safetensors |
| Qwen/Qwen3.5-0.8B (base) | no disponible en la información | no disponible | LLM generativo de propósito general | Apache-2.0 | Hugging Face |
| Alternativas de descomposición de consultas | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de modelos directamente comparables en la información proporcionada; la comparación con el modelo base se limita a la relación de ajuste declarada por el autor.

## Limitaciones y advertencias

- Modelo de tarea única: no está pensado para generar respuestas ni para conversación general; su salida es un JSON de consultas.
- Idiomas: solo japonés; no se declara soporte de castellano ni de otros idiomas.
- Riesgo de alucinación: al ser un modelo pequeño ajustado sobre datos generados mecánicamente, puede producir entidades o relaciones inexistentes en las subconsultas; el pipeline debe validar la salida contra el índice.
- Dependencia de formato: el consumidor debe parsear JSON y gestionar el placeholder __BRIDGE__; no se documenta un esquema formal ni validación.
- Datos de entrenamiento con licencia CC BY-SA 4.0: aunque los pesos se publican como Apache-2.0, la procedencia de los datos introduce obligaciones de atribución y compartir-igual que conviene revisar antes de un uso comercial.
- Sin cuantizaciones publicadas ni resultados de evaluación: la calidad real del ajuste no está cuantificada.
- Madurez: 25 descargas, 0 «like», un único checkpoint final; no hay garantía de mantenimiento.
- Contexto máximo no documentado: no se puede planificar el truncado de preguntas largas sin consultar la config del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FujiwaraAyumu/qwen3.5-0.8b-llm2026-plan-a1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset cl-nagoya/auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
