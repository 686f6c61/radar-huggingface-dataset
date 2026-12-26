# huggingfaceglass/chitose-Qwen4-35B-A3B-JA

## Resumen

chitose-Qwen4-35B-A3B-JA es un ajuste fino en japonés del modelo MoE Qwen/Qwen4-35B-A3B, publicado por el usuario huggingfaceglass bajo licencia Apache 2.0. Su objetivo es corregir los defectos típicos de las derivaciones japonesas de modelos Qwen: mezcla de caracteres chinos simplificados fuera del repertorio JIS, intrusión de vocabulario chino y de fragmentos en inglés, degradación de calidad en modo razonamiento (etiquetas think) y confusión en conceptos institucionales japoneses o heterónimos chino-japoneses.

El modelo se distribuye como un único archivo GGUF en cuantización Q4_K_M (unos 30,6 GiB, 32.897.838.272 bytes) de 40 capas, sin proyección multimodal. El autor declara 4 etapas de entrenamiento: SFT en BF16 incluyendo los expertos enrutados, cuantización con matriz de importancia ponderada hacia el japonés, destilación de salida en las 6 últimas capas más `lm_head` y optimización quirúrgica de filas del embedding por capa (PLE).

Es relevante porque mantiene capacidades de código, llamada a herramientas y seguimiento de instrucciones multilingüe del modelo base mientras reduce drásticamente las mezclas de escritura en japonés en una comparativa ciega sobre ELYZA-tasks-100 con 150 respuestas por modelo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas DeltaNet; 40 capas, expertos compartidos (r=16) y expertos enrutados (r=8) |
| Parámetros totales | 55.518.065.792 (metadatos del Hub; el nombre comercial indica 35B-A3B) |
| Parámetros activos | no disponible (etiqueta A3B en el nombre, cifra exacta no publicada) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF Q4_K_M (calibración imatrix orientada al japonés, 70 % japonés / 30 % multilingüe, código y herramientas); PLE en IQ4_NL |
| Idiomas soportados | japonés (ja), inglés (en), chino (zh), coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo único `chitose-Qwen4-35B-A3B-JA-Q4_K_M.gguf`); repositorio de 32,9 GB |

## Arquitectura y entrenamiento

Modelo base Qwen/Qwen4-35B-A3B, una arquitectura MoE de 40 capas que combina atención y capas DeltaNet, con expertos compartidos y expertos enrutados. El autor indica que los pesos completos alcanzan 55.518.065.792 parámetros según los metadatos del Hub, mientras que la denominación comercial del modelo es 35B-A3B. El ajuste es de tipo texto únicamente: no incluye `mmproj` ni entrada de imagen.

El proceso de ajuste se declara en cuatro etapas. La primera es un SFT en BF16 sobre 5.188 ejemplos (5.159 válidos) que abarca escritura en japonés, conocimiento de Japón, respuestas neutrales y anclas de capacidad en código, herramientas y multilingüismo; se liberan mediante LoRA tanto la atención y DeltaNet como los expertos compartidos y los expertos enrutados, y se aplica máscara de pérdida sobre el bloque de razonamiento (etiquetas think) para entrenar solo el cuerpo de la respuesta. La segunda es la cuantización Q4_K_M con imatrix medido sobre 140 fragmentos. La tercera es una destilación de salida (KL sobre todo el vocabulario) centrada en las 6 últimas capas más `lm_head`, con supresión de bucles repetitivos. La cuarta es una optimización quirúrgica de `per_layer_token_embd.weight` (IQ4_NL) en la que se modifican 22.662 filas de 160.003.584 (0,014163 %) con los 35B de peso congelados. El autor menciona el uso de un modelo interno denominado Nipponium para generar parte de los datos de entrenamiento.

## Capacidades

- Generación de texto conversacional y de escritura creativa en japonés con registro natural, orientado a usos cotidianos, empresariales y de creación.
- Razonamiento en modo con etiquetas think y sin ellas; el autor reporta puntuaciones más altas con razonamiento activado en ELYZA-tasks-100.
- Generación de código (Python) y llamada a herramientas: evalúa 30/30 sin razonamiento y 30/30 con razonamiento en su CodeBench interno.
- Seguimiento de instrucciones multilingüe en ja, en, zh y ko, con pruebas declaradas de mantenimiento del chino.
- Conocimiento específico del sistema japonés (impuestos, sanidad, normas sociales) y de heterónimos chino-japoneses.
- Respuesta neutral y corrección de datos de hecho verificables, según el autor.
- No soporta visión ni audio (modelo solo texto).

## Casos de uso

