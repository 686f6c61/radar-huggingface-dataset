# aywengo/kafka-sre-gemma4-31b-mlx-4bit

## Resumen

kafka-sre-gemma4-31b-mlx-4bit es la build cuantizada a 4 bits en formato MLX del checkpoint `dpo_e2` del proyecto kafka-sre-llm, un ajuste fino de Gemma 4 31B-it orientado a responder preguntas sobre Apache Kafka, Strimzi, Kubernetes y Argo CD dentro de un runtime de recuperacion (RAG). Lo publica el usuario aywengo como pre-release experimental v5.0.0-preview.1 y esta pensado para ejecutarse en Apple Silicon mediante la libreria MLX.

El modelo parte de `google/gemma-4-31B-it` (revision `842da3794eaa0b77d5f08bae87a17459d91ff475`), sobre el que se aplico SFT y despues DPO durante 2 epocas, fusionando el resultado en BF16. Esta build concreta (DWQ-4) se genero con el script propio `scripts/m8_dwq.py`: cuantizacion MLX a 4 bits con grupo de 64 y esquema affine, seguida de una destilacion de escalas y sesgos desde el checkpoint BF16 sobre 60 filas SFT. Solo contiene el modelo de lenguaje, sin torre de vision.

Es relevante porque es la build mas pequena publicada del proyecto (17,3 GB de repo, unos 30.700 millones de parametros) y la unica, junto con la PTQ-4 no publicada, que baja del umbral de 60 segundos de mediana de latencia. El autor la publica con transparencia total: incluye las barras de evaluacion fallidas y advierte de que es un preview experimental no apto para uso desatendido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4 31B-it), solo texto, sin torre de vision |
| Parametros totales | 30.697.345.280 (~30,7 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 4 bits, grupo 64, affine, con destilacion de escalas y sesgos (DWQ-4); existen builds BF16 y MLX 8 bits del mismo checkpoint |
| Idiomas soportados | ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en layout MLX (libreria mlx) |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 31B-it, un transformer decoder-only de aproximadamente 30.700 millones de parametros. El proceso de ajuste descrito en la model card es: partiendo de `google/gemma-4-31B-it`, se aplica supervised fine-tuning (SFT) y despues DPO durante 2 epocas, obteniendo el checkpoint `dpo_e2`, que se fusiona en BF16. El entrenamiento se realizo sobre el formato de prompt medido del runtime de recuperacion (configuracion RE): el mensaje de usuario incluye extractos de documentacion, tarjetas de consulta (lookup cards) y entradas de hechos, y el modelo responde a partir de ellos. No se especifica en la informacion disponible el numero de tokens de entrenamiento ni la composicion completa del dataset.

La innovacion tecnica de esta build es el proceso DWQ-4: en lugar de usar `mlx_lm convert -q`, se cuantiza a 4 bits con grupo 64 y esquema affine y despues se destilan unicamente las escalas y sesgos de cuantizacion desde el checkpoint BF16 sobre 60 filas SFT, mediante el script `scripts/m8_dwq.py`. Segun el autor, esta build queda en el limite de la regla de 4 bits: 11 respuestas defectuosas frente a las 8 de 50 del BF16 en la prueba P-27 (el limite +3 de la regla), y el extremo superior del intervalo frente a BF16 es 0,00, el borde de la bandera de regresion a 4 bits. Empató con PTQ-4 y gano el desempate por cero truncamientos.

## Capacidades

- Generacion de texto y respuesta a preguntas tecnicas sobre Apache Kafka, Strimzi, Kubernetes y Argo CD dentro del runtime de recuperacion del proyecto.
- Respuesta fundamentada en contexto recuperado: el modelo trabaja sobre extractos de documentacion, lookup cards y entradas de hechos incluidos en el mensaje de usuario (formato RE).
- Razonamiento operativo orientado a SRE: sugiere pasos y recomendaciones, pero no ejecuta comandos; el runtime solo sugiere y el operador ejecuta cada paso.
- Capacidad multilingue limitada al ingles (unico idioma declarado).
- No incluye tool calling funcional: la etapa GRPO de tool calling fallo sus barras (P-17) y su chequeo de no regresion (P-18), y ese checkpoint no se publica.
- No incluye capacidades de vision: esta build contiene solo el modelo de lenguaje, sin torre de vision.
- No se documentan en la informacion disponible capacidades de modo thinking, audio ni generacion de codigo general.

## Casos de uso

- Asistencia a operadores de Kafka en produccion: el modelo responde preguntas sobre configuracion de topicos, particiones, replicacion y consumer groups a partir de la documentacion recuperada, y el operador verifica cada recomendacion contra la fuente y el estado del cluster antes de actuar.
- Diagnostico guiado de clusters Strimzi en Kubernetes: dado un sintoma descrito por el operador y los extractos de documentacion pertinentes, el modelo propone hipotesis y pasos de verificacion, sin ejecutar nada por si mismo.
- Soporte a pipelines de despliegue con Argo CD: responde dudas sobre sincronizacion, estados de aplicaciones y rollback, usando las lookup cards y entradas de hechos del runtime como base factual.
- Base de un asistente interno de documentacion SRE: integrado en el runtime de recuperacion del proyecto, sirve como capa de generacion sobre un indice de documentacion tecnica, con la ventaja de que su build de 4 bits reduce los requisitos de memoria frente al BF16.
- Evaluacion e investigacion de cuantizacion: sirve como caso de estudio reproducible de DWQ-4 frente a PTQ-4, PTQ-8 y BF16, con resultados publicados de las pruebas P-27, P-24 y Q4, util para quienes investigan el impacto de la cuantizacion en modelos de dominio.
- Despliegue local en Apple Silicon para pruebas: al ser una build MLX de 4 bits, permite experimentar con un modelo de 31B en equipos con memoria unificada limitada, para validar el formato de prompt y el flujo de recuperacion antes de pasar a la build BF16.
- Generacion de borradores de runbooks: el modelo puede redactar borradores de procedimientos operativos a partir de la documentacion recuperada, que el equipo SRE revisa y valida antes de publicarlos.

## Benchmarks y rendimiento

Los resultados publicados en la model card son de evaluacion interna del proyecto, no benchmarks academicos estandar (MMLU, HumanEval, GSM8K). Se presentan a continuacion tal como se describen:

| Prueba | Resultado DWQ-4 (esta build) | Referencia BF16 | Notas |
|---|---|---|---|
| P-27 (respuestas defectuosas) | 11 de 50 | 8 de 50 | Limite +3 de la regla de 4 bits; en el limite |
| Intervalo superior DWQ-4 frente a BF16 | 0,00 | no aplica | Borde de la bandera de regresion a 4 bits |
| P-24 (bound mecanico de -5 puntos) | sin barra P-24; extremo inferior por debajo del bound | fallo el bound a 8, 4 y 2 bits (n 100 pares) | Todas las builds cuantizadas con barra P-24 fallaron |
| Q4 (barra de preferencia) | no evaluada en Q4 | fallo (n 250 casos pareados) | PTQ-4 fallo Q4 a 4 bits |
| Comparacion frente al release anterior (PTQ-4, 100 casos pareados) | 24 puntos menos de respuestas con afirmacion material no soportada (IC 90 %: 15 a 33) | no aplica | PTQ-4 no se publica; DWQ-4 no estaba en Q4 |

No se han publicado resultados de benchmarks academicos estandar en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repo pesa 17,3 GB; al ser una build MLX de 4 bits, se necesita memoria unificada suficiente para cargar esos pesos mas el overhead de inferencia. No se detalla en la informacion disponible una cifra exacta de memoria pico.
- GPU recomendadas: al ser formato MLX, esta disenada para Apple Silicon (chips de la serie M). No es directamente compatible con CUDA sin reconversion.
- Cabe en GPU consumer: si, en equipos Apple Silicon con memoria unificada suficiente para los 17,3 GB de pesos mas overhead; no se especifican modelos concretos de Mac en la informacion disponible.
- Opciones de despliegue: libreria MLX y mlx-lm. Para otras plataformas habria que usar las builds BF16 o 8 bits del mismo proyecto con vLLM, llama.cpp, Ollama o TGI, aunque estas opciones no se documentan en la informacion disponible.
- Latencia y throughput: el autor indica que esta build, junto con PTQ-4, es de las unicas por debajo de los 60 segundos de mediana; no se proporcionan cifras de throughput ni de latencia por token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| kafka-sre-gemma4-31b-mlx-4bit (esta build) | ~30,7 mil millones | no disponible | MLX 4 bits (DWQ-4) | apache-2.0 | Publicado, experimental |
| kafka-sre-gemma4-31b-mlx-8bit | ~30,7 mil millones | no disponible | MLX 8 bits (PTQ-8) | apache-2.0 | Publicado con fallo P-24 declarado; ~57 % de la memoria pico del BF16 |
| kafka-sre-gemma4-31b-bf16 | ~30,7 mil millones | no disponible | BF16 Transformers | apache-2.0 | Publicado; referencia de calidad maxima |
| google/gemma-4-31B-it (base) | ~30,7 mil millones | no disponible | BF16 | no disponible en la informacion | Modelo base sin ajuste de dominio |

La comparacion con otros modelos de dominio SRE o con modelos generales de tamano similar no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Preview experimental: la version v5.0.0-preview.1 es una pre-release y el autor la declara no apta para uso desatendido. Las respuestas deben usarse para localizar fuentes, verificando cada recomendacion operativa contra la fuente y el estado del cluster antes de actuar.
- El modelo sugiere, nunca ejecuta comandos; toda accion la realiza el operador.
- La barra de preferencia Q4 fallo tanto en BF16 como a 4 bits (PTQ-4, n 250 casos pareados).
- Todas las builds cuantizadas con barra P-24 fallaron el bound mecanico de -5 puntos (8, 4 y 2 bits, n 100 pares). DWQ-4 no tiene barra P-24 y su extremo inferior tambien queda por debajo del bound.
- Esta build esta en el limite de la regla de 4 bits: 11 respuestas defectuosas frente a 8 de 50 del BF16 en P-27, y el extremo superior del intervalo frente a BF16 es 0,00.
- Las builds de 2 bits (PTQ-2, DWQ-2, QAT-2) se retuvieron por salida degenerada.
- La etapa de tool calling (GRPO) fallo sus barras P-17 y P-18 y no se publica; no debe asumirse soporte de function calling.
- Riesgo de alucinacion: el propio diseno del runtime asume que el modelo puede emitir afirmaciones materiales no soportadas; la comparacion frente al release anterior muestra 24 puntos menos de este tipo de respuestas, pero no su eliminacion.
- Idioma: solo ingles declarado; no se garantiza calidad en castellano ni en otros idiomas.
- Sin torre de vision: no procesa imagenes.
- Licencia apache-2.0, que permite uso comercial, pero el estado experimental y los fallos de evaluacion documentados desaconsejan su uso en produccion sin validacion propia.
- No se documentan sesgos conocidos especificos en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aywengo/kafka-sre-gemma4-31b-mlx-4bit
- Checkpoint BF16 maestro: https://huggingface.co/aywengo/kafka-sre-gemma4-31b-bf16
- Build MLX 8 bits: https://huggingface.co/aywengo/kafka-sre-gemma4-31b-mlx-8bit
- Commit de subida de esta build: https://huggingface.co/aywengo/kafka-sre-gemma4-31b-mlx-4bit/tree/1faea8c9ef93e193a0704bb13c7438e6c9af8458
- Commit del BF16: https://huggingface.co/aywengo/kafka-sre-gemma4-31b-bf16/tree/517b0a410a8e1ca705adb3297617cebddd4bcd1d
- Commit de la build 8 bits: https://huggingface.co/aywengo/kafka-sre-gemma4-31b-mlx-8bit/tree/8c4d44d8c3bd61686b00f81db1eacbe93732b481
- Modelo base: google/gemma-4-31B-it (revision 842da3794eaa0b77d5f08bae87a17459d91ff475); no se proporciona URL directa en la informacion disponible.
- Papers, blogs, repos y demos adicionales: no disponibles en la informacion proporcionada.
