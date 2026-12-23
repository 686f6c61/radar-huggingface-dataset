# burrowdweller/spinfield-weightless

## Resumen

SpinFieldWeightless es un motor de ajedrez experimental publicado por el usuario burrowdweller en Hugging Face. No es un modelo de lenguaje neuronal al uso: no tiene parametros aprendidos ni datos de entrenamiento. Su funcion de evaluacion y su ordenacion de jugadas emergen de un campo de espin frustrado SO(3) definido sobre el grafo legal de ataques del ajedrez, combinado con una busqueda Best-First Minimax con seleccion por Lower Confidence Bound.

El autor reporta un rendimiento de aproximadamente 1320 Elo frente a Stockfish 16 (50% en empate a 4-4 en 8 partidas con UCI_Elo 1320 y 0,8 s por jugada en CPU), sin pesos, sin tablas de valores de piezas y sin datos de entrenamiento. Se ejecuta integramente en CPU en Python o en navegador mediante un modulo ES sin dependencias, lo que lo convierte en una curiosidad tecnica relevante para investigacion en evaluacion "zero-weight" y para experimentos de fisica aplicada a juegos de tablero.

Su relevancia actual es acotada pero interesante: demuestra que una evaluacion puramente fisica derivada de las reglas del ajedrez puede alcanzar un nivel de club bajo sin aprendizaje automatico, y sirve como banco de pruebas para tecnicas de busqueda con incertidumbre y para empaquetado de motores ligeros en navegador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Motor de ajedrez de fisica pura: campo de espin SO(3) frustrado sobre el grafo legal de ataques + busqueda Best-First Minimax (BFM-Turbo + LCB) |
| Parametros totales | 0 parametros aprendidos |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No aplica (sin pesos) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Sin artefactos ("artifacts": {}); modulo ES (`browser/entry.js`) y manifiesto `browser/manifest.json` bajo el esquema `chess-gpt-package-v1` |

## Arquitectura y entrenamiento

La evaluacion se construye en cinco capas fisicas derivadas de las reglas del ajedrez. Primero, se calculan momentos de espin por especie de pieza mediante una integral de Green de onda cilindrica 2D, G(r) = 1/sqrt(r), sobre el grafo de ataques legales en tablero vacio, normalizada a peon = 1,00. Los valores resultantes son peon 1,00, caballo 2,97, alfil 3,61, torre 5,18, dama 8,67 y rey 3,65, proximos a los valores clasicos. Segundo, se define un tensor de acoplamiento J(B) con ataques legales directos y rayos X atenuados detras del primer bloqueador, lo que codifica clavadas, enfiladas y baterias; los ataques del mismo color son ferromagneticos y los del color contrario, antiferromagneticos, escalados por la razon de momentos. Tercero, se aplican dos condiciones de contorno inducidas por reglas: un limite de jaque mate con dipolos de rey y un potencial de tunelizacion de peon hacia la promocion. Cuarto, se relajan los espines durante 6 ticks de precesion SO(3) de Rodrigues con amortiguacion de Gilbert geodesica, y se anade susceptibilidad magnetica segun el turno para modelar capturas inmediatas y horquillas. Quinto, la busqueda emplea Best-First Minimax con decaimiento de urgencia por masa de politica (FPU), seleccion de raiz por Lower Confidence Bound, deteccion exacta de mate en 1, reutilizacion del arbol entre jugadas y cache de transposiciones.

No hay datos de entrenamiento, RLHF, DPO ni ajuste supervisado: todos los coeficientes son analiticos o derivados de las reglas. El autor reporta tres variantes de ablacion (V0_raw_degree, V1_llg_sym y V2_llg_full) que muestran la contribucion de cada componente fisico.

## Capacidades

- Juego de ajedrez completo con generacion de jugadas legales y busqueda con deteccion exacta de mate en 1.
- Evaluacion posicional emergente sin pesos aprendidos ni tablas piece-square.
- Ordenacion de jugadas basada en un prior fisico derivado del campo de espin.
- Busqueda proof-safe con seleccion por LCB y reutilizacion de arbol entre jugadas.
- Ejecucion en CPU en Python y en navegador o Node.js mediante un modulo ES sin dependencias externas.
- Integracion en runners compatibles con el esquema `chess-gpt-package-v1` por ID de repositorio de Hugging Face.
- No soporta tool calling, agentes, vision, audio ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Investigacion sobre evaluacion zero-weight: usar el motor como linea base para comparar funciones de evaluacion puramente fisicas frente a evaluaciones neuronales en posiciones de holdout con CPL medio y tasa de errores graves.
- Arena de torneos en navegador: cargar el paquete `chess-gpt-package-v1` directamente por ID de repositorio en un runner web para enfrentar el motor contra otros motores ligeros sin instalacion ni GPU.
- Demostraciones educativas de fisica aplicada: ilustrar conceptos de campo de espin, frustracion magnetica y amortiguacion de Gilbert con un ejemplo funcional y verificable en ajedrez.
- Analisis de tactica basica: emplear la deteccion exacta de mate en 1 y los sondas de mate en 2 reportadas (8/8 superadas) para validar posiciones de entrenamiento o puzzles sencillos.
- Integracion en pipelines de CI para pruebas de motores: el modulo ES sin dependencias permite ejecutar pruebas de regresion de jugadas y evaluaciones en entornos Node.js sin compilar binarios.
- Prototipado de motores hibridos: sustituir la evaluacion fisica por una red ligera y mantener la busqueda BFM-Turbo + LCB como componente reutilizable en experimentos de busqueda con incertidumbre.
- Ensenanza de busqueda adversarial: estudiar el comportamiento de Best-First Minimax con FPU y LCB en un dominio de reglas conocidas y con deteccion exacta de terminales.

