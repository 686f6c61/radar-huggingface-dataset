# DenRakEiw/microduck-quacktum-leap-rollers-v4-own-policy-0866

## Resumen

`DenRakEiw/microduck-quacktum-leap-rollers-v4-own-policy-0866` es una política de control para el robot microduck (de Pollen Robotics), entrenada para desplazarse sobre ruedas ("rollers") en un entorno de simulación denominado Arena. Lo publica el usuario DenRakEiw como entrada de competición, derivada mediante finetune de la política base `a1rb4Ck/microduck-roller-2m`. El modelo no es un modelo de lenguaje: es una red neuronal de política para robótica, exportada en ONNX, que produce 14 acciones a partir de una observación de 61 dimensiones a 50 Hz.

La relevancia es acotada pero concreta: se trata de una política "perpetua" (se ejecuta de forma continua hasta que se le indique lo contrario) que puede cargarse en el daemon `robotctl` del robot microduck. El autor advierte explícitamente de que la entrada es solo de simulación y no está pensada para un robot real. El repositorio tiene un tamaño de 0,0 GB y no registra descargas ni "likes" en el momento de la consulta.

El interés técnico está en el método de entrenamiento: una red nueva con capas ocultas de 384 y 256 neuronas que observa velocidad, altura, distancia y giro de rueda, destilada inicialmente de la red de marcha de `microduck-roller-2m` y después optimizada para velocidad con PPO en una copia GPU de la física de la Arena.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política (MLP con capas ocultas de 384 y 256 neuronas) para control robótico |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (política reactiva; observación de 61 dimensiones, 14 acciones, 50 Hz) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible (el autor indica "sin condiciones" para uso como profesor y una "regla de honor" para remixes de runs grabados) |
| Formato de pesos | ONNX (`policy.onnx`) y `manifest.json` con esquema 2 del manifiesto de políticas de microduck |

## Arquitectura y entrenamiento

La política es una red neuronal propia con dos capas ocultas de 384 y 256 neuronas que, además de la observación estándar del microduck (61 dimensiones), consume velocidad, altura, distancia y giro de rueda. El entrenamiento se hizo en dos fases: primero aprendió a rodar imitando la red de marcha de `a1rb4Ck/microduck-roller-2m` (solo esa red como profesor; no se usan las tablas grabadas de ese archivo), y después se optimizó para velocidad con PPO en una copia GPU de la física de la Arena.

Como referencia de ritmo (distancia sobre tiempo) se usó primero la entrada anterior `quacktum-leap-rollers-v1-0883` y más tarde `jrubiosainz/microduck-roller-d69-own-policy-4e8c00c8`; en ambos casos sin usar acciones grabadas de esas entradas. Los cinco runs oficiales grabados se aceleraron con una búsqueda propia. Un detalle importante: la red entrenada no está incluida en el archivo, porque la Arena no entrega a las entradas la velocidad, altura y distancia que necesita; el archivo reproduce los cinco runs grabados, reconocidos por la pose de inicio, y desde cualquier otra pose de inicio toma el control una red de marcha antigua del autor no entrenada sobre ruedas. El autor indica que el código se escribió con agentes de IA.

## Capacidades

- Control robótico continuo: política perpetua que genera 14 acciones a 50 Hz a partir de 61 dimensiones de observación.
- Desplazamiento sobre ruedas en simulación (Arena), con cinco poses de inicio oficiales reconocidas.
- Observación ampliada: velocidad, altura, distancia y giro de rueda, además de la observación estándar.
- Normalizador de observaciones incluido en `policy.onnx`, de modo que se alimentan observaciones en bruto.
- Carga directa en el daemon del robot mediante `robotctl policy load`.
- No soporta tool calling, agentes, razonamiento multi-paso, multilingüismo, visión ni audio: no es un modelo de lenguaje.

## Casos de uso

