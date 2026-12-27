# alinalabaz/microduck-tug-rating-v71

## Resumen

`alinalabaz/microduck-tug-rating-v71` es una política de control para robótica simulada publicada en Hugging Face por el usuario alinalabaz, etiquetada con los tags `microduck`, `microduck-policy`, `microduck-arena` y `robotics`, y asociada al pipeline `robotics`. No es un modelo de lenguaje: se trata de un único archivo ONNX que implementa una política de 61 observaciones de entrada y 14 acciones de salida, pensada exclusivamente para la prueba de Tug of War de la Microduck Arena (un espacio de Hugging Face mantenido por pollen-robotics). El autor advierte explícitamente de que es solo para simulación y no un controlador válido para un robot real.

El modelo es un remix construido mediante fusiones sucesivas (`base_model_relation: merge`) sobre decenas de checkpoints previos de otros autores (jrubiosainz, DenRakEiw, rumezhak), y en concreto su red subyacente es la de su propio `tug-rating-v70`, afinada por aprendizaje por refuerzo contra el campo de la copa en siete ejecuciones consecutivas partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own`. En los cinco combates de rating (seed 1 a seed 5) la política reconoce el inicio a partir de los ángulos articulares de la pose inicial y reproduce una cinta de acciones en bucle abierto grabada de checkpoints de jrubiosainz; para cualquier otro combate (incluidos todos los de copa, que arrancan desde una semilla aleatoria secreta) actúa la red afinada desde el primer paso.

Su relevancia es acotada y muy específica: se trata de una entrada de competición con una puntuación de rating de 169,011482 cm, y su interés técnico reside en el mecanismo híbrido de política (cintas de acciones en bucle abierto para semillas conocidas más red neuronal para semillas desconocidas) y en la trazabilidad completa de qué parte del comportamiento proviene de qué checkpoint anterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal en formato ONNX de cuatro capas, 61 observaciones de entrada y 14 acciones de salida, con normalizador de observaciones; combinada con cintas de acciones en bucle abierto para las semillas de rating conocidas |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; el modelo recibe 61 observaciones por paso, sin ventana de contexto) |
| Tipos de cuantizacion | no disponible (el artefacto publicado es un único archivo ONNX) |
| Idiomas soportados | no disponible (política de control robótico, sin capacidades de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`microduck`/`onnx`, librería `microduck`) |
| Pipeline | robotics |
| Tamaño del repositorio | 0.0 GB |
| Relación con modelo base | `merge` sobre decenas de checkpoints de jrubiosainz, DenRakEiw y rumezhak |

## Arquitectura y entrenamiento

La política es una red neuronal en ONNX que consume 61 observaciones y emite 14 acciones. El autor indica que el afinado por refuerzo movió las cuatro capas ligeramente (ningún peso en más de 0,09) y que el normalizador de observaciones quedó intacto. La red se afinó contra el campo de la copa en siete ejecuciones encadenadas, partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own` (revisión `916771bdb7e9273f943ec581f8b6783e2aa2d125`), que a su vez es `DenRakEiw/microduck-songkran-duck-tug14` con su última capa reajustada por rumezhak. El alineamiento de la red con `tug-rating-v70` es exacto: el autor afirma que la red subyacente es la de v70 "respuesta por respuesta", de modo que en un combate de copa se comporta igual.

El entrenamiento combina dos regímenes. Para los cinco combates de rating (seeds 1 a 5) se usan cintas de acciones en bucle abierto grabadas de checkpoints de jrubiosainz (`tug-r328-d0170f16`, `tug-r327-9bb9c7ab`, `tug-r134-d7d8e28d` y otros), sobre las que se aplicó una búsqueda local con ganancias de entre 0,00000 y 0,0001 cm; la política detecta el inicio de rating por los ángulos articulares de la pose inicial y reproduce la cinta correspondiente, encadenando el paso mediante la acción emitida en el paso anterior. Para cualquier otro combate, cuya semilla inicial es aleatoria y secreta, no se dispara ninguna cinta y actúa la red afinada desde el primer paso. No hay datos sobre número de tokens ni composición de dataset porque no es un modelo de lenguaje; no se menciona RLHF ni DPO.

## Capacidades

- Control de política para robótica simulada en la prueba Tug of War de la Microduck Arena.
- Entrada de 61 observaciones y salida de 14 acciones por paso.
- Detección de inicio de combate de rating a partir de los ángulos articulares de la pose inicial y reproducción de cintas de acciones en bucle abierto para las semillas conocidas.
- Política neuronal de propósito general para combates de copa con semilla aleatoria secreta, activa desde el primer paso.
- Capacidades de lenguaje, razonamiento, código, matemáticas, visión, tool calling, agentes y multilingüismo: no disponibles; el modelo no cubre esas funciones.
- Capacidades especiales: ninguna documentada aparte del mecanismo híbrido cinta/red.

## Casos de uso

