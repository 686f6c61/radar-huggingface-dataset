# JoaoZaokk/Cassandra-AntiLoop

## Resumen
Cassandra-AntiLoop es un conjunto de criticos de trayectoria, sondas de estado oculto y guardas de inferencia en streaming desarrollados por JoaoZaokk. Su funcion es detectar y romper bucles degenerados de razonamiento, bloqueos por vacilacion cronica y atractores de repeticion acustica en modelos de lenguaje (de 1.7B a 35B), sistemas TTS Dual-AR expresivos como Fish S1-Mini y flujos de video y vision en tiempo real. En lugar de modificar los pesos del modelo anfitrion, Cassandra monitoriza la trayectoria generada en linea e interviene unicamente cuando esta entra en un bucle verificado.

El componente principal es un critico SwiGLU a nivel de token de 24.5M de parametros, acompanado de un LogitsProcessor de vLLM con sobrecoste cero, sondas de forward-hook con etiquetas L50+L75 y L14+L21, y una guarda acustica de 1.60 MB para TTS. El repositorio ocupa 0.6 GB y se publica bajo licencia Apache 2.0. Su relevancia actual radica en que permite recuperar modelos propensos a bucles en tareas de codigo y matematicas sin reentrenar ni alterar los pesos base, con sobrecostes medidos entre 19.9 y 346.2 ms por tarea.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Critico SwiGLU a nivel de token mas sondas de estado oculto y guarda acustica para TTS Dual-AR |
| Parametros totales | 24.5M (critico principal) |
| Parametros activos | no disponible |
| Longitud de contexto | 256K / 128K en el LogitsProcessor multi-escala |
| Tipos de cuantizacion | El sistema actua sobre modelos anfitriones en GGUF cuantizado; no se detallan cuantizaciones propias |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoints PyTorch (.pt); el anfitrion se ejecuta en GGUF |

## Arquitectura y entrenamiento
Cassandra-AntiLoop es una familia de componentes auxiliares que no muta los pesos del modelo anfitrion. El critico principal es una red SwiGLU de 24.5M de parametros que opera a nivel de token sobre la trayectoria generada. En modo vLLM se integra como LogitsProcessor, con capacidad de actuar en ventanas de 256K y 128K. En modo de sondas utiliza ganchos de forward sobre capas concretas (L50+L75 y L14+L21) para leer el estado oculto. Para TTS incluye una guarda acustica especifica (cassandra_s1mini_v1.pt, 1.60 MB) que detecta atractores de repeticion como risas o silabas repetidas.

El sistema incorpora los modulos SIGReg y DJEPA, que aparecen en las variantes v3 SIGReg+DJEPA y v3 Adaptive evaluadas en los benchmarks publicados. La intervencion se dispara solo ante bucles de repeticion verificados, bloqueos de vacilacion o cierres prematuros. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre el uso de RLHF o DPO.

## Capacidades
- Deteccion y ruptura de bucles degenerados de razonamiento (chain-of-thought) en modelos de 1.7B a 35B.
- Intervencion en bloqueos por vacilacion cronica y cierres prematuros de bloques de razonamiento con etiquetas think.
- Guarda acustica en tiempo real a 21.5 Hz para TTS expresivo Dual-AR (Fish S1-Mini), con eliminacion de atractores de risa, carcajada y repeticion de silabas.
- Monitorizacion de flujos de video y vision en tiempo real.
- Integracion como LogitsProcessor en vLLM con sobrecoste cero de arquitectura.
- Sondas de estado oculto mediante ganchos de forward en capas especificas.
- Modo dormido en modelos no propensos a bucles (tasa de disparo del 0.09% al 0.73% en los modelos limpios evaluados).
- Funcionamiento como sidecar en CPU junto a modelos anfitriones cuantizados en GGUF.

## Casos de uso
- Recuperacion de modelos propensos a bucles en generacion de codigo: en HumanEval con Gemma 4 26B-A4B, la variante v3 SIGReg+DJEPA eleva el resultado del 59.35% al 95.93% con un 1.41x de aceleracion y 192.5 ms de sobrecoste, sin modificar los pesos base.
- Razonamiento matematico en produccion: en MATH-500, la variante v3 Adaptive pasa del 65.33% al 87.00% con un 1.57x de aceleracion, lo que resulta adecuado para pipelines que necesitan reducir el consumo de tokens de pensamiento.
- Despliegue con vLLM: el LogitsProcessor multi-escala de 256K y 128K se integra en servidores vLLM existentes y rescata entre el 41.5% y el 67.4% de espirales intervenidas en modelos como Qwen3.5-9B, Qwen3.5-4B y MiniCPM5-2B.
- Sintesis de voz expresiva: la guarda acustica de 1.60 MB elimina atractores de risa y repeticion de silabas en Fish S1-Mini, pasando de 3/40 a 0/40 bucles en v8 ckpt_01200 con un incremento de RTF de +0.02.
- Monitorizacion de flujos de video y vision en tiempo real: las sondas de estado oculto permiten detectar derivas o repeticiones sin reentrenar el modelo de vision anfitrion.
- Evaluacion de modelos antes de produccion: el modo dormido (99.27%-99.91% de inactividad en modelos limpios) permite usar Cassandra como detector de patologias de razonamiento sin degradar el rendimiento de modelos sanos.
- Sidecar en CPU para entornos con GPU limitada: al no mutar pesos y ejecutarse el critico en CPU, puede anadirse a inferencias ya desplegadas en GGUF cuantizado con sobrecostes de decenas o cientos de milisegundos.

