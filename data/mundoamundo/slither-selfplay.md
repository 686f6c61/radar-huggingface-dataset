# mundoamundo/slither-selfplay

## Resumen

`mundoamundo/slither-selfplay` es una coleccion de checkpoints de un agente de reinforcement learning entrenado para jugar a slither.io, el juego multijugador de serpientes en navegador. Lo desarrolla el usuario de Hugging Face mundoamundo, con el codigo asociado publicado en el repositorio GitHub de Seth-Lupo. No es un modelo de lenguaje: es una politica neuronal (red de 8 canales en su version actual) entrenada con PPO en dos fases, primero en un simulador propio acelerado por GPU y despues afinada sobre servidores reales del juego.

El interes tecnico del artefacto esta en la metodologia de entrenamiento. La primera fase ejecuta self-play puro con una liga de versiones pasadas de si mismo (aproximadamente 1 millon de serpientes simuladas y unos 7,7 millones de decisiones por actualizacion de PPO), sin tocar nunca un servidor real. La segunda fase reutiliza esa politica como punto de partida y continua el entrenamiento PPO contra servidores reales de slither.io, con fases de perfilado (juego conservador, agresivo y anti-muerte).

El repositorio ocupa 1,5 GB y contiene checkpoints, estados de entrenamiento reanudables, estadisticas y registros de partidas. Es un recurso de investigacion para estudiar transferencia simulador-a-realidad, self-play con ligas y entrenamiento en linea de agentes, no un componente listo para produccion. La licencia figura como "other", sin terminos adicionales publicados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional de 8 canales (v4, actual); versiones historicas v1 (6 canales) y v2 (8 canales); politica de RL, no transformer |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada basada en observacion del estado del juego, no en texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (agente de juego; sin capacidades linguisticas) |
| Licencia | other (terminos no especificados en la informacion disponible) |
| Formato de pesos | `.pt` (PyTorch): `state_dict` crudo para politica de self-play; `{ver, sd}` para politica live; `{net, opt, upd, decisions, elapsed, pool, args}` para trainstate de self-play; `{ver, sd, opt}` para trainstate live |

## Arquitectura y entrenamiento

La politica es una red neuronal que consume una vista por canales del estado del juego (8 canales en la version v4, 6 en la v1 historica) y produce acciones de movimiento. El entrenamiento usa PPO (Proximal Policy Optimization) en un simulador propio ejecutado en GPU, con una liga de "yos pasados" almacenada en el estado de entrenamiento (`pool`) para estabilizar el self-play. Cada actualizacion de PPO equivale a unos 7,7 millones de decisiones; el checkpoint de pretraining recomendado (`selfplay_pretrained.pt`) corresponde a la actualizacion 435 de la version v4, con 3.300 millones de decisiones acumuladas y aproximadamente 1 millon de serpientes simuladas.

La segunda fase, denominada live fine-tuning, continua el PPO sobre servidores reales de slither.io partiendo de la politica de self-play. El pipeline live5 se organiza en fases de perfil: `meat_safe` (v716, v818), `aggro` (v989) y una fase corta anti-muerte (v1006). El estado de entrenamiento de self-play es reanudable copiandolo a `$SP_ROOT/ckpt.pt` y ejecutando `train.py`. Los checkpoints estan versionados por "view" (v1 a v4), y cargar un checkpoint antiguo en la red actual no produce error pero degrada el comportamiento por el cambio de forma de las entradas.

## Capacidades

- Juego autonomo de slither.io: control de la serpiente con politica entrenada, sin heuristicas manuales.
- Self-play competitivo contra versiones pasadas de si mismo durante el entrenamiento.
- Transferencia simulador-a-realidad: la politica de simulador se afina contra servidores reales.
- Perfilado de comportamiento: las fases de entrenamiento permiten obtener variantes conservadoras, agresivas y anti-muerte.
- Reanudacion de entrenamiento desde checkpoints completos (optimizador, liga y contadores).
- Analisis de partidas: el directorio `logs/` de live5 contiene unas 27.000 partidas registradas.
- No soporta tool calling, function calling, agentes multi-paso en el sentido LLM, ni capacidades multilingues, de vision o de audio.

