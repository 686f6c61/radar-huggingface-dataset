# alexhegit/microduck-heist-peak-hunt-rocm

## Resumen
microduck-heist-peak-hunt-rocm es una politica de control para el robot caminante Microduck, entrenada con aprendizaje por refuerzo (PPO) sobre el simulador MuJoCo mediante el framework microduck_rl_unilab. El modelo convierte 61 observaciones del estado del robot en 14 objetivos de posicion articular a una frecuencia de control de 50 Hz, lo que lo habilita como controlador de bajo nivel para locomocion en un robot con 14 grados de libertad. Lo publica el usuario alexhegit bajo la etiqueta `microduck-policy` dentro de la categoria de robotica.

El modelo se presenta como participante en el evento `sock-heist-6m` de la Microduck Arena, un espacio de Hugging Face gestionado por Pollen Robotics donde se comparan politicas de control. Su interes practico radica en que el entrenamiento se realizo sobre una GPU AMD con ROCm, lo que documenta una ruta de entrenamiento de RL completamente alternativa al ecosistema CUDA para tareas de robotica simulada.

No es un modelo de lenguaje: no tiene parametros linguisticos, contexto textual, capacidades conversacionales ni licencia asociada a corpus de texto. Es un artefacto de politica neuronal serializado en formato ONNX, con un tamano de repositorio declarado de 0,0 GB (las cifras de parametros y el peso exacto del fichero no se publican en la informacion disponible).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de politica para control de robot (entrenada con PPO); no se detalla la topologia interna |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica; ventana de 61 observaciones por paso a 50 Hz |
| Tipos de cuantizacion | no disponible; artefacto en ONNX |
| Idiomas soportados | no disponible (modelo de robotica, sin capacidades de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (repositorio etiquetado `onnx`) |

## Arquitectura y entrenamiento
El modelo es una politica neuronal entrenada con Proximal Policy Optimization (PPO) sobre MuJoCo, usando el framework microduck_rl_unilab. La interfaz es estricta: recibe un vector de 61 observaciones por paso y emite 14 objetivos de posicion articular, con un bucle de control a 50 Hz. No se documenta en la informacion disponible el numero de capas, las dimensiones ocultas, la funcion de activacion ni si la politica es determinista o estocastica en inferencia.

El entrenamiento se ejecuto en una GPU AMD con el stack ROCm, detalle que aparece en el nombre del repositorio (`rocm`) y que constituye la principal peculiaridad tecnica del artefacto: demuestra que el pipeline microduck_rl_unilab puede ejecutarse fuera de CUDA. Se desconoce el numero de pasos de entorno, la duracion del entrenamiento, la composicion de recompensas y si hubo fases de ajuste fino o curricula de dificultad; toda esa informacion esta marcada como no disponible.

## Capacidades
- Generacion de acciones de control articular: 14 objetivos de posicion a partir de 61 observaciones, a 50 Hz.
- Locomocion caminante simulada para el robot Microduck en el simulador MuJoCo.
- Participacion en el evento `sock-heist-6m` de la Microduck Arena, orientado a una tarea especifica de la competicion.
- Inferencia via ONNX, lo que permite desplegar la politica en runtimes ONNX independientes del framework de entrenamiento.
- Entrenamiento reproducible en GPUs AMD con ROCm mediante microduck_rl_unilab.
- No dispone de generacion de texto, razonamiento simbolico, codigo, vision, tool calling, soporte de agentes ni capacidades multilingues.

## Casos de uso
- Controlador de locomocion en simulacion: se carga el ONNX en MuJoCo o en un bucle de control propio y se alimenta con las 61 observaciones del robot para obtener los 14 objetivos articulares a 50 Hz. Es el uso previsto por el autor.
- Evaluacion comparativa en la Microduck Arena: sirve como referencia de politica para el evento `sock-heist-6m`, permitiendo medir su desempeno frente a otras politicas del repositorio de espaços de Hugging Face.
- Reproduccion de experimentos de RL con ROCm: el artefacto documenta un entrenamiento PPO ejecutado en GPU AMD, util para equipos que quieran validar microduck_rl_unilab sin hardware NVIDIA.
- Transferencia sim-a-real como punto de partida: al ser una politica entrenada en MuJoCo sobre el modelo del Microduck, puede usarse como inicializacion para ajuste fino en hardware real, aunque no hay datos publicados de despliegue fisico.
- Integracion en pipelines de control en tiempo real: al exportarse a ONNX, la politica puede incrustarse en un bucle de control a 50 Hz en C++ o Python con ONNX Runtime, sin depender de PyTorch en produccion.
- Docencia y prototipado de robotica: sirve como ejemplo minimo y licenciado en Apache 2.0 de una politica PPO completa (observaciones, acciones, frecuencia y simulador documentados) para cursos de aprendizaje por refuerzo aplicado a robots caminantes.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible; el repositorio declara 0,0 GB de tamano, consistente con una politica pequena en ONNX, pero no se publica el numero de parametros ni el peso real del fichero.
- GPU recomendadas: no disponible. El entrenamiento se realizo en una GPU AMD con ROCm, sin especificar el modelo concreto.
- GPU de consumo: no disponible; por la naturaleza de una politica de control a 50 Hz con entrada de 61 dimensiones, es previsible que quepa en cualquier GPU de consumo e incluso en CPU, pero esto no esta confirmado en la informacion proporcionada.
- Opciones de despliegue: ONNX Runtime (formato declarado); el entorno de entrenamiento y simulacion es microduck_rl_unilab sobre MuJoCo.
- Latencia y throughput estimados: no disponible. El unico dato temporal es la frecuencia de control objetivo de 50 Hz (periodo de 20 ms por paso).

## Comparativa con modelos similares
No se dispone de datos de otros modelos comparables en la informacion proporcionada. La unica referencia contextual es la existencia de otras politicas participantes en la Microduck Arena, pero no se han facilitado sus especificaciones.

| Modelo | Parametros | Contexto / interfaz | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microduck-heist-peak-hunt-rocm | no disponible | 61 observaciones -> 14 acciones a 50 Hz | no disponible | Apache 2.0 | ONNX en Hugging Face |
| Otras politicas de Microduck Arena | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles; al ser una politica entrenada en simulacion, su comportamiento fuera de la distribucion de entrenamiento (perturbaciones, friccion distinta, terreno nuevo) no esta documentado.
- Riesgo de fallo o comportamiento no deseado: en RL simulado existe riesgo de politicas sobreajustadas al simulador que fallan al transferirse a hardware real; no hay evidencia publicada de despliegue fisico.
- Alcance funcional limitado: solo produce 14 objetivos articulares a partir de 61 observaciones; no es un modelo general ni admite entradas fuera de ese contrato.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion y aviso de cambios; no impone restricciones de uso adicionales conocidas.
- Ausencia de documentacion tecnica: no se publican parametros, arquitectura interna, hiperparametros, recompensas ni curvas de entrenamiento, lo que dificulta la evaluacion rigurosa.
- Sin soporte de idiomas ni de texto: no debe emplearse en tareas de procesamiento de lenguaje.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion de la comunidad.

## Enlaces
- [Hugging Face: alexhegit/microduck-heist-peak-hunt-rocm](https://huggingface.co/alexhegit/microduck-heist-peak-hunt-rocm)
- [Microduck Arena (Pollen Robotics)](https://huggingface.co/spaces/pollen-robotics/microduck-arena)
- [microduck_rl_unilab (GitHub)](https://github.com/rocPAI-Forge/microduck_rl_unilab)