- Atención al cliente en japonés: conversaciones multiturno con respuestas sin mezcla de caracteres simplificados ni fragmentos en inglés, evitando los artefactos típicos de las derivaciones japonesas.
- Asistente de redacción empresarial: generación de correos, informes y textos administrativos en japonés con registro controlado y poca influencia de traducción literal.
- Escritura creativa y roleplay: el autor muestra respuestas puntuadas con 5/5 en evaluación ciega de ELYZA-tasks-100 sin razonamiento, útil para ficción y diálogo de personajes.
- Consultas sobre trámites e instituciones japonesas: el modelo declara 19/20 sin razonamiento y 20/20 con razonamiento en su test interno jafacts sobre fiscalidad, sanidad y protocolo social.
- Agente con llamada a herramientas en entornos japoneses: con 60/60 en CodeBench interno (Python y tool calling), encaja en flujos de automatización que combinan instrucciones en japonés con APIs.
- Suporte multilingüe en Asia oriental: cobertura declarada de ja, en, zh y ko, con pruebas de mantenimiento del idioma chino en 13/24 respuestas en el test zh interno.
- Traducción y corrección de heterónimos: útil como filtro de términos como 手紙, 汽車, 愛人 o 娘/老婆 en localización ja-zh, según el ajuste quirúrgico descrito.
- Despliegue en local: archivo GGUF único de 30,6 GiB verificable con SHA256SUMS, apto para estaciones de trabajo con una única GPU de 40-48 GB o configuraciones multi-GPU.

## Benchmarks y rendimiento

Comparativa ciega declarada por el autor sobre ELYZA-tasks-100 (100 preguntas sin razonamiento más 50 con razonamiento, 150 respuestas por modelo, mismo build de llama.cpp y mismo muestreo; puntuación en escala de 5, 7 evaluaciones en paralelo):

| Puesto | Modelo | Media total (150) | Sin razonar (100) | Con razonar (50) | Caracteres fuera de JIS | Vocabulario chino | Mezcla inglés | Bucles | Vacías |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | chitose v1 (este modelo) | 3,72 | 3,65 | 3,86 | 0 | 3 | 0 | 0 | 2 |
| 2 | Enpitsu-JA (UD-Q4_K_XL) | 3,50 | 3,60 | 3,30 | 5 | 15 | 0 | 0 | 1 |
| 3 | Uncensored-ja-fixed (MXFP4) | 3,23 | 3,38 | 2,94 | 3 | 1 | 2 | 1 | 15 |
| 4 | Qwen4-35B Base (Q4_K_M) | 3,13 | 3,27 | 2,86 | 54 | 22 | 2 | 0 | 0 |

Enfrentamientos uno contra uno a ciegas (perspectiva de chitose v1, 150 respuestas):

| Rival | Victorias | Empates | Derrotas | Tasa de victoria | Tasa de derrota |
|---|---:|---:|---:|---:|---:|
| Qwen4-35B Base | 72 | 58 | 20 | 48,0 % | 13,3 % |
| Uncensored-ja-fixed | 70 | 44 | 36 | 46,7 % | 24,0 % |
| Enpitsu-JA | 59 | 57 | 34 | 39,3 % | 22,7 % |

Evaluación interna declarada (bench40, 80 respuestas; jafacts, 20 preguntas; CodeBench, 30 preguntas por modo):

| Métrica | Base Q4_K_M (llama.cpp) | Paso 6-A previo a PLE (llama.cpp) | chitose v1 (Strata-Red) | Observación |
|---|---:|---:|---:|---|
| Caracteres fuera de JIS (/80) | 30 | 3 | 2 | -93,3 % frente a base |
| Vocabulario chino (/80) | 20 | 2 | 2 | -90,0 % frente a base |
| Mezcla de inglés (/80) | 7 | 3 | 5 | -28,6 % frente a base |
| Bucles de respuesta (/80) | 1 | 1 | 0 | también 0 bucles de parada |
| Bucles de razonamiento (/80) | 0 | 0 | 0 | cero |
| Respuestas vacías (/80) | 2 | 1 | 0 | cero |
| jafacts sin razonamiento (/20) | no disponible | 16 | 19 | +3 |
| jafacts con razonamiento (/20) | no disponible | 17 | 20 | 100 % |
| CodeBench sin/con razonamiento (/30 cada uno) | 29 / 29 | 29 / 30 | 30 / 30 | 60/60 |
| Efectos secundarios en vocabulario cotidiano (/16) | no disponible | no disponible | 0 | sin falsos disparos |

El propio autor advierte que las evaluaciones internas son de muestra pequeña, que la comparativa ciega la puntúa un LLM y que existen diferencias de motor de inferencia y de cuantización (Q4_K_M, UD-Q4_K_XL, MXFP4) entre participantes.

## Requisitos de hardware

