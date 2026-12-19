# aywengo/kafka-sre-gemma4-31b-mlx-4bit

## Resumen

`aywengo/kafka-sre-gemma4-31b-mlx-4bit` es un build cuantizado a 4 bits en formato MLX (DWQ-4) de un ajuste fino de Gemma 4 31B-it orientado a tareas de SRE sobre Apache Kafka, Strimzi, Kubernetes y Argo CD dentro del runtime de recuperacion del proyecto kafka-sre-llm. El checkpoint base (`dpo_e2`) parte de `google/gemma-4-31B-it` y se entrena con SFT seguido de DPO durante 2 epocas, fusionado en BF16. Este repositorio contiene unicamente los pesos del modelo de lenguaje, sin torre de vision.

La cuantizacion DWQ-4 se genero con el script propio `scripts/m8_dwq.py`: se cuantiza el checkpoint BF16 a 4 bits (grupo 64, afin) y despues se destilan unicamente las escalas y sesgos de cuantizacion desde el checkpoint BF16 sobre 60 filas de SFT. La model card declara explicitamente que es una version preview experimental, no apta para uso desatendido, y que no supero varias de sus propias barras de calidad (preferencia Q4, cota mecanica P-24 en builds cuantizados, y el limite de defectos de la regla de 4 bits).

Es relevante porque documenta de forma inusualmente transparente los resultados fallidos de su proceso de cuantizacion y evaluacion, lo que lo convierte en un caso de estudio sobre los compromisos de calidad al cuantizar modelos de 31B a 4 bits para despliegue en hardware Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4 31B-it como base; sin torre de vision en este build) |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits, grupo 64, afin (DWQ-4: escalas y sesgos destilados desde BF16 sobre 60 filas de SFT) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | MLX (safetensors), libreria `mlx` |

## Arquitectura y entrenamiento

El checkpoint base `dpo_e2` se construye a partir de `google/gemma-4-31B-it` (revision `842da3794eaa0b77d5f08bae87a17459d91ff475`), al que se aplica un ajuste fino supervisado (SFT) seguido de DPO durante 2 epocas, y se fusiona en BF16. El entrenamiento y la evaluacion se realizan sobre el formato de prompt medido del runtime de recuperacion (configuracion RE): el mensaje de usuario incluye extractos de documentacion, tarjetas de consulta y entradas de hechos, y el modelo responde a partir de ellos.

La cuantizacion de este repositorio no es una conversion estandar de `mlx_lm convert -q`, sino un procedimiento propio (DWQ-4) en el que, tras cuantizar a 4 bits con grupo 64 y esquema afin, se destilan unicamente las escalas y sesgos de cuantizacion desde el checkpoint BF16 usando 60 filas de SFT. La model card indica que la etapa de tool calling (GRPO) no supero sus barras (P-17 y P-18) y que ese checkpoint no se publica. Los builds de 2 bits (PTQ-2, DWQ-2, QAT-2) se retuvieron por producir salidas degeneradas.

## Capacidades

- Generacion de texto y respuesta conversacional en ingles dentro del runtime de recuperacion del proyecto.
- Razonamiento sobre documentacion tecnica de Apache Kafka, Strimzi, Kubernetes y Argo CD proporcionada en el prompt.
- Respuesta basada en fuentes: el modelo responde a partir de extractos, tarjetas de consulta y hechos incluidos en el mensaje del usuario.
- Capacidad de sugerir recomendaciones operativas (el runtime sugiere; el modelo nunca ejecuta comandos).
- Soporte de tool calling: la model card indica que la etapa GRPO de tool calling no supero sus barras y no se publica, por lo que el soporte efectivo de function calling en este build no esta disponible.
- Capacidades de agentes y razonamiento multi-paso: no disponible como capacidad verificada en la informacion proporcionada.
- Multilingue: solo ingles (`en`).
- Vision: no incluida (este build contiene solo el modelo de lenguaje, sin torre de vision).

## Casos de uso

- Asistente de diagnostico de clusters Kafka: el modelo recibe extractos de documentacion de Kafka y Strimzi junto con el estado del cluster y propone hipotesis de causa raiz y pasos de verificacion, que el operador ejecuta manualmente.
- Soporte a operadores de Strimzi y Kubernetes: consultas sobre configuracion de CRDs, reconciliacion de operadores y gestion de topicos, respondiendo a partir de las tarjetas de consulta y hechos inyectados en el prompt.
- Revision de manifiestos de Argo CD: el modelo analiza extractos de configuracion y documentacion para senalar posibles desviaciones o riesgos en despliegues GitOps, siempre con verificacion humana.
- Formacion de equipos SRE: respuestas trazables a fuentes sobre procedimientos operativos, utiles como material de consulta interna con citas verificables.
- Integracion en pipelines de retrieval aumentado (RAG): el modelo esta entrenado y medido sobre el formato de prompt del runtime de recuperacion, por lo que encaja directamente como generador en ese pipeline.
- Despliegue local en Apple Silicon para entornos con requisitos de confidencialidad: al ser un build MLX de 4 bits, permite ejecutar inferencia en equipos Mac sin enviar documentacion operativa a servicios externos.
- Evaluacion comparativa de tecnicas de cuantizacion: el repositorio documenta DWQ-4 frente a PTQ-4 y PTQ-8 con resultados detallados, lo que lo hace util como referencia metodologica para equipos que cuantizan modelos de 31B.

## Benchmarks y rendimiento

La model card no presenta una tabla de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.), pero si resultados de evaluaciones internas del proyecto:

