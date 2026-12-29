# alperendemirciai/frameguard-xlmr-onnx

## Resumen

FrameGuard XLM-R (ONNX) es un modelo de clasificación de texto multietiqueta derivado de `FacebookAI/xlm-roberta-base`, creado por el usuario alperendemirciai como parte del proyecto de curso FrameGuard (METU CENG7811). Su tarea es predecir cuál de los 14 marcos informativos (frames) del Media Frames Corpus utiliza un párrafo o titular de noticia: economía, moralidad, seguridad y defensa, política, identidad cultural, etc. El modelo forma parte de una extensión de navegador que ejecuta la inferencia en local mediante transformers.js con cuantización de 8 bits.

Técnicamente es un ajuste fino de XLM-RoBERTa base (arquitectura transformer encoder, unos 278 millones de parámetros) configurado como clasificación multietiqueta de 14 logits, con salida por sigmoide en lugar de softmax. Se entrenó sobre datos en inglés, búlgaro, portugués y ruso de SemEval-2027 Task 9 y SemEval-2023 Task 3, aunque esta versión concreta (fold 0 de validación cruzada) está pensada y documentada solo para inglés. La versión publicada en la rama principal recorta el vocabulario de XLM-R de 250.002 a 47.164 piezas para reducir el tamaño de descarga (0,4 GB).

Es relevante ahora por su enfoque de despliegue: un modelo de análisis de encuadre periodístico empaquetado en ONNX de 8 bits y ejecutable íntegramente en el navegador del cliente, sin servidor. Las métricas absolutas son bajas (micro-F1 de 0,419 en inglés sobre 239 párrafos), por lo que debe entenderse como una herramienta exploratoria o de señal débil, no como un clasificador de producción fiable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base), cabeza de clasificación multietiqueta de 14 salidas |
| Parametros totales | Aproximadamente 278 millones (base `FacebookAI/xlm-roberta-base`; no confirmado explícitamente en la ficha) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens (truncado por párrafo); ventana nativa de XLM-R: 512 tokens |
| Tipos de cuantizacion | ONNX 8-bit (`dtype: "q8"` en transformers.js) |
| Idiomas soportados | Inglés (esta variante con vocabulario recortado); el ajuste fino empleó datos en EN, BG, PT y RU |
| Licencia | No disponible en la ficha; el modelo base XLM-RoBERTa es MIT y los datos de entrenamiento pertenecen a los organizadores de las tareas SemEval |
| Formato de pesos | ONNX (para transformers.js); el repositorio ocupa 0,4 GB |

## Arquitectura y entrenamiento

El modelo es un encoder transformer XLM-RoBERTa base con una cabeza de clasificación multietiqueta de 14 clases. La inferencia produce 14 logits y la decisión se toma con una sigmoide por etiqueta (nunca softmax); un umbral sin etiquetas positivas se interpreta como "sin marco". El protocolo de entrada es de un párrafo por inferencia, truncado a 256 tokens conservando el token final `</s>`, y los titulares se prefijan con `[TITLE] `.

El ajuste fino se realizó sobre los párrafos anotados con frames de SemEval-2027 Task 9 (inglés, búlgaro, portugués y ruso) y de SemEval-2023 Task 3. Esta publicación corresponde al pliegue 0 de validación cruzada, por lo que no ha visto los documentos de ese pliegue. La innovación práctica está en la compresión: el vocabulario se recorta de 250.002 a 47.164 piezas, conservando las que aparecen en noticias públicas en inglés (CNN/DailyMail, AG News), todos los caracteres individuales y los tokens especiales. Las palabras compuestas por piezas conservadas obtienen las mismas puntuaciones que con el vocabulario completo; el resto se trocea en subpiezas, lo que explica el aviso de uso solo en inglés. La cuantización a 8 bits altera la media de probabilidad en 0,0031 (micro-F1 pasa de 0,418 a 0,419).

## Capacidades

- Clasificación multietiqueta de texto periodístico en 14 marcos informativos (Economic, Morality, Crime and punishment, Security and defense, Political, Public opinion, entre otros).
- Procesamiento de titulares mediante prefijo `[TITLE] ` y de párrafos completos cortados a 256 tokens.
- Ejecución local en navegador mediante transformers.js con pesos ONNX cuantizados a 8 bits.
- Soporte multilingüe teórico por el ajuste fino (EN, BG, PT, RU), aunque esta variante del vocabulario está restringida a inglés.
- No dispone de tool calling, razonamiento multi-paso, capacidades de agente, visión ni audio; es un clasificador puro.
- Funciona con umbral configurable: ausencia de etiquetas positivas equivale a "sin marco".

## Casos de uso

