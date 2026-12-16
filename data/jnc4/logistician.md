# jnc4/logistician

## Resumen

Logistician's network es una red neuronal de evaluacion (NNUE) para el motor de ajedrez UCI Logistician, desarrollado por el usuario jnc4. No se trata de un modelo de lenguaje: es una red de tipo NNUE (Efficiently Updatable Neural Network) disenada especificamente para evaluar posiciones de ajedrez dentro de un motor de busqueda alfa-beta, siguiendo el mismo paradigma que Stockfish.

La red transforma una representacion de la posicion (entradas de pieza-casilla, amenazas y pares de peones) en una evaluacion escalar que el motor utiliza para guiar su busqueda. Se entrena desde pesos aleatorios con la herramienta bullet sobre posiciones de auto-juego de Leela Chess Zero, re-puntuadas con la red BT4 de Leela.

Su relevancia es acotada al ambito de la programacion de motores de ajedrez: es un componente de un motor concreto, distribuido bajo GPL-3.0, con un repo de 0,1 GB y sin descargas ni likes registrados en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NNUE (red neuronal de evaluacion para ajedrez) |
| Parametros totales | no disponible (pesos en fichero de 66.560.832 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos NNUE; se distribuye en formato nativo y .gz) |
| Idiomas soportados | no aplica |
| Licencia | GPL-3.0 o posterior |
| Formato de pesos | `.nnue` (nativo) y `.nnue.gz` (comprimido) |

## Arquitectura y entrenamiento

La red es una NNUE con la disposicion de capas de Stockfish. La capa de entrada combina 768 entradas de pieza-casilla bajo 32 buckets de rey espejados, 7.680 entradas de amenazas y 1.488 entradas de pares de peones. Estas entradas se proyectan a 1.024 unidades ocultas por lado (perspectiva blanca y negra) y la salida se reparte en 192 stacks de salida.

El entrenamiento parte de pesos aleatorios y se realiza con bullet sobre posiciones de auto-juego de Leela Chess Zero, re-puntuadas con la red BT4 de Leela. Los datos de Leela se distribuyen bajo ODbL v1.0 (contenidos individuales bajo DbCL v1.0), y el re-puntuado fue realizado por los desarrolladores de Stockfish y xu-shawn.

## Capacidades

- Evaluacion estatica de posiciones de ajedrez para motores UCI.
- Integracion como red NNUE dentro del motor Logistician.
- Representacion de caracteristicas de pieza-casilla, amenazas y estructura de peones.
- No dispone de generacion de texto, codigo, vision ni capacidades linguisticas.
- No soporta tool calling, agentes ni razonamiento multi-paso fuera del arbol de busqueda del motor.
- No es multilingue ni tiene modo de pensamiento.

## Casos de uso

- Motor de ajedrez para analisis de partidas: la red proporciona la funcion de evaluacion que el motor Logistician usa para puntuar posiciones durante la busqueda alfa-beta.
- Integracion en interfaces UCI: al cargar el fichero `.nnue` en el motor Logistician, se habilita el analisis de posiciones desde GUIs compatibles con UCI (por ejemplo, entornos de analisis de ajedrez).
- Entrenamiento y experimentacion en NNUE: el fichero sirve como referencia para estudiar el diseno de entradas (768 + 7.680 + 1.488) y la disposicion de stacks de salida al estilo Stockfish.
- Reproduccion de evaluaciones: los hashes SHA-256 publicados permiten verificar la integridad de los pesos antes de usarlos en produccion o en estudios comparativos.
- Base para fine-tuning o re-entrenamiento: al estar bajo GPL-3.0 y acompanado de la herramienta bullet, puede reutilizarse como punto de partida en experimentos de entrenamiento de redes NNUE.
- Comparacion de motores: permite medir el impacto de una red NNUE concreta en la fuerza de juego de un motor UCI frente a otras redes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: las redes NNUE estan disenadas para ejecutarse en CPU con instrucciones SIMD; el fichero de 66,5 MB cabe en memoria RAM sin problema.
- GPU: no es necesaria para la inferencia; el motor Logistician ejecuta la red en CPU.
- Consumer GPU: no aplica como requisito; no se requiere GPU.
- Despliegue: se usa cargando el fichero `.nnue` en el motor Logistician (UCI); no aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano del fichero | Licencia | Disponibilidad |
|---|---|---|---|---|
| Logistician's network | NNUE para ajedrez | 66.560.832 bytes | GPL-3.0 | Hugging Face (jnc4/logistician) |
| Redes NNUE de Stockfish | NNUE para ajedrez | no disponible | GPL-3.0 | Repositorio de Stockfish |
| Redes de Leela Chess Zero (BT4) | Red neuronal de ajedrez | no disponible | ODbL/DbCL (datos) | storage.lczero.org |

No se dispone de datos comparativos de fuerza o rendimiento entre estas redes en la informacion proporcionada.

## Limitaciones y advertencias

- Es una red especifica de ajedrez: no sirve para tareas de lenguaje, vision ni proposito general.
- Depende del motor Logistician y de su formato de entradas; no es portable a otros motores sin adaptacion.
- La licencia GPL-3.0 impone obligaciones de copyleft para uso y redistribucion.
- Los datos de entrenamiento derivan de Leela Chess Zero bajo ODbL v1.0 y DbCL v1.0, con condiciones de atribucion y comparticion.
- No hay informacion sobre fuerza de juego, Elo ni resultados de torneos.
- El repo registra 0 descargas y 0 likes, por lo que no hay evidencia de uso o validacion por la comunidad.
- No se especifican sesgos ni riesgos de alucinacion porque no es un modelo generativo.

## Enlaces

- Hugging Face: https://huggingface.co/jnc4/logistician
- Repositorio del motor Logistician: https://github.com/JNC4/logistician
- Herramienta bullet: https://github.com/jw1912/bullet
- Datos de entrenamiento de Leela Chess Zero: https://storage.lczero.org/files/training_data/
- Licencia ODbL v1.0: https://opendatacommons.org/licenses/odbl/1-0/
- Dataset de re-puntuado (vondele): https://huggingface.co/datasets/vondele
- Dataset de re-puntuado (xushawn): https://huggingface.co/datasets/xushawn
