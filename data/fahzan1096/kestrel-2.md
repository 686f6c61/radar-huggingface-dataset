# Fahzan1096/kestrel-2

## Resumen

Kestrel 2 es el peso de red neuronal de valor (value network) principal del motor de ajedrez Kestrel, un motor escrito en Rust 2024 con nucleo `no_std` (sin asignacion dinamica en la ruta de ajedrez) y host UCI. El modelo se publica bajo el identificador `Fahzan1096/kestrel-2` y el archivo de pesos se denomina `kestrel-2-tsg-sgm.k3sg`, con un tamano de 13.656.440 bytes (aproximadamente 13,6 MB) y un SHA-256 publicado para verificacion de integridad.

A diferencia de un modelo de lenguaje, Kestrel 2 no genera texto ni movimiento: estima el valor de una posicion de ajedrez para alimentar la busqueda del motor. Su arquitectura, denominada K3SG v2 (TSG-SGM, Tri-Stream Cross-Gated), combina tres flujos de caracteristicas (rey-relativo, global y compuerta por fase) fusionados en una cabeza MLP. Es relevante ahora porque el autor prioriza la reproducibilidad (checksums, assets de release y puertas de fuente) frente a afirmaciones de Elo no verificadas, y porque publica ademas los datasets de posiciones de self-play asociados.

El modelo esta orientado exclusivamente al analisis de ajedrez dentro del ecosistema Kestrel y no esta pensado para decisiones del mundo real ni para tareas de seguridad critica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | K3SG v2 (TSG-SGM, Tri-Stream Cross-Gated): red de valor con tres flujos y cabeza MLP |
| Parametros totales | no disponible (solo se publica el tamano del archivo: 13.656.440 bytes) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: modelo de valor sobre posiciones de ajedrez, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | CC BY 4.0 (pesos); Apache-2.0 (codigo fuente del motor) |
| Formato de pesos | K3SG v2 (archivo `.k3sg`) |

## Arquitectura y entrenamiento

K3SG v2 es una red de valor con tres flujos de caracteristicas que se combinan mediante compuertas cruzadas. El flujo A es rey-relativo (caracteristicas de piezas agrupadas por rey, con `KB=32` y `H_K=512`); el flujo B es global (caracteristicas pieza-casilla globales, con `FB=768` y `H_G=512`); y el flujo C es una compuerta condicionada por fase (`PHASES=8`). La fusion desemboca en una cabeza MLP `1024 -> 32 -> 32 -> 1` con ruta directa de skip y una ruta king-PSQT. Se emplean ademas cubos de material (`MB=8`). La implementacion vive en `src/core/model/k3sg.rs` y `src/core/model/k3sg_eval.rs` del repositorio fuente.

En cuanto al entrenamiento, la model card no detalla el numero de tokens ni la composicion exacta del dataset, pero indica que los datos de posiciones de self-play se publican en un repositorio de datasets de Hugging Face (`Fahzan1096/kestrel-positions-selfplay`). Existe un pipeline de bot de Lichess en el repositorio fuente que puede recolectar posiciones FEN "quiet" y subir shards compactos al dataset, configurable mediante variables de entorno. No se menciona uso de RLHF, DPO ni tecnicas de decodificacion especulativa; el modelo no es un modelo de lenguaje y su objetivo es la evaluacion de posiciones.

## Capacidades

- Evaluacion de posiciones de ajedrez: estima un valor escalar por posicion para guiar la busqueda del motor.
- Integracion UCI: se carga como peso principal del motor Kestrel 2 mediante la variable `KESTREL_MODEL` o la ruta `models/kestrel-2-tsg-sgm.k3sg`.
- Fallback legacy: el host resuelve modelos en orden `KESTREL_MODEL`, luego `models/kestrel-2-tsg-sgm.k3sg`, luego `models/kestrel-1.knn`.
- Verificacion de integridad: SHA-256 publicado para validar el archivo descargado.
- Compatibilidad con `no_std`: el nucleo del motor no usa heap en la ruta de ajedrez.
- No es un modelo de generacion de movimiento (policy) por si mismo; depende del motor para la busqueda.
- No dispone de tool calling, agentes, capacidades multilingues ni vision.

## Casos de uso

