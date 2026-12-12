# leminhohoho/hltv-tick-encoder

## Resumen

hltv-tick-encoder es un codificador neuronal de pequeno tamano (0,67 M de parametros, dimension latente d=192) entrenado de forma auto-supervisada sobre el estado bruto por tick de partidas de Counter-Strike 2 y CS:GO. Lo desarrolla el usuario leminhohoho y su proposito no es generar texto ni conversar, sino comprimir la secuencia conjunta de estado de los 10 jugadores en un vector por jugador y tick que resulte util para predecir eventos de corto plazo, como recibir dano, disparar o morir en el siguiente segundo.

El modelo trabaja exclusivamente con senales crudas: posicion tridimensional normalizada, orientacion (yaw y pitch codificados como seno y coseno), flag de vivo y bando de cada jugador, muestreadas a 8 Hz. No usa caracteristicas agregadas ni estadisticas de puntuacion. La entrada es un tensor float32 de forma [B, W, 10, 9] y la salida es un embedding de ancho 192 por cada par (tick, jugador).

Su relevancia es metodologica: la model card documenta con honestidad que la mayor parte de la mejora frente a caracteristicas manuales proviene de codificar conjuntamente a los 10 jugadores, no del aprendizaje auto-supervisado, y que el modelo no captura habilidad estable entre partidas. Es un componente de investigacion para pipelines de analitica de esports, no un modelo listo para produccion general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP por jugador + 2 capas de atencion espacial sobre los 10 jugadores + 3 Conv1D causales dilatadas sobre el tiempo |
| Parametros totales | 0,67 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana W configurable; datos a 8 Hz) |
| Tipos de cuantizacion | no disponible (checkpoints PyTorch en float32) |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | no disponible |
| Formato de pesos | checkpoints PyTorch (`.pt`) con `model` state_dict y `args` |

## Arquitectura y entrenamiento

La arquitectura procesa cada jugador con un MLP sobre sus 9 canales por tick, aplica dos capas de atencion espacial completa entre los 10 jugadores para modelar interacciones del equipo y del rival, y despues pasa la representacion por tres Conv1D causales dilatadas a lo largo del eje temporal. El resultado es un vector z de ancho 192 por cada par (tick, jugador). El modelo se define en `t1_model.py`.

El entrenamiento es auto-supervisado con cuatro objetivos: predecir la siguiente direccion de vista como vector unitario, el siguiente desplazamiento, el siguiente flag de vivo y el estado enmascarado de otros jugadores. Se entreno sobre 364 mapas y aproximadamente 55.000 pasos de datos de tick brutos. Se publican dos checkpoints, `ck14k.pt` y `ck30k.pt`, que segun el autor son numericamente equivalentes porque la perdida se aplana tras unos 10.000 pasos. La resolucion de la fuente es de 8 Hz (una fila de posicion cada 8 frames), lo que el autor senala como techo de la resolucion del dato original, no de 64 tick.

## Capacidades

- Codificacion auto-supervisada de estado por tick de los 10 jugadores en un espacio latente de 192 dimensiones.
- Prediccion de eventos de corto plazo (siguiente segundo) mediante una sonda MLP sobre el embedding: enemigo me ve, mato o muero, recibo dano, disparo.
- Modelado de interacciones espaciales conjuntas entre los 10 jugadores gracias a la atencion espacial.
- Modelado temporal causal mediante convoluciones dilatadas.
- No soporta generacion de texto, codigo, matematicas ni vision.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues.

## Casos de uso

- Deteccion temprana de riesgo de combate: usando la sonda sobre el embedding del ultimo tick observado, un sistema de analitica puede estimar la probabilidad de que un jugador reciba dano o muera en el siguiente segundo (AUC 0,762 y 0,783 respectivamente) para generar avisos o metricas de posicionamiento.
- Analisis de posicionamiento tactico: el embedding conjunto de los 10 jugadores permite estudiar como la configuracion espacial y de vision de ambos equipos se relaciona con eventos inmediatos, util para herramientas de coaching y revision de demos.
- Investigacion en analitica de esports: sirve como base para experimentos de representacion auto-supervisada sobre datos de tick, con protocolo de sonda reproducible en `t2_probe2.py`.
- Etiquetado asistido de demos: las probabilidades de evento del siguiente segundo pueden priorizar clips o momentos de interes para revision manual.
- Extraccion de caracteristicas para modelos posteriores: el vector z por (tick, jugador) puede alimentar clasificadores o modelos de prediccion dentro de la ronda, siempre que la tarea dependa de estado intra-ronda.
- Validacion de pipelines de datos: los ficheros `TICKS_STAGE0.md` documentan la extraccion y validacion de ticks, utiles como referencia para construir datasets similares.
- No es adecuado para estimar habilidad estable de jugador entre partidas: la model card reporta que anadir un perfil causal del embedding de 64 dimensiones cambio la precision no empatada en -0,50 pp [-1,02, +0,01] sobre 17.556 pares.

