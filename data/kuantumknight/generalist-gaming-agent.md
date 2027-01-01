# KuantumKnight/generalist-gaming-agent

## Resumen

Generalist Gaming Agent es un repositorio publicado por el usuario KuantumKnight que distribuye la política de inferencia (no los pesos) de un agente controlador capaz de jugar a videojuegos de navegador a partir de una captura de pantalla, una descripción del objetivo, los controles disponibles y un registro de las entradas recientes. No se trata de un modelo entrenado desde cero: el repositorio empaqueta el código de planificación, el archivo `policy.json` con los ajustes del entorno y los digests SHA-256 de los ficheros Python, y delega la generación en el checkpoint Qwen4-35B-A3B FP8 servido con SGLang.

La propuesta es relevante porque aborda un problema clásico de los agentes visuales: convertir observaciones parciales en acciones discretas y seguras (pulsaciones mantenidas, clics con coordenadas normalizadas de 0 a 1000) sin necesidad de reentrenar un modelo de visión-lenguaje. El agente pide a Qwen4 una única acción por paso y mantiene la entrada activa hasta que la siguiente acción pueda sustituirla sin riesgo, lo que reduce el número de llamadas al modelo y facilita el control en tiempo real.

El repositorio incluye además una evaluación sobre ocho juegos de Open Jam, una comparativa frente a un actor Flash-Next con planificador en segundo plano, resultados de la competición de Kaggle de diciembre de 2026 y un módulo experimental de flujo óptico (`flow.py`) para predecir el movimiento de objetivos. La licencia no está declarada en la información disponible y el único idioma indicado es el inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible para la política; el modelo subyacente es Qwen4-35B-A3B (checkpoint FP8 servido con SGLang) |
| Parametros totales | No disponible (35B en el nombre del checkpoint Qwen4-35B-A3B) |
| Parametros activos | No disponible (sufijo A3B en el nombre del checkpoint) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 (checkpoint Qwen4-35B-A3B FP8) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | No disponible |
| Formato de pesos | No se distribuyen pesos; se publican ficheros Python, `policy.json` y datos de evaluación (CSV) |

## Arquitectura y entrenamiento

El repositorio no entrena ni modifica pesos: la model card indica explícitamente que se usó el checkpoint Qwen4-35B-A3B FP8 de Kaggle (versión 2 de Transformers/default) con SGLang y que los pesos deben obtenerse del publicador. La "arquitectura" del agente es, por tanto, un bucle de control: en cada paso se construye un estado con `objective`, `controls`, `frame` (índice), `input_delay_ms` y `accepted` (historial de entradas aceptadas), se adjunta la captura de pantalla y se solicita al modelo una acción restringida mediante decodificación condicionada (`compact.py` define el conjunto de acciones permitidas).

Las acciones tienen la forma `[["hold","ArrowRight",400]]`, es decir, una tecla mantenida durante milisegundos, o coordenadas de puntero en el rango 0-1000 por eje. La regla de decisión fija un único paso por consulta, lo que limita la latencia pero también la capacidad de planificar secuencias largas; el propio autor señala que el controlador puede repetir acciones ineficaces, perder objetivos en movimiento durante la inferencia o leer mal el texto de los menús. No se documentan datos de entrenamiento, composición del dataset ni uso de RLHF o DPO, ya que no hay entrenamiento propio. El módulo `flow.py` implementa un experimento de flujo óptico (sección 13 del paper) con dos vistas en escala de grises separadas 150 ms y un horizonte de predicción de 400 ms; ninguno de los policies puntuados lo utilizó.

## Capacidades

- Juego de videojuegos de navegador a partir de una única captura de pantalla por paso.
- Interpretación de una descripción textual del objetivo y de los controles disponibles.
- Generación de acciones discretas restringidas: pulsaciones mantenidas con duración en milisegundos y clics con coordenadas normalizadas 0-1000.
- Mantenimiento de entradas entre pasos hasta que una nueva acción pueda sustituirlas de forma segura.
- Decodificación condicionada al conjunto de acciones definido en `compact.py`.
- Registro de recibos de entrada (`accepted`) para evitar comandos redundantes.
- Predicción de movimiento mediante flujo óptico (módulo `flow.py`, experimental, hasta tres pares de coordenadas centro-actual y pronóstico a 400 ms).
- Capacidad multimodal visión-lenguaje heredada del checkpoint Qwen4-35B-A3B servido por SGLang.
- Soporte de agentes de un solo paso; no hay documentación de tool calling, function calling ni razonamiento multi-paso explícito.

