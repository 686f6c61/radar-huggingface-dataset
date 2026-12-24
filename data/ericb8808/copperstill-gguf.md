# EricB8808/copperstill-GGUF

## Resumen

`copperstill-GGUF` es una coleccion de cuantizaciones GGUF del checkpoint `copperstill` (variante `round1_grpo` en BF16), un modelo de lenguaje de 4,54 mil millones de parametros obtenido por destilacion de `Qwen/Qwen4-35B-A3B` sobre el modelo base `Qwen/Qwen3.5-4B`. Lo publica el autor independiente EricB8808 y esta orientado a tareas de generacion de codigo, razonamiento matematico y uso de herramientas (tool calling) en entornos con recursos limitados.

La propuesta principal es comprimir la mejora de razonamiento de un modelo profesor MoE de 35B (con 3B activos) en un modelo denso de 4,5B que quepa en un portatil con 16 GB de RAM. Segun la model card, el checkpoint BF16 pasa de un promedio macro de 73,12% en el modelo base a 84,20% en la suite de evaluacion del autor, cerrando el 69,2% de la brecha respecto al profesor. La version `Q4_K_M` (2,741 GB) mantiene un 80,48% de promedio macro, lo que la hace desplegable en CPU o GPU consumer.

El modelo se distribuye en tres cuantizaciones GGUF (`Q4_K_M`, `Q6_K` y `Q8_0`) con licencia Apache 2.0, compatibles con llama.cpp, Ollama y cualquier servidor con API compatible con OpenAI. Su relevancia actual radica en que demuestra un flujo de destilacion completo (SFT, weight-space interpolation estilo WiSE-FT y GRPO) publicando dataset, pesos BF16, cuantizaciones y checksums de verificacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de `Qwen/Qwen3.5-4B`); detalles internos de atencion no disponibles |
| Parametros totales | 4.205.751.296 segun metadatos del Hub (la model card indica 4,54B en BF16) |
| Parametros activos | No aplica (modelo denso). El profesor `Qwen/Qwen4-35B-A3B` es MoE con 3B activos |
| Longitud de contexto | No disponible en la model card; el ejemplo de llama.cpp usa `-c 16384` |
| Tipos de cuantizacion | `Q4_K_M`, `Q6_K`, `Q8_0` (GGUF) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (BF16 completo en el repo `EricB8808/copperstill`) |

## Arquitectura y entrenamiento

`copperstill` parte de `Qwen/Qwen3.5-4B` y se destila desde `Qwen/Qwen4-35B-A3B` siguiendo un pipeline en dos fases documentado en la model card. La primera fase combina ajuste supervisado (SFT) sobre el dataset de destilacion publicado y una interpolacion en espacio de pesos del tipo WiSE-FT entre el modelo base y el ajustado, con un coeficiente `alpha`. La segunda fase aplica GRPO (Group Relative Policy Optimization) sobre el checkpoint seleccionado de la primera ronda.

Las ablaciones publicadas muestran el efecto de cada etapa sobre el promedio macro: `round1_sft` (`alpha=1.00`) obtiene 76,67%; `round1_wise50` (`alpha=0.50`) sube a 82,76% con 78,40% en MATH-500; `round1_wise35` (`alpha=0.35`) alcanza 83,75% con 71,43% en MBPP+ y 92,42% en GSM8K; `round1_grpo`, la variante distribuida, llega a 84,20%; y `round2_grpo` (etiquetada como "unpoisoned") baja a 83,83%, por lo que no se selecciono. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni el uso de RLHF o DPO.

