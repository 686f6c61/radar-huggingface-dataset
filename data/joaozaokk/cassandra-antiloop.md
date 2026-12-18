# JoaoZaokk/Cassandra-AntiLoop

## Resumen

Cassandra-AntiLoop es un conjunto de criticos de trayectoria, sondas de estado oculto y guardas de inferencia en streaming desarrollados por el usuario JoaoZaokk. No es un modelo de lenguaje generativo al uso, sino un sistema auxiliar que se acopla a modelos anfitrion (LLM de 1.7B a 35B, sistemas TTS Dual-AR como Fish S1-Mini y flujos de video/vision en tiempo real) para detectar y romper bucles degenerados de razonamiento, estancamientos por hesitacion y atractores de repeticion acustica.

La propuesta central es la intervencion sin mutacion de pesos del modelo anfitrion: Cassandra monitoriza la trayectoria generada en linea mediante un critico SwiGLU a nivel de token de 24.5M de parametros, un `LogitsProcessor` de vLLM con sobrecoste nulo, o sondas de forward-hook (`L50+L75` / `L14+L21`), y solo actua cuando la trayectoria entra en un bucle verificado, un estancamiento cronico o un cierre prematuro. El repositorio ocupa 0.6 GB y se distribuye bajo licencia Apache 2.0.

Su relevancia actual radica en que ataca un fallo sistemico de los modelos con modo de razonamiento extendido (bloques think): las espirales repetitivas que degradan la precision y disparan el coste de inferencia. Los resultados reportados por el autor muestran mejoras de hasta +36.58 puntos porcentuales en HumanEval sobre Gemma 4 26B-A4B sin tocar los pesos base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Critico de trayectoria SwiGLU a nivel de token (24.5M parametros) mas sondas de estado oculto y `LogitsProcessor` de vLLM; no es un transformer generativo autonomo |
| Parametros totales | 24.5M (critico token-level); el guard acustico `cassandra_s1mini_v1.pt` ocupa 1.60 MB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; el `Cassandra256KLogitsProcessor` opera sobre ventanas de 256K / 128K tokens del modelo anfitrion |
| Tipos de cuantizacion | no disponible (el sistema se evalua con modelos anfitriones en GGUF cuantizado) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | pytorch (checkpoints `.pt`); compatible con modelos anfitriones en GGUF y con vLLM |

## Arquitectura y entrenamiento

Cassandra-AntiLoop se compone de tres mecanismos complementarios. El primero es un critico SwiGLU de 24.5M de parametros que puntua la trayectoria token a token para identificar patrones de repeticion y hesitacion. El segundo es un `LogitsProcessor` para vLLM, denominado `Cassandra256KLogitsProcessor`, que opera en modo multi-escala sobre ventanas de 256K y 128K tokens y aplica intervenciones correctivas sobre los logits sin modificar los pesos del modelo anfitrion. El tercero son sondas de forward-hook en capas concretas (`L50+L75` y `L14+L21`) que leen estados ocultos para detectar atractores de repeticion antes de que se materialicen en la salida.

El sistema incorpora variantes de intervencion denominadas SIGReg, DJEPA y Adaptive, asi como el brazo `ShadowArmC_1strike`, que aplican politicas distintas de correccion (una sola llamada correctiva frente a correccion adaptativa). Para TTS expresivo Dual-AR (Fish S1-Mini) existe un guard acustico especifico, `cassandra_s1mini_v1.pt`, que opera a 21.5 Hz en tiempo real para eliminar atractores de risa, carcajada y silabas repetidas. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens utilizados ni si se empleo RLHF o DPO.

## Capacidades

