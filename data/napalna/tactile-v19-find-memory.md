# napalna/tactile-v19-find-memory

## Resumen

`napalna/tactile-v19-find-memory` es un checkpoint de investigación de una política de aprendizaje por refuerzo (PPO) para un brazo robótico simulado UR10e equipado con una mano Sharpa Wave. El modelo aprende a tocar, agarrar y levantar objetos sobre una mesa sin usar visión, apoyándose únicamente en propiocepción y en cinco almohadillas táctiles en las puntas de los dedos. No es una política de manipulación finalista: está entrenada exclusivamente para recopilar datos de contacto que sirvan después para entrenar modelos de percepción táctil.

El entrenamiento se realizó en MuJoCo Warp con 40 objetos del conjunto YCB y contactos rígidos, a razón de 2 GPUs por 4096 mundos paralelos. El checkpoint publicado corresponde al paso 300,2 millones de pasos globales de entorno sobre un plan de 300 millones, es decir, prácticamente al final del entrenamiento previsto. La observación combina ángulos y velocidades articulares, pose del TCP, wrench de la brida, wrench táctil por almohadilla, bandera de contacto, punto y normal de contacto, acción previa y una codificación 1-D CNN de los últimos 30 pasos de tacto.

La relevancia de este checkpoint es acotada y muy específica: sirve como referencia reproducible para quien investigue recolección de datos táctiles en simulación o quiera reutilizar la política como generador de episodios. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, el tamaño es de 0,0 GB y no se declara licencia ni idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal PPO con codificador 1-D CNN sobre historial táctil de 30 pasos; observación compuesta (propiocepción, pose TCP, wrench de brida, wrench táctil por almohadilla, contacto, punto, normal, acción previa) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de historial de 30 pasos a 20 Hz (1,5 s) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch `latest.pt`) |
| Idiomas soportados | no disponible (modelo de control robótico, no lingüístico) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`latest.pt`, `checkpoints/step_<N>M.pt`); carga con `torch.load(path)["model"]` en `tacfind.networks.model.TacFind` |

## Arquitectura y entrenamiento

La política es un agente PPO que mapea una observación multimodal a 28 incrementos de objetivos articulares (6 del brazo UR10e y 22 de la mano Sharpa Wave) a 20 Hz. La observación incluye ángulos, velocidades y objetivos articulares, pose del TCP, wrench de la brida, wrench táctil por cada una de las cinco almohadillas, bandera de contacto, punto y normal de contacto y la acción previa; a ello se añade una codificación 1-D CNN de los últimos 30 pasos de señal táctil, lo que aporta memoria temporal corta al controlador. El checkpoint se denomina "find-memory", lo que sugiere que esa componente de memoria fue el cambio central de la versión v19.

El entrenamiento se ejecutó en MuJoCo Warp con contactos rígidos y 40 objetos YCB, usando 2 GPUs y 4096 mundos paralelos. La función de recompensa por paso combina un término de sentido de 0,05, un término de agarre de 0,0 (condición binaria: pulgar más otra almohadilla sobre un mismo objeto durante 0,2 s y fuera de la mesa) y un término de elevación de 5,0 × min(altura / 0,1 m, 1). El checkpoint publicado está en el paso 300,2 M de 300 M planificados. No se documentan en la información disponible detalles sobre el tamaño de la red, el número de tokens de entrenamiento (no aplica) ni técnicas de RLHF/DPO.

## Capacidades

- Control táctil ciego: tocar, agarrar y levantar objetos sobre una mesa sin entrada de visión, usando solo propiocepción y cinco almohadillas táctiles.
- Memoria temporal corta: integra los últimos 30 pasos de tacto mediante una CNN 1-D, lo que permite secuencias de contacto con persistencia.
- Generación de datos de contacto: su propósito declarado es producir episodios táctiles para entrenar modelos de percepción posteriores.
- Control articular continuo a 20 Hz sobre 28 grados de libertad (6 de brazo, 22 de mano).
- Generalización a 40 objetos YCB en simulación con contactos rígidos.
- No soporta tool calling, function calling, agentes de razonamiento, generación de texto, código, matemáticas, visión, audio ni capacidades multilingües.

## Casos de uso

- Recolección de datos táctiles para percepción: ejecutar la política en MuJoCo Warp para generar episodios de contacto etiquetados con objeto, punto y normal, que alimenten el entrenamiento de clasificadores táctiles posteriores. Es el uso para el que fue diseñada.
- Estudio de control ciego en manipulación: analizar hasta qué punto la propiocepción más el tacto bastan para agarrar y levantar objetos sin cámara, comparando curvas de recompensa y tasas de éxito por objeto.
- Benchmark de simulación con contactos rígidos: usar el entorno y la política como referencia reproducible en MuJoCo Warp con 4096 mundos paralelos para medir coste computacional y estabilidad numérica.
- Aprendizaje por imitación desde datos simulados: emplear los episodios generados como datos de partida para políticas de manipulación supervisadas o para inicializar un entrenamiento con visión.
- Investigación en memoria temporal para control: evaluar el efecto del codificador CNN de 30 pasos frente a políticas sin memoria, comparando versiones del README de "Runs".
- Pruebas de transferencia sim-a-real: usar el checkpoint como política base para experimentos de adaptación de dominio en un UR10e con mano Sharpa Wave real, asumiendo la brecha de simulación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta el paso de entrenamiento (300,2 M de 300 M pasos globales de entorno) y los términos de recompensa, sin tasas de éxito, curvas numéricas ni comparaciones con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0,0 GB, lo que sugiere un checkpoint pequeño, pero no se publica el número de parámetros.
- GPU recomendadas: el entrenamiento usó 2 GPUs con 4096 mundos paralelos en MuJoCo Warp; para inferencia de una sola política no se especifican modelos concretos.
- Cabe en GPU de consumo: probablemente sí por el tamaño del repo, pero no confirmado en la información disponible.
- Opciones de despliegue: carga directa con PyTorch (`torch.load(path)["model"]` en `tacfind.networks.model.TacFind`); requiere el entorno MuJoCo Warp para ejecutar la simulación.
- Latencia y throughput: control a 20 Hz por política; métricas de throughput no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otras políticas táctiles comparables ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Es un checkpoint de investigación, no una política de manipulación finalista; su objetivo es recolectar datos, no resolver tareas de producción.
- Entrenada solo en simulación (MuJoCo Warp) con contactos rígidos; la brecha sim-a-real no está cuantificada.
- Depende de un hardware concreto (UR10e más mano Sharpa Wave) y de cinco almohadillas táctiles; no es portable a otras morfologías sin reentrenamiento.
- Sin visión: cualquier tarea que requiera localización visual de objetos queda fuera de su alcance.
- Licencia no declarada: no hay autorización explícita para uso comercial; conviene contactar con el autor antes de cualquier despliegue.
- Sin métricas publicadas de éxito, robustez o generalización más allá de los 40 objetos YCB de entrenamiento.
- El repositorio tiene 0 descargas y 0 likes, y no se declaran idiomas ni datos de sesgos; el riesgo de alucinación no aplica, pero sí el de sobreajuste a la distribución simulada.
- El código asociado está en una rama concreta (`exp/blind-collector`); la reproducibilidad depende de esa rama y de la versión `20261206-211910_v19_find_memory`.

## Enlaces

- Hugging Face: https://huggingface.co/napalna/tactile-v19-find-memory
- Código: https://github.com/AhnJinYoung/tactile-object-classification (rama `exp/blind-collector`)
- No se han encontrado otros enlaces (papers, blogs, demos) en la información disponible.
