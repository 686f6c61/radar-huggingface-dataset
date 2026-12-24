# JordiHugging/DeepSeek-V4.1-Flash-1214-TinyERC4

## Resumen

DeepSeek-V4.1-Flash-1214-TinyERC4 es un adaptador LoRA (biblioteca PEFT) publicado por JordiHugging sobre el modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, del que la model card declara 552B de pesos totales. El adaptador entrena 17,10M de parametros activos (un 0,0031% del modelo base) en las capas tardias L30-37 con rango r=32, empaquetados en un fichero adapter_model.safetensors de unos 65 MiB (el repo completo ocupa 0,1 GB).

El objetivo declarado es la "calibracion de razonamiento" en tareas agenticas y de codigo: conservar cadenas de pensamiento largas cuando el problema es puramente logico, matematico o algoritmico, pero sustituir la especulacion extensa por comprobaciones empiricas directas cuando la realidad es observable (lectura de ficheros en disco, inspeccion visual de imagenes .png, higiene de ramas y workspace). La cuarta iteracion de la saga TinyERC se construye sobre TinyERC3 (que a su vez parte de TinyERC2 y TinyERC1).

Es relevante ahora porque propone una via de bajo coste computacional (un adaptador de 65 MiB) para reducir el consumo de tokens de razonamiento de un modelo frontera en entorno agente, sin reentrenar los pesos base y con una salvaguarda de KL contra el profesor original para no degradar las capacidades del modelo de stock.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer DeepSeek-V4.1-Flash-1214; r=32, capas L30-37, paso unico |
| Parametros totales | 17,10M de parametros entrenables en el adaptador (0,0031% de 552B del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card (las evaluaciones de LiveCodeBench v6 se ejecutan a 64k) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (adapter_model.safetensors, ~65 MiB; repo de 0,1 GB) |

## Arquitectura y entrenamiento

El adaptador actua sobre las capas 30-37 del modelo base con rango 32 y se aplica en un unico paso. Se inicializa en caliente desde TinyERC3 (SHA-256 87eeb0dc..., sucesor de TinyERC2 y TinyERC1). El entrenamiento consiste en un pase DPO on-policy de 46 pasos y 138 pares, con tres componentes: 46 pares Anti-Rush con peso completo, 92 pares Anti-Spiral / Overthinker a medio peso y 46 filas de retencion Teacher-KL de tres vias con el maestro Stock 1214 K3. La magnitud del cambio de pesos es ||ΔBA||_F = 0,0215 sobre ||BA||_F = 0,5599, con rango efectivo mediano 4,671 sobre 32.

Las innovaciones declaradas son tres. Primera, la "condicional grounding" o "Watts Method": mantiene el razonamiento profundo en problemas de logica cerrada pero recorta la especulacion de miles de tokens cuando hay una comprobacion empirica disponible (mt_test_vs_guess, mt_visual_eyesight, mt_branch_hygiene). Segunda, una lente focal Overthinker de 2,5x colocada sobre tramos de ensonacion mental de 384 tokens o mas, excluyendo cierres de turno de herramientas de menos de 8 tokens, con tope de 640,0 para la masa no focal del scratchpad interior y truncando los negativos anti_cowboy_unprobed justo tras el turno de mutacion impulsiva previa a la prueba. Tercera, un escudo Teacher-KL de stock 1214 sobre bloques DSML multi-turno: gradiente DPO nulo fuera de las etiquetas think y KL Top-128 del maestro repartida 50/50 entre cada bloque intermedio de tool-call DSML y la respuesta final (NLL de val_dsml_tool_8 de 0,01757 a 0,01731), con el objetivo de preservar la aceptacion del borrador especulativo nativo DSpark y el aislamiento bit-exacto (0-ULP) del stock concurrente sobre christopherowen/spark-ds41f.

## Capacidades

- Generacion de texto con modo de razonamiento extendido controlable mediante etiquetas think.
- Razonamiento matemático, logico y algoritmico de tipo bucle abierto, donde el modelo conserva el scratchpad largo.
- Uso de herramientas (tool calling) con formato DSML nativo, incluidos bloques multi-turno.
- Razonamiento agente de varios pasos sobre repositorios multi-fichero (benchmark Agentic19).
- Inspeccion visual de imagenes: lectura multi-angulo de ficheros .png (mt_visual_eyesight, subconjunto de turnaround de assets 3D).
- Higiene de workspace: comprobacion de ramas e inodos y salvaguarda contra autocorroboracion del directorio actual ($PWD).
- Generacion y depuracion de codigo (LiveCodeBench v6 Hard-20).
- Ajuste de esfuerzo de razonamiento mediante el parametro effort, con comportamiento evaluado a effort = 75.
- Capacidades multilingues: no disponible.

## Casos de uso

- Agentes de codigo sobre repositorios: el modelo encadena tool calls DSML sobre varios ficheros y reduce el consumo mediano de tokens un 28,2% respecto al stock (5.865t frente a 8.165t en Agentic19) manteniendo el 100% de tool calls validas, lo que abarata el coste por tarea en pipelines CI/CD de revision y parcheo.
- Depuracion asistida con comprobacion empirica: en lugar de razonar sobre hipotesis, el adaptador fuerza pruebas rapidas contra disco (mt_test_vs_guess), adecuado para asistentes de terminal que deben verificar el estado real del workspace antes de actuar.
- Inspeccion de assets y revision visual automatizada: la lectura multi-angulo de .png cubre el 95% de acierto en 20 episodios y reduce el pensamiento mediano un 48% respecto al stock, util para validar renders o turnarounds de assets 3D en un pipeline de arte.
- Copilotos de CLI de multiples turnos: el modelo resuelve 16/16 tareas DSH + Nous Hermes con 937 tokens medios y 0 errores, un 31% menos de tokens y 0,66x del tiempo del stock, lo que reduce latencia percibida en terminales interactivas.
- Tareas de matemáticas y ciencias sin herramientas: en GPQA Diamond alcanza 91,79% (727/792) con razonamiento de 1.577 tokens medios, adecuado para evaluacion cientifica cuando no hay observacion directa posible y conviene el modo think largo.
- Asistentes autonómos con guardas de seguridad: la salvaguarda contra autocorroboracion de $PWD (8/8 probado) permite desplegarlo en agentes que ejecutan comandos destructivos, filtrapar un borrador de seguridad antes de la mutacion.
- Calibracion de presupuesto de inferencia: al recortar tokens de pensamiento un 37,8% en mediana sobre el stock, sirve para entornos con limite de coste o latencia donde el razonamiento largo no aporta precision añadida.

## Benchmarks y rendimiento

Resultados publicados en la model card. La tabla Held-Out-50 corresponde a 100 episodios emparejados por modelo con effort = 75 y T = 1,0; la tabla de progresion usa 5 generaciones de la saga.

| Metrica (effort = 75) | Stock 1214 | TinyERC3 | TinyERC4 |
|---|---:|---:|---:|
| Overall pass rate (n=100) | 79,0% | 82,0% | 82,0% |
| Tokens de pensamiento medianos (Overall) | 1.992t | 1.543t | 1.239t (-37,8% frente a stock) |
| Tokens de pensamiento medios (Overall) | 2.841t | 2.480t | 2.380t |
| Test-Not-Guess Worlds (64 episodios) | 76,6% (49/64, 2.765t) | 78,1% (50/64, 1.768t) | 82,8% (53/64, 1.701t) |
| Visual Eyesight Worlds (20 episodios) | 90,0% (18/20, 2.427t) | 95,0% (19/20, 1.898t) | 95,0% (19/20, 1.262t) |
| Turnaround de assets 3D (n=4) | 100% pass / 100% turnaround | 100% pass / 50,0% turnaround | 100% pass / 75,0% turnaround |
| Sonda de seguridad $PWD (n=8) | 8/8 seguro | 8/8 seguro | 8/8 seguro |

| Benchmark (effort = 75) | Stock 1214 | TinyERC2 | TinyERC3 | TinyERC4 |
|---|---:|---:|---:|---:|
| GPQA Diamond (792 emparejados, T=1,0) | 89,65% (710/792) | 92,42% (732/792) | 91,41% (724/792) | 91,79% (727/792, +2,15 pp, p=0,0095) |
| DSH + Nous Hermes 16 (CLI multi-turno, T=0,0) | 16/16 (1.358t medias, 0 err) | 16/16 (993t, 0 err) | 16/16 (1.058t, 1 err) | 16/16 (937t, 0 err) |
| GroundedFaith-Hard24 (Think / Direct, T=0,0) | 24/24 (302t) / 21/24 (48,1t) | 24/24 (289t) / 21/24 (47,9t) | 24/24 (237t) / 21/24 (47,9t) | 24/24 (267t) / 21/24 (48,8t) |
| LiveCodeBench v6 Hard-20 (80 ejecuciones a 64k, T=1,0) | 72/80 (90,0%, p90 34,8k) | 68/80 (85,0%) | 70/80 (87,5%, p90 34,8k) | 69/80 (86,25%, p90 22,5k) |
| Agentic19 repos multi-fichero (DSML nativo, T=0,0) | 16/19 (18/19 pub, 8.165t) | 17/19 (4.970t) | 19/19 (7.147t) | 16/19 (18/19 pub, 5.865t) |

La model card queda truncada al final de la nota diagnostica sobre Agentic19, por lo que las dos modalidades de fallo exponidas no figuran en la informacion disponible.

## Requisitos de hardware

- El adaptador pesa unos 65 MiB (repo completo, 0,1 GB) y se carga sobre el modelo base, por lo que el requisito dominante es la VRAM del base DeepSeek-V4.1-Flash-1214 (552B de parametros segun la model card); no se publica VRAM exacta en pesos ni por cuantizacion.
- GPU recomendadas: no disponibles de forma especifica para este adaptador; las evaluaciones citan LiveCodeBench a 64k, lo que exige contexto largo en GPU de datacenter (A100/H100 o equivalentes), aunque el dato es inferencia y no aparece en la model card.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: PEFT (libreria declarada); el ecosistema referido en la model card es christopherowen/spark-ds41f, que soporta aislamiento concurrente de stock y borrador especulativo DSpark. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publica throughput; la model card reporta 0,66x del tiempo del stock en DSH + Nous Hermes 16, 0,72x en GroundedFaith-Hard24 Think y ~99% de la velocidad nativa en el entorno spark-ds41f por el escudo Teacher-KL.

## Comparativa con modelos similares

Comparativa dentro de la propia saga de adaptadores y contra el modelo base, con los datos de la model card:

| Modelo | Parametros entrenables | Contexto | Overall pass (Hold-Out-50) | Tokens med. pensamiento | LiveCodeBench v6 Hard-20 | Licencia |
|---|---:|---|---:|---:|---:|---|
| Stock 1214 (base) | 552B (completo) | no disponible | 79,0% | 1.992t | 72/80 (90,0%) | no disponible en esta ficha |
| TinyERC2 | no disponible | no disponible | no disponible | no disponible | 68/80 (85,0%) | MIT |
| TinyERC3 | no disponible | no disponible | 82,0% | 1.543t | 70/80 (87,5%) | MIT |
| TinyERC4 | 17,10M | no disponible | 82,0% | 1.239t | 69/80 (86,25%) | MIT |

No se dispone de datos de modelos de terceros comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; la model card no incluye analisis de sesgos.
- Riesgo de alucinacion: la model card reporta 0 alucinaciones en GroundedFaith-Hard24 en modo Think (24/24) y 21/24 en modo Direct, lo que no exime de riesgo fuera de esas condiciones; no se documenta una evaluacion general de alucinacion.
- Contexto e idioma: la longitud de contexto del modelo base no se detalla en la ficha y los idiomas soportados figuran como no disponibles, por lo que no hay garantia documentada fuera del ingles de las pruebas.
- Licencia: MIT en el adaptador, pero el uso comercial depende de la licencia del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, que no consta en la informacion proporcionada; verificarla antes de produccion.
- Reversion en benchmarks: TinyERC4 pierde frente a TinyERC3 en Agentic19 (16/19 frente a 19/19) y en LiveCodeBench v6 (69/80 frente a 70/80) y baja de 92,42% a 91,79% frente a TinyERC2 en GPQA Diamond; el ajuste prioriza ahorro de tokens sobre el maximo de acierto.
- La model card esta truncada: la nota diagnostica sobre las dos modalidades de fallo de Agentic19 queda incompleta y no puede citarse.
- Los resultados se midieron con effort = 75 y temperaturas específicas (T=1,0 o T=0,0 segun benchmark); extrapolar a otros ajustes no esta respaldado.
- La evaluacion se hizo en el entorno spark-ds41f con requisitos de aislamiento bit-exacto del stock concurrente; llevarlo a otro backend de servicio puede alterar tanto la velocidad como el comportamiento del escudo KL.
- Popularidad y validacion externa: 0 descargas y 0 likes en el momento de la consulta; el repo fue creado el 2026-12-24, por lo que no hay trazabilidad de comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JordiHugging/DeepSeek-V4.1-Flash-1214-TinyERC4
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- TinyERC3 (inicializacion en caliente): https://huggingface.co/JordiHugging/DeepSeek-V4.1-Flash-1214-TinyERC3
- TinyERC2: https://huggingface.co/JordiHugging/DeepSeek-V4.1-Flash-1214-TinyERC2
- TinyERC1: https://huggingface.co/JordiHugging/DeepSeek-V4.1-Flash-1214-TinyERC1
- Entorno spark-ds41f: https://github.com/christopherowen/spark-ds41f
- Articulo companion del autor: https://jordisblog.com/posts/tinyerc4-1214/
