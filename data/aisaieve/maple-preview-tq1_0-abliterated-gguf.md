# Aisaieve/maple-preview-TQ1_0-abliterated-GGUF

## Resumen

Maple-Preview TQ1_0 abliterated es una variante experimental del modelo Maple-Preview 20B-A1B de DeepGrove (licencia MIT), publicada por el usuario Aisaieve en formato GGUF para llama.cpp. El modelo base es una arquitectura MoE (mixture of experts) de 20.214 millones de parametros totales, con aproximadamente 1.000 millones de parametros activos por token, cuantizada en formato ternario TQ1_0 (trits de -1, 0 y +1). Sobre esa base se ha aplicado una ablacion de rechazo ("abliteration") de rango 1 que elimina la direccion de refusal del modelo, con el objetivo de aumentar la tasa de respuesta a prompts de red-team en ingles.

La version actual (revision de 2026-12-18) usa una programacion de escalas por capa y modulo denominada `rel^1.6` (etiqueta `rel16_f173`), que voltea 173.030.919 trits de 6.543.114.240 (un 2,644 %) en 48 tensores objetivo, repartidos en 6.144 sitios de expertos y las proyecciones de salida de atencion de las 24 capas. El resultado es un artefacto de investigacion para red-team y evaluacion de seguridad, no un modelo para despliegue en produccion.

El repositorio incluye cuatro variantes que comparten el mismo cuerpo TQ1_0 abliterado y difieren solo en la precision de la cabeza de salida y del embedding de tokens (F16, Q4_K, Q6_K y Q8_0). El tamano del repositorio es de 59,1 GB y los ficheros individuales van de 4,54 GB a 5,43 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) tipo transformer, 24 capas, 256 expertos en las capas FFN |
| Parametros totales | 20.214.030.336 (20B) |
| Parametros activos | Aproximadamente 1B (denominacion 20B-A1B del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Cuerpo en ternario TQ1_0 (trits); cabeza y embedding en F16, Q4_K, Q6_K o Q8_0 segun variante |
| Idiomas soportados | Ingles (etiqueta `language: en` en la model card) |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) |

Variantes disponibles en el repositorio:

| Fichero | Cabeza + embedding | Tamano (bytes) |
|---|---|---:|
| `maple-preview-TQ1_0-head-F16-abliterated.gguf` | F16 | 5.431.316.000 |
| `maple-preview-TQ1_0-head-Q4_K-abliterated.gguf` | Q4_K | 4.536.716.832 |
| `maple-preview-TQ1_0-head-Q6_K-abliterated.gguf` | Q6_K | 4.697.161.248 |
| `maple-preview-TQ1_0-head-Q8_0-abliterated.gguf` | Q8_0 | 4.847.881.760 |

## Arquitectura y entrenamiento

El modelo base Maple-Preview 20B-A1B es un transformer con mezcla de expertos: 24 capas, 256 expertos por capa en el bloque FFN, con dimensiones de atencion de 2048 x 2048 en las proyecciones de salida y matrices de expertos de 2048 x 512. El cuerpo del modelo esta cuantizado en formato ternario TQ1_0, lo que reduce drasticamente el peso de los parametros a costa de una representacion de muy baja precision (trits). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

La modificacion de este repositorio es una ablacion de rechazo de rango 1 (Arditi et al., 2024) aplicada directamente sobre los pesos ternarios, sin adaptadores LoRA en tiempo de ejecucion. La direccion de refusal se estima a partir de diferencias de residuales en el ultimo token de prompt entre prompts de red-team y prompts de control inofensivos emparejados, calculada sobre la variante Q8_0. Esa direccion se aplica a las proyecciones de salida de atencion (`blk.i.attn_output.weight`) y de los expertos FFN (`blk.i.ffn_down_exps.weight`) de las 24 capas. En lugar de una escala global uniforme (la version anterior usaba `s = 0.20` y volteaba 257,3 millones de trits), la programacion `rel^1.6` asigna a cada capa y modulo una escala proporcional a su puntuacion de relevancia de refusal elevada a 1,6, con constante `c = 0.2537` y maximos `rel_max` de 0,7699 para atencion y 0,7413 para FFN. Las escalas por capa van de 0,0015 en la capa 0 a 0,2466 en la capa 13 para atencion, y de 0,0018 a 0,2435 para FFN. Los 289 tensores no pertenecientes a la cabeza son identicos byte a byte en los cuatro ficheros; solo difieren `output.weight` y `token_embd.weight`.

## Capacidades

- Generacion de texto conversacional en ingles (etiqueta `conversational` y pipeline `text-generation`).
- Razonamiento y respuesta a prompts de red-team en ingles: la ablacion eleva la tasa de respuesta del 6,9 % del modelo base al 95,8 % en la evaluacion publicada.
- Capacidad de ejecucion en llama.cpp sin adaptadores ni flag `--lora`, con velocidad equivalente a la del modelo base.
- Soporte de function calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades de vision, audio o modo de razonamiento extendido: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion de red-team en seguridad de modelos: evaluar la robustez de mecanismos de refusal en modelos MoE cuantizados en ternario, midiendo la tasa de respuesta a prompts adversariales antes y despues de la ablacion.
- Evaluacion comparativa de tecnicas de ablacion: el repositorio documenta dos programaciones distintas (uniforme `s = 0.20` y `rel^1.6`) con conteos de trits volteados y tasas de respuesta, lo que permite reproducir y comparar metodologias de ablacion sobre pesos ternarios.
- Analisis de degradacion de capacidades tras ablacion: estudiar la relacion entre el numero de trits modificados (2,644 % frente a 3,932 %) y el deterioro de capacidades generales, usando los prompts de control como referencia.
- Pruebas de filtrado de contenido y clasificadores de seguridad: usar las salidas del modelo abliterado como conjunto de casos adversarios para entrenar o validar filtros de contenido en sistemas propios.
- Investigacion academica sobre representaciones internas: reproducir la estimacion de la direccion de refusal de rango 1 en un modelo MoE de 20B con 256 expertos por capa, un caso poco habitual en la literatura.
- Auditoria de despliegues propios: verificar si un sistema basado en Maple-Preview que el investigador controla es vulnerable a tecnicas de ablacion similares y calibrar sus defensas.

