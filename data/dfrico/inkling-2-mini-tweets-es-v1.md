# dfrico/inkling-2-mini-tweets-es-v1

## Resumen

Inkling-2-Mini Tweets ES es un adaptador LoRA de 54 MB entrenado sobre el modelo base cuantizado a 4 bits `mlx-community/Inkling-2-Mini-4bit`, desarrollado por el usuario dfrico. Su propósito es concreto: convertir una nota breve en un tuit con estilo natural de la comunidad tecnológica española. No es un modelo generalista, sino un ajuste fino especializado en una única tarea de generación de texto corto en castellano de España.

El adaptador se entrenó con 690 tuits reales de 78 personas de la comunidad tecnológica española, principalmente de 2026 y con contenido político filtrado, a los que Claude Sonnet convirtió en notas de entrada. La versión publicada (v1.1) no cambia los pesos respecto a v1: solo ajusta la temperatura de muestreo de 0,75 a 0,5, lo que según la evaluación del autor mejora la fidelidad factual del 63 % al 87 % en 117 notas de prueba de 15 personas no vistas en entrenamiento.

Es relevante como ejemplo reproducible de ajuste fino local en Apple Silicon con MLX: el autor documenta datos, scripts de entrenamiento, evaluación con votación humana y comparación contra tuits reales y contra Claude Opus en modo casual. El repositorio ocupa 0,1 GB e incluye el adaptador, el script de ejemplo y los resultados de evaluación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo base transformer (Inkling-2-Mini) con adaptador LoRA sobre capas de atención; no se detalla la arquitectura interna del base |
| Parámetros totales | No disponible (adaptador LoRA de 54 MB, rango 32; parámetros del base no indicados) |
| Parámetros activos | No disponible (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Base en 4 bits (MLX); el adaptador se distribuye en safetensors sin cuantizar |
| Idiomas soportados | Español (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | `adapters.safetensors` (adaptador LoRA para MLX) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA únicamente sobre las capas de atención, con rango 32 y tasa de aprendizaje 9e-5, sobre el modelo base `mlx-community/Inkling-2-Mini-4bit` en formato MLX. El entrenamiento se realizó con `mlx-lm` (PR #2086, commit de9a97b) en un Mac con Apple Silicon. Se hicieron tres pasadas de entrenamiento en unos 45 minutos; el autor publica la primera pasada por ser la de mejor resultado.

Los datos de entrenamiento son 753 tuits de 78 personas de la comunidad tecnológica española (690 para entrenamiento y 63 para seguimiento), mayoritariamente tuits cortos de 2026 y con los políticos filtrados. Cada tuit se transformó en una nota mediante Claude Sonnet. La evaluación se hizo con 117 notas de 15 personas no vistas en entrenamiento, una generación por nota. La versión v1.1 mantiene los pesos y solo cambia la temperatura de 0,75 a 0,5, con la respuesta iniciándose de forma directa como en las pruebas. El autor no documenta RLHF ni DPO; el ajuste es supervisado sobre pares nota-tuit.

## Capacidades

- Generación de texto corto en español de España con registro informal de tuit.
- Transformación de una nota breve en un tuit con estilo natural, no solo reescritura literal.
- Generación estocástica con temperatura configurable (0,5 en la configuración recomendada v1.1) y semilla opcional para reproducibilidad.
- Ejecución local en Apple Silicon mediante MLX, sin dependencia de servicios en la nube.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe limitada al español según la model card.

## Casos de uso

- Redacción de tuits divulgativos: a partir de una nota técnica (por ejemplo, "he montado un servidor en casa y hace más ruido que la nevera"), el adaptador produce un tuit con el registro de la comunidad tecnológica española, útil para cuentas personales o de proyectos que publican contenido técnico en X.
- Generación de borradores para hilos o publicaciones cortas: el modelo sirve como primer borrador que el autor revisa, dado que el propio autor advierte de que aproximadamente 1 de cada 8 tuits contiene un error factual.
- Automatización de resúmenes sociales de notas de producto o changelog: convierte notas internas en mensajes breves para redes, siempre con revisión humana por el riesgo de alucinación.
- Prototipado de asistentes de escritura en aplicaciones de notas: al ejecutarse en local con MLX, puede integrarse en una app de escritura para Mac sin enviar datos a la nube.
- Investigación sobre ajuste fino con LoRA en Apple Silicon: el repositorio incluye scripts de datos, entrenamiento y evaluación, y sirve como referencia reproducible para experimentos similares en otros dominios o idiomas.
- Evaluación de detectores de texto generado: el autor publica resultados de clasificadores entrenados sobre tuits de v1 y de Opus, útiles para estudiar la detección de contenido sintético en español.
- Generación de variantes de un mismo mensaje: con temperatura y semilla configurables, permite producir distintas redacciones de una misma nota para elegir la mejor.

## Benchmarks y rendimiento

Evaluación del autor con 117 notas de 15 personas no vistas en entrenamiento, una generación por nota. La evaluación de calidad la realizó Claude Opus 5.5 sin conocer qué modelo escribió cada texto:

| Métrica | v1 (temp. 0,75) | v1.1 (temp. 0,5) | Opus casual | Tuits reales |
|---|---|---|---|---|
| Datos correctos | 63 % | 87 % | 100 % | — |
| Claridad (1-5) | 3,0 | 3,7 | 4,4 | 4,2 |
| Naturalidad (1-5) | 3,2 | 3,6 | 4,6 | 4,4 |

Votación humana (10 personas, 20 pares cada una, tuit del modelo junto a tuit real):

| Métrica | v1 (0,75) | v1.1 (0,5) |
|---|---|---|
| Elegido como humano frente al tuit real (5 votantes) | 20 % | 24 % |
| Elegido como mejor escrito frente al tuit real (5 votantes) | 32 % | 40 % |

El autor indica que las diferencias en la votación humana son demasiado pequeñas para ser concluyentes con tan pocos votantes. En la primera votación (7 personas, 70 pares por modelo), el 33 % de v1 fue elegido como humano frente al tuit real, y el 71 % en el caso de Opus casual.

Puntuación de detectores propios del autor (0 = seguro de que es IA, 1 = seguro de que es humano; clasificadores entrenados sobre tuits de v1 y Opus, por tanto no neutrales):

| Métrica | v1 (0,75) | Opus casual | Opus normal | Tuits reales |
|---|---|---|---|---|
| Puntuación del detector | 0,37 | 0,24 | 0,17 | 0,46 |
| AUC frente a tuits reales | 60 % | 76 % | 86 % | — |

El autor advierte de que los detectores dieron 0,82 a texto que no era un tuit (razonamiento en inglés del modelo sin entrenar) y que los votantes humanos encontraron Opus más convincente que lo que sugerían los detectores.

## Requisitos de hardware

- Memoria: el autor reporta un pico de 17,8 GB de memoria al escribir un tuit con el modelo base de 4 bits más el adaptador.
- Hardware: Mac con Apple Silicon (requisito explícito para MLX). No se documentan requisitos para GPU NVIDIA u otras plataformas.
- GPU consumer: no disponible para CUDA; el adaptador está en formato MLX y el script de ejemplo usa `mlx-lm`.
- Despliegue: `mlx-lm` (PR #2086, commit de9a97b) mediante `pip install git+https://github.com/ml-explore/mlx-lm.git@refs/pull/2086/head` y el script `example.py` incluido en el repositorio. No se documentan opciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor solo indica que cada ejecución produce un borrador nuevo y que fijar una semilla numérica da el mismo borrador.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini Tweets ES v1.1 | LoRA sobre base 4 bits | Adaptador de 54 MB (base no indicado) | No disponible | Apache 2.0 | Hugging Face, MLX |
| Claude Opus (modo casual) | Modelo propietario de propósito general | No disponible | No disponible | Propietaria | API de Anthropic |
| Tuits reales de la comunidad | Referencia humana | — | — | — | Corpus de 753 tuits del autor |

En la evaluación del autor, Opus casual supera al adaptador en todas las medidas de calidad (100 % de datos correctos, 4,4 de claridad, 4,6 de naturalidad frente a 87 %, 3,7 y 3,6 de v1.1). El adaptador se acerca más a los tuits reales en la puntuación de los detectores del autor (0,37 frente a 0,46), aunque el autor señala que esos detectores no son neutrales. No se dispone de comparación con otros modelos open source de generación de tuits en español.

## Limitaciones y advertencias

- El propio autor advierte de que aproximadamente 1 de cada 8 tuits de v1.1 contiene un error factual; recomienda verificar los datos antes de publicar.
- v1.1 copia más literalmente la nota de entrada: el 29 % de las frases de cuatro palabras coinciden con la nota, frente al 15 % de v1 y el 10 % de los tuits reales. Si la nota ya parece un tuit, el modelo suele devolverla casi sin cambios.
- v1.1 usa menos emojis: aparecen en el 8 % de los tuits, frente al 17 % de v1.
- Sigue por detrás de Claude Opus y de los tuits reales en todas las medidas evaluadas.
- La votación humana se hizo con amigos del autor, no con una muestra aleatoria, y con pocos votantes; las diferencias entre v1 y v1.1 no son concluyentes.
- Los detectores de IA del autor están entrenados sobre tuits de v1 y Opus, por lo que no son neutrales.
- El corpus de entrenamiento es pequeño (690 tuits de 78 personas) y está sesgado hacia la comunidad tecnológica española de 2026; el estilo generado refleja ese registro y puede no funcionar bien para otros dominios o registros.
- El adaptador solo funciona sobre el modelo base `mlx-community/Inkling-2-Mini-4bit` en MLX; no es portable a otros formatos sin conversión.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base puede tener condiciones propias que conviene revisar.
- No se documenta longitud de contexto ni comportamiento fuera de la tarea de generación de tuits.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dfrico/inkling-2-mini-tweets-es-v1
- Modelo base: https://huggingface.co/mlx-community/Inkling-2-Mini-4bit
- Repositorio `mlx-lm` (PR #2086): https://github.com/ml-explore/mlx-lm/pull/2086
- Proyecto en inglés que inspiró el trabajo: https://huggingface.co/poseljacob (referencia citada en la model card)