- Análisis de encuadre en titulares de noticias: clasificar titulares en inglés de feeds públicos para detectar qué marcos predominan (seguridad, economía, política) y construir alertas editoriales básicas.
- Extensión de navegador para lectura crítica de noticias: al abrir un artículo, la extensión ejecuta inference ONNX local y muestra los frames plausibles de cada párrafo sin enviar contenido a servidores externos.
- Prototipos de investigación en comunicación política: obtener una señal inicial y muestreable de frames en corpus de noticias para orientar anotación humana posterior, aprovechando la ventaja de privacidad del procesamiento local.
- Clasificación de párrafos en pipelines ETL de medios: procesar boletines y archivos de agencias en inglés y etiquetar cada párrafo con uno o varios frames para indexación y búsqueda facetada.
- Filtrado y micro-marcado en herramientas de monitorización mediática: añadir etiquetas de encuadre a alertas de menciones repetidas (un mismo marco en muchos medios) como señal de encuadre coordinado.
- Demos educativas de clasificación multietiqueta: ilustrar la diferencia entre softmax y sigmoide por etiqueta, el efecto de truncar a 256 tokens y el impacto de la cuantización q8 en la salida de un transformer.
- Integración en aplicaciones offline/jamstack: usar transformers.js en una web estática para clasificar fragmentos de texto de usuarios sin infraestructura de servidor.

## Benchmarks y rendimiento

| Conjunto | Modelo | Micro-F1 (anotador oficial; "no frame" como clase 15) |
|---|---|---|
| Validación cruzada 5 pliegues, PyTorch, vocabulario completo, cinco modelos | FrameGuard XLM-R | EN 0,379 · BG 0,429 · PT 0,638 · RU 0,605 |
| Pliegue retenido (239 párrafos en inglés), archivo ONNX 8-bit | Este archivo | 0,419 |
| Pliegue retenido antes de la conversión a 8-bit | Este archivo | 0,418 (diferencia media absoluta de probabilidad 0,0031) |

## Requisitos de hardware

- Inferencia en navegador: no requiere GPU dedicada; transformers.js con ONNX q8 está pensada para CPU del cliente (WebAssembly) y el repositorio completo pesa 0,4 GB.
- VRAM estimada para ejecución en servidor: aproximadamente 0,3-0,5 GB en ONNX q8; alrededor de 1,1 GB en FP16 para un modelo XLM-R base completo (cálculo orientativo, no confirmado en la ficha).
- Cabe en cualquier GPU consumer para el modelo base en FP16 (RTX 3060 12 GB, RTX 4090, etc.); la versión q8 funciona incluso en CPU.
- Opciones de despliegue: transformers.js (diseño principal), runtime ONNX (onnxruntime-web o onnxruntime CPU), y conversión a PyTorch/safetensors desde el modelo base para vLLM o TGI si se reconstruye la cabeza de clasificación; llama.cpp no es aplicable al ser encoder.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FrameGuard XLM-R (este) | ~278 M (XLM-R base) | 256 tokens efectivos | Clasificación de 14 frames, multietiqueta | No disponible (base MIT) | Hugging Face, transformers.js/ONNX |
| FacebookAI/xlm-roberta-base | ~278 M | 512 tokens | Representaciones generales | MIT | Hugging Face |
| XLM-R multilingüe con vocabulario completo (commit `8ddd81c...` del mismo repo) | ~278 M | 512 tokens | Clasificación de 14 frames, multietiqueta | No disponible (base MIT) | Hugging Face (289 MB) |
| Otros modelos de detección de frames o propaganda ajustados sobre SemEval | No disponible | No disponible | Clasificación de texto | No disponible | No disponible |

No se han localizado en la información proporcionada otros modelos comparables publicados con la misma tarea y formato; la comparación cuantitativa entre ellos no está disponible.

## Limitaciones y advertencias

- Las puntuaciones son bajas en términos absolutos (micro-F1 de 0,419 en inglés), lo habitual en esta tarea: muchas predicciones son erróneas. No debe usarse para tomar decisiones sobre personas o medios.
- Las probabilidades no están calibradas; no interpretarlas como probabilidades fiables.
- Esta versión tiene el vocabulario recortado a inglés: las palabras no incluidas se trocean, degradando la calidad en otros idiomas. Para ingles es seguro; para BG, PT o RU hay que usar el commit con el vocabulario completo (289 MB).
- Entrenado sobre los temas y medios de las tareas compartidas; otras fuentes informativas, otros idiomas y otros géneros no están probados.
- Es el modelo del pliegue 0 de validación cruzada: no ha visto esos documentos, pero sus métricas de validación cruzada se refieren al procedimiento de cinco modelos, no a este archivo concreto.
- Licencia del modelo no especificada de forma explícita en la ficha; la licencia MIT del base no cubre necesariamente los datos de entrenamiento, que pertenecen a los organizadores de SemEval y no están en el repositorio.
- Es un modelo de curso (proyecto académico) con 0 descargas y 0 likes en el momento de la consulta: sin mantenimiento comunitario demostrado.
- No dispone de tool calling, agentes ni multimodelidad; cualquier flujo que requiera razonamiento deben construirse encima.
- La cuantización q8, aunque con impacto mínimo en micro-F1 (0,418 → 0,419), introduce diferencias de probabilidad de ~0,003 de media absoluta; revisar umbrales tras cuantizar.

## Enlaces

- Hugging Face: https://huggingface.co/alperendemirciai/frameguard-xlmr-onnx
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Commit con vocabulario completo: https://huggingface.co/alperendemirciai/frameguard-xlmr-onnx/commit/8ddd81c1a01cfc10ec0146c057ce23e046413187
- SemEval-2027 Task 9: no disponible en la información proporcionada
- SemEval-2023 Task 3: no disponible en la información proporcionada
- Repositorio de la extensión FrameGuard: no disponible en la información proporcionada
