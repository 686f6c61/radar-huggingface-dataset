# DatologyAI/luxical-two-code-langid

## Resumen

Luxical-Two Code Language Classifier es un modelo de clasificacion de texto especializado en identificar el lenguaje de programacion de fragmentos de codigo fuente y texto tecnico. Lo desarrolla DatologyAI, empresa centrada en curacion y seleccion de datos para entrenamiento de modelos, y se presenta como un fine-tuning del modelo base DatologyAI/luxical-two con una cabeza MLP de dos capas ReLU (256 -> 384 -> 384 -> 101) para producir 101 clases de salida.

El modelo resuelve un problema concreto y recurrente en pipelines de procesamiento de datos a gran escala: dado un fragmento de codigo, determinar a que lenguaje pertenece entre un conjunto de 100 lenguajes mas una clase catch-all `others`. A diferencia de clasificadores basados en heuristicas o expresiones regulares, emplea representaciones aprendidas del modelo base, lo que permite manejar fragmentos cortos, ambiguos o con mezcla de sintaxis.

Con 518 millones de parametros, licencia Apache 2.0 y un diseno CPU-friendly, esta pensado para integrarse en procesos de filtrado y etiquetado de datasets masivos donde el coste por inferencia y la ausencia de GPU son factores criticos. Su relevancia actual radica en que la curacion de datos de codigo es una etapa clave en la construccion de modelos de generacion de codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (modelo base Luxical-Two) con cabeza MLP de 2 capas ReLU (256 -> 384 -> 384 -> 101) |
| Parametros totales | 518.068.762 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (clasifica lenguajes de programacion, no idiomas naturales) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Clases de salida | 101 (100 lenguajes de programacion + `others`) |
| Modelo base | DatologyAI/luxical-two |
| Tamano del repo | 2.1 GB |
| Requisito de codigo | `trust_remote_code=True` y `luxical>=2.0.0` |
| Plataformas soportadas | CPython 3.11-3.13 en macOS y Linux |

## Arquitectura y entrenamiento

El modelo parte de DatologyAI/luxical-two, un encoder transformer de aproximadamente 518 millones de parametros, sobre el que se anade una cabeza de clasificacion MLP con dos capas ReLU y una proyeccion final a 101 clases. El proceso es un fine-tuning supervisado para la tarea de identificacion de lenguaje de programacion, no un entrenamiento desde cero.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO (no aplicables en principio a una tarea de clasificacion). Tampoco se especifican innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. La innovacion principal declarada es el enfoque CPU-friendly, que hace viable el etiquetado de grandes volumenes de codigo sin acelerador hardware. La integracion requiere el paquete `luxical>=2.0.0` y `trust_remote_code=True`, lo que implica la ejecucion de codigo personalizado incluido en el repositorio.

## Capacidades

- Clasificacion de fragmentos de codigo fuente en 100 lenguajes de programacion mas una clase `others`.
- Prediccion de etiqueta de alta confianza con probabilidad asociada mediante el metodo `predict`.
- Prediccion top-k configurable (`top_k`) para obtener las k clases mas probables.
- Acceso a logits crudos a traves de la interfaz estandar `SequenceClassifierOutput` de transformers.
- Cobertura de lenguajes que abarca desde lenguajes generales (Python, Rust, Go, Java, C, C++, TypeScript) hasta lenguajes de dominio especifico (Solidity, VHDL, Verilog, GLSL), formatos de configuracion (YAML, TOML, JSON, Dockerfile, Makefile) y lenguajes de plantillas (Handlebars, Twig, Smarty, Pug, EJS).
- Clasificacion de texto tecnico y documentacion (markdown, asciidoc, restructuredtext, org, tex).
- Inferencia en CPU, sin necesidad de GPU.
- No soporta generacion de texto, tool calling, razonamiento multi-paso ni capacidades multimodales; es exclusivamente un clasificador.

## Casos de uso

