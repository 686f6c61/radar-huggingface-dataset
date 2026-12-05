# bac2qh/Qwen-MT-Lumen-MLX-8bit

## Resumen

Qwen-MT-Lumen-MLX-8bit es una conversión no oficial al formato MLX con cuantización de 8 bits del modelo de traducción ATH-MaaS/Qwen-MT-Lumen, un transformer de 14.770 millones de parámetros construido sobre la arquitectura Qwen3. Lo publica el usuario bac2qh y está pensado para ejecutarse en hardware de Apple Silicon mediante la librería MLX. El modelo original forma parte de la propuesta Lumen para la campaña WMT26, centrada en traducción automática de alta calidad.

El modelo resuelve el problema de la traducción automática multilingüe con un enfoque de prompt estructurado: recibe un texto fuente, un idioma destino y un bloque de directrices (guidelines) que condicionan el registro y el estilo de la traducción. La conversión reduce el peso original en BF16 (unos 29,5 GB) hasta aproximadamente 15,7 GB gracias a una cuantización afín de 8 bits con tamaño de grupo 64, lo que equivale a unos 8,5 bits por peso.

Es relevante ahora porque permite desplegar un modelo de traducción de casi 15.000 millones de parámetros en equipos con memoria unificada de Apple, algo inviable con los pesos originales en BF16. Conviene subrayar que esta build contiene únicamente el modelo: los resultados de WMT26 del equipo original procedían de un pipeline de decodificación completo con división estructurada del texto, comprobaciones de reglas y reintentos, que aquí no se incluye.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3) |
| Parametros totales | 14.769.617.920 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4.096 tokens (prompt más salida) |
| Tipos de cuantizacion | 8 bits afín, tamaño de grupo 64 (unos 8,5 bits por peso) |
| Idiomas soportados | 23 direcciones de traducción, la mayoría desde inglés; chino a inglés no incluida |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (librería mlx) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de la familia Qwen3 con 14,77 mil millones de parámetros. La model card de esta conversión no detalla la composición del dataset de entrenamiento, el número de tokens vistos, ni si se aplicaron fases de RLHF o DPO; esa información correspondería a la model card del modelo original ATH-MaaS/Qwen-MT-Lumen, que no se incluye en la información disponible. Tampoco se especifica si emplea atención lineal, decodificación especulativa u otras innovaciones de inferencia.

La conversión se realizó una sola vez con mlx-lm 0.31.1 mediante el comando de conversión con cuantización de 8 bits y grupo 64, partiendo de la revisión 3bf800fcf95d8ae7e58c6f2221fd1e100d9dfca8 del repositorio original, carpeta model_shards. Se introdujo un único cambio de configuración: el config.json original declara rope_theta dentro de rope_parameters (esquema de transformers 5.x), mientras que el código qwen3 de mlx-lm 0.31.1 lee rope_theta en el nivel superior, por lo que esta build añade "rope_theta": 10000 con el valor tomado de rope_parameters. No se modificó nada más. La plantilla de chat es la del modelo original, con formato Human/Assistant.

## Capacidades

- Traducción automática en 23 direcciones, la mayoría con el inglés como idioma de origen.
- Control de estilo y registro mediante un bloque de directrices (guidelines) que se inyecta en el prompt.
- Procesamiento de texto fuente con estructura, ya que el prompt separa explícitamente directrices y texto a traducir.
- Decodificación greedy recomendada por el autor de la conversión para reproducir el comportamiento esperado.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe limitada a las direcciones listadas en la model card original; el par chino a inglés no está entre ellas.

## Casos de uso