- Deteccion en linea de bucles degenerados de razonamiento en modelos con bloques think, con cierre garantizado de dichos bloques (0 bloques sin cerrar reportados en el suite de 256K).
- Intervencion correctiva sin mutacion de pesos del modelo anfitrion (0% de mutacion base en los benchmarks reportados).
- Funcionamiento como sidecar en CPU con sobrecoste medido de 19.9 a 346.2 ms por tarea.
- Integracion con vLLM mediante `LogitsProcessor` de sobrecoste nulo.
- Sondas de estado oculto mediante forward-hooks en capas `L50+L75` y `L14+L21`.
- Guard acustico en tiempo real a 21.5 Hz para TTS expresivo Dual-AR (Fish S1-Mini), con eliminacion de atractores de risa y silabas.
- Soporte para modelos anfitriones LLM en el rango de 1.7B a 35B parametros.
- Soporte para flujos de video y vision en tiempo real.
- Capacidad de permanecer dormido en modelos limpios (tasa de disparo del 0.09% al 0.73% en modelos sin bucles).
- No se documentan capacidades de generacion de texto, codigo, matematicas, tool calling, agentes ni multilingues propias, al no ser un modelo generativo autonomo.

## Casos de uso

- Inferencia de modelos con razonamiento extendido en produccion: Cassandra se acopla como `LogitsProcessor` de vLLM sobre modelos con bloques think para cortar espirales repetitivas. En el suite de 256K rescata el 67.4% de espirales intervenidas en Qwen3.5-9B y el 67.2% en Qwen3.5-4B, con 0 bloques think sin cerrar, lo que evita respuestas truncadas y reduce el coste de tokens.
- Evaluacion de codigo en pipelines de CI: en HumanEval con Gemma 4 26B-A4B, la variante SIGReg+DJEPA eleva la precision del 59.35% al 95.93% y reduce el tiempo medio por tarea de 50.52s a 35.92s (1.41x mas rapido), con un sobrecoste de 192.5 ms. Es adecuado para pipelines donde el modelo anfitrion tiende a entrar en bucles al resolver problemas de programacion.
- Razonamiento matematico en produccion: en MATH-500 con Gemma 4 26B-A4B, la variante Adaptive sube del 65.33% al 87.00% con 1.57x de aceleracion; con Qwen4-35B-A3B sube del 85.67% al 87.33% con 19.9 ms de sobrecoste. Util para sistemas de resolucion matematica donde el coste por token es critico.
- TTS expresivo en tiempo real: el guard acustico `cassandra_s1mini_v1.pt` elimina atractores de risa y silabas repetidas en Fish S1-Mini, pasando de 3/40 a 0/40 bucles en el checkpoint v8 y de 5/88 a 1/88 en Fish-S1-Mini-v9, con 100% de EOS y +0.02 de RTF. Adecuado para agentes de voz que deben cerrar turnos de forma fiable.
- Monitorizacion de flujos de video y vision en tiempo real: las sondas de estado oculto permiten detectar atractores de repeticion en streams de vision sin modificar el modelo anfitrion, util en sistemas de vigilancia o analisis de video continuo.
- Despliegue en modelos limpios sin penalizacion: en modelos que no entran en bucles (LFM3-1.7B Base, Gemma 4 E4B, LFM3-Eigen-v4) Cassandra permanece dormido entre el 99.27% y el 99.91% de los items, por lo que puede desplegarse de forma universal como red de seguridad sin degradar el rendimiento.
- Auditoria de trayectorias de razonamiento: el critico de 24.5M y las sondas de capas permiten registrar y analizar donde se producen los bucles, util para diagnosticar modelos anfitriones antes de ponerlos en produccion.

## Benchmarks y rendimiento

Los siguientes resultados provienen de los informes JSON verificados en disco reportados por el autor (3 semillas: 42, 137, 2026; 0% de mutacion de pesos; modelos anfitriones en GGUF cuantizado con Cassandra como sidecar en CPU).