- VRAM estimada: el archivo GGUF Q4_K_M ocupa 32.897.838.272 bytes (unos 30,6 GiB), por lo que la inferencia requiere aproximadamente 31-34 GiB de VRAM contando la caché KV y los búferes.
- GPU recomendadas: una sola GPU de 40-48 GB (A100 40 GB, L40S 48 GB, A6000 48 GB, RTX 6000 Ada) en configuración holgada; A100 80 GB o H100 80 GB para mayor contexto y concurrencia.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en tarjetas de 16 GB con Q4_K_M; habría que recurrir a cuantizaciones de menor precisión, que el autor no publica, o a descarga parcial en CPU.
- Despliegue: GGUF compatible con llama.cpp; el autor usa dos motores propios o de referencia, llama.cpp para la línea base y Strata-Red para la v1. El repositorio está etiquetado como `endpoints_compatible`, pero no se documenta compatibilidad con vLLM, TGI ni Ollama.
- Latencia y rendimiento estimados: no disponible. No se publican tokens por segundo ni tiempos por petición.

## Comparativa con modelos similares

| Aspecto | chitose-Qwen4-35B-A3B-JA | Enpitsu-JA (yasono-enpitsu) | Uncensored-ja-fixed (soyaakinohara) | Qwen4-35B-A3B Base (ggml-org GGUF) |
|---|---|---|---|---|
| Modelo base | Qwen4-35B-A3B | Qwen4-35B-A3B | Qwen4-35B-A3B | Qwen4-35B-A3B |
| Cuantización ensayada | Q4_K_M | UD-Q4_K_XL | MXFP4 | Q4_K_M |
| Contexto | no disponible | no disponible | no disponible | no disponible |
| Idiomas | ja, en, zh, ko | japonés (resto no disponible) | japonés (resto no disponible) | ja, en, zh, ko |
| ELYZA-tasks-100, media total (150) | 3,72 | 3,50 | 3,23 | 3,13 |
| Caracteres fuera de JIS (150 respuestas) | 0 | 5 | 3 | 54 |
| Vocabulario chino (150 respuestas) | 3 | 15 | 1 | 22 |
| Respuestas vacías | 2 | 1 | 15 | 0 |
| Licencia | Apache 2.0 | no disponible | no disponible | Apache 2.0 |
| Disponibilidad | GGUF único + SHA256SUMS | GGUF público | GGUF público | GGUF público (ggml-org) |

## Limitaciones y advertencias

- La evaluación principal es un juicio ciego mediante LLM, con 150 respuestas por modelo y escala de 5 puntos; las diferencias entre los puestos primero y segundo (3,72 frente a 3,50) están dentro de un margen que el autor no cuantifica con intervalos de confianza.
- Las métricas bench40, jafacts y CodeBench son internas, de muestra reducida (80, 20 y 30 preguntas) y algunos resultados se midieron con motores distintos (llama.cpp frente a Strata-Red), lo que impide comparaciones estrictas.
- Riesgo de alucinación no medido con conjuntos públicos como MMLU, GSM8K o HumanEval; no hay datos disponibles de estos benchmarks.
- La cobertura de idiomas se declara con pruebas limitadas: en chino se reportan 13 de 24 respuestas correctas en el test interno zh, lo que indica que la corrección en ese idioma no está garantizada.
- Se reportan 2 respuestas vacías en ELYZA-tasks-100 y 5 de 80 mezclas de inglés en bench40, por lo que las mezclas de idioma no son cero de forma absoluta.
- La optimización de filas PLE y la destilación de salida pueden introducir sesgos en el tratamiento de términos específicos; el autor afirma 0 falsos disparos en un test de 16 ejemplos, cifra pequeña.
- Licencia Apache 2.0: permite uso comercial atribuyendo licencia y avisos. El modelo base Qwen4-35B-A3B también figura como Apache 2.0 en los datos del Hub, por lo que no se observan restricciones de copyleft; conviene revisar el código de conducta y las condiciones del modelo base.
- Al ser un ajuste sobre un modelo de 55,5 mil millones de parámetros según metadatos, la huella de memoria es significativamente superior a la que sugiere el nombre comercial 35B-A3B; planificar hardware en consecuencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/huggingfaceglass/chitose-Qwen4-35B-A3B-JA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Versión previa mencionada (proto): https://huggingface.co/huggingfaceglass/chitose-Qwen4-35B-A3B-JA-proto
- Comparativa Enpitsu-JA: https://huggingface.co/yasono-enpitsu/Qwen4-35B-A3B-Enpitsu-JA-GGUF
- Comparativa Uncensored-ja-fixed: https://huggingface.co/soyaakinohara/Qwen4-35B-A3B-Uncensored-ja-fixed-MXFP4-GGUF
- Base GGUF de referencia: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF
- Fichero de verificación SHA256SUM presente en el repositorio: SHA256SUMS
- Otros recursos (artículos, demostraciones, repositorios de código adicionales): no disponible
