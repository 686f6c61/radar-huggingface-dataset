# napalna/tactile-v16-find-blind

## Resumen

`napalna/tactile-v16-find-blind` es un checkpoint de investigación de una política de aprendizaje por refuerzo (PPO) para un brazo robótico simulado UR10e equipado con una mano Sharpa Wave. El modelo resuelve una tarea muy concreta: tocar, agarrar y levantar objetos de una mesa **sin visión**, usando únicamente propiocepción y cinco almohadillas táctiles en las puntas de los dedos. No es un modelo de lenguaje ni un sistema de manipulación terminado, sino un recolector de datos táctiles cuyo objetivo es generar episodios de contacto para entrenar posteriormente modelos de percepción.

El checkpoint se encuentra en el paso 55,1 millones de pasos globales de entorno, sobre un plan de 300 millones (2 GPU x 4096 mundos), por lo que se trata de un estado intermedio de entrenamiento y no de un modelo convergido. La observación combina ángulos, velocidades y objetivos articulares, pose del TCP, wrench de la brida, wrench táctil por almohadilla, flag de contacto, punto, normal y acción previa, más una codificación CNN 1-D del tacto de los últimos 30 pasos. La acción son 28 incrementos de objetivos articulares (6 del brazo, 22 de la mano) a 20 Hz.

Su relevancia es acotada pero específica: documenta un enfoque de recolección de datos táctiles puros (sin cámara) en MuJoCo Warp con 40 objetos YCB y contactos rígidos, útil para quien investigue manipulación táctil, simulación con contactos stiff o aprendizaje por refuerzo a gran escala en paralelo. El repositorio de Hugging Face está prácticamente vacío (0,0 GB, 0 descargas, 0 likes) y la licencia no está declarada.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política PPO (red `tacfind.networks.model.TacFind`) con codificador CNN 1-D del historial táctil |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de observación de 30 pasos táctiles previos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`.pt`), cargado con `torch.load(path)["model"]` |

## Arquitectura y entrenamiento

La política se entrena con PPO en MuJoCo Warp, con contactos rígidos y 40 objetos YCB, en un entorno masivamente paralelo de 2 GPU x 4096 mundos. La observación incluye ángulos, velocidades y objetivos articulares, pose del TCP, wrench de la brida, wrench táctil por almohadilla, flag de contacto, punto, normal, acción previa y una codificación CNN 1-D del tacto de los últimos 30 pasos. La acción son 28 incrementos de objetivos articulares (6 del brazo UR10e y 22 de la mano Sharpa Wave) aplicados a 20 Hz.

La función de recompensa por paso combina tres términos: `sense` con peso 0,05, `grab` con peso 0,0 (condición de pulgar más otra almohadilla sobre un mismo objeto durante 0,2 s y fuera de la mesa) y `lift` con peso 5,0 multiplicado por `min(altura / 0,1 m, 1)`. El checkpoint corresponde al paso 55,1 M de 300 M planificados, por lo que el entrenamiento está incompleto. No se documentan innovaciones adicionales como decodificación especulativa ni atención lineal; la particularidad es la recolección de datos táctiles sin visión.

## Capacidades

- Manipulación táctil sin visión: tocar, agarrar y levantar objetos usando solo propiocepción y cinco almohadillas táctiles.
- Control articular continuo a 20 Hz sobre un brazo UR10e de 6 articulaciones y una mano Sharpa Wave de 22 articulaciones.
- Codificación temporal del tacto mediante CNN 1-D sobre los últimos 30 pasos.
- Detección implícita de contacto mediante flag de contacto, punto y normal por almohadilla.
- Recolección de datos de contacto para entrenamiento posterior de modelos de percepción.
- No soporta tool calling, function calling, agentes multi-paso, multilingüismo ni modos de razonamiento: no es un modelo de lenguaje.

## Casos de uso

- Recolección de datos táctiles para percepción: ejecutar la política en simulación para generar episodios de contacto etiquetados que alimenten el entrenamiento de clasificadores de objetos basados en tacto.
- Investigación en manipulación sin visión: estudiar hasta qué punto la propiocepción y el tacto bastan para agarrar y levantar objetos YCB sin cámara.
- Benchmark de simulación con contactos rígidos: usar MuJoCo Warp con 40 objetos YCB y contactos stiff como entorno de referencia para comparar políticas PPO.
- Estudio de recompensas dispersas: analizar el efecto de los pesos `sense`, `grab` y `lift` en la emergencia de conductas de agarre y elevación.
- Generación de currículos de datos: emplear el checkpoint intermedio (55,1 M pasos) como fuente de episodios diversos antes de la convergencia.
- Reproducción de experimentos: cargar `latest.pt` o `checkpoints/step_<N>M.pt` en `tacfind.networks.model.TacFind` para inspeccionar curvas (`metrics.jsonl`, `curves.png`) y reanudar entrenamientos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0,0 GB y no se detalla el número de parámetros.
- GPU recomendadas: el entrenamiento usó 2 GPU x 4096 mundos en MuJoCo Warp; no se especifica el modelo de GPU.
- ¿Cabe en GPU de consumo? No disponible.
- Opciones de despliegue: inferencia en PyTorch cargando el checkpoint con `torch.load(path)["model"]`; simulación en MuJoCo Warp.
- Latencia y throughput: no disponibles; la política opera a 20 Hz en el entorno simulado.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables de la misma categoría (políticas táctiles de recolección de datos) en la información disponible.

## Limitaciones y advertencias

- Checkpoint intermedio: solo 55,1 M de 300 M pasos planificados; no es una política de manipulación terminada.
- Entrenado exclusivamente para recolectar datos táctiles, no para despliegue en producción.
- Funciona solo en simulación (MuJoCo Warp) con contactos rígidos; no se documenta transferencia a hardware real.
- Sin visión: depende por completo de propiocepción y tacto, lo que limita la generalización a objetos y escenas no representados en los 40 objetos YCB.
- Licencia no declarada: no se puede confirmar el uso comercial.
- Repositorio vacío en Hugging Face (0,0 GB, 0 descargas, 0 likes); los pesos pueden no estar realmente publicados en la plataforma.
- Riesgo de sobreajuste a la distribución de objetos YCB y a la configuración concreta del simulador.
- No aplica sesgo lingüístico ni alucinación de texto, pero sí posible fallo silencioso en agarres no vistos.

## Enlaces

- Hugging Face: https://huggingface.co/napalna/tactile-v16-find-blind
- Código: https://github.com/AhnJinYoung/tactile-object-classification (rama `exp/blind-collector`)