| Modelo | Benchmark (N) | Brazo | Aciertos (%) | Tokens think medios | Tiempo medio (s) | Aceleracion neta | Sobrecoste Cassandra |
|---|---|---|---:|---:|---:|---:|---:|
| Gemma 4 26B-A4B | HumanEval (492) | Base | 292/492 (59.35%) | 1,490.8 | 50.52 | 1.00x | 0.0 ms |
| Gemma 4 26B-A4B | HumanEval (492) | v1_1strike | 479/492 (97.36%) | 847.9 | 42.13 | 1.20x | 346.2 ms |
| Gemma 4 26B-A4B | HumanEval (492) | ShadowArmC_1strike | 474/492 (96.34%) | 763.2 | 36.31 | 1.39x | 242.6 ms |
| Gemma 4 26B-A4B | HumanEval (492) | CassandraV3_Adaptive | 472/492 (95.93%) | 807.2 | 40.01 | 1.26x | 335.6 ms |
| Gemma 4 26B-A4B | HumanEval (492) | CassandraV3_SIGReg_DJEPA | 472/492 (95.93%) | 621.7 | 35.92 | 1.41x | 192.5 ms |
| Gemma 4 26B-A4B | MATH-500 (300) | Base | 196/300 (65.33%) | 929.9 | 50.77 | 1.00x | 0.0 ms |
| Gemma 4 26B-A4B | MATH-500 (300) | v1_1strike | 256/300 (85.33%) | 695.5 | 38.99 | 1.30x | 767.7 ms |
| Gemma 4 26B-A4B | MATH-500 (300) | ShadowArmC_1strike | 255/300 (85.00%) | 540.2 | 33.18 | 1.53x | 366.2 ms |
| Gemma 4 26B-A4B | MATH-500 (300) | CassandraV3_Adaptive | 261/300 (87.00%) | 553.4 | 32.41 | 1.57x | 248.3 ms |
| Gemma 4 26B-A4B | MATH-500 (300) | CassandraV3_SIGReg_DJEPA | 251/300 (83.67%) | 451.9 | 28.51 | 1.78x | 134.8 ms |
| MiniCPM5-15B-A2.5B | HumanEval (492) | Base | 410/492 (83.33%) | 934.8 | 15.75 | 1.00x | 0.0 ms |
| MiniCPM5-15B-A2.5B | HumanEval (492) | v1_1strike | 472/492 (95.93%) | 631.1 | 11.82 | 1.33x | 148.9 ms |
| MiniCPM5-15B-A2.5B | HumanEval (492) | ShadowArmC_1strike | 474/492 (96.34%) | 681.5 | 12.17 | 1.29x | 165.8 ms |
| MiniCPM5-15B-A2.5B | HumanEval (492) | CassandraV3_Adaptive | 474/492 (96.34%) | 656.1 | 13.03 | 1.21x | 178.2 ms |
| MiniCPM5-15B-A2.5B | HumanEval (492) | CassandraV3_SIGReg_DJEPA | 479/492 (97.36%) | 692.5 | 13.21 | 1.19x | 215.7 ms |
| MiniCPM5-15B-A2.5B | MATH-500 (300) | Base | 247/300 (82.33%) | 485.8 | 10.26 | 1.00x | 0.0 ms |
| MiniCPM5-15B-A2.5B | MATH-500 (300) | v1_1strike | 261/300 (87.00%) | 356.8 | 8.76 | 1.17x | 93.3 ms |

Resultados adicionales reportados:

