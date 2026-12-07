# katsukiono/Yubisashi-0.8B

## Resumen

Yubisashi-0.8B es una política de manipulación robótica para tareas de sobremesa en el simulador LIBERO, desarrollada por el autor individual katsukiono y publicada bajo licencia Apache 2.0. Su planteamiento es jerárquico y poco habitual dentro de los modelos visión-lenguaje-acción (VLA): en lugar de generar acciones directamente, un modelo de lenguaje de 0,8B (Qwen3.5-0.8B afinado con LoRA) observa el primer fotograma de cámara junto con la instrucción y responde con puntos de imagen etiquetados (qué objeto mover, dónde agarrarlo y dónde dejarlo, con alturas en milímetros). Un MLP de 289.287 parámetros traduce esas estimaciones en acciones, apoyándose en redes pequeñas sobre características congeladas de DINOv2-small que refinan las posiciones en cada paso.

La relevancia del modelo está en su filosofía de diseño: separa el "dónde" del "cómo", no entrena nada de extremo a extremo y cada componente es lo bastante pequeño como para entrenarse, ejecutarse y evaluarse en un único ordenador de sobremesa (Apple M4 Pro con 24 GB). Los pesos liberados conocen LIBERO, pero el autor sostiene que el diseño no depende del simulador, ya que las partes intercambian solo cantidades legibles y etiquetables por una persona (un punto de imagen, una posición 3D, una acción de 7 dimensiones), lo que permite reentrenar cada módulo por separado para otra escena, cámara o brazo.

El modelo se presentó originalmente como la política enviada a la Track 3 de la tercera ronda final de la Physical AI Robot Challenge 2026 (PARC2026), organizada en el marco de un proyecto NEDO por AIRoA y el laboratorio Matsuo-Iwasawa de la Universidad de Tokio. Esta versión reempaqueta esos pesos sin modificarlos. El nombre *Yubisashi* significa "señalar con el dedo" en japonés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Jerárquica VLA: localizador Qwen3.5-0.8B (LoRA fusionado) + red de vista + refinadores sobre DINOv2-small congelado + cabeza de acción MLP |
| Parametros totales | Localizador: 853M por variante (258M idénticos compartidos y almacenados una vez); DINOv2-small: 22M congelados; cabeza de acción: 289.287 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos liberados en fp16) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3.5-0.8B y facebook/dinov2-small |
| Pipeline | robotics |
| Tamaño del repositorio | 5,4 GB |

## Arquitectura y entrenamiento

La política se organiza en cinco etapas. Primero, un localizador basado en Qwen3.5-0.8B afinado con LoRA (rango 16 en todas las capas lineales) y fusionado, que a partir del primer fotograma de la cámara frontal y la instrucción responde con un JSON de la forma `{"object", "pick": [col, row, z], "place": [col, row, z]}`, con puntos en unidades de 0 a 1000 y alturas en milímetros. Existen cuatro variantes afinadas que responden a cuatro preguntas: agarre y colocación; qué tipo de fixture hay que operar; dónde en el fixture; y, en tareas con varios objetos, cuál es el siguiente objeto. El punto de colocación es la mediana entre la respuesta generada y dos pequeñas cabezas apuntadoras. Segundo, una red de vista estima la pose de la habitación y de la cámara a partir del primer fotograma y proporciona la matriz de cámara con la que se reproyectan los puntos de imagen a coordenadas del mundo; esa matriz se mantiene durante todo el episodio (un clasificador de habitación más antiguo sigue cargándose y ejecutándose, pero la red de vista anula su respuesta). Tercero, dos redes pequeñas sobre características congeladas de DINOv2-small, una para la cámara frontal (lejos) y otra para la cámara de muñeca (cerca), actualizan en cada paso las posiciones del objeto y del objetivo. Cuarto, una cabeza de acción MLP (44 → 512 → 512 → 7) mapea las estimaciones, el estado del efector final y las salidas de las redes pequeñas (tipo de objeto, orientación de agarre, parámetros del fixture) a la siguiente acción; una rama de terminación aprendida decide cuándo una tarea multiobjeto debe volver a consultar al localizador. Quinto, un posprocesado idéntico para todas las tareas: media exponencial de la traslación (0,3), límite de velocidad, retención de guiñada y protección frente al ruido de observación.