- Curacion de datasets de codigo a gran escala: etiquetar por lenguaje millones de ficheros extraidos de repositorios publicos antes de entrenar un modelo de generacion de codigo, filtrando por lenguaje objetivo y descartando la clase `others`. Su naturaleza CPU-friendly permite paralelizar en clusters sin GPU.
- Construccion de mezclas de datos balanceadas: medir la distribucion de lenguajes en un corpus y ajustar los pesos de muestreo por lenguaje durante el preentrenamiento.
- Enrutamiento en pipelines de CI/CD: clasificar artefactos o snippets entrantes para dirigir cada fragmento al linter, formateador o analizador estatico correspondiente.
- Deteccion de contenido fuera de dominio: usar la clase `others` como senal para descartar fragmentos que no son codigo ni texto tecnico reconocible (prosa, binarios mal decodificados, ruido).
- Analisis de repositorios y telemetria de desarrollo: agregar estadisticas de composicion por lenguaje en una organizacion o en un marketplace de codigo.
- Preetiquetado para anotacion humana: generar etiquetas iniciales de lenguaje en un corpus que luego se revisa manualmente, reduciendo el coste de anotacion.
- Filtrado de datos para modelos especializados: aislar subconjuntos por lenguaje (por ejemplo, solo Rust o solo Solidity) para fine-tuning de modelos verticales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: al tratarse de un modelo de 518 millones de parametros en formato safetensors (repo de 2.1 GB), la inferencia en fp32 requiere aproximadamente 2 GB de memoria; en fp16 aproximadamente 1 GB. No se especifican cuantizaciones oficiales.
- Inferencia en CPU: el modelo se presenta explicitamente como CPU-friendly, por lo que el despliegue sin GPU es el escenario previsto.
- GPU recomendadas: no disponible en la informacion proporcionada; cualquier GPU consumer con al menos 2-4 GB de VRAM podria alojar el modelo en fp32, aunque no se documenta soporte GPU especifico.
- Cabria en GPUs consumer como RTX 3060, RTX 4060 o superiores, dado su tamano, si bien no se confirma en la model card.
- Opciones de despliegue: transformers con `AutoModelForSequenceClassification` y `trust_remote_code=True`; requiere el paquete `luxical>=2.0.0`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Restricciones de plataforma: solo CPython 3.11-3.13 en macOS y Linux.

## Comparativa con modelos similares

| Modelo | Parametros | Clases | Licencia | Enfoque |
|---|---|---|---|---|
| DatologyAI/luxical-two-code-langid | 518 M | 101 | Apache 2.0 | Clasificador neuronal CPU-friendly |
| Heuristicas / expresiones regulares (p. ej. linguist de GitHub) | n/a | variable | variable | Reglas y extensiones de fichero |
| Clasificadores basados en fastText | variable (tipicamente < 10 M) | variable | variable | Bolsa de n-gramas, muy rapido |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de Luxical-Two Code Language Classifier frente a alternativas como linguist o fastText. La comparativa se limita a caracteristicas estructurales.

## Limitaciones y advertencias

- Solo clasifica entre las 101 clases definidas; cualquier lenguaje no listado se asigna a `others`, lo que puede confundir lenguajes minoritarios con ruido.
- Fragmentos muy cortos o con sintaxis ambigua (por ejemplo, una sola linea de configuracion) pueden clasificarse de forma poco fiable.
- Requiere ejecutar codigo personalizado del repositorio (`trust_remote_code=True`), lo que implica un riesgo de seguridad si no se audita el codigo.
- Dependencia del paquete `luxical>=2.0.0` y de versiones concretas de Python (3.11-3.13) y sistemas operativos (macOS, Linux); no soporta Windows segun la model card.
- No se documentan sesgos especificos, pero al ser un clasificador entrenado sobre codigo de repositorios publicos puede reflejar desequilibrios en la representacion de ciertos lenguajes.
- Riesgo de alucinacion no aplicable en sentido estricto (no genera texto), pero si de predicciones erroneas con alta confianza.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base DatologyAI/luxical-two de forma independiente.
- No se especifican limitaciones de contexto ni de idioma natural.
- Ausencia de benchmarks publicados dificulta la evaluacion objetiva de su calidad frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DatologyAI/luxical-two-code-langid
- Modelo base: https://huggingface.co/DatologyAI/luxical-two
- Repositorio GitHub de Luxical: https://github.com/datologyai/luxical
- Logo del proyecto: https://cdn-uploads.huggingface.co/production/uploads/647a1010ffe1b559f5418534/8k96TNLkIUM7M1g6xCtMY.png
