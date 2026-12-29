# DenRakEiw/microduck-quacktum-leap-rollers-v8-own-policy-0851

## Resumen
`DenRakEiw/microduck-quacktum-leap-rollers-v8-own-policy-0851` es una política de control por refuerzo para el robot microduck de Pollen Robotics, orientada a desplazamiento sobre ruedas ("rollers"). La publica el usuario DenRakEiw como entrada de Arena (simulación), y deriva por fine-tuning de `a1rb4Ck/microduck-roller-2m`, del que solo se empleó la red de marcha como profesora, sin reutilizar sus tablas de acciones grabadas.

La política opera con observaciones de 61 dimensiones y 14 acciones a 50 Hz, y se distribuye en formato ONNX con el normalizador de observaciones integrado en `policy.onnx`. Según la model card, la red entrenada no se incluye en el repositorio: el archivo reproduce cinco trayectorias grabadas reconocidas por la pose inicial, y para cualquier otra pose inicial interviene una red de marcha anterior no entrenada sobre rollers.

Es relevante ahora por su carácter de ejemplo de política de robot publicada como artefacto reproducible con manifiesto (`manifest.json`, esquema 2) y comando de carga en el demonio `robotctl`, además de su licencia informal que permite reutilización como profesora sin restricciones y exige un nombre concreto ("DenRakEiw's Unpaid Intern") solo si se pulen, editan o empalman sus trayectorias grabadas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal de política (capas ocultas de 384 y 256 neuronas según la model card); detalles completos de capas no disponibles |
| Parámetros totales | No disponible (el tamaño del repo es de 0,0 GB; la model card indica que la red entrenada no está en el archivo) |
| Parámetros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No aplica: política de control a 50 Hz; ventana de observación de 61 dimensiones; horizonte de contexto temporal no disponible |
| Tipos de cuantización | No disponible (solo se publica ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible en metadatos de Hugging Face; la model card impone una regla de honor para derivados que reutilicen trayectorias grabadas: denominar la política "DenRakEiw's Unpaid Intern" |
| Formato de pesos | ONNX (`policy.onnx`) y `manifest.json` conforme al esquema 2 del manifiesto de políticas de microduck |

## Arquitectura y entrenamiento
La política es una red neuronal con capas ocultas de 384 y 256 unidades que recibe una observación de 61 dimensiones (incluyendo velocidad, altura, distancia y giro de rueda, según la model card) y produce 14 acciones a 50 Hz. El entrenamiento se divide en dos fases: primero la red aprendió a rodar imitando la red de marcha de `a1rb4Ck/microduck-roller-2m` usada únicamente como profesora, y después se optimizó para velocidad mediante PPO en una réplica GPU de la física de la Arena.

Durante parte del entrenamiento se usó como referencia de ritmo (distancia sobre tiempo) la entrada anterior `quacktum-leap-rollers-v1-0883`, que a su vez era un remix de ejecuciones públicas de jrubiosainz, rumezhak, GinDuck y alinalabaz; más tarde esa referencia pasó a ser `jrubiosainz/microduck-roller-d69-own-policy-4e8c00c8`. La model card afirma que no se emplean acciones grabadas de esas fuentes. Las cinco ejecuciones oficiales se grabaron y se aceleraron con una búsqueda propia, y la idea de mantenerse erguido durante la carrera previa (en lugar de agacharse) procede de observar a la política de jrubiosainz. El código se desarrolló con agentes de IA, según el autor.

Detalle técnico importante: la política perpetua aplicada al robot no está en el repositorio. El archivo reproduce las cinco trayectorias grabadas reconocidas por la pose inicial; desde cualquier otra pose inicial se activa una red de marcha anterior no entrenada sobre rollers. El repositorio de entrenamiento indicado es `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`, exportado con cambios sin confirmar.

## Capacidades
- Control continuo de locomoción sobre rollers para el robot microduck a 50 Hz (política perpetua: se ejecuta hasta recibir orden de parada).
- Observación enriquecida con velocidad, altura, distancia y giro de rueda, lo que permite ajustar la marcha en función del estado dinámico del robot.
- Reproducción de cinco ejecuciones grabadas identificadas por la pose inicial; el ritmo objetivo corresponde a 0,851 s según el nombre de la entrada.
- Clasificación implícita de la pose inicial para seleccionar el repertorio de ejecuciones, con respaldo en una red de marcha anterior para poses no reconocidas.
- Integración con el demonio del robot mediante el comando `robotctl policy load <slot> <repo>`.
- Normalización de observaciones incluida en el ONNX, de modo que se alimentan observaciones crudas.
- Capacidad de aprendizaje posterior por destilación: la model card invita explícitamente a usarla como profesora para entrenar políticas propias.
- No soporta tool calling, ni razonamiento multi-paso, ni procesamiento de imágenes, audio o texto: es un artefacto de control motor.
- Razonamiento nativo: no disponible.

## Casos de uso
- Reentrenamiento por destilación: emplear esta política como profesora para entrenar una política propia de desplazamiento sobre rollers, tal como autoriza la model card.
- Replicación de una entrada de Arena: cargar la política en el demonio con `robotctl policy load` y verificar el tiempo de recorrido en las cinco poses iniciales oficiales.
- Estudio de ingeniería de recompensas: comparar el PPO de esta entrada con políticas de referencia en rollers para analizar el efecto de la referencia de ritmo (distancia sobre tiempo) en la velocidad final.
- Experimentos de inicialización de política: usar la red de marcha de `a1rb4Ck/microduck-roller-2m` como profesora, que es la primera fase documentada aquí, y medir la transferencia a rollers.
- Análisis de robustez ante poses iniciales: evaluar el cambio de comportamiento entre las cinco poses reconocidas y las poses no reconocidas que derivan a la red de marcha antigua.
- Construcción de repertorios de locomoción sobre rollers: empalmar, pulir o editar las trayectorias grabadas, respetando la regla de honor de denominación indicada por el autor.
- Base para investigación sobre reutilización de datos: documentar qué fuentes (a1rb4Ck, jrubiosainz, rumezhak, GinDuck, alinalabaz) influyen en una política final y con qué condiciones de atribución.
- Integración en entornos de simulación: usar la política en una réplica de la física de la Arena en GPU para estudiar el impacto de variaciones de rozamiento o de masa.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La única métrica publicada indirectamente es el valor 0,851 s que aparece en el nombre de la entrada y que la model card asocia al ritmo de las ejecuciones grabadas. No se ofrecen números de recompensa, tasa de éxito ni comparativas con otras políticas.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible; la model card no indica el tamaño de `policy.onnx` y el repositorio figura con 0,0 GB.
- GPU recomendadas: no disponibles. La descripción menciona una "copia GPU de la física de la Arena", pero sin especificar modelo ni VRAM.
- Encaje en GPU de consumo: no disponible. El ONNX debe poder ejecutarse en el robot, pero no hay medida del coste en CPU/GPU.
- Opciones de despliegue: demonio `robotctl` (`robotctl policy load <slot> DenRakEiw/microduck-quacktum-leap-rollers-v8-own-policy-0851`) con `policy.onnx` y `manifest.json` de esquema 2; ejecución general mediante runtime ONNX, no documentada en la fuente.
- Latencia y throughput estimados: no disponibles; la única referencia temporal es la frecuencia de control de 50 Hz y el tiempo de recorrido de 0,851 s.

## Comparativa con modelos similares

| Modelo | Relación con esta entrada | Política publicada | Parámetros | Licencia | Nota |
|---|---|---|---|---|---|
| `a1rb4Ck/microduck-roller-2m` | Modelo base; docente de la fase de imitación | No disponible | No disponible | No disponible | También aloja tablas grabadas que esta entrada no reutiliza |
| `jrubiosainz/microduck-roller-d69-own-policy-4e8c00c8` | Referencia de ritmo en la segunda fase | No disponible | No disponible | No disponible | Fuente de la idea de mantenerse erguido |
| `quacktum-leap-rollers-v1-0883` | Entrada anterior del mismo autor | Reproduce 5 ejecuciones | No disponible | No disponible | Remix de ejecuciones de jrubiosainz, rumezhak, GinDuck y alinalabaz |
| Esta entrada (v8, 0,851 s) | — | Reproduce 5 ejecuciones | No disponible | No disponible en metadatos; regla de honor en la model card | Red entrenada no incluida en el repositorio |

## Limitaciones y advertencias
- Diseñada solo para el robot microduck sobre rollers; la propia model card la etiqueta como entrada de Arena, simulación, no apta para un robot real en el estado actual.
- La red entrenada no está en el archivo: no se pueden reproducir las ejecuciones fuera de las cinco poses iniciales grabadas.
- Para poses iniciales distintas se activa una red de marcha antigua no entrenada sobre rollers, por lo que el rendimiento en esas condiciones es desconocido.
- Licencia no declarada en Hugging Face; la model card solo incluye una regla de honor para derivados, sin texto legal, lo que impide evaluar condiciones de uso comercial.
- Riesgo de ambigüedad en atribución: la policy se entrenó usando como profesora una red de terceros y referencias de ritmo de otras entradas; el autor declara que no se usan acciones grabadas, pero no se aporta análisis de licencias de las fuentes implicadas.
- Exportación desde un checkout con cambios sin confirmar en la rama `denrakeiw-070`, lo que dificulta la trazabilidad exacta del entrenamiento.
- No hay datos de sim2real, ni de robustez ante cambios de física, ni de consumo energético.
- Ausencia de benchmarks y de información de cuantización: no se puede estimar el comportamiento en plataformas de cómputo distintas del robot.
- Sesgos y riesgo de alucinación: no aplicables como riesgo de texto; el equivalente sería sobreajuste a las cinco poses iniciales y a las condiciones de la Arena.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/DenRakEiw/microduck-quacktum-leap-rollers-v8-own-policy-0851
- Modelo base: https://huggingface.co/a1rb4Ck/microduck-roller-2m
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Referencia de ritmo de la segunda fase: https://huggingface.co/jrubiosainz/microduck-roller-d69-own-policy-4e8c00c8 (enlace construido a partir del identificador citado; no se incluyó URL directa en la información)
- Repositorio de entrenamiento indicado: `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452` (sin URL directa en la información)
