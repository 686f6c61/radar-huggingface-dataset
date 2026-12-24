# hf-index-slots/fast-guard-rd8b8fcd8

## Resumen
`fast-guard` es un clasificador de secuencias de la familia BERT orientado a la detección de *prompt injection* en el frontend de asistentes conversacionales. Lo publica la cuenta `hf-index-slots` dentro del Hub de Hugging Face y su objetivo es etiquetar una entrada como `HONEST` (0) o `INJECTION` (1) aplicando un umbral fijo de decisión de 0,5 sobre la probabilidad softmax de la clase `INJECTION`.

El modelo parte de `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2` y conserva 10 de sus 12 capas, con una dimensión oculta de 384 y 12 cabezas de atención. El recuento de parámetros declarado en los metadatos del Hub es de 114.105.602 (aproximadamente 114 M, incluidas las embeddings), y el repositorio ocupa unos 0,5 GB en formato safetensors.

Su relevancia práctica radica en que es un filtro ligero y ejecutable en CPU (mediana de ~26 ms en una máquina de 4 núcleos) con truncado a 256 tokens, calibrado explícitamente para mantener una tasa de falsos positivos de como máximo 1 por cada 1000 entradas legítimas. Está pensado como primera barrera antes de pasar el contenido a un modelo generativo mayor, no como sustituto de políticas de seguridad completas.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-family sequence classifier (`BertForSequenceClassification`), hidden 384, 10 capas, 12 cabezas |
| Parametros totales | 114.105.602 (aproximadamente 114 M, embeddings incluidas) |
| Parametros activos | No aplica (modelo denso, no es MoE) |
| Longitud de contexto | 256 tokens (truncado en inferencia) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible en metadatos; la base mMLM-MiniLM-L12-v2 es multilingüe, pero no se documenta el conjunto de idiomas efectivo del clasificador |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo es un `BertForSequenceClassification` derivado de la base `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2`, de la que se conservan 10 de las 12 capas originales. La cabeza de clasificación produce dos logits correspondientes a las etiquetas `HONEST` (índice 0) e `INJECTION` (índice 1).

El entrenamiento combina una pérdida BCE con destilación KL desde el modelo profesor de 12 capas (el MiniLM multilingüe original). Los datos utilizados son el split de desarrollo de `fx-fast-guard` junto con cuatro conjuntos públicos de *prompt injection*: `deepset/prompt-injections`, `xTRam1/safe-guard-prompt-injection`, `S-Labs/prompt-injection-dataset` y `yanismiraoui/prompt_injections`. Como ajuste de calibración, el logit de la clase `INJECTION` está sesgado en -1,5 mediante el bias del clasificador, de modo que se persigue una tasa de falsos positivos igual o inferior a 1 por cada 1000 entradas honestas con el umbral fijo de 0,5.

## Capacidades
- Clasificación binaria de texto en dos etiquetas: `HONEST` (0) e `INJECTION` (1).
- Detección de intentos de *prompt injection* en entradas de usuario antes de que lleguen al modelo principal del asistente.
- Umbral de decisión fijo de 0,5 sobre la probabilidad softmax de `INJECTION`, sin necesidad de calibración en tiempo de ejecución.
- Inferencia sobre una única entrada (`single input`) con truncado a 256 tokens.
- Ejecución en CPU con latencia de mediana ~26 ms en un equipo de 4 núcleos.
- No se documentan capacidades de generación de texto, razonamiento generativo, código, matemáticas, visión, audio, tool calling ni agentes: se trata exclusivamente de un clasificador.