## Benchmarks y rendimiento
| Modelo anfitrion | Benchmark (N) | Brazo | Resultado | Tokens de pensamiento medios | Tiempo medio (s) | Aceleracion | Sobrecoste medio |
|---|---|---:|---:|---:|---:|---:|---:|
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
| MiniCPM5-15B-A2.5B | HumanEval (492) | CassandraV3_Adaptive | 474/492 (96.34%) | 656.1 | 13 (datos parciales) | no disponible | no disponible |
| Qwen4-35B-A3B | MATH-500 (300) | Base | 257/300 (85.67%) | no disponible | 13.17 | 1.00x | 0.0 ms |
| Qwen4-35B-A3B | MATH-500 (300) | CassandraV3_SIGReg_DJEPA | 262/300 (87.33%) | no disponible | no disponible | 1.11x | 19.9 ms |

Resultados adicionales del LogitsProcessor de 256K y 128K (8 benchmarks, N=1,102, 0 impactos de limite): rescata el 67.4% (149/221) de espirales intervenidas en Qwen3.5-9B, el 67.2% (178/265) en Qwen3.5-4B y el 41.5% (54/130) en MiniCPM5-2B, con 0 bloques think sin cerrar. En modelos limpios (LFM3-1.7B Base, Gemma 4 E4B, LFM3-Eigen-v4) permanece dormido en el 99.27%-99.91% de los elementos.

Guarda acustica en Fish S1-Mini: de 3/40 a 0/40 bucles en v8 ckpt_01200 (100% EOS, +0.02 RTF) y de 5/88 (5.68%) a 1/88 (1.14%) en Fish-S1-Mini-v9 (0/48 en EVAL_24, 0 desbocamientos, 100% EOS).

## Requisitos de hardware
- El critico principal tiene 24.5M de parametros y la guarda acustica 1.60 MB, por lo que el sistema auxiliar cabe en CPU sin VRAM dedicada.
- Los benchmarks publicados se ejecutaron con modelos anfitriones cuantizados en GGUF y Cassandra como sidecar en CPU.
- El requisito de VRAM depende del modelo anfitrion (Gemma 4 26B-A4B, MiniCPM5-15B-A2.5B, Qwen4-35B-A3B, Qwen3.5-9B, Qwen3.5-4B, MiniCPM5-2B, LFM3-1.7B, Gemma 4 E4B, LFM3-Eigen-v4); no se detalla la VRAM exacta por configuracion.
- Opciones de despliegue: vLLM mediante LogitsProcessor, ganchos de forward en PyTorch y ejecucion como sidecar en CPU.
- Sobrecoste medido: entre 19.9 ms y 346.2 ms por tarea en los benchmarks GGUF de tres semillas; 248.3-335.6 ms en las variantes v3 Adaptive.
- No se proporcionan cifras de latencia ni throughput absolutos por GPU.

## Comparativa con modelos similares
| Sistema | Tipo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---:|---|---|---|
| Cassandra-AntiLoop | Critico y guarda de trayectoria | 24.5M (critico) | 256K / 128K | Intervencion en linea sin mutar pesos | Apache 2.0 |
| LogitsProcessors genericos de vLLM | Filtro de logits | no aplica | Segun anfitrion | Reglas heuristiques de repeticion | Apache 2.0 |
| Repetition penalty / no_repeat_ngram | Parametro de decodificacion | no aplica | Segun anfitrion | Penalizacion estatica de tokens | Segun anfitrion |
| Reentrenamiento o fine-tuning del anfitrion | Modificacion de pesos | Del anfitrion | Del anfitrion | Ajuste supervisado | Segun anfitrion |

No se dispone de comparativas publicadas frente a otros criticos de trayectoria especializados. Los datos de rendimiento comparan cada anfitrion con y sin Cassandra, no frente a sistemas de terceros.

## Limitaciones y advertencias
- El repositorio figura con 0 descargas y 2 likes, creado el 17 de diciembre de 2026, por lo que la validacion externa es muy limitada.
- Los resultados proceden de informes propios del autor (reports/gold_cassandra_v3_*.json) y no de evaluaciones independientes.
- No se detallan los idiomas soportados ni el comportamiento multilingue del critico.
- No se documentan sesgos conocidos del critico ni tasas de falsos positivos en dominios distintos a los evaluados.
- Algunos modelos anfitriones citados en los benchmarks (Gemma 4 26B-A4B, Qwen4-35B-A3B, MiniCPM5) no tienen informacion verificable en el material disponible; conviene contrastar su existencia y disponibilidad antes de reproducir los resultados.
- El sobrecoste puede llegar a 767.7 ms por tarea en la variante v1_1strike, lo que puede afectar a despliegues con requisitos estrictos de latencia.
- El repositorio ocupa 0.6 GB, pero no se describen los ficheros de pesos ni instrucciones completas de instalacion en el extracto disponible.
- Aunque la licencia es Apache 2.0, el uso comercial de los modelos anfitriones depende de sus propias licencias.

## Enlaces
- Hugging Face: https://huggingface.co/JoaoZaokk/Cassandra-AntiLoop
