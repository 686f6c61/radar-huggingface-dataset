# figranium/folate

## Resumen

Folate es un modelo discriminativo de tipo cross-encoder disenado especificamente para el "grounding" de elementos del DOM en tareas de automatizacion de navegador. Lo desarrolla el usuario figranium y parte de `google/electra-base-discriminator`, afinado sobre el split de entrenamiento de `osunlp/Mind2Web`. Su funcion no es generar texto, sino puntuar la relevancia de cada elemento interactivo de una pagina (botones, enlaces, campos de entrada) frente a una instruccion en lenguaje natural, devolviendo una probabilidad calibrada y un selector CSS o XPath resuelto.

La propuesta de valor es la eficiencia: el artefacto principal es un ONNX cuantizado dinamicamente a INT8 de aproximadamente 107 MB, con un consumo de RAM de en torno a 180-250 MB, pensado para convivir con un navegador headless en maquinas con menos de 2 GB de huella total. La inferencia se ejecuta unicamente con `onnxruntime` y `tokenizers`, sin necesidad de PyTorch ni de `transformers`.

Se trata de un modelo de 12 capas con 768 dimensiones ocultas y 12 cabezas de atencion, con una longitud de secuencia fija de 96 tokens WordPiece. Es relevante ahora porque los agentes de navegador necesitan un componente de localizacion de elementos rapido, determinista y sin alucinacion, que puede ejecutarse en CPU en portatiles y contenedores sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ElectraForSequenceClassification (transformer encoder, 12 capas, 768 hidden, 12 cabezas, num_labels=1) |
| Parametros totales | no disponible (backbone Electra-base, ~110 M en el checkpoint base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 96 tokens WordPiece (truncado y padding fijo) |
| Tipos de cuantizacion | INT8 dinamica (QUInt8) sobre ONNX; checkpoint base en float32 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX cuantizado (`model_quantized.onnx`, ~107 MB) y safetensors float32 (`folate-base`, ~418 MB) |

## Arquitectura y entrenamiento

Folate es un cross-encoder discriminativo construido sobre `google/electra-base-discriminator` con una cabeza de clasificacion de secuencia de una sola etiqueta. Cada par (consulta de accion, elemento serializado) se procesa conjuntamente y se reduce a un unico logit, sobre el que se aplica una sigmoide para obtener una probabilidad de relevancia calibrada entre 0 y 1. Los elementos candidatos se serializan en una cadena estructurada de hasta 96 tokens con etiquetas como `[TAG]`, `[TYPE]`, `[DATA-TESTID]`, `[TEXT]` y `[PARENT]`, incluyendo hasta 10 atributos HTML de alta senal y el texto interno normalizado (limitado a 80 caracteres).

El entrenamiento se realizo sobre el split de entrenamiento de `osunlp/Mind2Web`, convirtiendo cada paso de accion en pares binarios de clasificacion. Cada elemento positivo se emparejo con hasta 7 negativos muestreados del mismo estado de pagina, con una division 90/10 entre entrenamiento y validacion. No se menciona en la informacion disponible el uso de RLHF, DPO ni un recuento explicito de tokens de entrenamiento. La exportacion se hizo a ONNX en `opset_version=17` con ejes dinamicos de batch y secuencia, seguida de cuantizacion dinamica con `onnxruntime.quantization.quantize_dynamic`. La inferencia en produccion usa un pipeline de dos etapas: un prefiltrado lexico rapido (hasta 48 candidatos) seguido del ranking neuronal.

## Capacidades

- Grounding de elementos del DOM: dada una instruccion en lenguaje natural, puntua y ordena los elementos interactivos candidatos de la pagina.
- Clasificacion zero-shot de relevancia entre consulta y elemento serializado.
- Salida de selectores CSS o XPath garantizados como existentes en el DOM de origen.
- Soporte de acciones de un solo paso: `click`, `type`, `select` y `hover`.
- Extraccion de candidatos via `lxml` XPath sobre etiquetas interactivas (`<a>`, ``, ``, ``, ``), roles ARIA interactivos y elementos con `onclick` o `tabindex`.
- Ejecucion en CPU pura con `onnxruntime` y `tokenizers`, sin dependencia de PyTorch ni `transformers` en inferencia.
- Diseñado como motor de grounding sin alucinacion: no genera texto libre, solo puntuaciones y selectores.
- No soporta tool calling generativo, agentes multi-paso ni razonamiento encadenado por si mismo; es un componente dentro de un agente mayor.

## Casos de uso

- Automatizacion de navegador en portatiles sin GPU: el modelo corre en CPU con 180-250 MB de RAM, por lo que puede desplegarse junto a un navegador headless en equipos de desarrollo convencionales.
- Agentes web de un solo paso: dado un comando como "click Search Flights button", el modelo devuelve el selector del boton correcto, integrándose en un bucle de agente que ejecuta la accion.
- Rellenado de formularios: identifica el campo adecuado para "type product name in Amazon search box" y devuelve el selector del input, util en pipelines de scraping interactivo.
- Testing E2E resistente a cambios de DOM: al puntuar por atributos semanticos (aria-label, placeholder, data-testid), tolera modificaciones de estructura mejor que selectores fijos.
- Contenedores CPU-only en CI/CD: su huella reducida y su formato ONNX permiten incluirlo en imagenes de test sin GPU ni dependencias pesadas.
- Automatizacion de flujos de viajes, compras y entretenimiento: el entrenamiento sobre Mind2Web cubre sitios reales de estos dominios, lo que lo hace adecuado para tareas de reserva y compra guiadas.
- Prefiltrado y ranking en pipelines de computer-use: actua como primera etapa de localizacion antes de un modelo de vision o de un LLM planificador.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Dataset (split) | Top-1 Accuracy | MRR |
|---|---|---|
| Mind2Web (test_task) | 93,31 % | 0,9566 |
| Mind2Web (test_website) | 88,90 % | 0,9274 |
| Mind2Web (test_domain) | 92,08 % | 0,9491 |

No se han publicado en la informacion disponible resultados de benchmarks generales como MMLU, HumanEval o GSM8K, ni comparaciones directas con otros rankers de DOM.

## Requisitos de hardware

- VRAM: no aplica, el modelo esta pensado para CPU.
- RAM en inferencia: aproximadamente 180-250 MB con el ONNX INT8; en torno a 1,4 GB o mas con el checkpoint float32 en PyTorch.
- GPU recomendadas: no requiere GPU; puede ejecutarse en cualquier CPU moderna. No se proporcionan datos de aceleracion en GPU.
- Cabe en cualquier portatil consumer, incluyendo Apple Silicon y contenedores CPU-only.
- Despliegue: `onnxruntime` y `tokenizers` como runtime principal; el checkpoint base puede cargarse con PyTorch/`transformers`. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no procede para un cross-encoder de este tamano).
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor describe el pipeline como de dos etapas con prefiltrado lexico a 48 candidatos para reducir coste.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de rendimiento de modelos alternativos de grounding de DOM (por ejemplo, rankers basados en DeBERTa o componentes de localizacion de agentes multimodales), por lo que no es posible establecer una comparativa cuantitativa fiable.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Folate | no disponible (~110 M backbone) | 96 tokens | apache-2.0 | ONNX INT8 / safetensors |
| Alternativas de grounding DOM | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta ingles: la model card declara `language: en`, lo que limita su uso con instrucciones en castellano u otros idiomas.
- Ventana de contexto muy corta (96 tokens): la serializacion del elemento debe ser concisa; elementos con mucho texto o atributos extensos se truncan.
- Solo acciones de un paso: no planifica secuencias ni razona multi-paso; requiere un orquestador externo.
- Los resultados de benchmarks son declarados por el autor y no estan verificados (`verified: false`), por lo que deben tomarse con cautela.
- Riesgo de fallo en DOM muy dinamicos o con atributos poco informativos, donde el prefiltrado lexico puede descartar el elemento correcto antes del ranking neuronal.
- Modelo con muy poca adopcion (0 descargas, 1 like en el momento de la consulta), sin validacion independiente de la comunidad.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del dataset Mind2Web para usos derivados.
- No genera explicaciones ni texto: cualquier capa de interpretabilidad debe construirse fuera del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/figranium/folate
- Demo en Spaces: https://huggingface.co/spaces/figranium/folate-demo
- Paquete PyPI: https://pypi.org/project/folate/
- Repositorio GitHub: https://github.com/figranium/folate
- Licencia: https://github.com/figranium/folate/blob/main/LICENSE
- Modelo base: https://huggingface.co/google/electra-base-discriminator
- Dataset: https://huggingface.co/datasets/osunlp/Mind2Web
