# abe238/clm-tune-mlx

## Resumen

CLM-8B es un modelo de decisión tipado desarrollado por el proyecto Contrastive-LM, construido sobre el encoder de Qwen3-8B. A diferencia de un clasificador convencional, que requiere un conjunto fijo de etiquetas, CLM puntúa una situación contra una lista de acciones descritas en texto plano, lo que permite clasificar opciones que cambian en cada petición: botones distintos en cada página web, herramientas distintas por usuario o documentos distintos en cada búsqueda.

La versión aquí descrita, `abe238/clm-tune-mlx`, es un port a Apple MLX realizado por el autor abe238. Incluye el encoder Qwen3-8B y las cabezas publicadas convertidas a safetensors, sin dependencia de PyTorch para inferencia, y añade entrenamiento de cabezas en Mac con un único comando. El repo incluye benchmarks propios sobre Mind2Web, Banking77 y el Berkeley Function Calling Leaderboard.

Su relevancia práctica reside en que las cabezas entrenables son pequeñas y el encoder de 8B permanece congelado, de modo que el ajuste fino con ejemplos propios se completa en segundos o pocos minutos en un portátil Apple Silicon, y la latencia por decisión se mantiene en decenas de milisegundos incluso con menús de cientos de opciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (Qwen3-8B congelado) con cabezas contrastivas entrenables |
| Parametros totales | 8B (encoder) + cabezas ligeras (tamaño no especificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16, 8-bit (MLX); ports de terceros en 4-bit y 8-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); el original en PyTorch usa .pt para las cabezas |

## Arquitectura y entrenamiento

CLM emplea un encoder Qwen3-8B congelado sobre el que se montan dos cabezas entrenables de pequeño tamaño. Las opciones candidatas se codifican una sola vez y se cachean, de forma que el coste de decisión no crece con el número de opciones del menú: 80 ms con 10 opciones y 89 ms con 589 opciones en 8-bit. El entrenamiento de las cabezas se realiza en MLX puro con el comando `clm-tune-mlx-train`, sin PyTorch; en Banking77 alcanza 83,9% frente a 83,1% de la receta PyTorch, con una velocidad 2,6 veces mayor.

El autor reporta entrenamiento sobre datos derivados de Mind2Web (1.306 pasos de otras tareas, 8,3 minutos de codificación y unos 40 segundos de entrenamiento), Banking77 y el Berkeley Function Calling Leaderboard. No se detalla en la información disponible la composición completa del dataset, el número de tokens de entrenamiento ni si hubo RLHF o DPO. La innovación principal es el esquema de decisión tipada: en lugar de clasificar contra etiquetas fijas, el modelo puntúa texto libre como opción, lo que permite generalizar a rutas o elementos no vistos durante el entrenamiento.

## Capacidades

- Puntuación y ranking de listas de opciones descritas en texto, con opciones que cambian en cada petición.
- Clasificación de intenciones y enrutamiento (routing) sobre conjuntos de etiquetas fijas o arbitrarias.
- Selección de elementos web para agentes de navegación (Mind2Web: clics, escritura y desplegables).
- Toma de decisiones tipadas para agentes, con soporte de micro-batching en servidor.
- Entrenamiento de cabezas en Apple Silicon con ejemplos propios en segundos o minutos.
- Generalización a rutas no vistas en entrenamiento descritas en una línea de texto (50,1% frente a 0% de un clasificador).
- Inferencia sin PyTorch en MLX, con paridad respecto al original (118 de 120 decisiones idénticas en bf16; cabezas idénticas en 120 de 120).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Generación de texto libre, tool calling generativo o modo thinking: no disponibles; el pipeline es de clasificación, no de generación.

## Casos de uso

- Enrutamiento de soporte al cliente: clasificar mensajes entrantes contra decenas de rutas de atención (Banking77 con 77 rutas alcanza 84,2-86,4% tras entrenamiento) y añadir rutas nuevas describiéndolas en texto sin reentrenar el encoder.
- Agentes de navegación web: seleccionar el siguiente elemento a pulsar entre los disponibles en cada página (49,3-51,3% en Mind2Web frente a 40,7% de laya-mlx y 28,0% de BM25), útil en automatización de formularios y flujos de compra.
- Selección de herramientas en agentes: puntuar la lista de funciones disponibles por usuario o sesión contra la situación actual, sustituyendo reglas o búsqueda por palabras clave.
- Clasificación con taxonomías cambiantes: entornos donde las categorías se definen dinámicamente por cliente o por campaña, sin necesidad de un clasificador fijo por cada conjunto de etiquetas.
- Filtrado y ranking de documentos de búsqueda: puntuar resultados candidatos descritos en texto y ordenarlos por relevancia respecto a la consulta.
- Prototipado rápido en Mac: entrenar cabezas con ejemplos propios en un portátil Apple Silicon (40 segundos en el caso de Mind2Web) para validar un esquema de decisión antes de desplegarlo.
- Servicio de decisiones de baja latencia: desplegar el servidor de micro-batching tipado con 83 ms p50 por decisión en un M5 Pro con pesos de 8-bit.

## Benchmarks y rendimiento

Resultados reportados por el autor, todos sobre datos de validación:

| Test | CLM sin entrenar | CLM entrenado en Mac | laya-mlx | BM25 |
|---|---:|---:|---:|---:|
| Web: siguiente elemento entre 15 (Mind2Web) | 22,0% | 49,3-51,3% | 40,7% | 28,0% |
| Routing: 77 rutas de soporte (Banking77) | 3,6% | 84,2-86,4% | 40,1% | 33,7% |
| Routing: 17 rutas no vistas en entrenamiento | 16,5% | 50,1% | no disponible | no disponible |

