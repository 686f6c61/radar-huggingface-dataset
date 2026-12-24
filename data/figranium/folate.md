# figranium/folate

## Resumen

Folate es un modelo de reranking de elementos DOM disenado para automatizacion de navegadores y agentes web. Lo desarrolla figranium y se construye afinando `google/electra-base-discriminator` como cross-encoder discriminativo sobre el split de entrenamiento de `osunlp/Mind2Web`, un dataset de acciones de agentes web reales. El resultado se exporta a ONNX y se cuantiza dinamicamente a INT8 (QUInt8), con un tamano en disco de aproximadamente 107 MB.

El modelo resuelve un problema concreto: dada una instruccion en lenguaje natural (por ejemplo, "click Search Flights button") y una lista de elementos interactivos extraidos del HTML, devuelve una probabilidad calibrada de relevancia para cada candidato junto con un selector CSS o XPath. Funciona como motor de grounding sin alucinacion para acciones de un solo paso (`click`, `type`, `select`, `hover`) en entornos con recursos limitados: portatiles, Apple Silicon o contenedores solo de CPU.

Su relevancia actual radica en que permite ejecutar agentes de navegador con menos de 2 GB de huella total junto a un navegador headless, usando unicamente `onnxruntime` y `tokenizers` en inferencia, sin necesidad de PyTorch ni `transformers`. La arquitectura es un transformer ELECTRA base (12 capas, 768 de dimension oculta, 12 cabezas de atencion) con una ventana de 96 tokens WordPiece.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ELECTRA base (`ElectraForSequenceClassification`, 12 capas, 768 hidden size, 12 cabezas, `num_labels=1`) |
| Parametros totales | no disponible de forma explicita; backbone `google/electra-base-discriminator` (aproximadamente 110 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 96 tokens WordPiece (truncado y rellenado) |
| Tipos de cuantizacion | INT8 dinamica QUInt8 (`model_quantized.onnx`) y FP32 (`folate-base`, safetensors) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 17) y safetensors (checkpoint float32) |

## Arquitectura y entrenamiento

Folate parte de `google/electra-base-discriminator` y se configura como clasificador de secuencia con una sola etiqueta logit, que se transforma en probabilidad mediante sigmoide. La entrada es un par (consulta de accion, elemento DOM serializado). Cada elemento se serializa con `lxml.html` en una cadena estructurada de hasta 96 tokens que incluye el nombre de etiqueta en minusculas, hasta diez atributos HTML de alta senal (`id`, `name`, `type`, `role`, `aria-label`, `placeholder`, `title`, `alt`, `href`, `data-testid`), el texto interno normalizado (limitado a 80 caracteres) y la etiqueta `[PARENT]` inmediata.

El entrenamiento se realiza sobre el split de entrenamiento de `osunlp/Mind2Web`, convirtiendo cada paso de accion en pares binarios (consulta, elemento serializado). Cada positivo se empareja con hasta 7 candidatos negativos muestreados del mismo estado de pagina, con una particion 90/10 entre entrenamiento y validacion. Las descripciones de accion se normalizan eliminando marcadores sintacticos entre corchetes. No se documenta en la informacion disponible el uso de RLHF ni DPO. El export a ONNX se hace en FP32 con `opset_version=17` y ejes dinamicos de batch y secuencia, seguido de cuantizacion dinamica con `onnxruntime.quantization.quantize_dynamic` (`QuantType.QUInt8`).

## Capacidades

- Clasificacion zero-shot de elementos DOM: asigna una probabilidad de relevancia (0.0 a 1.0) a cada candidato interactivo para una instruccion en lenguaje natural.
- Resolucion de selectores: devuelve un selector CSS o XPath garantizado a existir en el DOM de origen, ordenado por relevancia decreciente.
- Grounding de acciones de un solo paso: `click`, `type`, `select` y `hover`.
- Extraccion de candidatos interactivos: etiquetas `<a>`, ``, ``, ``, ``, roles ARIA interactivos y elementos con `onclick` o `tabindex`.
- Inferencia solo en CPU mediante `onnxruntime` y `tokenizers`, sin dependencias de PyTorch ni `transformers`.
- Tuberia de dos etapas integrada en `FolateSelectorFinder`: prefiltrado lexico rapido (`max_candidates=48`) seguido de mini-batching (`batch_size=16`) sobre `CPUExecutionProvider`.
- Soporte exclusivo de ingles en las instrucciones de accion.
- No implementa tool calling generativo ni razonamiento multi-paso: es un ranker discriminativo, no un modelo generador.

## Casos de uso

