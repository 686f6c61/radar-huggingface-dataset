# jrubiosainz/microduck-roller-d18

## Resumen

microduck-roller-d18 es una política de control para robótica simulada publicada por jrubiosainz dentro del ecosistema Microduck Arena. No es un modelo de lenguaje ni una red neuronal de propósito general: es un fichero ONNX de 903.377 bytes que implementa una estrategia de tipo lookup table para la prueba de 2 metros Roller Sprint, con una red PPO como respaldo cuando la observación no coincide con ninguna entrada almacenada. El modelo deriva directamente de jrubiosainz/microduck-roller-forja-s4 y reutiliza secuencias almacenadas de rumezhak/microduck-roller-composite-v1, con la red de respaldo procedente de jrubiosainz/microduck-game-roller-ppo.

La relevancia de esta ficha es acotada: se trata de un artefacto de investigación en robótica simulada, con cero descargas y cero likes en el momento de la consulta, y el propio autor advierte explícitamente de que es un resultado in-sample y que no debe usarse en un robot físico. Su interés técnico está en cómo combina una tabla de acciones indexada por observación con una política neuronal de respaldo, un patrón poco habitual que conviene documentar con precisión para evitar expectativas equivocadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de control en ONNX: tabla de búsqueda por observación más cercana con red PPO como respaldo |
| Parametros totales | No disponible (fichero ONNX de 903.377 bytes; no se desglosa el número de parámetros) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica; entrada `obs` de forma [1, 61], salida `actions` de forma [1, 14] |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de robótica, no de texto) |
| Licencia | Apache-2.0 para las partes que la portan, según el NOTICE del repositorio; el campo de licencia de la ficha de Hugging Face figura como no disponible |
| Formato de pesos | ONNX (`policy.onnx`, sha256 `7fa5aeba5174b3a018659ce0de03ec8e14757e7a96ac3591fa521ec28bcb2e32`) |

## Arquitectura y entrenamiento

El artefacto `policy.onnx` es un grafo ONNX que recibe una observación de 61 dimensiones y emite 14 comandos de acción. Internamente combina dos mecanismos: una tabla de búsqueda que, dada una observación, selecciona la entrada almacenada más cercana y devuelve la secuencia de acciones asociada a esa semilla, y una red neuronal PPO que actúa como respaldo cuando la observación no encaja con la tabla. El autor indica que la red de respaldo se mantiene operador por operador respecto a su origen, de modo que el cambio introducido en esta revisión afecta únicamente a los inicializadores `T_obs` y `T_act` de la tabla.

La cadena de procedencia es larga y está documentada con hashes en el NOTICE. La tabla base y la raíz de asentamiento provienen de rumezhak/microduck-roller-composite-v1 (Apache-2.0). La red de respaldo es un fine-tune PPO (run hr1, checkpoint it01900) de jrubiosainz/microduck-game-roller-ppo, que a su vez parte de HannesVonEssen/microduck-running (iteración 12.195, Apache-2.0) y se entrenó con Vottivott/microduck-playground, construido sobre pollen-robotics/microduck_rl. El padre inmediato es jrubiosainz/microduck-roller-forja-s4. Respecto a ese padre, solo cambian las filas de las semillas 1 y 2 en sus comandos de pierna: las filas 0-25 y todos los comandos de cabeza y cuello permanecen idénticos. En la semilla 1 se añaden 33 acciones nuevas en las filas 26-68 (0,89 s antes) y en la semilla 2 se añaden 36 acciones nuevas en las filas 26-67 (0,88 s antes).

## Capacidades

- Control de locomoción en simulación para la prueba de 2 metros Roller Sprint de Microduck Arena.
- Recuperación de secuencias de acción almacenadas por semilla oficial mediante búsqueda de la observación más cercana.
- Respaldo mediante red PPO cuando la observación no coincide con la tabla, de modo que la política sigue emitiendo acciones fuera de las trayectorias memorizadas.
- Emisión de comandos de pierna, cabeza y cuello en un vector de 14 acciones a partir de una observación de 61 valores.
- Ejecución determinista y reproducible: el autor reporta evaluaciones oficiales bit a bit en dos procesos independientes por plataforma (Linux x86-64 y macOS arm64).
- No dispone de generación de texto, razonamiento, código, visión, tool calling, capacidades multilingües ni modo de pensamiento.

## Casos de uso

- Replay de evaluación en Microduck Arena: el modelo se carga con el runner v5 de Arena 0.7.0 para reproducir las semillas oficiales 1 a 5 y verificar los tiempos de finalización reportados (0,885 s, 0,875 s, 0,88 s, 0,89 s y 0,88 s), con una media de 0,882 s a 0,30 m/s. Es adecuado porque el artefacto incluye recibos de replay por plataforma.
- Estudio de lookup tables en políticas de control: sirve como caso concreto para analizar cómo se comporta una política híbrida tabla más red cuando se sustituyen filas de la tabla sin tocar el grafo, ya que el autor documenta exactamente qué inicializadores cambian.
- Auditoría de procedencia de modelos derivados: el repositorio incluye NOTICE, hashes sha256 por fichero y revisiones fijadas de cada fuente, lo que lo convierte en un ejemplo útil para diseñar flujos de trazabilidad en artefactos derivados.
- Banco de pruebas de determinismo entre plataformas: los recibos `x86-replay-receipt.json` y `arm-receipt.json` permiten comprobar si una misma política ONNX produce resultados idénticos en x86-64 y arm64.
- Referencia negativa en documentación sobre generalización: al ser resultados in-sample, el modelo ilustra el riesgo de confundir memorización de trayectorias con capacidad de generalización, y puede citarse como ejemplo en guías de evaluación.
- Integración en pipelines de simulación con ONNX Runtime: al ser un único fichero ONNX de menos de 1 MB con entradas y salidas de forma fija, se puede cargar en cualquier runtime compatible con ONNX para pruebas de integración ligeras.