Ninguna parte se entrena de extremo a extremo. La cabeza de acción se entrena desde cero mediante clonación de comportamiento, los refinadores y la red de vista se entrenan sobre características congeladas de DINOv2, y el localizador se afina con LoRA. No se generan trozos de acción (*action chunks*): hay una acción por paso. Permanecen algunas constantes fijas en la lectura del estado del agarre y en los límites de altura cerca del objetivo, definidas como atributos de clase en `yubisashi/policy.py`. El modelo se entrenó para tareas de las que no tiene demostraciones: tareas LIBERO *invertidas*, cuyo objetivo deshace o redirige el de una tarea pública sobre la misma escena.

## Capacidades

- Localización visual de objetos y puntos de agarre y colocación a partir de una instrucción en lenguaje natural y un fotograma de cámara, con salida estructurada en JSON (puntos de imagen en 0-1000 y alturas en milímetros).
- Generación de políticas de manipulación para tareas de sobremesa en el simulador LIBERO, con una acción de 7 dimensiones por paso.
- Razonamiento multiobjeto: una rama de terminación aprendida decide cuándo consultar de nuevo al localizador para pasar al siguiente objeto.
- Identificación del tipo de fixture a operar y de la zona del fixture donde actuar (variantes específicas del localizador).
- Refinamiento continuo de posiciones en cada paso mediante dos redes sobre características de DINOv2-small (cámara frontal y cámara de muñeca).
- Estimación de la pose de cámara y de la habitación a partir del primer fotograma.
- Capacidad de generalización a tareas invertidas sin demostraciones, según reporta el autor.
- No dispone de tool calling, function calling ni capacidades de agente conversacional; su uso es exclusivamente robótico.

## Casos de uso

- Manipulación de sobremesa en simulación: ejecutar tareas de agarre y colocación en LIBERO con instrucciones en lenguaje natural, usando el localizador para decidir puntos de agarre y destino y la cabeza de acción para generar los comandos del brazo.
- Investigación en políticas jerárquicas VLA: servir de base para estudiar la separación entre el "dónde" (localizador) y el "cómo" (cabeza de acción), ya que cada módulo se puede inspeccionar y validar por separado antes de lanzar episodios completos.
- Reentrenamiento por módulo para nuevas escenas: al intercambiar solo cantidades legibles (punto de imagen con altura, posición 3D, acción de 7 dimensiones), se puede reentrenar el localizador o los refinadores con un conjunto de datos pequeño propio para otra cámara o brazo, sin tocar el resto.
- Evaluación de robustez frente a perturbaciones: el repositorio incluye un banco de 80 episodios perturbados (desenfoque de cristal de nivel 10 sobre 10, cámara movida, texturas sustituidas) útil para medir la resistencia del modelo a ruido visual antes de desplegarlo en entornos reales.
- Docencia y prototipado en hardware de consumo: todo el pipeline (entrenamiento, ejecución y evaluación) cabe en un Apple M4 Pro con 24 GB, lo que permite montar un laboratorio de robótica de bajo coste con fines formativos.
- Pruebas de tareas invertidas o redirigidas: el modelo se diseñó para objetivos que deshacen o redirigen tareas públicas, por lo que sirve para evaluar la generalización de políticas VLA más allá de las demostraciones vistas.
- Base para comparativas de VLA: al ser un modelo pequeño y con código de inferencia incluido, se puede usar como referencia frente a políticas VLA grandes afinadas para el mismo entorno.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| Leaderboard de competición (dos rondas consecutivas), políticas VLA grandes afinadas para el mismo entorno | 0,000 |
| Leaderboard de competición, versión previa a la release de este modelo | 0,162 |
| Banco propio de 80 episodios perturbados (estados iniciales separados del entrenamiento) | 29 completados, de los cuales 27 sin desplazar ningún otro objeto |
| Episodio de ejemplo (tarea `u40` sin perturbación) | Completado en 161 pasos |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K ni similares) en la información disponible, ya que se trata de un modelo de robótica y no de un modelo de lenguaje general.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 5,4 GB y los pesos se liberan en fp16, por lo que se requiere capacidad suficiente para cargar el localizador (853M parámetros por variante, con 258M compartidos) más DINOv2-small y las redes auxiliares.
- Hardware de referencia del autor: un único ordenador de sobremesa Apple M4 Pro con 24 GB, suficiente para entrenar, ejecutar y evaluar todas las partes.
- GPU recomendadas: no disponible. El diseño prioriza que cada componente sea pequeño, por lo que no se documentan requisitos de GPU de datacenter (A100, H100) ni de consumo (RTX 4090).
- Cabe en hardware de consumo según el autor (Apple M4 Pro, 24 GB); no se detallan otras GPU concretas.
- Opciones de despliegue: el repositorio incluye código de inferencia propio (`yubisashi/policy.py`, `examples/run_episode.py`) y scripts para continuar el entrenamiento. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. Se conoce que un episodio de ejemplo se completó en 161 pasos y que se genera una acción por paso, sin trozos de acción.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Yubisashi-0.8B | 853M (localizador) + 22M (DINOv2) + 289.287 (cabeza) | No disponible | VLA jerárquico: el LM emite puntos, no acciones | Apache 2.0 | Hugging Face |
| Políticas VLA grandes afinadas para LIBERO | No disponible | No disponible | VLA de extremo a extremo | No disponible | No disponible |
| Qwen/Qwen3.5-0.8B (modelo base) | 0,8B | No disponible | Modelo de lenguaje | No disponible | Hugging Face |
| facebook/dinov2-small (modelo base) | 22M | No disponible | Codificador de visión | No disponible | Hugging Face |