- Competición en la Arena de microduck: la política se presenta como entrada oficial con runs grabados en las cinco poses de inicio, pensada para medirse frente a otras entradas en el mismo entorno simulado.
- Base para entrenar políticas propias: el autor permite explícitamente usar la política como profesor ("sin condiciones") para entrenar una política nueva y renombrarla libremente.
- Evaluación de métodos de destilación y PPO en robótica de bajo coste: sirve como caso reproducible de destilación de una red de marcha seguida de optimización de velocidad con PPO sobre física simulada en GPU.
- Pruebas de integración del daemon `robotctl`: al seguir el esquema 2 del manifiesto de políticas y traer el normalizador embebido, es útil para validar el pipeline de carga de políticas en el robot.
- Estudio de políticas perpetuas: al ejecutarse de forma continua hasta recibir orden contraria, encaja en experimentos sobre control continuo sin episodios discretos.
- Remezcla de runs grabados: el autor permite pulir, editar o empalmar los runs registrados, lo que habilita experimentos de post-procesado de trayectorias (con la regla de honor de renombrar el resultado como "DenRakEiw's Unpaid Intern").

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento que aparece en la model card es el tiempo de 0,866 s asociado a la entrada "Quacktum Leap Rollers v4", sin tabla comparativa ni métricas adicionales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,0 GB y el modelo se distribuye como `policy.onnx`, por lo que la huella es mínima.
- GPU recomendadas: no disponible. El entrenamiento se realizó con PPO en una copia GPU de la física de la Arena, pero no se especifica el hardware.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del artefacto (0,0 GB) y que se ejecuta a 50 Hz sobre observaciones de 61 dimensiones, aunque no hay confirmación en la información disponible.
- Opciones de despliegue: carga en el robot con `robotctl policy load <slot> DenRakEiw/microduck-quacktum-leap-rollers-v4-own-policy-0866`; inferencia mediante ONNX Runtime. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible; la política está diseñada para ejecutarse a 50 Hz.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `DenRakEiw/microduck-quacktum-leap-rollers-v4-own-policy-0866` | Política robótica ONNX (rollers) | no disponible | no aplica (61-D obs, 14 acciones) | 0,866 s (entrada Arena) | no disponible | Hugging Face, 0 descargas |
| `a1rb4Ck/microduck-roller-2m` | Política robótica base (rollers) | no disponible | no aplica | no disponible | no disponible | Hugging Face (modelo base del finetune) |
| `quacktum-leap-rollers-v1-0883` | Entrada anterior del mismo autor | no disponible | no aplica | 0,883 s | no disponible | Referenciada en la model card |
| `jrubiosainz/microduck-roller-d69-own-policy-4e8c00c8` | Política de otro autor (rollers) | no disponible | no aplica | no disponible | no disponible | Hugging Face (referencia de ritmo) |

## Limitaciones y advertencias

- Solo simulación: el autor advierte explícitamente de que la entrada es de Arena y no está pensada para un robot real.
- La red entrenada no está en el archivo: el artefacto reproduce cinco runs grabados reconocidos por la pose de inicio; desde cualquier otra pose toma el control una red de marcha antigua no entrenada sobre ruedas, con comportamiento distinto al anunciado.
- Dependencia de la pose de inicio: el reconocimiento de los runs se basa en la pose inicial, por lo que cambios en la configuración de arranque alteran la política efectiva.
- Licencia no disponible en la ficha de Hugging Face; las condiciones reales constan solo como texto informal en la model card (uso libre como profesor y regla de honor de renombrado en remixes de runs).
- Riesgo de sobreajuste a la física simulada de la Arena: la optimización PPO se hizo sobre una copia GPU de esa física, sin validación en hardware real.
- Procedencia mixta de referencias: parte del entrenamiento usó como referencia de ritmo entradas de otros autores (jrubiosainz, rumezhak, GinDuck, alinalabaz), aunque el autor afirma no usar acciones grabadas de ellas.
- Sin datos de benchmarks, parámetros, cuantizaciones ni idiomas: no es posible comparar cuantitativamente con alternativas a partir de la información disponible.
- El código se escribió con agentes de IA, según declara el propio autor; conviene revisarlo antes de reutilizarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/DenRakEiw/microduck-quacktum-leap-rollers-v4-own-policy-0866
- Modelo base: https://huggingface.co/a1rb4Ck/microduck-roller-2m
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento citado: `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`
- Referencia de ritmo citada: `jrubiosainz/microduck-roller-d69-own-policy-4e8c00c8` (no se proporciona URL en la información disponible)