- Traducción de documentación técnica al inglés: el modelo acepta directrices que fijan terminología y registro, lo que permite mantener coherencia en glosarios de productos y API a lo largo de un lote de ficheros.
- Localización de interfaces de usuario: con contexto de 4.096 tokens se pueden traducir cadenas agrupadas por pantalla, inyectando directrices de longitud y tono para respetar restricciones de espacio.
- Traducción de artículos y notas de prensa: el bloque de guidelines permite ajustar el estilo formal o divulgativo según el medio de destino, y la decodificación greedy aporta reproducibilidad entre ejecuciones.
- Preprocesado multilingüe para pipelines de datos: traducción por lotes de corpus hacia inglés como paso previo a tareas de clasificación o extracción de información.
- Traducción asistida en escritorio sobre Apple Silicon: al ejecutarse con MLX en memoria unificada, encaja en flujos locales sin depender de servicios en la nube, útil para contenido sensible que no debe salir del equipo.
- Evaluación e investigación en traducción automática: sirve como punto de partida reproducible para comparar variantes de prompt y directrices sobre las mismas 23 direcciones, aunque sin el pipeline de postproceso del equipo original.
- Generación de subtítulos y textos cortos: con salidas de pocos cientos de tokens y contexto suficiente para el diálogo de un clip, la latencia en hardware Apple resulta manejable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card de esta conversión no incluye métricas (BLEU, COMET, MMLU u otras) y remite a los resultados de WMT26 del equipo original, que se obtuvieron con un pipeline de decodificación completo no incluido en esta build.

## Requisitos de hardware

- VRAM o memoria unificada estimada: unos 15,7 GB para los pesos en 8 bits, más overhead de contexto y caché KV; en la práctica conviene disponer de 18-20 GB libres.
- Hardware objetivo: Apple Silicon con memoria unificada suficiente; la librería MLX está diseñada para chips M-series.
- Equipos viables: Mac con chip M1/M2/M3/M4 Pro, Max o Ultra con 24 GB o más de memoria unificada; los modelos base con 16 GB quedan al límite.
- GPU NVIDIA: no es el objetivo de esta build; para CUDA habría que usar los pesos originales en BF16 o generar una cuantización GGUF/AWQ a partir del modelo base.
- Despliegue: mlx-lm (load y generate) es la vía documentada; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen-MT-Lumen-MLX-8bit | 14,77 mil millones | 4.096 | MLX safetensors 8 bits | Apache 2.0 | Conversión no oficial, solo Apple Silicon |
| ATH-MaaS/Qwen-MT-Lumen (original) | 14,8 mil millones | 4.096 | BF16, unos 29,5 GB | Apache 2.0 (declarada, sin fichero LICENSE en el repo) | Pesos de referencia; requiere más memoria |
| Otros modelos de traducción de la familia Qwen | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la información proporcionada |

No se dispone de información suficiente para comparar rendimiento (BLEU, COMET) con alternativas de la misma categoría.

## Limitaciones y advertencias

- Conversión no oficial: no ha sido revisada ni respaldada por los autores del modelo original; el comportamiento puede diferir del BF16 de referencia.
- Solo modelo: no incluye el pipeline de decodificación del equipo de WMT26 (división estructurada, comprobaciones de reglas, reintentos), por lo que los resultados no serán equivalentes a los publicados.
- Contexto muy corto: 4.096 tokens para prompt más salida limita la traducción de documentos largos a fragmentos.
- Cobertura de idiomas restringida a 23 direcciones, mayoritariamente desde inglés; el par chino a inglés no está soportado.
- Riesgo de alucinación y de deriva de estilo fuera de las directrices, especialmente con textos ambiguos o muy técnicos.
- Sesgos: no se documentan análisis de sesgo en la información disponible; al ser un modelo de traducción, puede reproducir sesgos presentes en los corpus de entrenamiento del modelo base.
- Licencia Apache 2.0 declarada por el modelo original, pero el repositorio original no incluye fichero de licencia; conviene verificar los términos antes de un uso comercial en producción.
- Dependencia de la versión de mlx-lm: el cambio manual de rope_theta sugiere posibles incompatibilidades con futuras versiones de la librería.
- No apto para tareas fuera de traducción: no se documentan capacidades de código, matemáticas, tool calling ni agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bac2qh/Qwen-MT-Lumen-MLX-8bit
- Modelo base: https://huggingface.co/ATH-MaaS/Qwen-MT-Lumen
- Revisión del modelo base usada: https://huggingface.co/ATH-MaaS/Qwen-MT-Lumen/tree/3bf800fcf95d8ae7e58c6f2221fd1e100d9dfca8
- Librería MLX: https://github.com/ml-explore/mlx
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
