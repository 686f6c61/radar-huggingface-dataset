# DenRakEiw/microduck-quacktum-leap-rollers-v10-own-policy-0846

## Resumen

`microduck-quacktum-leap-rollers-v10-own-policy-0846` es una política de control por refuerzo para el robot microduck de Pollen Robotics, orientada a locomoción sobre ruedas («rollers»). La publica el usuario DenRakEiw como entrada de competición («Arena entry») y se deriva por ajuste fino de la red de marcha de `a1rb4Ck/microduck-roller-2m`, usada únicamente como profesora. El modelo resuelve el problema de generar una trayectoria de marcha estable y rápida en cinco posiciones de salida oficiales de la Arena, con una marca declarada de 0,846 s.

Técnicamente es una política de red neuronal densa (capas ocultas de 384 y 256 neuronas) que consume observaciones de 61 dimensiones —incluyendo velocidad, altura, distancia y giro de rueda— y emite 14 acciones a 50 Hz. El entrenamiento combina imitación inicial de la red de marcha y optimización posterior con PPO sobre una copia en GPU de la física de la Arena. El artefacto distribuido es un `policy.onnx` con normalizador de observaciones integrado y un `manifest.json` conforme al esquema 2 del manifiesto de políticas microduck.

Su relevancia es acotada pero clara: documenta un flujo completo de entrenamiento y exportación para un robot de bajo coste, con una política perpetua cargable en una ranura de política del demonio `robotctl`. Debe subrayarse que el autor indica explícitamente que es solo simulación y no apta para un robot real, y que la red entrenada no se incluye en el repositorio: el archivo reproduce cinco ejecuciones grabadas reconocidas por la pose inicial y, ante cualquier otra pose, delega en una red de caminata anterior no entrenada con ruedas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal densa (capas ocultas de 384 y 256 neuronas) para política de control; entrada de 61 dimensiones, salida de 14 acciones |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; política reactiva perpetua a 50 Hz |
| Tipos de cuantizacion | No disponible (exportación en ONNX; el autor no documenta cuantizaciones) |
| Idiomas soportados | No disponible (pipeline de robótica, sin capacidades de lenguaje) |
| Licencia | No disponible en metadatos; el autor impone una regla informal de atribución (ver limitaciones) |
| Formato de pesos | ONNX (`policy.onnx`) y manifiesto `manifest.json` (esquema 2 de microduck) |
| Modelo base | a1rb4Ck/microduck-roller-2m (relación: finetune) |
| Frecuencia de control | 50 Hz |
| Tamaño del repositorio | 0,0 GB (el artefacto no contiene la red entrenada) |

## Arquitectura y entrenamiento

La política es una red completamente conectada con dos capas ocultas de 384 y 256 neuronas. Su vector de observación tiene 61 componentes e incluye variables cinemáticas y de estado añadidas por el autor respecto a la red profesora: velocidad, altura, distancia y giro de rueda. La salida son 14 acciones a 50 Hz, con un normalizador de observaciones incrustado en el propio `policy.onnx`, de modo que la política recibe observaciones brutas sin preprocesado externo.

El entrenamiento se realizó en dos fases. Primero, aprendizaje por imitación de la red de marcha incluida en `a1rb4Ck/microduck-roller-2m`, usada exclusivamente como profesora (el autor declara no haber empleado ninguna tabla de ejecuciones grabadas de ese repositorio). Después, optimización de velocidad con PPO sobre una réplica en GPU de la física de la Arena. Como referencia de ritmo (distancia sobre tiempo) se usó inicialmente la entrada previa `quacktum-leap-rollers-v1-0883` y más tarde `jrubiosainz/microduck-roller-d69-own-policy-4e8c00c8`, sin reutilizar acciones grabadas de ninguna de ellas. Las cinco ejecuciones finales se grabaron en las cinco salidas oficiales y se aceleraron con una búsqueda propia. El código de entrenamiento se desarrolló con agentes de IA y pertenece al repositorio `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452` (exportado desde un checkout con cambios sin confirmar).

