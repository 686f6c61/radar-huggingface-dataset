# empiriolabsai/code-language-id

## Resumen

Code Language ID es un clasificador de lenguaje de programación para ficheros fuente, fragmentos de código, marcado y ficheros de configuración, desarrollado por EmpirioLabs AI. Se trata de un fine-tuning de `jhu-clsp/mmBERT-base` (arquitectura ModernBERT) con 307.549.465 parámetros, orientado a una tarea de clasificación de texto en 25 etiquetas y con una ventana de hasta 8.192 tokens, incluyendo tokens especiales.

El modelo resuelve la identificación del lenguaje sin depender de la extensión ni del nombre del fichero, lo que resulta útil en pipelines de análisis estático, indexación de repositorios, resaltado de sintaxis y enrutado de ficheros para revisión. Su rasgo diferencial es el contexto largo: frente a aproximaciones que solo leen los primeros 512 tokens o unos pocos kilobytes de los extremos, Code Language ID puede localizar código situado en el centro de documentos extensos rodeados de prosa.

La relevancia actual radica en que publica resultados comparativos frente a Magika 1.0.3, CodeBERTa y Philomath, con una macro F1 del 98,44 % en ficheros completos, 89,77 % en fragmentos y 98,00 % en ficheros "enterrados" en texto. Se distribuye con licencia Apache 2.0 y en formatos safetensors y ONNX (FP32 e INT8), además de soporte para transformers.js.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (base: jhu-clsp/mmBERT-base) |
| Parametros totales | 307.549.465 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (incluyendo tokens especiales) |
| Tipos de cuantizacion | FP32 (ONNX) e INT8 (ONNX cuantizado); en transformers.js se usa `dtype: "q8"` |
| Idiomas soportados | `code` (etiqueta del Hub); 25 lenguajes de programación, marcado y configuración |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y ONNX (`onnx/model.onnx`, `onnx/model_quantized.onnx`) |

Etiquetas de salida (en orden): `batchfile`, `c`, `cpp`, `csharp`, `css`, `dockerfile`, `go`, `haskell`, `html`, `java`, `javascript`, `lua`, `makefile`, `markdown`, `perl`, `php`, `powershell`, `python`, `ruby`, `rust`, `scala`, `shell`, `sql`, `tex`, `typescript`.

## Arquitectura y entrenamiento

El modelo parte de `jhu-clsp/mmBERT-base`, un encoder ModernBERT multilingüe de 307,5 millones de parámetros, y se ajusta como clasificador de secuencia con una cabeza que emite una distribución sobre 25 etiquetas. La arquitectura ModernBERT emplea atención con RoPE, alternancia de capas locales y globales y un diseño optimizado para contextos largos, lo que explica la ventana de 8.192 tokens.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; estos datos figuran como no disponibles. Sí se documenta la evaluación: 5.000 ficheros completos, 5.000 fragmentos interiores de 3 a 8 líneas (entre 40 y 280 caracteres) y 600 ficheros rodeados de prosa, con código situado después del token 2.048 y documentos de hasta 8.105 tokens. La consistencia entre backends se midió sobre 1.002 entradas: 100,00 % de coincidencia de la etiqueta top con PyTorch usando ONNX FP32 y 99,30 % con ONNX INT8.

## Capacidades

- Clasificación de lenguaje de programación en 25 etiquetas, con salida de distribución de probabilidad (softmax sobre logits).
- Identificación sin extensión ni nombre de fichero, a partir únicamente del contenido.
- Procesamiento de contexto largo de hasta 8.192 tokens, lo que permite detectar código embebido en documentos extensos.
- Cobertura de lenguajes compilados, interpretados, de marcado y de configuración: C, C++, C#, Go, Haskell, Java, JavaScript, TypeScript, Lua, Perl, PHP, PowerShell, Python, Ruby, Rust, Scala, Shell, SQL, Batchfile, CSS, HTML, Markdown, Dockerfile, Makefile y TeX.
- Ejecución en Python vía `transformers` (pipeline `text-classification`), en JavaScript vía `@huggingface/transformers` y en ONNX Runtime con `input_ids` y `attention_mask` int64.
- Compatibilidad con Text Embeddings Inference y endpoints compatibles según los tags del Hub.
- No dispone de generación de texto, tool calling, capacidades de agente, visión ni audio: es un modelo exclusivamente discriminativo.