## Benchmarks y rendimiento

Resultados de la sonda (MLP sobre el embedding del ultimo tick observado, con y sin caracteristicas manuales), evaluados sobre 71 partidas no vistas en preentrenamiento ni en ajuste de la sonda. AUC con 3 semillas y bootstrap agrupado por ventanas:

| Objetivo | Tasa base | Caract. manuales | Encoder aleatorio + manuales | Encoder + manuales |
|---|---|---|---|---|
| Enemigo me ve | 1,9 % | 0,613 | 0,753 | 0,761 |
| Mato o muero | 1,9 % | 0,619 | 0,761 | 0,783 |
| Recibo dano | 2,9 % | 0,663 | 0,728 | 0,762 |
| Disparo | 8,8 % | 0,607 | 0,653 | 0,668 |

El autor indica que la mayor parte de la ganancia frente a caracteristicas manuales proviene de codificar conjuntamente a los 10 jugadores, no del aprendizaje auto-supervisado: la misma arquitectura con pesos aleatorios ya aporta +12 a +14 puntos de AUC. El SSL adicional aporta +0,85, +2,07, +3,33 y +1,55 de AUC, y el intervalo de confianza pareado al 95 % excluye cero solo para "recibo dano" y "disparo". Un baseline que aplana la ventana cruda (16, 32 o 48 ticks mas caracteristicas manuales) alcanza solo 0,61-0,69, lo que indica que la ganancia no es simplemente mas senal cruda.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 0,67 M de parametros en float32 el checkpoint ocupa del orden de unos pocos MB y la inferencia cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no requiere GPU dedicada; cualquier GPU moderna (RTX 3060 o superior) es mas que suficiente, y una CPU puede servir para lotes pequenos.
- Cabe en GPU consumer: si, en practicamente todas.
- Opciones de despliegue: PyTorch nativo; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no es un modelo de lenguaje).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de modelos comparables documentados en la informacion proporcionada. Se trata de un codificador especifico de dominio (datos de tick de Counter-Strike) sin equivalentes publicos identificados en la model card.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hltv-tick-encoder | 0,67 M | no disponible | AUC 0,668-0,783 en 4 objetivos | no disponible | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia no esta declarada, lo que impide confirmar si el uso comercial esta permitido; conviene contactar con el autor antes de usarlo en produccion.
- El modelo no captura habilidad estable entre partidas: los embeddings promediados por mapa no mejoran el modelo pre-partido de pares de kills (XGBoost de 88 caracteristicas, 61,1 % de precision por pares) y el perfil causal de 64 dimensiones degrada la precision no empatada en -0,50 pp.
- La mayor parte de la ganancia frente a caracteristicas manuales proviene de la codificacion conjunta de los 10 jugadores, no del aprendizaje auto-supervisado; el SSL solo mejora de forma significativa en dos de los cuatro objetivos.
- La resolucion de los datos es de 8 Hz, techo de la fuente original; no se debe interpretar como datos de 64 tick.
- Los dos checkpoints publicados son numericamente equivalentes, por lo que no aportan variedad de comportamiento.
- No procesa lenguaje, por lo que no tiene sesgos linguisticos ni capacidades multilingues, pero puede heredar sesgos presentes en las demos de entrenamiento (por ejemplo, estilos de juego de la poblacion de partidas usada).
- Riesgo de alucinacion no aplica en el sentido habitual, pero las predicciones de eventos son probabilisticas y con tasas base muy bajas (1,9 %-8,8 %), por lo que un AUC moderado no implica precision util en produccion sin calibracion.
- No hay informacion sobre latencia ni throughput, lo que dificulta planificar despliegues en tiempo real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/leminhohoho/hltv-tick-encoder
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
