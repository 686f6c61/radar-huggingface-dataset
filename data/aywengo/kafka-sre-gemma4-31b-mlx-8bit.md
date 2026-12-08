# aywengo/kafka-sre-gemma4-31b-mlx-8bit

## Resumen

kafka-sre-gemma4-31b-mlx-8bit es la build cuantizada a 8 bits (PTQ-8) del checkpoint `dpo_e2`, un fine-tune de Gemma 4 31B-it desarrollado por el usuario aywengo para el runtime de recuperación kafka-sre-llm (versión v5.0.0-preview.1). El modelo responde preguntas sobre Apache Kafka, Strimzi, Kubernetes y Argo CD dentro de un pipeline RAG que inyecta en el mensaje del usuario extractos de documentación, tarjetas de búsqueda y entradas de hechos, de modo que el modelo debe responder a partir de ese material. Está pensado como asistente de SRE que sugiere pasos operativos pero nunca ejecuta comandos.

El checkpoint de partida es Gemma 4 31B-it (revisión `842da3794eaa0b77d5f08bae87a17459d91ff475`), sometido a SFT y después a DPO durante 2 épocas, fusionado en BF16. Esta build concreta se generó con `mlx_lm convert -q` a 8 bits, grupo 64 y cuantización afín, y ocupa aproximadamente el 57 % de la memoria pico del BF16. Solo contiene los pesos de lenguaje: no incluye la torre de visión.

La relevancia de esta publicación es tanto técnica como metodológica: el autor publica la build con todos sus resultados, incluidos los criterios que no superó. La build 8 bits falló el límite mecánico de −5 puntos del protocolo P-24 (extremo inferior −0,07, n=100 pares) y se distribuye con esa desviación declarada. Es un modelo marcado como experimental, preview y no apto para uso desatendido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4), solo pesos de lenguaje, sin torre de visión |
| Parametros totales | 30.697.345.280 (≈30,7 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits, group size 64, affine (PTQ-8); existen builds BF16 y 4 bits DWQ-4 del mismo checkpoint |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería MLX) |
| Modelo base | aywengo/kafka-sre-gemma4-31b-bf16 (a su vez Gemma 4 31B-it) |
| Metodo de entrenamiento | SFT + DPO (2 épocas), fusionado en BF16 |
| Tamano del repositorio | 32,6 GB |
| Libreria | mlx |

## Arquitectura y entrenamiento

El modelo parte de Gemma 4 31B-it, un transformer denso de aproximadamente 30,7 mil millones de parámetros. Sobre ese checkpoint se aplicó primero un ajuste supervisado (SFT) y después DPO durante 2 épocas, con el resultado fusionado en un maestro BF16 del que derivan todas las builds. El entrenamiento y la evaluación se realizaron sobre el formato de prompt medido del runtime (configuración RE): el mensaje de usuario transporta extractos de documentación, tarjetas de búsqueda y entradas de hechos, y el modelo debe responder a partir de ellos (freeze 1.0, P-03; 4.1, P-37).

La build de este repositorio es una cuantización post-entrenamiento (PTQ-8) generada con `mlx_lm convert -q` a 8 bits, grupo 64 y esquema afín, exportada desde el checkpoint BF16. No se ha aplicado destilación de escalas ni sesgos (a diferencia de la build DWQ-4). El autor documenta que una etapa posterior de tool calling mediante GRPO (`grpo_k1`) no superó sus umbrales (P-17) ni su comprobación de no regresión (P-18) y no se distribuye, por lo que el checkpoint publicado es el elegido tras ese fallo (W140 (1)).

## Capacidades

- Generación de texto conversacional en inglés orientada a dominios de infraestructura: Apache Kafka, Strimzi, Kubernetes y Argo CD.
- Respuesta fundamentada en material recuperado (RAG): el modelo responde a partir de extractos de documentación, tarjetas de búsqueda y entradas de hechos incluidos en el prompt.
- Sugerencia de pasos operativos y diagnósticos de SRE, con la restricción explícita de que el runtime sugiere pero nunca ejecuta comandos.
- Capacidad de señalar fuentes dentro del material recuperado ("use answers to find sources"), según la model card.
- Soporte de tool calling: no disponible en la build distribuida; la etapa GRPO de tool calling falló sus umbrales y no se publica.
- Capacidades multimodales: no disponibles en esta build (sin torre de visión).
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Asistencia a operadores de Kafka en producción: el modelo recibe extractos de la documentación de Apache Kafka y del operador Strimzi y propone diagnósticos y pasos de remediación que el operador verifica y ejecuta manualmente, adecuado porque el runtime está diseñado para no ejecutar comandos.
- Soporte interno de guardia (on-call) para Kubernetes: con tarjetas de búsqueda y entradas de hechos inyectadas, el modelo ayuda a interpretar estados de clúster, eventos y errores de despliegue antes de escalar a un ingeniero senior.
- Consultas sobre pipelines de entrega con Argo CD: el modelo puede responder preguntas sobre sincronización de aplicaciones, estados de salud y rollbacks a partir de la documentación recuperada, integrándose en un bot interno de consulta.
- Base para un buscador semántico con generación aumentada: dado que el modelo fue entrenado y medido sobre el formato de prompt del runtime RE, encaja como generador final de un pipeline RAG que ya haga la recuperación y solo necesite redactar la respuesta con citas.
- Despliegue en estaciones de trabajo Apple Silicon: al ser una build MLX de 8 bits con aproximadamente el 57 % de la memoria pico del BF16, permite ejecutar un modelo de 30,7 B en hardware de consumo de gama alta para pruebas y validación de respuestas.
- Evaluación comparativa de cuantizaciones: sirve como referencia para medir la degradación de calidad entre BF16, 8 bits y 4 bits dentro de un mismo checkpoint, ya que el autor publica los resultados de cada build con sus umbrales fallidos.
- Generación de runbooks internos asistida: el modelo puede redactar borradores de procedimientos operativos a partir de la documentación corporativa inyectada, que después revisa un SRE antes de publicarse.

