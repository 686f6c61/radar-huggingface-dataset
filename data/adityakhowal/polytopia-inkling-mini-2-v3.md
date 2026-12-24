# AdityaKhowal/PolyTopia-inkling-mini-2-v3

## Resumen

PolyTopia-inkling-mini-2-v3 es un adaptador de politica (model delta) entrenado por AdityaKhowal sobre el modelo base thinkingmachines/Inkling-2-Mini-Base para jugar al videojuego Polytopia. No es un modelo de lenguaje generalista: es un jugador especializado que combina un scorer congelado de movimientos legales con una actualizacion recurrente del estado del tablero, y que se distribuye como parches de pesos recurrentes especificos por terreno (dryland, pangea y v3) que reemplazan parametros de las capas recurrentes 16 y 17 del modelo base.

El entrenamiento se realizo con aprendizaje por refuerzo sobre contrastes de continuaciones alternativas desde la misma posicion, y se ejecuta en local sobre Apple Silicon mediante MLX. La revision empaquetada gano 324 de 576 partidas contra el bot Crazy, frente a las 263 de la version v1, con una diferencia combinada de +10,6 puntos porcentuales. El repositorio no contiene los pesos originales de Inkling ni el juego o el simulador, que deben obtenerse por separado.

Su relevancia es acotada pero tecnica: demuestra un flujo de ajuste fino por RL de bajo coste (entrenado en un M1) sobre un modelo base congelado, con evaluacion pareada por semillas de mapa y un protocolo de verificacion reproducible mediante hashes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo delta sobre Inkling-2-Mini-Base; parches de pesos recurrentes en capas 16 y 17 (indices base 0) que modifican message queries y matrices de puerta |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el jugador procesa tres tokens de resumen del tablero dos veces cada dos turnos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo no genera texto) |
| Licencia | no disponible |
| Formato de pesos | safetensors (dryland.safetensors, pangea.safetensors, v3.safetensors); libreria mlx |

## Arquitectura y entrenamiento

El jugador mantiene congelada la mayor parte de la red Inkling-2-Mini-Base y solo actualiza dos capas recurrentes (16 y 17) que procesan tres tokens de resumen del tablero dos veces cada dos turnos. La actualizacion modifica las message queries y las matrices de puerta. Cada accion se selecciona sobre el menu legal vigente, y el jugador no genera razonamiento escrito. Los parches se aplican como reemplazos alternativos de los parametros recurrentes, incluidas las filas 10 y 11 de message_queries, y requieren los ratings, terminos de terreno, features, contextos y el player en Python incluidos en el repositorio.

El entrenamiento por refuerzo utilizo resultados de continuaciones alternativas desde la misma posicion: 720 contrastes con retornos terminales distintos para los experimentos de tierra, mas 789 contrastes de horizonte mas corto para el experimento especifico por terreno. Dryland usa la actualizacion compartida solo-terminal; Pangea emplea una actualizacion separada y un scorer de tierra anterior congelado; el resto de terrenos usa el jugador v3 previo. Un experimento posterior que gano 79/144 frente a 91/144 del modelo retenido en inicios de seleccion emparejados fue descartado. Las comparaciones publicadas no permiten aislar el efecto del bucle recurrente.

## Capacidades

- Juego de Polytopia en modo un jugador contra bots, con observaciones filtradas por niebla de guerra e IDs de propietario relativos al jugador.
- Seleccion de acciones sobre el menu legal de comandos (ID, origen, destino, argumento) devolviendo el indice de la lista legal.
- Actualizacion en vivo del tablero mediante dos capas recurrentes que procesan resumenes de tablero dos veces cada dos turnos.
- Cobertura de seis terrenos (Dryland, Lakes, Continents, Archipelago, Water World, Pangea), tres modos (Perfection, Domination, Might) y cuatro tamanos de mapa (11, 14, 16 y 18).
- Soporte de dos asientos iniciales (1 y 2) y presets 1-6 en el orden de la tabla de terrenos.
- No genera texto ni razonamiento escrito; no dispone de tool calling, function calling, vision, audio ni capacidades multilingues.

## Casos de uso

- Evaluacion de agentes de RL en juegos de estrategia por turnos: el jugador sirve como referencia reproducible para comparar politicas sobre las mismas 288 semillas de mapa en seis terrenos y tres modos, con partidas no resueltas a turno 100 contadas como no victorias.
- Investigacion sobre adaptadores de bajo coste (model delta): permite estudiar como parches en solo dos capas recurrentes de un modelo base congelado modifican el comportamiento de una politica, con entrenamiento realizado en un M1.
- Benchmarking local en Apple Silicon: el pipeline MLX y el player en Python permiten ejecutar partidas completas en macOS con Python 3.12 sin GPU dedicada, usando un proceso de inferencia monohilo.
- Verificacion de integridad de artefactos: `python check.py` recalcula hashes y resultados, lo que lo hace util como caso de estudio de trazabilidad en repositorios de modelos.
- Desarrollo de hosts compatibles: el esquema de observacion (tiles height x width x 32, 20 globales, 64 flags de tecnologia, N x 4 comandos legales, indices row-major y -1 para coordenadas ausentes) sirve como especificacion para integrar el jugador en simuladores propios.
- Analisis de generalizacion por terreno: los parches separados para Dryland y Pangea frente al parche v3 permiten estudiar el efecto de especializacion por terreno en el rendimiento (Water World pasa de 6/96 a 28/96 entre v1 y esta revision).