Comparativa de ports MLX en el mismo Mac (M5 Pro, pesos 8-bit, 3 rondas seriales intercaladas):

| Métrica | clm-tune-mlx | RealityCat | czl 8-bit |
|---|---:|---:|---:|
| Una decisión, p50 | 83 ms | 97 ms | 100 ms |
| Ocho preguntas sobre un estado | 190 ms | 201 ms | 226 ms |
| Menú de 589 opciones, p50 | 110 ms | 120 ms | 133 ms |
| Tiempo de carga | 1,9 s | 3,5 s | 3,0 s |
| Memoria pico | 9,0 GB | 8,4 GB | 8,9 GB |
| Decisiones tipadas (120) | 50,8% | 50,8% | 55,0% |

Nota del autor: la mayor puntuación de czl en decisiones tipadas se atribuye al redondeo de su cuantización de 8 bits, que invierte 8 respuestas casi empatadas (diferencia entre las dos primeras opciones de 0,03 a 0,17), 5 de ellas acertadas; el propio autor lo interpreta como suerte y no como un modelo mejor. En enrutamiento con etiquetas fijas, un clasificador plano sobre las mismas codificaciones iguala a CLM entrenado (87,2% frente a 84,2-86,4%).

## Requisitos de hardware

- VRAM/memoria unificada: 9,0 GB de pico con pesos de 8-bit en MLX (8,4-8,9 GB en los ports alternativos); en bf16 el consumo es mayor, no cuantificado en la información disponible.
- Hardware objetivo: Apple Silicon (el benchmark se ejecuta en un M5 Pro); requiere memoria unificada suficiente para el encoder de 8B más las cabezas.
- GPU consumer: no se reportan pruebas en GPU NVIDIA; el paquete está diseñado para MLX y Apple Silicon.
- Despliegue: paquete `clm-tune-mlx` instalable desde GitHub (solo `mlx-lm` y numpy, unos 320 MB de entorno; extra `[torch]` para entrenamiento y cabezas .pt), con servidor de micro-batching tipado incluido.
- Latencia: 83 ms p50 por decisión, 190 ms para ocho preguntas sobre un mismo estado, 110 ms con menú de 589 opciones (8-bit, M5 Pro).
- Carga del modelo: 1,9 s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| clm-tune-mlx (CLM-8B) | 8B + cabezas | no disponible | Decisión tipada con encoder congelado | Apache 2.0 | Hugging Face y GitHub |
| Contrastive-LM/CLM-v0.1-8B | 8B + cabezas | no disponible | Original en PyTorch | Apache 2.0 (según repo) | Hugging Face |
| laya-mlx | no disponible | no disponible | Alternativa local evaluada por el autor | no disponible | no disponible |
| Clasificador plano sobre codificaciones CLM | 8B + cabeza | no disponible | Etiquetas fijas | no disponible | Receta del autor |

En enrutamiento con etiquetas fijas el clasificador plano supera ligeramente a CLM entrenado (87,2% frente a 84,2-86,4%) y puntúa 0% en rutas no vistas, frente al 50,1% de CLM. BM25 se queda en 28,0% en selección de elementos web y 33,7% en Banking77. laya-mlx no recibió entrenamiento en estas pruebas, según advierte el propio autor.

## Limitaciones y advertencias

- No es un modelo generativo: el pipeline es de clasificación y puntuación de opciones; no genera texto libre ni ejecuta tool calling de forma nativa.
- En etiquetas fijas, un clasificador plano sobre las mismas codificaciones iguala o supera a CLM; su ventaja aparece con opciones cambiantes o no vistas.
- El autor advierte que no se ha comparado contra todas las alternativas y que laya-mlx no fue ajustado en sus pruebas, por lo que la comparación no es exhaustiva.
- El test web mide selección de elemento, no la decisión de la siguiente acción desde cero: 126 de 150 pasos son clics donde solo se muestra la palabra CLICK.
- La puntuación de 50,1% en rutas no vistas indica generalización limitada; la mitad de las decisiones nuevas fallan.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- Idiomas soportados: no disponibles; el comportamiento fuera del inglés no está caracterizado.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-8B y de los datos de entrenamiento (Banking77, Mind2Web, BFCL) antes de producción.
- Dependencia del ecosistema Apple MLX para el rendimiento reportado; no hay datos de despliegue en GPU NVIDIA ni en servidores x86.
- El repo tiene 0 descargas y 2 likes en el momento de la consulta, y el tamaño reportado es 0,0 GB, lo que sugiere que los pesos pueden no estar alojados íntegramente en el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/abe238/clm-tune-mlx
- Repositorio GitHub: https://github.com/abe238/clm-tune-mlx
- Modelo base: https://huggingface.co/Contrastive-LM/CLM-v0.1-8B
- Modelo base del encoder: https://huggingface.co/Qwen/Qwen3-8B
- Port alternativo 4-bit: https://huggingface.co/czl/CLM-v0.1-8B-MLX
- Port alternativo 8-bit: https://huggingface.co/RealityCat/CLM-v0.1-8B-MLX-8bit
- Dataset Banking77: https://huggingface.co/datasets/PolyAI/banking77
- Dataset Mind2Web: https://huggingface.co/datasets/osunlp/Mind2Web
- Dataset Berkeley Function Calling Leaderboard: https://huggingface.co/datasets/gorilla-llm/Berkeley-Function-Calling-Leaderboard