## Casos de uso

- Resaltado de sintaxis en editores y visores web: el modelo clasifica el contenido de un fichero o fragmento pegado y devuelve la etiqueta de lenguaje para seleccionar el modo de resaltado, sin depender de la extensión.
- Enrutado de ficheros en pipelines de revisión de código: en un repositorio con extensiones ausentes o incorrectas, se usa la predicción para decidir qué linter, analizador estático o revisor asignar a cada fichero.
- Indexación y búsqueda en repositorios: al catalogar código de terceros, la etiqueta de lenguaje permite filtrar y agrupar por tecnología antes de construir índices de búsqueda o embeddings de código.
- Detección de código en documentación técnica: gracias a la ventana de 8.192 tokens, puede localizar bloques de código dentro de manuales, informes o ficheros Markdown extensos donde el código aparece tras miles de tokens de prosa.
- Clasificación de fragmentos en herramientas de análisis de snippets: con fragmentos de 3 a 8 líneas (40 a 280 caracteres) obtiene una macro F1 del 89,77 %, adecuada para etiquetar fragmentos extraídos de foros, incidencias o chats.
- Ejecución en navegador o en el borde: la variante ONNX INT8 (369,4 MB) y el soporte de transformers.js permiten clasificar código en cliente sin enviar el contenido a un servidor.
- Filtrado previo en pipelines de seguridad o cumplimiento: para decidir qué ficheros requieren inspección según su lenguaje (por ejemplo, separar scripts de shell o PowerShell de ficheros de configuración).

## Benchmarks y rendimiento

Macro F1 con igual peso por lenguaje, medido por EmpirioLabs AI el 2026-12-20. Cada par de columnas compara Code Language ID con el modelo indicado sobre las mismas entradas.

| Comparación | Lenguajes | Ficheros, Ours | Ficheros, otro | Fragmentos, Ours | Fragmentos, otro | Enterrados, Ours | Enterrados, otro |
|---|---:|---:|---:|---:|---:|---:|---:|
| Magika 1.0.3 | 25 | 98,44 % | 95,45 % | 89,77 % | 66,68 % | 98,00 % | 0,00 % |
| CodeBERTa | 6 | 99,36 % | 95,27 % | 93,87 % | 85,34 % | 98,13 % | 4,76 % |
| Philomath | 14 | 98,92 % | 91,41 % | 90,38 % | 72,02 % | 98,31 % | 0,38 % |

Notas sobre la evaluación publicada:

- Magika cubre el conjunto completo de 25 etiquetas; CodeBERTa comparte `go`, `java`, `javascript`, `php`, `python` y `ruby`; Philomath comparte `c`, `cpp`, `csharp`, `go`, `java`, `javascript`, `lua`, `perl`, `php`, `powershell`, `python`, `ruby`, `rust` y `scala`. Una respuesta fuera del conjunto compartido cuenta como fallo.
- La prueba de ficheros enterrados sitúa el código después del token 2.048, con documentos de hasta 8.105 tokens. CodeBERTa y Philomath leen los primeros 512 tokens y Magika 1.024 bytes de cada extremo, de modo que ambos extremos contienen solo prosa. El autor advierte que esta prueba aísla el acceso al centro del documento y no representa la detección ordinaria de ficheros.
- La F1 individual más baja en ficheros completos fue del 94,58 %.
- Paridad de backend: sobre 1.002 entradas, la etiqueta top coincide con PyTorch en el 100,00 % con ONNX FP32 y en el 99,30 % con ONNX INT8.

## Requisitos de hardware