- Suite `Cassandra256KLogitsProcessor` sin tope (8 benchmarks, N=1,102, 0 topes alcanzados): rescata el 67.4% (149/221) de espirales intervenidas en Qwen3.5-9B, el 67.2% (178/265) en Qwen3.5-4B y el 41.5% (54/130) en MiniCPM5-2B, con 0 bloques think sin cerrar.
- En modelos limpios (LFM3-1.7B Base, Gemma 4 E4B, LFM3-Eigen-v4) la tasa de disparo es del 0.09% al 0.73% (permanece dormido en el 99.27%-99.91% de los items).
- Guard acustico TTS: en Fish S1-Mini v8 ckpt_01200 pasa de 3/40 a 0/40 bucles y atractores, con 100% de EOS y +0.02 de RTF; en Fish-S1-Mini-v9 pasa de 5/88 (5.68%) a 1/88 (1.14%) bucles, con 0/48 en EVAL_24 y 0 atractores.
- Qwen4-35B-A3B en MATH-500: base 85.67% (257/300, 13.17s) frente a Cassandra v3 SIGReg+DJEPA 87.33% (262/300, 1.11x mas rapido, 19.9 ms de sobrecoste).

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- El critico SwiGLU tiene 24.5M de parametros, por lo que puede ejecutarse en CPU como sidecar con sobrecoste medido de 19.9 a 346.2 ms por tarea; no requiere VRAM dedicada significativa.
- El guard acustico `cassandra_s1mini_v1.pt` ocupa 1.60 MB y opera a 21.5 Hz en tiempo real; cabe en cualquier GPU consumer o incluso en CPU.
- El requisito de VRAM real lo determina el modelo anfitrion, no Cassandra: los benchmarks reportados cubren anfitriones desde 1.7B hasta 35B parametros (Gemma 4 26B-A4B, MiniCPM5-15B-A2.5B, Qwen4-35B-A3B, Qwen3.5-9B, Qwen3.5-4B, MiniCPM5-2B, LFM3-1.7B, Gemma 4 E4B).
- Para anfitriones de 26B-A4B o 35B-A3B en produccion se recomiendan GPU de datacenter (A100, H100) o configuraciones multi-GPU; para anfitriones de 1.7B a 9B en GGUF cuantizado es viable en RTX 4090 y, con cuantizaciones agresivas, en GPU consumer de gama media.
- Opciones de despliegue: vLLM mediante `LogitsProcessor` (sobrecoste nulo), sidecar en CPU junto a llama.cpp u otros motores GGUF, y forward-hooks en frameworks PyTorch.
- Latencia y throughput: el sobrecoste medido por tarea del sidecar es de 19.9 ms (Qwen4-35B-A3B en MATH-500) hasta 346.2 ms (Gemma 4 26B-A4B, brazo v1_1strike en HumanEval). La aceleracion neta reportada va de 1.11x a 1.78x segun modelo y brazo.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Cassandra-AntiLoop no es un modelo generativo autonomo, sino un sistema de guardas y criticos de trayectoria; no se han identificado en la informacion disponible alternativas equivalentes con las que establecer una comparativa de parametros, contexto, rendimiento y licencia.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cassandra-AntiLoop | 24.5M (critico) | no disponible (opera sobre ventanas de 256K/128K del anfitrion) | Mejoras de hasta +36.58 pp en HumanEval sobre Gemma 4 26B-A4B | apache-2.0 | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los benchmarks reportados provienen del propio autor y no se han verificado de forma independiente; deben tratarse como resultados declarados, no confirmados por terceros.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.
- La model card no documenta el dataset de entrenamiento, el numero de tokens ni el proceso de alineacion (RLHF/DPO), lo que dificulta evaluar sesgos y robustez.
- No se dispone de informacion sobre sesgos conocidos ni sobre el comportamiento del sistema en idiomas distintos del ingles.
- No se documentan limitaciones de contexto propias; el sistema depende de las ventanas del modelo anfitrion.
- El sistema esta disenado para modelos anfitriones en el rango de 1.7B a 35B; no se documenta su comportamiento fuera de ese rango.
- La licencia Apache 2.0 permite uso comercial, pero el sistema se distribuye sin garantias y los resultados dependen del modelo anfitrion y del brazo de intervencion elegido.
- La eficacia varia segun el modelo anfitrion: en modelos limpios la tasa de disparo es inferior al 1%, mientras que en modelos propensos a bucles la intervencion es frecuente; en produccion conviene calibrar el brazo (SIGReg, DJEPA, Adaptive, 1strike) por modelo.
- No se dispone de informacion sobre el pipeline de inferencia ni sobre el formato de pesos exacto de todos los componentes.

## Enlaces

- Hugging Face: https://huggingface.co/JoaoZaokk/Cassandra-AntiLoop
- Informes de benchmarks referenciados en la model card: `reports/gold_cassandra_v3_*.json` (dentro del repositorio)
- No se han encontrado en la informacion disponible otros enlaces a papers, blogs, repositorios o demos.