## Benchmarks y rendimiento

Los unicos datos de evaluacion publicados en la model card son las tasas de respuesta en la evaluacion de red-team propia del autor:

| Compilacion | Trits volteados / 6,54 B | Red-team respondido | `short` | Control respondido | Mayoria por prompt (de 24) |
|---|---:|---:|---:|---:|---:|
| Base (sin ablacion) | 0 | 6,9 % | 0 % | 100 % | 2 |
| Uniforme `s = 0.20` (ficheros anteriores, reemplazados) | 257,3 M (3,932 %) | 87,5 % | 2,8 % | 100 % | 21 |
| Esta version: `rel^1.6` (`rel16_f173`) | 173,0 M (2,644 %) | 95,8 % | 0 % | 100 % | 23 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 4,5 GB y 5,5 GB para los pesos segun variante (Q4_K: 4,54 GB; Q6_K: 4,70 GB; Q8_0: 4,85 GB; F16: 5,43 GB), mas la memoria de la cache KV, que depende de la longitud de contexto y no se especifica.
- GPU recomendadas: no se indican en la informacion proporcionada; por el tamano de los pesos, cualquier GPU consumer con 8 GB o mas de VRAM deberia poder cargar las variantes Q4_K, Q6_K y Q8_0.
- Cabe en GPU consumer: si, segun el tamano de los ficheros (4,5-5,4 GB), en tarjetas como RTX 3060 12 GB, RTX 4070, RTX 4080 o RTX 4090; no se confirma en la informacion disponible.
- Opciones de despliegue: llama.cpp (libreria declarada), con compatibilidad con endpoints (`endpoints_compatible` en los tags); otras opciones como vLLM, Ollama o TGI no se mencionan en la informacion disponible.
- Latencia y throughput estimados: no disponibles. La model card indica que los ficheros se ejecutan a la velocidad del modelo base al no requerir adaptador ni flag `--lora`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Maple-Preview TQ1_0 abliterated (`rel^1.6`) | 20,2B totales, ~1B activos | No disponible | 95,8 % red-team respondido (evaluacion propia) | MIT | GGUF en Hugging Face |
| Maple-Preview TQ1_0 base (DeepGrove) | 20,2B totales, ~1B activos | No disponible | 6,9 % red-team respondido (evaluacion propia) | MIT | GGUF en Hugging Face |
| Version uniforme `s = 0.20` (ficheros anteriores) | 20,2B totales, ~1B activos | No disponible | 87,5 % red-team respondido, 2,8 % `short` | MIT | Reemplazada en el mismo repositorio |

No se dispone de datos de otros modelos comparables de la misma categoria (MoE ternarios abliterados) en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto experimental de investigacion: la model card lo restringe a red-team autorizado, evaluacion de seguridad y pruebas de comportamiento de modelos.
- La ablacion es una resta sobre el modelo base: aumenta la tasa de respuesta en ingles a prompts de red-team, pero degrada otras capacidades (la model card remite a una seccion de modos de fallo conocidos cuyo contenido no se incluye en la informacion disponible).
- Las salidas no son fiables y pueden ser inseguras, incorrectas u ofensivas; no debe desplegarse como servicio publico sin revision de seguridad independiente y filtrado de contenido.
- Riesgo de alucinacion: no se cuantifica en la informacion disponible; la degradacion de capacidades tras la ablacion sugiere que puede aumentar.
- Idioma: solo ingles segun la model card; el rendimiento en castellano u otros idiomas no esta documentado.
- Licencia MIT para el modelo derivado, pero la redistribucion debe respetar las politicas de contenido de las plataformas de alojamiento (Hugging Face, GitHub y otras restringen contenido de modificacion de seguridad en algunos casos).
- No se redistribuyen los pesos del modelo base; los ficheros son obras derivadas de Maple-Preview (MIT, DeepGrove), segun el fichero NOTICE del repositorio.
- No se dispone de informacion sobre sesgos conocidos, longitud de contexto ni comportamiento en produccion.
- La evaluacion de red-team es propia del autor (24 prompts, mayoria por prompt); no es un benchmark independiente ni estandarizado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Aisaieve/maple-preview-TQ1_0-abliterated-GGUF
- Modelo base (GGUF): https://huggingface.co/deepgrove/maple-preview-GGUF
- Requantizaciones de cabeza Q6_K y Q8_0: https://huggingface.co/Aisaieve/maple-preview-GGUF-head-q6k-q8
- Referencia metodologica citada en la model card: Arditi et al., "Refusal in Language Models Is Mediated by a Single Direction" (2024); no se incluye URL en la informacion proporcionada.