## Casos de uso

- Investigacion en self-play: usar `selfplay_pretrained_trainstate.pt` como base para reproducir o extender el entrenamiento con liga, modificando hiperparametros de PPO y midiendo la curva de rendimiento con `stats.jsonl`.
- Estudio de sim-to-real: comparar el rendimiento de `selfplay_pretrained.pt` (nunca expuesto a servidores) frente a `live_finetuned.pt` para cuantificar la brecha entre simulador y entorno real.
- Desarrollo de bots de juego: reutilizar `live4 v388_best` (mejor partida registrada con 7.468 de longitud y 52 eliminaciones) como politica de referencia en el proyecto slither-bot.
- Analisis de comportamiento emergente: procesar las 27.000 partidas de `logs/` para estudiar estrategias de supervivencia, agresividad y toma de decisiones en entornos multiagente.
- Benchmark de algoritmos de RL: emplear el pipeline como banco de pruebas para comparar PPO con alternativas (SAC, IMPALA) sobre el mismo simulador y metrica.
- Docencia en reinforcement learning: el codigo y los checkpoints permiten ilustrar un ciclo completo de entrenamiento, evaluacion y despliegue de un agente en un entorno no trivial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento concreto es la mejor partida registrada de `live4 v388_best`: 7.468 de longitud y 52 eliminaciones. No hay metricas agregadas (longitud media, tasa de supervivencia, win rate) en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio pesa 1,5 GB, pero incluye multiples checkpoints, estados de entrenamiento y registros; el tamano de un unico `state_dict` de politica no se especifica.
- GPU recomendadas: no disponibles. El entrenamiento se describe como ejecutado en GPU con simulador acelerado, sin modelo de GPU indicado.
- Compatibilidad con GPU de consumo: no confirmada; una red de 8 canales es previsiblemente ligera, pero no hay datos publicados que lo verifiquen.
- Opciones de despliegue: carga directa con PyTorch (`torch.load` + `Net().load_state_dict`), tal como muestra la model card; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de artefacto).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|
| slither-selfplay (este) | Politica RL para slither.io | PPO + self-play + fine-tuning live | other | Hugging Face + GitHub |
| slither-bot (Seth-Lupo) | Bot de slither.io | Usa `live4 v388_best` de este proyecto | no disponible | GitHub |
| Alternativas comparables de RL para juegos | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros proyectos de RL para slither.io con los que establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona en lenguaje natural y no admite prompts.
- La licencia "other" no especifica condiciones de uso comercial; es necesario contactar con el autor antes de cualquier uso en produccion.
- Dependencia estricta de la "view" del codigo: cargar checkpoints antiguos (v1-v3) con el codigo actual (v4) no da error pero produce un comportamiento deficiente.
- El agente fue entrenado contra servidores reales de slither.io; su uso puede contravenir los terminos de servicio del juego y los checkpoints no incorporan salvaguardas frente a politicas anti-bot.
- Riesgo de sobreajuste al simulador: la politica de self-play puro puede degradarse en servidores reales, como sugiere la propia existencia de la fase de fine-tuning live.
- Sin datos publicados de robustez, sesgos ni evaluacion agregada; las cifras de rendimiento son anecdotas de partidas individuales.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion externa por parte de la comunidad.
- Sin soporte documentado de cuantizacion ni de formatos de despliegue estandar, lo que complica su integracion en pipelines de inferencia convencionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mundoamundo/slither-selfplay
- Codigo y ejecucion: https://github.com/Seth-Lupo/slither-selfplay
- Bot que usa el checkpoint live4 v388_best: https://github.com/Seth-Lupo/slither-bot
- Manifiesto de ficheros: `manifest.json` dentro del repositorio de Hugging Face