| Evaluacion | Resultado | Estado |
|---|---|---|
| Barra de preferencia Q4 (n 250 casos emparejados) | Fallida en BF16 y en 4 bits (PTQ-4) | Fallida |
| Cota mecanica P-24 (−5 puntos, n 100 items emparejados) | Fallida en builds cuantizados de 8, 4 y 2 bits; DWQ-4 no tiene barra P-24 y su extremo inferior tambien queda por debajo | Fallida |
| Regla de 4 bits P-27 (n 50) | DWQ-4: 11 respuestas defectuosas frente a 8 de BF16 (limite +3 de la regla); extremo superior del intervalo frente a BF16 = 0.00 | En el limite |
| Tool calling GRPO (P-17, P-18) | Ambas barras fallidas; checkpoint no publicado | Fallida |
| Builds de 2 bits (PTQ-2, DWQ-2, QAT-2) | Salidas degeneradas | Retenidos |
| Comparacion PTQ-4 vs release anterior (100 casos emparejados) | 24 puntos menos de respuestas con afirmacion material no respaldada (intervalo 90 %: 15 a 33 puntos) | Informativa, sin barra |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: no disponible de forma exacta; el tamano del repositorio es de 17.3 GB en pesos MLX de 4 bits. El build BF16 de referencia ocupa mas, y el build PTQ-8 se describe como aproximadamente el 57 % de la memoria pico de BF16.
- GPU recomendadas: el formato MLX esta pensado para Apple Silicon (unified memory); no se indica compatibilidad con GPU NVIDIA en la informacion disponible.
- Cabe en consumer GPU: no disponible; para Apple Silicon, el requisito depende de la memoria unificada del equipo, no especificada en la model card.
- Opciones de despliegue: libreria `mlx` (MLX / mlx-lm). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: la model card indica que DWQ-4 (junto con PTQ-4) es de los unicos builds por debajo de la mediana de 60 segundos; no se proporcionan cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Estado |
|---|---|---|---|---|---|
| kafka-sre-gemma4-31b-mlx-4bit (este) | no disponible (base 31B) | no disponible | 4 bits DWQ-4, grupo 64 | apache-2.0 | Publicado, en el limite de la regla de 4 bits |
| kafka-sre-gemma4-31b-bf16 | no disponible (base 31B) | no disponible | BF16 | apache-2.0 | Publicado; referencia de mayor calidad medida |
| kafka-sre-gemma4-31b-mlx-8bit | no disponible (base 31B) | no disponible | 8 bits PTQ-8, grupo 64 | apache-2.0 | Publicado con fallo P-24 declarado |
| PTQ-4 (mismo checkpoint) | no disponible (base 31B) | no disponible | 4 bits PTQ, grupo 64 | apache-2.0 | No publicado: empate con DWQ-4, perdio el desempate por truncaciones |

No se dispone de datos de modelos externos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Version preview experimental (v5.0.0-preview.1): la model card indica explicitamente que no es apta para uso desatendido; las recomendaciones deben verificarse contra la fuente y el estado del cluster antes de actuar.
- El modelo sugiere, nunca ejecuta comandos; el operador realiza cada paso manualmente.
- No supero la barra de preferencia Q4 en BF16 ni en 4 bits.
- Todos los builds cuantizados con barra P-24 fallaron la cota mecanica de −5 puntos.
- DWQ-4 esta en el limite de la regla de 4 bits: 11 respuestas defectuosas frente a 8 de BF16 en P-27 (limite +3), con extremo superior del intervalo frente a BF16 en 0.00.
- El soporte de tool calling no esta disponible: la etapa GRPO fallo sus barras y su checkpoint no se publica.
- Solo soporta ingles.
- Sin torre de vision: no procesa imagenes.
- Riesgo de alucinacion: la evaluacion mide afirmaciones materiales no respaldadas por las fuentes; el propio proceso de evaluacion reporta este tipo de fallos.
- Restricciones de licencia: apache-2.0, lo que permite uso comercial segun los terminos de la licencia, aunque la model card advierte del caracter experimental y de los resultados fallidos.
- Los builds de 2 bits se retuvieron por salidas degeneradas; no deben usarse.
- La cuantizacion se destilo sobre solo 60 filas de SFT, lo que limita la representatividad del proceso de destilacion de escalas y sesgos.
- El recuento de parametros del repositorio no esta verificado y no debe inferirse del tamano de pesos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aywengo/kafka-sre-gemma4-31b-mlx-4bit
- Modelo base BF16: https://huggingface.co/aywengo/kafka-sre-gemma4-31b-bf16
- Build MLX 8 bits: https://huggingface.co/aywengo/kafka-sre-gemma4-31b-mlx-8bit
- Commit de subida del BF16: https://huggingface.co/aywengo/kafka-sre-gemma4-31b-bf16/tree/517b0a410a8e1ca705adb3297617cebddd4bcd1d
- Commit de subida del MLX 8 bits: https://huggingface.co/aywengo/kafka-sre-gemma4-31b-mlx-8bit/tree/8c4d44d8c3bd61686b00f81db1eacbe93732b481
- Commit de subida de este build: https://huggingface.co/aywengo/kafka-sre-gemma4-31b-mlx-4bit/tree/1faea8c9ef93e193a0704bb13c7438e6c9af8458
- Modelo base de Google: `google/gemma-4-31B-it`, revision `842da3794eaa0b77d5f08bae87a17459d91ff475` (referenciado en la model card; sin enlace directo en la informacion disponible)
