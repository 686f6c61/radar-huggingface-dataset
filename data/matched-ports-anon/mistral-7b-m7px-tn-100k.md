# matched-ports-anon/Mistral-7B-m7px-TN-100k

## Resumen

Mistral-7B-m7px-TN-100k es un checkpoint de referencia publicado por el usuario anónimo `matched-ports-anon` para el benchmark del artículo "Did the Tuning Arrive? Matched Native References for Chat Vectors on 36 Continually Pretrained Models". Se trata del modelo objetivo `gair-prox/Mistral-7B-ProXMath` (una variante de Mistral-7B-v0.1 orientada a matemáticas) tras aplicar la receta completa de ajuste por instrucciones del benchmark sobre 100.000 conversaciones del mixture SFT de Tulu 3 (versión OLMo 2).

El modelo tiene 7.241.732.096 parámetros en precisión completa, una arquitectura transformer densa derivada de Mistral-7B-v0.1 y se distribuye como safetensors en bfloat16 (copia redondeada de los pesos float32 de entrenamiento). Su relevancia es metodológica: permite reproducir las puntuaciones de referencia del benchmark y comparar métodos de portado de ajuste entre modelos emparentados contra el modelo realmente entrenado.

No es un producto de chat: se publica exclusivamente como referencia de benchmark para análisis de diferencias de pesos entre ejecuciones emparejadas y para evaluar métodos de transferencia de instrucciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Mistral-7B-v0.1) |
| Parametros totales | 7.241.732.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el entrenamiento truncó secuencias a 1.024 tokens) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos publicados en bfloat16) |
| Idiomas soportados | no disponible (los datos de entrenamiento son mayoritariamente en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (sharded), con `config.json`, `generation_config.json`, tokenizer, `chat_template.jinja` y `SHA256SUMS` |

## Arquitectura y entrenamiento

Arquitectura transformer densa de la familia Mistral-7B, inicializada desde `gair-prox/Mistral-7B-ProXMath` (commit `36168dfaa5e081052a7a24956eb21643b6ae7c39`), cuyo origen último es `mistralai/Mistral-7B-v0.1` (commit `27d67f1b5f57dc0953326b2601d68371d40ea8da`). El entrenamiento es un ajuste supervisado completo (full-parameter SFT) con TRL `SFTTrainer` y transformers 5.17.0: una época, 3.123 pasos de optimizador, batch efectivo de 32 (4 por dispositivo × 8 pasos de acumulación), AdamW con valores por defecto (betas 0,9/0,999, epsilon 1e-8, sin weight decay, clipping de gradiente a 1,0), learning rate máximo de 5e-6 con 10 pasos de calentamiento y decaimiento lineal hasta cero. Pesos en float32 con autocast en bfloat16, gradient checkpointing, semilla de entrenamiento 0 y semilla de datos 0. El coste computacional fue de unas 3,6 GPU-horas en una NVIDIA H200 por ejecución completa.

Los datos provienen de `allenai/tulu-3-sft-olmo-2-mixture-0225` (split de entrenamiento), mezclados con semilla 0, tomando las primeras 100.000 conversaciones que terminan en turno de asistente y tienen como máximo 6.000 caracteres. Se empleó la plantilla de chat de `mistralai/Mistral-7B-Instruct-v0.1` (que no tiene turno de sistema: el turno de sistema se pliega en el primer turno de usuario) y se descartaron las conversaciones rechazadas por la plantilla, resultando en algo menos de 100.000 ejemplos (3.123 pasos en lugar de 3.125). La pérdida se calcula sobre tokens de prompt y respuesta, truncando secuencias a 1.024 tokens. No hubo optimización por preferencias, ni ajuste de seguridad, ni evaluación de seguridad.

## Capacidades

- Generación de texto conversacional en formato de chat compatible con la plantilla de Mistral-7B-Instruct-v0.1.
- Sigue instrucciones con restricciones verificables: la evaluación de referencia con IFEval (prompt-level strict) reporta un 55,6%, frente al 9,2% del objetivo sin ajustar y el 40,1% de la referencia propia del primer 5% (T5).
- Ajuste por instrucciones en el dominio de matemáticas heredado del modelo base ProXMath, aunque no se han medido métricas específicas de matemáticas en la ficha.
- No se documentan en la información disponible capacidades de visión, audio, tool calling, function calling ni comportamiento de agentes.
- No se documenta modo de razonamiento (thinking mode) ni etiquetas think.

## Casos de uso

- Reproducción de puntuaciones de referencia del benchmark: cargar el checkpoint con transformers 5.x o vLLM y ejecutar los scorers del benchmark (evaluación greedily en bfloat16 con vLLM 0.31.0 y lm-evaluation-harness 0.4.13) para validar cifras publicadas.
- Comparación de métodos de portado de ajuste fino entre modelos emparentados: usar este checkpoint como referencia T_N (target entrenado de verdad) contra el que se mide cualquier método de transferencia de chat vectors.
- Análisis de diferencias de pesos entre ejecuciones emparejadas: comparar tensor a tensor los pesos de T_N con los del target sin ajustar y con los del donante (`Mistral-7B-donor-B-100k`) para estudiar cómo se mueven los parámetros bajo la misma receta.
- Estudio de recetas de SFT: base comparable para aislar el efecto de datos, semilla o hiperparámetros manteniendo la alineación de batches y el orden de datos del benchmark.
- Investigación sobre donantes y vectores de chat: al compartirse la misma receta y semilla, permite medir cuánto del ajuste de instrucciones "arraiga" en modelos preentrenados de forma continua.
- Validación de pipelines de evaluación de IFEval: servir como punto de calibración conocido (55,6%) en el arnés de evaluación.

## Benchmarks y rendimiento

| Benchmark | Configuracion | Target sin ajustar | T5 (primer 5%) | Este modelo (T_N) |
|---|---|---|---|---|
| IFEval (prompt-level strict) | 541 prompts, greedy, corte en primer end-of-turn, bfloat16, seed 0 | 9,2% | 40,1% | 55,6% |

No se han publicado resultados de otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita en la ficha; con 7,24 mil millones de parámetros, en bfloat16 son aproximadamente 14,5 GB de pesos (tamaño del repositorio 14,5 GB), más memoria de activaciones y caché KV.
- GPU recomendadas: no especificadas; el entrenamiento se realizó en una NVIDIA H200 (3,6 GPU-horas por ejecución).
- Cabe en GPU de consumo con cuantización (no se documentan formatos GGUF ni cuantizaciones publicadas para este checkpoint).
- Opciones de despliegue: transformers 5.x (el `config.json` usa `rope_parameters` y `dtype`) y vLLM; la librería indicada en el Hub es transformers, con tag `text-generation-inference` y `endpoints_compatible`.
- Latencia y throughput: no disponibles; la evaluación se hizo con vLLM 0.31.0 en modo greedy, pero no se reportan cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Relacion | Proposito | Licencia |
|---|---|---|---|---|
| Mistral-7B-m7px-TN-100k | 7.241.732.096 | Este modelo | Referencia de benchmark, referencia T_N | Apache 2.0 |
| gair-prox/Mistral-7B-ProXMath | no disponible | Modelo base del ajuste | Modelo de matemáticas preentrenado (target sin ajustar) | no disponible |
| matched-ports-anon/Mistral-7B-donor-B-100k | no disponible | Donante de la familia | Base entrenada con la misma receta, semilla 0 | no disponible |
| mistralai/Mistral-7B-v0.1 | 7.242.227.712 (según documentación pública, no disponible en esta ficha) | Base de la familia | Modelo base generalista | Apache 2.0 |

Comparativa de contexto y rendimiento: no disponible en la información proporcionada. Sobre IFEval, el benchmark compara el target sin ajustar (9,2%), la referencia T5 (40,1%) y este modelo (55,6%) dentro de la misma familia.

## Limitaciones y advertencias

- Uso fuera de alcance: no es un asistente ni debe usarse en productos, ni en aplicaciones médicas, legales o financieras, ni en usos prohibidos por las licencias o por los términos de uso aceptable del modelo base.
- Solo lleva ajuste supervisado: sin optimización por preferencias, sin ajuste de seguridad y sin evaluación de seguridad. Puede generar texto falso, dañino u ofensivo.
- Variabilidad de semilla: una sola receta y una sola semilla; en los pares de semillas del artículo, reevaluar con otra semilla desplazó IFEval hasta 3,2 puntos.
- Variabilidad de evaluación: volver a puntuar el mismo modelo en otro trabajo desplazó IFEval entre 1,7 y 2,2 puntos en el mismo tipo de GPU y hasta 3,0 entre tipos de GPU; solo deben compararse métodos dentro de una misma ejecución de puntuación.
- Contaminación potencial: la receta incluye Persona-IF, escrita para los tipos de restricción que evalúa IFEval, por lo que la ganancia en IFEval es esperable; se desconoce el solapamiento entre los datos de preentrenamiento del target y IFEval.
- Idiomas: los datos de entrenamiento son mayoritariamente en inglés; la calidad en otros idiomas no se ha medido.
- Plantilla de chat: el benchmark puntuó todos los modelos de la familia con la plantilla de `mistralai/Mistral-7B-Instruct-v0.1` en un commit fijado; `chat_template.jinja` en este repositorio es la plantilla guardada con el tokenizer en el momento del entrenamiento.
- Precisión: es una copia en bfloat16; los pesos float32 originales no se han publicado, con diferencias a nivel de redondeo bfloat16.
- Licencia de datos: el mixture SFT de Tulu 3 (versión OLMo 2) tiene partes ODC-BY y algunos subconjuntos fueron generados por modelos de terceros cuyos términos pueden aplicar, aunque la ficha se corta en ese punto y no detalla más.
- Metadatos del Hub: cuenta con 56 descargas y 0 likes; los idiomas no están declarados en el Hub.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/matched-ports-anon/Mistral-7B-m7px-TN-100k
- Modelo base del ajuste: https://huggingface.co/gair-prox/Mistral-7B-ProXMath
- Modelo base de la familia: https://huggingface.co/mistralai/Mistral-7B-v0.1
- Donante de la familia: https://huggingface.co/matched-ports-anon/Mistral-7B-donor-B-100k
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/tulu-3-sft-olmo-2-mixture-0225
- Artículo y protocolo del benchmark: el README cita "Did the Tuning Arrive? Matched Native References for Chat Vectors on 36 Continually Pretrained Models" (anónimo, en revisión) y su README con la sección "Protocol", pero no se proporciona URL.