- Competición en la Microduck Arena: la entrada está diseñada para presentarse a los combates de Tug of War del espacio de pollen-robotics, donde el rating publicado (169,011482 cm) se compara con el de otros participantes.
- Investigación sobre políticas híbridas en bucle abierto y cerrado: sirve para estudiar cómo una cinta de acciones fijada por semilla puede complementarse con una red que generaliza a semillas aleatorias, y para medir la ganancia marginal de cada componente.
- Análisis de trazabilidad y remezcla de checkpoints: el modelo documenta qué parte del comportamiento proviene de qué checkpoint previo de jrubiosainz, DenRakEiw o rumezhak, lo que permite auditar contribuciones en cadenas de fusiones largas.
- Experimentos de búsqueda local sobre políticas de control: las ganancias de 0,00000 a 0,0001 cm registradas por el autor permiten estudiar la sensibilidad del rating a perturbaciones pequeñas del comportamiento.
- Banco de pruebas de infraestructura de evaluación en robótica simulada: el archivo ONNX de 61 a 14 se puede usar para validar entornos de ejecución y reproducción de combates con los mismos seeds.
- Reproducción de resultados de la comunidad: al estar la red alineada respuesta por respuesta con `tug-rating-v70` y las cintas documentadas con revisión y run ID, el modelo sirve para reproducir puntuaciones ajenas sin depender de artefactos privados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento que aparece es la puntuación de rating en Tug of War:

| Metrica | Valor |
|---|---|
| Rating (Tug of War, simulación) | 169.011482 cm |
| Comparación interna | `tug-rating-v70`: 169.011468 cm |
| Comparación externa | `jrubiosainz/microduck-tug-r328 search remix`: 169.011475 cm |
| Rating por seed (parcial) | seed 1: 169.07263 cm; seed 2: 169.13285 cm; seed 3: 168.82387 cm; seed 4: 169.47002 cm; seed 5: valor no reproducido en la información disponible |

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0.0 GB y se publica como un único archivo ONNX con 61 entradas y 14 salidas, por lo que el requisito de memoria es mínimo y compatible con CPU.
- GPU recomendadas: no aplica ni figura recomendación alguna; la carga de la política no exige GPU.
- Cabe en cualquier GPU consumer: previsiblemente sí, aunque la información no detalla tamaño de fichero ni consumo exacto.
- Opciones de despliegue: ejecución de ONNX Runtime en el entorno de la Microduck Arena; no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a una política ONNX.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada/salida | Rating o dato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v71` | Política ONNX (microduck) | 61 obs / 14 acciones | 169.011482 cm | no disponible | Repo HF, 0 descargas, 0 likes |
| `alinalabaz/tug-rating-v70` | Política ONNX (microduck) | 61 obs / 14 acciones | 169.011468 cm | no disponible | Repo HF (referido en la model card) |
| `jrubiosainz/microduck-tug-r328-d0170f16` (search remix) | Política ONNX (microduck) | 61 obs / 14 acciones | 169.011475 cm | no disponible | Repo HF |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | Política ONNX (microduck) | 61 obs / 14 acciones | no disponible en la información | no disponible | Repo HF |
| `DenRakEiw/microduck-songkran-duck-tug14` | Política ONNX (microduck) | 61 obs / 14 acciones | no disponible en la información | no disponible | Repo HF |

## Limitaciones y advertencias

- Uso exclusivamente en simulación: el autor indica de forma explícita que no es un controlador para un robot real.
- No es un modelo de lenguaje: carece de generación de texto, razonamiento, código, visión, tool calling y capacidades multilingües; no debe evaluarse con benchmarks de LLM.
- Comportamiento dependiente de la semilla: para las semillas de rating conocidas reproduce cintas fijas; si los ángulos articulares de la pose inicial no coinciden o la arena cambia la detección del inicio, la cinta no se dispara y actúa la red general.
- Las ganancias de la búsqueda local son muy pequeñas (0,00000 a 0,0001 cm) y las puntuaciones comparadas difieren en el orden de 0,00001 cm, lo que está por debajo de la precisión práctica de la evaluación; no deben interpretarse como ventajas significativas.
- Herencia de artefactos ajenos: al ser una fusión de decenas de checkpoints de terceros, cualquier problema de licencia o de procedencia de los modelos base se propaga; la licencia del propio repositorio figura como no disponible.
- Repositorio sin señales de mantenimiento: 0 descargas, 0 likes y una actualización apenas cuatro segundos posterior a la creación.
- Alucinación: no aplica en el sentido habitual de modelos generativos, pero sí existe riesgo de extrapolación si se usa fuera del entorno de la Microduck Arena para el que fue entrenado.
- Sesgos conocidos: no disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v71
- Microduck Arena (espacio mencionado en la model card): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base principal citado: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelo base de la línea de rating: https://huggingface.co/jrubiosainz/microduck-tug-r328-d0170f16
- Modelo base de la línea de rating: https://huggingface.co/jrubiosainz/microduck-tug-r327-9bb9c7ab
- Modelo base de la línea de rating: https://huggingface.co/jrubiosainz/microduck-tug-r134-d7d8e28d
- Modelo base de la línea de copa: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