## Benchmarks y rendimiento

La model card no publica puntuaciones de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Sí documenta resultados de sus protocolos internos de evaluación:

| Prueba | Build | Resultado | Umbral |
|---|---|---|---|
| P-24 (límite mecánico) | PTQ-8 (esta build) | extremo inferior −0,07, n=100 pares | −5 puntos; fallado |
| Q4 (preferencia) | BF16 y PTQ-4 | fallado, n=250 casos pareados | no superado |
| P-27 (defectos) | DWQ-4 frente a BF16 | 11 respuestas defectuosas frente a 8 de 50; extremo superior del intervalo 0,00 | límite +3; en el borde |
| P-17 / P-18 (tool calling, GRPO) | grpo_k1 | fallados ambos | checkpoint no distribuido |
| Comparación de afirmaciones no soportadas | PTQ-4 frente a la build 4 bits del base | 24 puntos menos de respuestas con afirmaciones materiales no soportadas (intervalo 90 %: 15 a 33), n=100 | sin umbral |
| 2 bits (PTQ-2, DWQ-2, QAT-2) | — | salida degenerada | retenidas |

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 32,6 GB en safetensors de 8 bits, por lo que la inferencia requiere del orden de 33 GB de memoria unificada o VRAM, más el espacio para el contexto y el runtime.
- La build está pensada para máquinas que no pueden alojar el BF16: según el autor, ocupa aproximadamente el 57 % de la memoria pico del BF16.
- GPU recomendadas: no disponibles en la información proporcionada; el formato MLX está orientado a Apple Silicon (memoria unificada), por lo que el hardware natural son equipos Mac con al menos 48-64 GB de memoria unificada.
- GPU de consumo: no se especifican modelos compatibles; al ser MLX, no está pensada para GPUs NVIDIA/AMD convencionales.
- Opciones de despliegue: `mlx_lm` (librería declarada). No se documentan opciones vLLM, llama.cpp, Ollama o TGI para esta build.
- Latencia y throughput: no disponibles. La model card menciona que las builds de 4 bits son las únicas por debajo de los 60 segundos de mediana, lo que implica que esta build de 8 bits supera esa mediana.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| kafka-sre-gemma4-31b-mlx-8bit (este) | 30,7 B | no disponible | MLX safetensors 8 bits | apache-2.0 | Fine-tune de dominio SRE; falló P-24; preview experimental |
| kafka-sre-gemma4-31b-bf16 | 30,7 B | no disponible | Transformers safetensors BF16 | apache-2.0 | Referencia de máxima calidad medida del mismo checkpoint |
| kafka-sre-gemma4-31b-mlx-4bit (DWQ-4) | 30,7 B | no disponible | MLX safetensors 4 bits | apache-2.0 | Build más pequeña distribuida; en el límite +3 de defectos en P-27 |
| google/gemma-4-31B-it | 30,7 B | no disponible | safetensors | licencia de Gemma (no indicada en la información) | Modelo base sin ajuste de dominio |

## Limitaciones y advertencias

- Estado preview y experimental: el autor indica explícitamente que no es apto para uso desatendido; las respuestas deben verificarse contra la fuente y el estado del clúster antes de actuar.
- Fallo declarado del criterio P-24: esta build de 8 bits no superó el límite mecánico de −5 puntos (extremo inferior −0,07, n=100 pares) y se publica con esa desviación.
- El criterio de preferencia Q4 falló tanto en BF16 como en 4 bits, lo que afecta a la calidad general del checkpoint del que deriva esta build.
- Riesgo de alucinación: el modelo debe responder a partir del material recuperado; el autor advierte de que las recomendaciones operativas deben verificarse contra la fuente y el estado real del clúster.
- Idiomas: solo inglés según la etiqueta de idioma; no se documenta soporte de castellano.
- Sin torre de visión: esta build contiene únicamente los pesos de lenguaje.
- Tool calling no disponible: la etapa GRPO falló sus umbrales y su comprobación de no regresión, y no se distribuye.
- Licencia apache-2.0 declarada en el repositorio, pero al derivar de Gemma 4 conviene verificar las condiciones de la licencia del modelo base antes de un uso comercial.
- Despliegue limitado al ecosistema MLX: no hay builds GGUF, NVFP4 ni FP8 de este checkpoint en esta release (se publican por separado en v5.0.0).
- Las builds de 2 bits se retuvieron por salida degenerada; no deben considerarse alternativas viables.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aywengo/kafka-sre-gemma4-31b-mlx-8bit
- Checkpoint BF16 maestro: https://huggingface.co/aywengo/kafka-sre-gemma4-31b-bf16
- Build 4 bits DWQ-4: https://huggingface.co/aywengo/kafka-sre-gemma4-31b-mlx-4bit
- Commit de subida de esta build: https://huggingface.co/aywengo/kafka-sre-gemma4-31b-mlx-8bit/tree/8c4d44d8c3bd61686b00f81db1eacbe93732b481
- Commit del maestro BF16: https://huggingface.co/aywengo/kafka-sre-gemma4-31b-bf16/tree/517b0a410a8e1ca705adb3297617cebddd4bcd1d
- Commit de la build 4 bits: https://huggingface.co/aywengo/kafka-sre-gemma4-31b-mlx-4bit/tree/1faea8c9ef93e193a0704bb13c7438e6c9af8458
- Modelo base original: google/gemma-4-31B-it (revisión 842da3794eaa0b77d5f08bae87a17459d91ff475)