## Benchmarks y rendimiento

Ablacion de tres variantes sobre 50 FENs de holdout, con Stockfish 16 a profundidad 12 y 0,4 s por jugada:

| Variante | Componentes activos | CPL medio | CPL mediano | Tasa de mejor jugada SF | Tasa de errores graves (>= 150 cp) |
|---|---|---|---|---|---|
| V0_raw_degree | Sp + movilidad + limites de rey/promocion | 91,86 | 68,0 | 24% | 26% |
| V1_llg_sym | + rayos X/clavadas + LLG SO(3) 6 ticks + vacio + frustracion simetrica + prior fisico | 45,32 | 14,5 | 30% | 8% |
| V2_llg_full | + susceptibilidad magnetica de primer golpe (e1) y horquilla (w2) | 42,10 | 21,0 | 36% | 6% |

Sondas tacticas y de mate en 2 con V2_llg_full a 0,6 s por jugada: 8/8 superadas (dama libre, torre libre con captura de tablas demostrada, caballo libre, salvar dama colgada, horquilla de caballo Nf6+, mate forzado en 2 con Re8+ y con Qh3+).

Escalera de Elo calibrada contra Stockfish 16 (0,8 s por jugada en CPU, 8 pares de aperturas balanceadas):

| Oponente (Stockfish 16, 100 ms por jugada) | V-D-E | Puntuacion | Evaluaciones medias por jugada |
|---|---|---|---|
| Stockfish 16 UCI_Elo = 1320 | 4-0-4 | 50,0% | 1.275 |
| Stockfish 16 UCI_Elo = 1500 | 1-1-6 | 18,8% | 1.356 |

## Requisitos de hardware

- VRAM: no aplica; el motor se ejecuta en CPU y no usa GPU.
- GPU recomendadas: ninguna; no requiere aceleracion grafica.
- Cabe en cualquier equipo consumer, incluido un navegador moderno o un worker de Node.js.
- Opciones de despliegue: Python en CPU, modulo ES (`browser/entry.js`) en navegador o Node.js, y runners compatibles con `chess-gpt-package-v1` cargando el ID `burrowdweller/spinfield-weightless`.
- Latencia y throughput: el autor reporta presupuestos de 0,4 a 0,8 s por jugada en CPU, con un promedio de 1.275 a 1.356 evaluaciones por jugada; no se detallan latencias absolutas ni throughput en posiciones por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SpinFieldWeightless | 0 aprendidos | No aplica | ~1320 Elo vs Stockfish 16 (4-0-4) | MIT | Hugging Face, modulo ES sin dependencias |
| Stockfish 16 (referencia) | No disponible | No aplica | Elo calibrado por UCI_Elo | GPLv3 | Distribucion oficial |
| Motores neuronales tipo Leela Chess Zero | Millones de parametros de red | No aplica | Elo de elite con entrenamiento masivo | GPLv3 | Distribucion oficial |

No se dispone de datos comparativos con otros motores zero-weight en la informacion proporcionada.

## Limitaciones y advertencias

- Nivel de juego limitado: aproximadamente 1320 Elo frente a Stockfish 16, con solo 18,8% de puntuacion contra UCI_Elo 1500; no es apto para juego competitivo serio.
- Evaluacion estadistica fragil: las cifras de Elo provienen de 8 partidas por nivel, con varianza alta y sin intervalos de confianza publicados.
- Sin capacidades de lenguaje: no genera texto, no razona en lenguaje natural y no soporta tool calling ni agentes.
- Dependencia de la implementacion de busqueda: el rendimiento depende de BFM-Turbo + LCB y de los parametros de tiempo; no se documentan sensibilidades a presupuestos de busqueda distintos.
- Riesgo de errores tacticos en posiciones complejas: la tasa de errores graves es del 6% en la ablacion, y el CPL mediano de V2 (21,0) es peor que el de V1 (14,5), lo que sugiere inestabilidad en algunas posiciones.
- Licencia MIT: permite uso comercial y modificacion con atribucion; no se documentan restricciones adicionales.
- Mantenimiento y soporte: repositorio con 0 descargas y 0 likes, creado y actualizado en diciembre de 2026; no hay evidencia de mantenimiento continuo ni de comunidad.
- Idiomas y sesgos: no aplica en el sentido habitual, pero no hay documentacion sobre sesgos de evaluacion en posiciones atipicas ni sobre cobertura de reglas especiales (enroque, al paso, promociones multiples) mas alla de lo descrito.

## Enlaces

- Hugging Face: https://huggingface.co/burrowdweller/spinfield-weightless
- Resultados de benchmarks citados en la model card: `results.json` (en el repositorio)
- Paquete de navegador: `browser/manifest.json` y `browser/entry.js` (en el repositorio)
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion proporcionada.