## Benchmarks y rendimiento

El autor reporta tiempos de finalización por semilla en la prueba de 2 metros Roller Sprint, medidos con el runner v5 de Arena 0.7.0 a una velocidad de comando de 0,30 m/s:

| Semilla | Tiempo | Acciones emitidas | Filas de cinta | Filas de tabla | Cambio respecto al padre |
|---|---:|---:|---:|---:|---|
| S1 | 0,885 s | 70 | 70 | 70 | 33 acciones nuevas en filas 26-68 (0,89 s antes) |
| S2 | 0,875 s | 69 | 69 | 69 | 36 acciones nuevas en filas 26-67 (0,88 s antes) |
| S3 | 0,88 s | 69 | 69 | 70 | ninguno |
| S4 | 0,89 s | 70 | 120 | 71 | ninguno |
| S5 | 0,88 s | 69 | 69 | 69 | ninguno |

Media reportada: 0,882 s, en dos procesos independientes por plataforma (Linux x86-64 y macOS arm64). El padre inmediato, jrubiosainz/microduck-roller-forja-s4, reportaba tiempos oficiales por semilla de [0,89, 0,88, 0,88, 0,89, 0,88] con una media de 0,884 s, de modo que la mejora declarada es de 0,002 s en la media. El propio autor advierte de que son replays offline y no un resultado de leaderboard, y de que se trata de resultados in-sample. No se han publicado resultados de benchmarks adicionales (tipo MMLU, HumanEval o GSM8K) en la información disponible, dado que no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el fichero ONNX ocupa 903.377 bytes (menos de 1 MB), por lo que el peso en memoria es mínimo y el cuello de botella será el simulador, no la política.
- GPU recomendadas: no se especifican; al ser un grafo ONNX pequeño con entrada [1, 61] y salida [1, 14], es ejecutable en CPU sin problema.
- Cabe en cualquier GPU consumer, y también en CPU, dado el tamaño del artefacto.
- Opciones de despliegue: ONNX Runtime (el formato nativo del fichero), y el runner v5 de Microduck Arena 0.7.0 utilizado por el autor para los replays oficiales. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponibles; el autor solo reporta tiempos de finalización de la tarea (media de 0,882 s a 0,30 m/s), no latencia por inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada / salida | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jrubiosainz/microduck-roller-d18 | Tabla de búsqueda + PPO en ONNX | obs [1, 61] / actions [1, 14] | Media 0,882 s en 2 m Roller Sprint (in-sample) | Apache-2.0 en las partes que la portan; campo de licencia no disponible | Hugging Face, 0 descargas, 0 likes |
| jrubiosainz/microduck-roller-forja-s4 | Padre inmediato, misma familia | No disponible en la información | Media 0,884 s por semilla [0,89, 0,88, 0,88, 0,89, 0,88] | No disponible | Hugging Face (referenciado) |
| rumezhak/microduck-roller-composite-v1 | Fuente de la tabla base | No disponible en la información | No disponible | Apache-2.0 | Hugging Face (referenciado) |
| jrubiosainz/microduck-game-roller-ppo | Red PPO de respaldo | No disponible en la información | No disponible | Apache-2.0 | Hugging Face (referenciado) |

## Limitaciones y advertencias

- El autor indica explícitamente "Simulation only" y advierte de que no se use esta política en un robot físico.
- Los resultados son in-sample y no constituyen evidencia de generalización a otros puntos de inicio; la tabla está construida sobre las semillas oficiales.
- La mejora frente al padre inmediato es marginal (0,882 s frente a 0,884 s de media) y se limita a las filas de las semillas 1 y 2.
- El campo de licencia de la ficha de Hugging Face figura como no disponible; la licencia Apache-2.0 se aplica solo a las partes que la portan según el NOTICE, por lo que conviene revisar ese fichero antes de cualquier uso comercial.
- El repositorio tiene 0 descargas y 0 likes, sin señales de validación por parte de la comunidad.
- No hay información sobre sesgos, alucinación o cobertura idiomática porque no es un modelo de lenguaje; esas categorías no aplican.
- No se documentan requisitos de hardware, latencia por inferencia ni opciones de cuantización.
- La cadena de dependencias es profunda (cuatro modelos base encadenados), lo que complica la auditoría si no se siguen los hashes y revisiones fijadas en el NOTICE.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jrubiosainz/microduck-roller-d18
- Padre inmediato: https://huggingface.co/jrubiosainz/microduck-roller-forja-s4
- Fuente de la tabla base: https://huggingface.co/rumezhak/microduck-roller-composite-v1
- Red PPO de respaldo: https://huggingface.co/jrubiosainz/microduck-game-roller-ppo
- Política de running upstream: https://huggingface.co/HannesVonEssen/microduck-running
- Entorno de entrenamiento: https://huggingface.co/Vottivott/microduck-playground
- Base de RL de Pollen Robotics: https://huggingface.co/pollen-robotics/microduck_rl