- Inferencia en CPU: viable para un encoder de 307,5 millones de parámetros; la variante ONNX INT8 de 369,4 MB es la opción más ligera en memoria y disco.
- VRAM estimada: no disponible de forma explícita en la documentación. Como referencia por tamaño de pesos, FP32 ronda 1,2 GB (el fichero ONNX FP32 mide 1.230,8 MB) e INT8 ronda 0,37 GB; a ello hay que sumar activaciones y memoria del runtime, especialmente con secuencias de hasta 8.192 tokens.
- GPU recomendadas: no se especifican en la información disponible. Por tamaño, cualquier GPU con 2-4 GB de VRAM libre es suficiente para FP32 en lotes pequeños; para lotes grandes con contexto completo conviene una GPU de datacenter (A100, H100) o una consumer de gama alta (RTX 4090).
- Cabe en GPU consumer: sí, por tamaño de pesos; el factor limitante es la longitud de secuencia y el tamaño de lote.
- Opciones de despliegue: `transformers` (pipeline `text-classification`), ONNX Runtime, `@huggingface/transformers` (transformers.js) y Text Embeddings Inference, según los tags del Hub.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Etiquetas | Macro F1 ficheros | Macro F1 fragmentos | Macro F1 enterrados | Licencia |
|---|---|---:|---:|---:|---:|---:|---|
| Code Language ID (EmpirioLabs AI) | 307,5 M | 8.192 tokens | 25 | 98,44 % | 89,77 % | 98,00 % | Apache 2.0 |
| Magika 1.0.3 | no disponible | 1.024 bytes por extremo | 25 | 95,45 % | 66,68 % | 0,00 % | no disponible |
| CodeBERTa (huggingface) | no disponible | 512 tokens | 6 | 95,27 % | 85,34 % | 4,76 % | no disponible |
| Philomath | no disponible | 512 tokens | 14 | 91,41 % | 72,02 % | 0,38 % | no disponible |

Las cifras de los competidores proceden de la evaluación publicada por EmpirioLabs AI y se refieren únicamente al subconjunto de etiquetas compartido con cada modelo. Los parámetros y licencias de los modelos comparados no figuran en la información disponible.

## Limitaciones y advertencias

- Los documentos con varios lenguajes mezclados, los fragmentos muy cortos y los lenguajes sintácticamente parecidos pueden resultar ambiguos.
- El modelo devuelve siempre una de las 25 etiquetas, incluso para texto plano o lenguajes no soportados; no existe una clase "desconocido".
- Para documentos largos se recomienda dividir en secciones y comprobar predicciones contradictorias entre secciones.
- La prueba de ficheros enterrados es un escenario artificial que aísla el acceso al centro del documento y no debe tomarse como rendimiento esperado en detección ordinaria.
- Los benchmarks publicados han sido medidos por el propio autor del modelo; no se han localizado evaluaciones independientes en la información disponible.
- Sesgos concretos por lenguaje o dominio: no disponibles en la documentación.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de etiqueta incorrecta con alta confianza en entradas ambiguas.
- Licencia Apache 2.0: permite uso comercial, modificación y redistribución con atribución; deben conservarse los ficheros LICENSE y NOTICE.
- El repositorio ocupa 2,8 GB, por lo que conviene descargar solo los ficheros necesarios (por ejemplo, la variante ONNX INT8) en entornos con espacio limitado.
- El modelo no genera texto ni ejecuta herramientas; cualquier expectativa de uso como asistente o agente queda fuera de su alcance.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/empiriolabsai/code-language-id
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Licencia: https://huggingface.co/empiriolabsai/code-language-id/blob/main/LICENSE
- NOTICE: https://huggingface.co/empiriolabsai/code-language-id/blob/main/NOTICE
- Web de EmpirioLabs AI: https://empiriolabs.ai
- Plataforma: https://platform.empiriolabs.ai
- Documentación: https://docs.empiriolabs.ai
- Organización en Hugging Face: https://huggingface.co/empiriolabsai
- Discord: https://discord.gg/bM52azW4ZD
- Magika 1.0.3 (comparado): https://pypi.org/project/magika/1.0.3/
- CodeBERTa language-id (comparado): https://huggingface.co/huggingface/CodeBERTa-language-id
- Philomath programming-language-identification (comparado): https://huggingface.co/philomath-1209/programming-language-identification
- Imagen de resultados: https://media.empiriolabs.ai/assets/hf/code-language-id/v1/results.png