- Agentes de navegador en portatiles y dispositivos Apple Silicon: el modelo opera con 180-250 MB de RAM en runtime y menos de 2 GB totales junto a un navegador headless, lo que permite ejecutar automatizacion web en equipos sin GPU dedicada.
- Automatizacion de formularios web: dada una instruccion como "type product name in search box", el modelo identifica el `` correcto y devuelve su selector para que el orquestador inyecte el texto, evitando heuristicas fragiles basadas en XPath fijos.
- Testing de regresion de interfaces: integrado en pipelines de CI, el modelo puede localizar botones y campos por descripcion semantica tras cambios de maquetacion, reduciendo el mantenimiento de selectores manuales.
- Rellenado de formularios administrativos y de compras: la serializacion incluye `name`, `type`, `aria-label` y `data-testid`, atributos que suelen identificar campos de forma univoca en aplicaciones empresariales.
- Scraping guiado por intencion en entornos CPU-only: contenedores sin GPU pueden ejecutar el ranker con `onnxruntime` y `tokenizers`, sin necesidad de instalar PyTorch.
- Asistente de accesibilidad o automatizacion personal: el modelo puede mapear ordenes habladas o escritas a elementos concretos de una pagina cargada, habilitando automatizacion de tareas repetitivas de navegacion.
- Componente de grounding en arquitecturas de agentes mas grandes: sirve como modulo de seleccion de elemento antes de un modelo generador que decide la accion de alto nivel, reduciendo el coste computacional frente a pasar el HTML completo a un LLM.

## Benchmarks y rendimiento

Evaluacion declarada por el autor sobre el dataset externo Web UI Grounding Core Sample (revision `6f6be50b7b72`), con 100 pasos de accion, 100 URLs unicas, 10 dominios y 2.573 pares candidatos. Metricas con INT8 ONNX en CPU:

| Metrica | Valor |
|---|---|
| Top-1 Accuracy (%) | 93 |
| Top-3 Accuracy (%) | 100 |
| MRR | 0.965 |

La tabla comparativa de la model card incluye un metodo baseline llamado "Keyword overlap", pero los valores completos de esa fila no estan disponibles en la informacion proporcionada. Los resultados del model-index estan marcados como no verificados (`verified: false`).

## Requisitos de hardware

- VRAM para inferencia: no aplica en el modelo cuantizado, que ejecuta en CPU. Consumo de RAM en runtime: 180-250 MB con `model_quantized.onnx`.
- Checkpoint FP32 (`folate-base`): aproximadamente 418 MB en disco y 1.4+ GB de RAM con PyTorch.
- Huella total recomendada: menos de 2 GB junto a un navegador headless.
- GPU: no requerida. El modelo cuantizado esta pensado para `CPUExecutionProvider`. No se documentan requisitos de GPU ni recomendaciones de modelos como A100, H100 o RTX 4090.
- Consumer GPU: no es necesaria; el modelo cabe sobradamente en cualquier CPU moderna y en Apple Silicon.
- Opciones de despliegue: `onnxruntime` con `tokenizers` (runtime principal). El checkpoint safetensors puede cargarse con PyTorch o `transformers`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, ya que el modelo es un cross-encoder ONNX y no un modelo generativo.
- Latencia y throughput: no disponibles de forma numerica; la model card indica que usa planificacion de memoria cache-friendly con `batch_size=16` y prefiltrado lexico de hasta 48 candidatos, sin cifras concretas publicadas.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparativas detalladas con modelos alternativos de grounding DOM. El baseline "Keyword overlap" aparece en la tabla de evaluacion, pero sus valores no estan disponibles. Modelos como `osunlp/Mind2Web`-based rankers o cross-encoders de recuperacion no constan en los datos proporcionados.

| Modelo | Parametros | Contexto | Top-1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| folate | APPROX 110 M (ELECTRA base) | 96 tokens | 93 % | Apache 2.0 | ONNX + safetensors |
| Keyword overlap (baseline) | no aplica | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos: al estar entrenado con `osunlp/Mind2Web`, el comportamiento puede degradarse en dominios web poco representados en ese dataset (sitios corporativos privados, intranets o aplicaciones SPA con DOM altamente dinamico).
- Alucinacion: el modelo es discriminativo y devuelve selectores existentes en el DOM de origen, por lo que el riesgo de salida inventada es bajo; sin embargo, puede seleccionar un elemento semantico erroneo si la instruccion es ambigua.
- Idioma: solo ingles en las instrucciones de accion.
- Longitud de contexto limitada a 96 tokens, lo cual restringe la informacion disponible por elemento y puede perder senal en paginas con atributos muy largos o texto interno extenso.
- Acciones de un solo paso: no gestiona razonamiento multi-paso ni planificacion de secuencias de acciones.
- Resultados de benchmarks marcados como no verificados (`verified: false`) en el model-index, por lo que conviene reproducirlos en el dominio de despliegue.
- Licencia Apache 2.0: permite uso comercial con atribucion y cumplimiento de los terminos; los datos de entrenamiento (Mind2Web) tienen sus propias condiciones, que deben revisarse.
- Uso en produccion: la cuantizacion dinamica INT8 puede introducir diferencias menores de precision respecto al checkpoint FP32; conviene validar la precision en el conjunto real de paginas objetivo.
- Extractor de candidatos limitado a un conjunto de atributos y etiquetas predefinidas; elementos interactivos implementados con componentes personalizados o shadow DOM pueden quedar fuera del conjunto candidato.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/figranium/folate
- Demo: https://huggingface.co/spaces/figranium/folate-demo
- PyPI: https://pypi.org/project/folate/
- Repositorio GitHub: https://github.com/figranium/folate
- Licencia Apache 2.0: https://github.com/figranium/folate/blob/main/LICENSE
- Backbone: https://huggingface.co/google/electra-base-discriminator
- Dataset de entrenamiento: https://huggingface.co/datasets/osunlp/Mind2Web
- Dataset de evaluacion: https://huggingface.co/datasets/DattoResearch/web-ui-grounding-core-sample