## Benchmarks y rendimiento

Resultados contra el bot Crazy sobre 576 inicios (288 mapas jugados desde ambos asientos, seis terrenos, tres modos, tamanos 11, 14, 16 y 18; partidas sin resolver a turno 100 cuentan como no victoria):

| Terreno | v1 | Esta revision |
|---|---:|---:|
| Dryland | 30/96 | 42/96 |
| Lakes | 59/96 | 63/96 |
| Continents | 63/96 | 72/96 |
| Archipelago | 41/96 | 53/96 |
| Water World | 6/96 | 28/96 |
| Pangea | 64/96 | 66/96 |
| Total | 263/576 | 324/576 |

Por modo (192 inicios cada uno): Perfection 95 a 111, Domination 94 a 114, Might 74 a 99. Por conjunto de asientos: 133 a 159 y 130 a 165. Diferencia combinada de +10,6 puntos porcentuales (intervalo bootstrap pareado al 95%: +6,1 a +15,1 puntos, remuestreando semillas de mapa dentro de cada terreno).

En un benchmark de desarrollo anterior: 172/288 frente a 158/288 de v1, con derrota en tres terrenos. En un archivo separado de 251 inicios, la media equiponderada de las seis tasas de victoria por terreno fue 56,99% frente a 55,14% de GPT-6.3 Astra medium; en recuento bruto, 112/251 frente a 129/251; el intervalo pareado al 95% de la diferencia equiponderada abarca de -8,72 a +12,65 puntos y el autor lo califica de comparacion informal que no establece superioridad.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 0,0 GB porque solo contiene los parches delta; el modelo base Inkling-2-Mini-Base se descarga aparte y su huella no se especifica.
- GPU recomendadas: no disponible. El entrenamiento se realizo en un M1 Mac y la inferencia se probo en macOS con Python 3.12 mediante MLX.
- Cabe en GPU de consumo: si, en Apple Silicon (probado en M1), siempre que se disponga del modelo base completo en local.
- Opciones de despliegue: el cargador estandar de Transformers no implementa esta politica personalizada; se usa el player en Python incluido, con proceso de inferencia dedicado y monohilo porque el runtime reemplaza temporalmente la funcion de mascara de atencion de Inkling durante la evaluacion de la rama en vivo.
- Latencia y throughput: no disponibles. El autor indica que el jugador empaquetado reprodujo recuentos de turnos, acciones y resultados de diez comprobaciones de replay locales cubriendo los seis terrenos y los tres modos.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| PolyTopia-inkling-mini-2-v3 | Delta RL sobre Inkling-2-Mini-Base | no disponible | no disponible | 324/576 vs Crazy | no disponible | Hugging Face (pesos delta) |
| PolyTopia-inkling-mini-2-v1 | Delta RL sobre el mismo base | no disponible | no disponible | 263/576 vs Crazy | no disponible | Hugging Face |
| GPT-6.3 Astra medium (referencia del autor) | Modelo generalista como bot | no disponible | no disponible | 129/251 bruto; 55,14% equiponderado | no disponible | no disponible |

No se dispone de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El jugador no genera texto ni razonamiento; no es un modelo de lenguaje utilizable para tareas generales.
- La licencia no esta declarada, por lo que el uso comercial no puede asumirse permitido; ademas, la licencia del modelo base Inkling-2-Mini-Base debe verificarse por separado.
- El repositorio no incluye el modelo base, el juego ni el simulador; requiere descargar Inkling-2-Mini-Base en la revision b733a3f3232b24bf3f8015d80ca16705d972d40a.
- El cargador auto de Transformers no sirve; es necesario usar el player incluido y un host que suministre arrays enteros en el orden del esquema.
- La inferencia debe ejecutarse en un proceso monohilo dedicado porque el runtime sustituye temporalmente la funcion de mascara de atencion.
- Water World concentra 128 de los 251 inicios del archivo de comparacion y tuvo exposicion previa en entrenamiento, lo que sesga la comparacion informal.
- El intervalo agregado no establece una ventaja fiable en cada terreno por separado, y la combinacion de paneles se decidio tras observar el primero.
- Las comparaciones publicadas no aislar el efecto del bucle recurrente; el autor lo advierte explicitamente.
- El bot de referencia Crazy y los resultados dependen de un protocolo concreto (partidas sin resolver a turno 100 contadas como no victoria), no comparable con metricas de otros juegos.
- Sesgos conocidos y riesgo de alucinacion: no aplican en el sentido habitual de un LLM, pero no hay informacion sobre sesgos de politica en el repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AdityaKhowal/PolyTopia-inkling-mini-2-v3
- Revision anterior v3: https://huggingface.co/AdityaKhowal/PolyTopia-inkling-mini-2-v3/tree/492a053fc6868fd35d4c5f45d907366e3ad2d71d
- Version v1: https://huggingface.co/AdityaKhowal/Inkling-2-Mini-Base-Polytopia
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini-Base
- Resultados pareados (results.csv) y archivo de comparacion (archive.csv): referenciados en el repositorio, sin URL directa en la informacion disponible.