## Casos de uso

- Evaluación de agentes visuales en entornos web: el repositorio sirve como referencia reproducible para medir la tasa de victorias de un controlador de acción única frente a variantes con secuencias cortas y seguimiento opcional sobre juegos de Open Jam.
- Automatización de pruebas de regresión en juegos HTML5: el agente puede ejecutar una política fija sobre una build concreta y detectar regresiones comparando las puntuaciones entre versiones.
- Investigación en control visual con modelos de lenguaje: permite estudiar el efecto del horizonte de acción (1 paso frente a secuencias cortas) manteniendo fijo el checkpoint, la semilla y la imagen inicial.
- Prototipado de agentes para tareas de interfaz gráfica: las acciones de pulsación sostenida y clic con coordenadas normalizadas son directamente reutilizables en automatización de UI web más allá de los juegos.
- Benchmarking de servidores de inferencia multimodal: el ejemplo incluido exige un servidor SGLang local en `127.0.0.1:8001` con decodificación condicionada, lo que lo convierte en una prueba de latencia realista (mediana de 132 ms por paso en la evaluación publicada).
- Análisis de movimiento en escenas 2D: el módulo `flow.py` puede emplearse de forma independiente para estimar el desplazamiento de objetivos en clips sintéticos o grabaciones de partidas.
- Competiciones de agentes en Kaggle: el repositorio documenta la integración con el paquete oficial `gga` y los resultados obtenidos en la competición Generalist Gaming Agent de diciembre de 2026.

## Benchmarks y rendimiento

Evaluación sobre ocho juegos nuevos de Open Jam (10 minutos por partida, misma semilla y misma imagen inicial por juego):

| Controller | Victorias | Empates | Derrotas | Tiempo mediano por paso |
|---|---:|---:|---:|---:|
| Acción única | 4 | 2 | 2 | 132 ms |
| Secuencias cortas y seguimiento opcional | 2 | 2 | 4 | 142 ms |

Comparativa posterior frente a un actor Flash-Next con planificador en segundo plano (cuatro juegos adicionales, un par excluido por caída del navegador): Flash-Next ganó 4, empató 2 y perdió 1. La regla ampliada de segundo fotograma para Flash-Next ganó 5 de 8 juegos de desarrollo y 3 de 4 de validación frente a la política Flash-Next original.

Resultados de la competición en Kaggle (una puntuación pública por entrada, sin desglose por juego):

| Fecha (diciembre de 2026) | Controller | Puntuación pública |
|---|---|---:|
| 29 | Qwen4 acción única (este repositorio) | 0.097 |
| 30 | Actor y planificador Flash-Next | 0.150 |
| 31 | Flash-Next con regla ampliada de fotogramas | 0.161 |