Las cuantizaciones GGUF se generaron a partir del BF16 `round1_grpo`. La model card advierte que `Q4_K_M` se cuantizo sin matriz de importancia (`imatrix`), lo que supone una perdida de 3,72 puntos en el promedio macro. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal; si se menciona el uso de `--jinja` en llama.cpp para la plantilla de chat.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla de chat compatible con llama.cpp y Ollama.
- Generacion de codigo: HumanEval+ 84,76% y MBPP+ 67,46% en BF16 (79,27% y 67,72% en `Q4_K_M`).
- Razonamiento matematico: MATH-500 77,20% y GSM8K 91,58% en BF16 (72,20% y 91,21% en `Q4_K_M`).
- Tool calling y function calling: `tool_eval_50` al 100% en BF16 y 92% en `Q4_K_M`.
- Razonamiento de varios pasos orientado a agentes, heredado del entrenamiento del profesor y reforzado con GRPO.
- Capacidades multilingues limitadas al ingles segun los metadatos del Hub.
- No se documentan capacidades de vision, audio, modo de pensamiento explicito ni otras modalidades.

## Casos de uso

- Asistente de codigo en portatil de 16 GB: cargando `copperstill-Q4_K_M.gguf` (2,741 GB) con llama-cli o llama-server y `-c 16384`, se obtiene un asistente de codigo y matematicas que deja margen de RAM para el resto del sistema; apto para autocompletado, explicacion de funciones y correccion de errores.
- Agente de tool calling en produccion ligera: el 100% en `tool_eval_50` en BF16 y 92% en `Q4_K_M` permite integrar llamadas a funciones en flujos de automatizacion (consulta de bases de datos, APIs REST) con un servidor `llama-server` compatible con OpenAI.
- Tutoria de matematicas de secundaria: GSM8K al 91,21% incluso en `Q4_K_M` y MATH-500 al 72,20% lo hacen adecuado para resolver y explicar problemas aritmeticos y algebraicos en aplicaciones educativas offline.
- Generacion de codigo en pipelines de CI/CD: con `Q6_K` o `Q8_0` para mayor fidelidad, se puede ejecutar en runners con GPU consumer para generar pruebas unitarias, documentacion o parches menores sin depender de APIs externas.
- Prototipado rapido de agentes de investigacion: el flujo de destilacion publicado (dataset y repositorio GitHub) permite reproducir y extender el entrenamiento sobre otras tareas con el mismo pipeline SFT + WiSE-FT + GRPO.
- Despliegue en entornos air-gapped: al ser un GGUF Apache 2.0 sin dependencias de red, se puede servir con Ollama en una maquina aislada para tareas de analisis de texto tecnico y razonamiento logistico.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye checksums SHA-256 y resultados por cuantizacion, util para validar pipelines de cuantizacion en proyectos que necesiten medir la perdida de calidad frente a BF16.

## Benchmarks y rendimiento

Resultados de la suite del autor (Locked Phase 1 Suite, 2.411 tareas, `max_tokens=3072`):

| Modelo | HumanEval+ | MBPP+ | MATH-500 | GSM8K | tool_eval_50 | Macro Avg | Tamano |
|---|---:|---:|---:|---:|---:|---:|---:|
| Profesor `Qwen/Qwen4-35B-A3B` (UD-Q4_K_XL) | 90,24% | 73,28% | 88,80% | 93,40% | 100,00% | 89,14% | 36,2 GB |
| Base `Qwen/Qwen3.5-4B` BF16 | 87,20% | 70,90% | 36,60% | 70,89% | 100,00% | 73,12% | ~8,42 GB |
| `copperstill` BF16 (`round1_grpo`) | 84,76% | 67,46% | 77,20% | 91,58% | 100,00% | 84,20% | 8,424 GB |
| `copperstill` `Q4_K_M` GGUF | 79,27% | 67,72% | 72,20% | 91,21% | 92,00% | 80,48% | 2,741 GB |