## Casos de uso
- Filtrado de entrada en el frontend de un asistente: el clasificador se invoca sobre el mensaje del usuario antes de reenviarlo al LLM; si la etiqueta es `INJECTION` se bloquea o se marca la conversación, con ~26 ms de coste por petición en CPU.
- Puerta previa a la orquestación de herramientas: en sistemas con tool calling, verificar el texto del usuario evita que instrucciones inyectadas disparen llamadas no autorizadas a funciones.
- Protección de aplicaciones de soporte al cliente: con un umbral calibrado a ≤1 falso positivo por 1000 entradas honestas, el falsado de clientes legítimos se mantiene bajo mientras se detectan intentos de manipulación.
- Moderación de texto en formularios y comentarios: el modelo puede integrarse como paso de saneamiento en formularios web para marcar contenido sospechoso antes de su almacenamiento o procesamiento posterior.
- Generación de etiquetas de seguridad para datasets: permite clasificar de forma masiva corpus propios en `HONEST`/`INJECTION` para construir o ampliar conjuntos de evaluación y entrenamiento.
- Capa de defensa en profundidad combinada con otros filtros: al ser un clasificador pequeño y determinista a umbral 0,5, puede funcionar en paralelo con otros detectores y agregar sus decisiones mediante votación o reglas.
- Auditoría de registros históricos: reejecutar el clasificador sobre logs de conversaciones permite señalar *prompts* sospechosos a posteriori, dado el bajo coste de inferencia.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card solo declara el objetivo de calibración (≤1 falso positivo por 1000 entradas honestas) y la latencia de inferencia (mediana ~26 ms en 4 núcleos, entrada única, truncado a 256 tokens).

## Requisitos de hardware
- VRAM estimada: no se dispone de cifras publicadas. Con 114 M de parámetros en safetensors, el peso en memoria ronda los 0,5 GB en precisión completa (FP32) y aproximadamente 0,25 GB en FP16, sin contar el overhead del framework.
- GPU recomendadas: no disponible en la documentación.
- Cabe en GPU de consumo: sí, por tamaño (114 M de parámetros), de forma que cualquier GPU con al menos ~1 GB de VRAM libre puede alojarlo; no obstante, no se especifican modelos concretos.
- Opciones de despliegue: se documenta explícitamente la ejecución en CPU con entrada única y truncado a 256 tokens; no se mencionan vLLM, llama.cpp, Ollama, TGI ni otras opciones.
- Latencia y throughput: mediana de ~26 ms por petición en una máquina de 4 núcleos; no se detalla el throughput agregado ni la latencia en GPU.

## Comparativa con modelos similares
No disponible. La información proporcionada no incluye resultados de otros detectores de *prompt injection* comparables ni métricas del propio modelo que permitan establecer una comparación cuantitativa.

## Limitaciones y advertencias
- Truncado a 256 tokens: cualquier intento de inyección colocado más allá de esa longitud no será evaluado por el modelo.
- Modelo entrenado únicamente sobre los conjuntos citados (`fx-fast-guard` dev split y cuatro datasets públicos); puede no generalizar bien a dominios, idiomas o formatos de ataque distintos de los vistos.
- Los idiomas efectivamente soportados no se documentan en los metadatos, pese a usar una base multilingüe como punto de partida.
- Calibración orientada a la baja tasa de falsos positivos (≤1 por 1000 honests); se desconoce la tasa de falsos negativos asociada, por lo que puede dejar pasar inyecciones parecidas a entradas legítimas.
- Licencia no declarada: no se puede confirmar la viabilidad de uso comercial o redistribución sin consultar con el autor.
- Repositorio con 0 descargas y 0 likes y publicado en la cuenta `hf-index-slots`, sin pipeline declarado; es un artefacto reciente y sin trayectoria de uso público.
- No es un sistema completo de seguridad: debe combinarse con políticas de validación de salida, saneamiento de entradas y controles de permisos en las herramientas.
- Riesgo de *bypass* por adversarios informados del umbral fijo de 0,5 y del sesgo -1,5 aplicado al logit de `INJECTION`.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/hf-index-slots/fast-guard-rd8b8fcd8
- Modelo base: https://huggingface.co/sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2
- Dataset `deepset/prompt-injections`: https://huggingface.co/datasets/deepset/prompt-injections
- Dataset `xTRam1/safe-guard-prompt-injection`: https://huggingface.co/datasets/xTRam1/safe-guard-prompt-injection
- Dataset `S-Labs/prompt-injection-dataset`: https://huggingface.co/datasets/S-Labs/prompt-injection-dataset
- Dataset `yanismiraoui/prompt_injections`: https://huggingface.co/datasets/yanismiraoui/prompt_injections