Una entrada anterior obtuvo 0.372 con controladores separados para los cuatro juegos visibles, que aportan como máximo 0.25 según la regla de puntuación; la evaluación privada usa otros 16 juegos. El módulo de flujo óptico acertó 212 de 312 objetivos visibles en el primer pronóstico sobre 96 clips sintéticos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en el repositorio; depende del checkpoint Qwen4-35B-A3B FP8 servido por SGLang, cuyos requisitos no se detallan.
- GPU recomendadas: no disponibles. El ejemplo asume un servidor SGLang local accesible en `127.0.0.1:8001` con el modelo servido como `qwen4` y decodificación condicionada sobre imágenes.
- Viabilidad en GPU de consumo: no disponible; el tamaño del checkpoint (35B en FP8) hace improbable su despliegue en GPUs de gama de consumo sin cuantización adicional, pero no se aportan datos al respecto.
- Opciones de despliegue: SGLang (única opción documentada). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Cliente: Python 3.12 con NumPy y OpenCV; `flow.py` requiere además Pillow.
- Latencia: mediana de 132 ms por paso con acción única y 142 ms con secuencias cortas y seguimiento opcional, excluyendo el despacho de la entrada. El throughput no se reporta.
- El controlador completo (`agent.py`) requiere el paquete oficial `gga` obtenido tras unirse a la competición de Kaggle.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Generalist Gaming Agent (KuantumKnight) | Política de agente sobre Qwen4-35B-A3B FP8 | No disponible (checkpoint de 35B según el nombre) | No disponible | 4V-2E-2D en 8 juegos de Open Jam; 0.097 público en Kaggle | No disponible | Hugging Face, requiere `gga` para el controlador completo |
| Actor Flash-Next con planificador en segundo plano | Política de agente | No disponible | No disponible | 4V-2E-1D en 4 juegos adicionales; 0.150 público en Kaggle | No disponible | No distribuido en este repositorio |
| Flash-Next con regla ampliada de segundo fotograma | Política de agente | No disponible | No disponible | 5/8 en desarrollo y 3/4 en validación; 0.161 público en Kaggle | No disponible | No distribuido en este repositorio |
| Qwen4-35B-A3B FP8 | Modelo base visión-lenguaje | 35B según el nombre del checkpoint | No disponible | No disponible | No disponible en la información proporcionada | Publicado por Qwen; checkpoint también en Kaggle |

Los dos comparadores directos son variantes de política evaluadas por el mismo autor, no modelos independientes; no se dispone de datos de contexto, licencia o arquitectura para ninguno de ellos.

## Limitaciones y advertencias

- La política puede repetir acciones ineficaces, perder objetivos en movimiento durante la inferencia y leer incorrectamente el texto de los menús.
- La evaluación se realizó con un único arranque por juego, por lo que no permite estimar la varianza entre ejecuciones.
- En los ocho juegos evaluados no se activó la restricción a entrada de ratón; el comportamiento con controles exclusivamente de puntero no está validado.
- Solo se soporta inglés según los metadatos del repositorio.
- La licencia no está declarada, por lo que no puede asumirse uso comercial sin consultar al autor.
- No se distribuyen los pesos del modelo; es necesario obtener Qwen4-35B-A3B FP8 del publicador y desplegarlo con SGLang.
- El controlador completo requiere el paquete `gga` y el protocolo de observación e entrada de la competición; el repositorio excluye el arnés de competición, los recursos de los juegos y los cuadernos privados.
- El módulo `flow.py` es experimental: la mayoría de coincidencias retenidas en la repetición de práctica provinieron de un solo juego y un parche en movimiento puede pertenecer al fondo de la escena.
- La puntuación pública de Kaggle (0.097) no es directamente comparable con la de una entrada anterior (0.372) porque esta última usaba controladores separados para los cuatro juegos visibles.
- Riesgo de alucinación y sesgos no evaluados en la documentación disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/KuantumKnight/generalist-gaming-agent
- Dataset de evaluación: https://huggingface.co/datasets/KuantumKnight/generalist-gaming-agent
- Study overview (Space): https://huggingface.co/spaces/KuantumKnight/generalist-gaming-agent
- Checkpoint Qwen4-35B-A3B FP8: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Checkpoint en Kaggle: https://www.kaggle.com/models/huikang/qwen4-35b-a3b-fp8
- Competición Generalist Gaming Agent: https://www.kaggle.com/competitions/generalist-gaming-agent/data
- Regla de puntuación de la competición: https://www.kaggle.com/competitions/generalist-gaming-agent/overview/evaluation
- Juegos de test Open Jam: https://www.kaggle.com/datasets/alexchilton/gga-open-jam-games-test-set
- Resultados de transferencia: https://huggingface.co/datasets/KuantumKnight/generalist-gaming-agent/blob/main/transfer.csv
- Resultados de movimiento: https://huggingface.co/datasets/KuantumKnight/generalist-gaming-agent/blob/main/motion.csv
- Repetición de flujo óptico: https://huggingface.co/datasets/KuantumKnight/generalist-gaming-agent/blob/main/flow-replay.csv
- Paper (PDF) y fuente LaTeX: referenciados como `./paper.pdf` y `./paper.tex` dentro del repositorio.
