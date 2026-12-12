# alinalabaz/microduck-sock-heist-tape-v3

## Resumen

microduck-sock-heist-tape-v3 es una política de control para robótica de simulación publicada por el usuario alinalabaz en Hugging Face. Se trata de una entrada para la competición Microduck Arena, concretamente para la prueba "Sock Heist" sobre una pista de 6 metros, y no de un controlador para un robot real. El modelo se distribuye como un único fichero ONNX que recibe 61 observaciones y emite 14 acciones.

El interés técnico del artefacto es limitado pero instructivo: no contiene ninguna red neuronal. Almacena cinco cintas de acciones en bucle abierto, una por cada semilla oficial del entorno, y la política identifica la semilla a partir de los ángulos articulares de la pose inicial para reproducir la cinta correspondiente, encadenando cada acción con la anterior. Es, por tanto, un registro de trayectorias más que un modelo aprendido.

El modelo es un remix explícito de dos políticas publicadas por otros autores. Cuatro de las cinco semillas reproducen sin cambios trayectorias de rumezhak/microduck-sock-heist-composite-v14, y la quinta parte de la trayectoria de GinDuck/microduck-gin-sock-d12 y se refina con una búsqueda local iterada. Su relevancia es la de un caso de estudio sobre reutilización, atribución y optimización marginal en entornos de evaluación reproducibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Ninguna red neuronal; tabla de reproducción de acciones en bucle abierto (5 cintas, una por semilla) |
| Parámetros totales | No disponible (no aplica; no hay pesos de red) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana de observación de 61 valores y 264 pasos de control por cinta |
| Tipos de cuantización | No disponible (formato ONNX; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible (no procesa lenguaje) |
| Licencia | No disponible |
| Formato de pesos | ONNX (fichero único) |

## Arquitectura y entrenamiento

No hay arquitectura neuronal. La política es un mecanismo de reproducción: recibe 61 observaciones, deduce la semilla a partir de los ángulos articulares de la pose de inicio y selecciona una de las cinco cintas de acciones almacenadas. Cada acción se indexa a partir de la acción emitida en el paso anterior, de modo que la secuencia se reproduce de forma determinista y en bucle abierto, sin realimentación del estado del entorno más allá de la identificación inicial de la semilla.

El "entrenamiento" se reduce a la grabación de trayectorias ajenas y a una búsqueda local sobre una de ellas. Las semillas 1 a 4 se copian sin modificar de composite v14. La semilla 5 parte de la revisión 7140ff45cc16 de gin-sock-d12 (4,780 s) y se refina con una búsqueda local iterada que perturba unos pocos pasos antes del salto final (ruido aleatorio o mezcla hacia las acciones de la semilla 2 en el mismo punto de su tramo), repara el resto de la cinta con una búsqueda voraz corta y conserva el resultado si termina antes. De los 264 pasos de control de esa cinta, los primeros 221 son los de GinDuck y solo los últimos 43 difieren. Todo el proceso se ejecutó sobre una réplica exacta x86-64 del evaluador de la Arena (runner versión 5).

## Capacidades

- Reproducción determinista de cinco trayectorias de control, una por semilla oficial del entorno Sock Heist.
- Identificación de la semilla activa a partir de los ángulos articulares de la pose inicial.
- Emisión de 14 acciones por paso a partir de 61 observaciones, encadenadas con la acción previa.
- Ejecución en bucle abierto: no corrige desviaciones respecto a la trayectoria grabada.
- Inferencia en formato ONNX, apta para ejecutarse en el evaluador de la Arena.
- No dispone de tool calling, razonamiento multi-paso, capacidades multilingües ni modo de pensamiento.
- No incorpora visión, audio ni procesamiento de lenguaje.

## Casos de uso

- Evaluación comparativa en Microduck Arena: sirve como entrada de referencia para la prueba Sock Heist de 6 m, con un tiempo medio medido de 4,755 s y 5/5 terminadas.
- Estudio de atribución y remezcla: permite analizar cómo se compone una política a partir de trayectorias publicadas por terceros y cómo documentar qué parte es propia y qué parte es ajena.
- Reproducción de resultados: al ser una cinta determinista sobre un evaluador concreto (MuJoCo 3.10.0, runner v5), facilita la verificación exacta de tiempos en réplicas del entorno.
- Optimización marginal de trayectorias: el método de búsqueda local aplicado a los últimos 43 pasos de la semilla 5 es un ejemplo replicable para afinar cintas existentes sin reentrenar.
- Docencia sobre control en bucle abierto: ilustra de forma directa las limitaciones de una política que no reacciona al estado, útil en cursos de robótica introductoria.
- Pruebas de infraestructura de evaluación: un artefacto ONNX pequeño y determinista resulta cómodo para validar pipelines de simulación y réplicas del evaluador.
- Análisis de sensibilidad de semillas: las diferencias entre cintas (de 4,610 s a 5,065 s) permiten estudiar la variabilidad entre condiciones iniciales del mismo entorno.

## Benchmarks y rendimiento

| Métrica | microduck-sock-heist-tape-v3 | GinDuck/microduck-gin-sock-d12 | rumezhak/microduck-sock-heist-composite-v14 |
|---|---:|---:|---:|
| Tiempo medio (s), evaluador oficial | 4,755 | 4,756 | 4,757 |
| Semillas completadas | 5/5 | No disponible | No disponible |
| Semilla 1 (s) | 4,610 | No disponible | 4,610 (origen) |
| Semilla 2 (s) | 5,065 | No disponible | 5,065 (origen) |
| Semilla 3 (s) | 4,650 | No disponible | 4,650 (origen) |
| Semilla 4 (s) | 4,675 | No disponible | 4,675 (origen) |
| Semilla 5 (s) | 4,775 | 4,780 (revisión 7140ff45cc16) | No disponible |

Medición realizada con el evaluador oficial (arena.evaluate) sobre x86-64 Linux y MuJoCo 3.10.0. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,0 GB y el artefacto es un único fichero ONNX sin pesos de red, por lo que la huella de memoria es mínima.
- GPU recomendadas: no se especifican; al no haber inferencia neuronal, la ejecución puede realizarse en CPU.
- GPU de consumo: no aplica en el sentido habitual; cualquier equipo capaz de ejecutar el evaluador MuJoCo es suficiente.
- Opciones de despliegue: runtime ONNX junto con el evaluador de la Arena (runner versión 5) y MuJoCo 3.10.0; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no son aplicables a este tipo de artefacto.
- Latencia y throughput: no disponibles. El coste dominante es la simulación física del entorno, no la política.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Tiempo medio (s) | Licencia | Disponibilidad |
|---|---|---|---:|---:|---|---|
| microduck-sock-heist-tape-v3 | Cinta de acciones ONNX (bucle abierto) | No aplica | No aplica | 4,755 | No disponible | Hugging Face |
| GinDuck/microduck-gin-sock-d12 | Política de la Arena (base de la semilla 5) | No disponible | No aplica | 4,756 | No disponible | Hugging Face |
| rumezhak/microduck-sock-heist-composite-v14 | Política de la Arena (origen de las semillas 1 a 4) | No disponible | No aplica | 4,757 | No disponible | Hugging Face |

La comparación se limita a las tres entradas de la misma prueba Sock Heist citadas en la model card; no se dispone de datos de otras alternativas.

## Limitaciones y advertencias

- Solo para simulación: no es un controlador válido para un robot real, tal como advierte el autor.
- Política en bucle abierto: no corrige desviaciones; cualquier perturbación respecto a la trayectoria grabada invalida el resultado.
- Dependencia del evaluador: los tiempos se midieron sobre una réplica x86-64 del evaluador de la Arena (runner versión 5) y MuJoCo 3.10.0; cambios de versión pueden alterar los resultados.
- Identificación frágil de semilla: depende de los ángulos articulares de la pose inicial; poses alteradas o no previstas pueden provocar la selección de una cinta incorrecta.
- Licencia no disponible: no se especifican condiciones de uso comercial ni de redistribución, lo que impide asumir permisos.
- Atribución y consentimiento: cuatro de las cinco cintas proceden de otra política y la quinta deriva de una tercera; el autor deja abierta la posibilidad de que los autores originales objeten al uso.
- Mérito marginal: la mejora sobre la mejor entrada pública es de un tick de 5 ms en una sola semilla, por lo que no debe interpretarse como una ventaja sustancial de método.
- Sin datos de sesgo, alucinación o multilingüismo: no aplican al no procesar lenguaje, pero tampoco se documentan evaluaciones de robustez frente a variaciones del entorno.
- Repositorio sin descargas ni likes y con licencia e idiomas sin declarar: madurez y soporte comunitario inexistentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-sock-heist-tape-v3
- Espacio de la competición Microduck Arena: https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Política base (origen de las semillas 1 a 4): https://huggingface.co/rumezhak/microduck-sock-heist-composite-v14
- Política base (origen de la semilla 5): https://huggingface.co/GinDuck/microduck-gin-sock-d12