La información disponible no permite una comparación cuantitativa detallada con alternativas concretas de la misma categoría; los únicos datos comparativos son los del leaderboard de la competición, donde las políticas VLA grandes afinadas para el mismo entorno obtuvieron 0,000 frente al 0,162 de la versión previa de este modelo.

## Limitaciones y advertencias

- Los pesos liberados están entrenados específicamente para LIBERO; su rendimiento fuera de ese simulador no está documentado, aunque el diseño permita reentrenar módulos por separado.
- El modelo solo admite instrucciones en inglés.
- No es un modelo de lenguaje general: no ofrece tool calling, function calling ni razonamiento conversacional, y no debe evaluarse con benchmarks de texto.
- Riesgo de alucinación en el localizador: al generar puntos de imagen y alturas como texto estructurado, puede producir coordenadas incorrectas o inconsistentes con la escena; el posprocesado y las cabezas apuntadoras mitigan parcialmente este riesgo, pero no lo eliminan.
- Permanecen constantes fijas en la lectura del estado del agarre y en los límites de altura cerca del objetivo, lo que puede limitar la adaptación a otros brazos o configuraciones sin modificar el código.
- El banco de evaluación propio reporta 29 episodios completados de 80 perturbados, de los cuales 27 sin desplazar otros objetos; es decir, un porcentaje relevante de episodios no se completa o provoca desplazamientos.
- La red de vista anula la respuesta de un clasificador de habitación más antiguo que sigue cargándose y ejecutándose, lo que añade complejidad innecesaria al pipeline.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo en entornos reales ni sobre su seguridad física en un brazo real.
- El repositorio tiene 59 descargas y 0 likes en el momento de la consulta, por lo que la validación por parte de la comunidad es aún muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/katsukiono/Yubisashi-0.8B
- Modelo base Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Modelo base DINOv2-small: https://huggingface.co/facebook/dinov2-small
- Código de inferencia y scripts de entrenamiento: incluidos en el repositorio (`yubisashi/policy.py`, `examples/run_episode.py`)
- Vídeo de ejemplo: `replay.mp4` y `examples/episode.gif` en el repositorio
- Physical AI Robot Challenge 2026 (PARC2026): no disponible como enlace en la información proporcionada