Ablaciones de entrenamiento (promedio macro): `round1_sft` (`alpha=1.00`) 76,67%; `round1_wise50` (`alpha=0.50`) 82,76%; `round1_wise35` (`alpha=0.35`) 83,75%; `round1_grpo` 84,20%; `round2_grpo` 83,83%. `Q6_K` y `Q8_0` no tienen resultados publicados por separado.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 3,5 GB con `Q4_K_M` (archivo de 2,741 GB mas overhead de contexto), en torno a 4,5 a 5 GB con `Q6_K` (3,464 GB) y 5,5 a 6 GB con `Q8_0` (4,482 GB).
- Cabe en portatiles con 16 GB de RAM, que es el objetivo declarado del autor, incluso en modo CPU-only.
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 4070, RTX 4090) puede cargar la version `Q6_K` o `Q8_0`; modelos de datacenter como A100 o H100 no son necesarios y el modelo queda sobredimensionado en如果他们.
- Opciones de despliegue: Ollama (`ollama run hf.co/EricB8808/copperstill-GGUF:Q4_K_M`), llama.cpp (`llama-cli` y `llama-server` compatibles con la API de OpenAI) y cualquier runtime que consuma GGUF.
- Parametros de inferencia sugeridos en la model card: `-c 16384 -ngl 99 --jinja --temp 0.6 --top-p 0.95 --top-k 20`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro Avg (suite del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `copperstill` BF16 | 4,54B denso | No disponible | 84,20% | Apache 2.0 | Hugging Face, GitHub |
| `copperstill` `Q4_K_M` | 4,54B denso | No disponible (uso a 16K) | 80,48% | Apache 2.0 | Hugging Face |
| `Qwen/Qwen3.5-4B` BF16 | ~4B denso | No disponible | 73,12% | No disponible | Hugging Face |
| `Qwen/Qwen4-35B-A3B` (profesor) | 35B MoE, 3B activos | No disponible | 89,14% | No disponible | Hugging Face |

La comparativa debe interpretarse con cautela: los resultados provienen de la suite del autor del modelo, no de evaluaciones independientes, y las tareas de codigo y matematicas son las que mas se benefician de la destilacion. En benchmarks publicos ajenos a esa suite no hay datos disponibles.

## Limitaciones y advertencias

- `Q4_K_M` se cuantizo sin `imatrix` y pierde 3,72 puntos de promedio macro frente a BF16, con caida de `tool_eval_50` del 100% al 92% y de `HumanEval+` de 84,76% a 79,27%.
- El modelo retrocede en codigo frente al base sin modificar: MBPP+ baja de 70,90% a 67,46% en BF16, y la tasa de bucles en HumanEval+ sube al 24,4% (BF16) y 22,6% (`Q4_K_M`) frente al 10,4% del base, con `max_tokens=3072`.
- No se realizo ninguna evaluacion formal de seguridad ni red-teaming; el riesgo de alucinacion no ha sido medido.
- El modelo solo declara ingles; el rendimiento en castellano u otros idiomas no esta evaluado.
- El checkpoint `round1_grpo` seleccionado procede de una ronda anterior a `round2_grpo` etiquetada como "unpoisoned", lo que sugiere que el autor detecto contaminacion en la primera ronda; en produccion convendria revisar el system card adjunto.
- La licencia Apache 2.0 permite uso comercial sin restricciones explicitas, pero debe respetarse la licencia del modelo base `Qwen/Qwen3.5-4B`, que no se detalla en la informacion disponible.
- Los numeros de benchmark provienen de la suite del propio autor (2.411 tareas) y no han sido reproducidos de forma independiente.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/EricB8808/copperstill-GGUF
- Pesos BF16: https://huggingface.co/EricB8808/copperstill
- Dataset de destilacion: https://huggingface.co/datasets/EricB8808/copperstill-dataset
- Repositorio GitHub: https://github.com/EricVision8808/copperstill
- System card: https://huggingface.co/EricB8808/copperstill-GGUF/blob/main/SYSTEM_CARD.md
- Checksums SHA-256: https://huggingface.co/EricB8808/copperstill-GGUF/blob/main/SHA256SUMS.txt
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo profesor: https://huggingface.co/Qwen/Qwen4-35B-A3B