- Motor de ajedrez en produccion local: integrar el peso en el motor Kestrel compilado con `make engine` para analisis de partidas y posiciones en entornos de escritorio o servidor.
- Analisis de partidas y estudio: usar el motor con Kestrel 2 como evaluador para revisar partidas propias o de terceros y detectar errores tacticos y de valoracion.
- Investigacion en redes de valor compactas: el modelo sirve como referencia reproducible (checksum y fuente publicados) para experimentar con arquitecturas de tres flujos y compuertas por fase.
- Benchmarking de motores: emplear el peso como baseline en pruebas SPRT o gauntlets frente a otras configuraciones del propio motor o motores rivales.
- Generacion de datasets de self-play: combinado con el pipeline de bot de Lichess y el dataset publicado, permite recolectar posiciones FEN y entrenar o validar variantes del modelo.
- Despliegue en entornos con restricciones de memoria: al ocupar unos 13,6 MB y no requerir heap en la ruta de ajedrez, es adecuado para sistemas embebidos o contenedores ligeros que ejecuten el motor UCI.
- Integracion en pipelines de analisis automatizado: el protocolo UCI permite conectar el motor a scripts que procesen lotes de posiciones y registren evaluaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las afirmaciones de fuerza deben respaldarse con partidas medidas (SPRT/gauntlet) antes de tratarse como definitivas, y que el release prioriza la reproducibilidad sobre afirmaciones de Elo no verificadas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el archivo de pesos ocupa 13,6 MB, por lo que la huella de memoria es muy reducida y cabe en cualquier GPU consumer moderna e incluso en CPU.
- GPU recomendadas: no se especifican; al ser una red de valor pequena, cualquier GPU (incluidas RTX 4090, A100 o H100) es sobredimensionada, y la ejecucion en CPU es viable.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer actual, y tambien en CPU.
- Opciones de despliegue: el motor Kestrel compilado en Rust (`make engine`, binario `./build/engine`) con host UCI; el peso se carga via `KESTREL_MODEL`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kestrel 2 (K3SG v2) | Red de valor para ajedrez | 13,6 MB (archivo) | no aplica | CC BY 4.0 (pesos) / Apache-2.0 (fuente) | Hugging Face + GitHub release |
| Kestrel 1 (KNN1) | Red de valor legacy para ajedrez | no disponible | no aplica | no disponible | Hugging Face (`Fahzan1096/kestrel-1`) |
| Otras redes de valor de motores de ajedrez | Red de valor | no disponible | no aplica | variable | no disponible en la informacion proporcionada |

La comparativa se limita al linaje del propio proyecto (Kestrel 1 frente a Kestrel 2) porque no se han proporcionado datos de modelos comparables de terceros.

## Limitaciones y advertencias

- Es exclusivamente una red de valor de ajedrez; no genera movimientos (no es un modelo de policy) y no funciona sin el motor de busqueda.
- El rendimiento depende de la configuracion de busqueda del motor, del hardware y de la build de integracion.
- El archivo de pesos es grande (13,6 MB) en comparacion con el legacy KNN1, lo que puede ser relevante en entornos con restricciones de almacenamiento.
- No se han publicado benchmarks ni resultados de fuerza verificados; cualquier afirmacion de Elo debe validarse con SPRT o gauntlets.
- El modelo no esta destinado a decisiones del mundo real ni a sistemas de seguridad critica fuera del analisis de ajedrez.
- La licencia de los pesos es CC BY 4.0, que exige atribucion; el codigo fuente del motor es Apache-2.0.
- No dispone de capacidades multilingues, vision, audio, tool calling ni agentes; el campo de idioma (`en`) refleja la documentacion, no capacidades linguisticas del modelo.
- Riesgo de alucinacion y sesgos: no aplica en el sentido habitual de un LLM, pero la evaluacion de posiciones puede ser imprecisa segun la fase y el material de la posicion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Fahzan1096/kestrel-2
- Repositorio fuente (GitHub): https://github.com/fahzan1296/kestrel
- Release de Kestrel 2: https://github.com/fahzan1296/kestrel/releases/tag/kestrel-2
- Dataset de posiciones de self-play: https://huggingface.co/datasets/Fahzan1096/kestrel-positions-selfplay
- Modelo legacy Kestrel 1: https://huggingface.co/Fahzan1096/kestrel-1
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