## Capacidades

- Control locomotor sobre ruedas del robot microduck en simulación, con política perpetua («runs until told otherwise») cargable en una ranura del demonio de políticas.
- Generación de marcha estable en las cinco posiciones de salida oficiales de la Arena dentro de una simulación.
- Política reactiva a 50 Hz con consumición directa de observaciones brutas gracias al normalizador integrado.
- Selección de comportamiento dependiente de la pose inicial: reconocimiento de la pose de salida y ejecución de la trayectoria grabada correspondiente.
- Reserva mediante una red de caminata anterior del autor ante cualquier pose de inicio distinta de las cinco oficiales.
- No dispone de generación de texto, razonamiento simbólico, código, matemáticas, visión, audio, tool calling ni capacidades multilingües.

## Casos de uso

- Evaluación comparativa en la Arena de microduck: carga de la política en una ranura y ejecución de las cinco salidas oficiales para medir tiempo de recorrido frente a otras entradas, con la referencia declarada de 0,846 s.
- Investigación en aprendizaje por imitación seguida de RL: uso de la política como punto de partida o como referencia de curriculum de velocidad para experimentos con PPO y recompensas de ritmo.
- Banco de pruebas de control a 50 Hz: validación de integración entre políticas exportadas en ONNX y el demonio `robotctl`, incluyendo el tratamiento de observaciones brutas.
- enseñanza y demostración de flujos de RL para robótica de bajo coste: reproducción del pipeline en `pollen-robotics/microduck_rl` desde la rama y el commit documentados, con imitación de una profesora y ajuste con PPO.
- Desarrollo de políticas derivadas: entrenamiento de nuevas políticas usando esta red como profesora (el autor lo permite sin condiciones) para tareas de velocidad o estabilidad en ruedas.
- Reproducción de observaciones cualitativas: análisis de la estrategia de permanecer erguido durante la carrera previa en lugar de agacharse, documentada por el autor como idea adoptada al observar la política de `jrubiosainz`.
- Pruebas de regresión de gestión de políticas: verificación de la instalación y ejecución del manifiesto de esquema 2 y del reconocimiento de pose inicial en un entorno de integración continua, siempre en simulación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato cuantitativo aportado por el autor es el tiempo declarado en la Arena: 0,846 s sobre las cinco salidas oficiales, en simulación y sin cifras de precisión, error ni varianza.

| Metrica | Valor |
|---|---|
| Tiempo en la Arena (cinco salidas oficiales) | 0,846 s (dato declarado por el autor) |
| MMLU / HumanEval / GSM8K y similares | No aplica |
| Otros benchmarks publicados | No disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con cifras exactas. La arquitectura es una red densa de dos capas ocultas (384 y 256 neuronas) con entrada de 61 y salida de 14; por su tamaño, el coste de inferencia es mínimo y cabe sin dificultad en CPU, aunque el autor no publica recuento de parámetros ni tamaños de archivo.
- GPU recomendadas: no disponible. La política no requiere GPU para inferirse; la GPU se empleó en el entrenamiento (copia de la física de la Arena) y el repositorio indica que se trabajó en el contexto de `pollen-robotics/microduck_rl`.
- GPU de consumo: previsiblemente compatible con cualquier GPU o incluso ejecución en CPU por el tamaño de la red, pero no hay datos publicados que lo confirmen.
- Opciones de despliegue: ejecución mediante ONNX Runtime a través del demonio `robotctl` (`sudo robotctl policy load <slot> DenRakEiw/microduck-quacktum-leap-rollers-v10-own-policy-0846`). vLLM, llama.cpp, Ollama y TGI no aplican a este artefacto.
- Latencia y throughput: no disponibles. La política está diseñada para operar a 50 Hz, pero el autor no publica medidas de latencia de inferencia ni de carga del manifiesto.
- Almacenamiento: el repositorio ocupa aproximadamente 0,0 GB, con el artefacto ONNX y el manifiesto de política.

## Comparativa con modelos similares

| Modelo | Relacion con este | Datos clave | Licencia | Disponibilidad |
|---|---|---|---|---|
| DenRakEiw/microduck-quacktum-leap-rollers-v10-own-policy-0846 | Política evaluada | Red densa 384/256, entrada 61, 14 acciones, 50 Hz, 0,846 s declarados; replica cinco ejecuciones grabadas; la red no se incluye | No disponible (regla informal de atribución) | Hugging Face, 0 descargas, 0 likes |
| a1rb4Ck/microduck-roller-2m | Modelo base (profesora) | Red de marcha sobre ruedas usada solo como profesora; incluye tablas de ejecuciones grabadas que este modelo no emplea | No disponible | Hugging Face |
| jrubiosainz/microduck-roller-d69-own-policy-4e8c00c8 | Referencia de ritmo | Usada como referencia de distancia sobre tiempo en parte del entrenamiento; dio la idea de permanecer erguido en la carrera previa | No disponible | Hugging Face |
| quacktum-leap-rollers-v1-0883 | Entrada previa del mismo autor | Entrada anterior con ritmo declarado de 0,883 s; remezcla de ejecuciones públicas de terceros | No disponible | Hugging Face |

No se dispone de datos de benchmarks ni de conteo de parámetros de ninguno de los modelos comparados, por lo que la comparativa se limita a relaciones de entrenamiento y disponibilidad.

## Limitaciones y advertencias

- Solo simulación: el autor indica explícitamente que el artefacto no es para un robot real. No debe desplegarse en hardware físico.
- No contiene la red entrenada: el archivo reproduce cinco ejecuciones grabadas y las identifica por la pose inicial. Ante cualquier otra pose de inicio interviene una red de caminata anterior del autor que no fue entrenada con ruedas, con comportamiento no garantizado.
- La política entrenada, con capas de 384 y 256 neuronas, no se distribuye, porque según el autor la Arena no proporciona a las entradas las variables de velocidad, altura y distancia que necesita. Eso impide reutilizarla fuera de las cinco salidas grabadas.
- Licencia no disponible en metadatos: la reutilización como profesora se permite sin condiciones declaradas y suavizar, editar o empalmar ejecuciones grabadas se permite, pero con una regla informal («on your honour») de renombrar el resultado como «DenRakEiw's Unpaid Intern». Esta cláusula no es una licencia estándar y puede generar incertidumbre legal en uso comercial o derivados.
- Sesgos de evaluación: el rendimiento de 0,846 s está medido por el propio autor en una simulación concreta y se acelera mediante una búsqueda propia, sin varianza ni medidas independientes.
- Riesgo de sobreajuste a la física de la Arena: el PPO se entrenó en una copia en GPU de esa física específica y las trayectorias se optimizaron para cinco salidas fijas, por lo que la transferencia a otros entornos o perturbaciones no está documentada.
- Reproducibilidad incompleta: el entrenamiento se exportó desde un checkout con cambios sin confirmar, y el código se escribió con agentes de IA, lo que dificulta reconstruir exactamente el proceso.
- Sin idiomas, benchmarks, cuantizaciones ni conteo de parámetros publicados; no hay evidencia de robustez ante fallos, resbalamientos o cargas variables.
- Atribución de terceros: se apoya en trabajos de a1rb4Ck, jrubiosainz, rumezhak, GinDuck y alinalabaz; cualquier redistribución debe respetar la licencia (no disponible) de esas fuentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DenRakEiw/microduck-quacktum-leap-rollers-v10-own-policy-0846
- Modelo base: https://huggingface.co/a1rb4Ck/microduck-roller-2m
- Política usada como referencia de ritmo: https://huggingface.co/jrubiosainz/microduck-roller-d69-own-policy-4e8c00c8
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento: `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del demonio (esquema 2)
- Entrada previa del mismo autor: quacktum-leap-rollers-v1-0883 (sin enlace disponible en la información proporcionada)
- Papers, blogs y demos: no disponibles en la información proporcionada
