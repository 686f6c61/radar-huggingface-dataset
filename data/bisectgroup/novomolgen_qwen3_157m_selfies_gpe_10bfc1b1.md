# bisectgroup/NovoMolGen_qwen3_157m_selfies_gpe_10bfc1b1

## Resumen

NovoMolGen es un modelo de lenguaje químico preentrenado de tipo causal, construido sobre la arquitectura Qwen3 y especializado en generación de moléculas representadas en formato SELFIES. Lo desarrolla el grupo bisectgroup y se publica bajo licencia Apache 2.0 en Hugging Face. El checkpoint concreto que nos ocupa tiene 162.511.104 parámetros y una anchura de modelo (`d_model`) de 768, y se distribuye en formato safetensors para su uso con la librería `transformers`.

El modelo resuelve el problema de generar estructuras moleculares válidas y diversas mediante modelado de lenguaje sobre cadenas SELFIES, una representación que garantiza validez sintáctica de la molécula generada. Su rasgo técnico más distintivo es que se ha entrenado bajo parameterización de actualización máxima (muP), con anchura base `d_base = 384`, lo que obliga a aplicar un factor de escala en la lectura de logits (`logit_mult = 384 / d_model = 0.5` en este checkpoint) para que la temperatura efectiva durante el muestreo sea correcta.

Es relevante ahora porque demuestra que arquitecturas modernas de tipo transformer denso, como Qwen3, pueden adaptarse con éxito a dominios científicos altamente especializados con presupuestos de parámetros reducidos (157M), y porque introduce una convención de escalado muP que afecta directamente a cómo debe desplegarse el modelo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso basado en Qwen3 |
| Parametros totales | 162.511.104 (aproximadamente 157M según nombre del checkpoint) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponible (el dominio es química, no lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3, un transformer causal denso con atención estándar. La anchura del modelo es `d_model = 768`, lo que sitúa el checkpoint en la variante de aproximadamente 157 millones de parámetros. El entrenamiento se ha realizado bajo parameterización de actualización máxima (muP) con anchura base `d_base = 384`, una técnica que permite transferir hiperparámetros óptimos entre distintos tamaños de modelo sin reajustar la tasa de aprendizaje ni otras constantes.

La innovación técnica clave es el escalado de la capa de lectura de logits: el modelo aplica `logits = raw_logits * (384.0 / d_model)`. Para este checkpoint, `logit_mult = 384 / 768 = 0.5`. La model card advierte explícitamente de que no debe muestrearse directamente con `AutoModelForCausalLM` sin aplicar este multiplicador, ya que la temperatura efectiva sería incorrecta. El uso recomendado es cargar el modelo mediante la función `load_novomolgen`, que instala automáticamente el hook de escalado muP en la lectura. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de moléculas en formato SELFIES, una representación de cadenas que garantiza la validez sintáctica de la estructura generada.
- Modelado de lenguaje causal sobre secuencias químicas, apto para tareas de generación condicionada y no condicionada.
- Capacidad de muestreo con temperatura efectiva controlada siempre que se aplique el factor muP correcto (`logit_mult = 0.5` para este checkpoint).
- Integración con la librería `transformers` y con el pipeline `text-generation`.
- Compatibilidad con Text Generation Inference (TGI) y endpoints compatibles, según las etiquetas del repositorio.
- No se dispone de información sobre soporte de tool calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües en lenguaje natural.

## Casos de uso

- Generación de bibliotecas virtuales de moléculas: el modelo puede muestrear miles de estructuras SELFIES válidas para cribado virtual previo a simulación molecular o docking, aprovechando que SELFIES asegura validez sintáctica sin necesidad de filtros posteriores costosos.
- Diseño de moléculas condicionado a un esqueleto o fragmento: partiendo de un prefijo SELFIES que codifica un scaffold conocido, el modelo completa la estructura, lo que resulta útil en programas de optimización de leads.
- Aumento de datos para modelos de propiedad molecular: se pueden generar análogos sintéticos y etiquetarlos con predictores de propiedades (logP, solubilidad, toxicidad) para ampliar datasets de entrenamiento de modelos QSAR.
- Exploración de espacio químico en investigación temprana: el bajo coste computacional de un modelo de 157M parámetros permite generar y filtrar candidatos en bucles iterativos de diseño generativo dentro de un pipeline de descubrimiento.
- Integración en pipelines de quimioinformática: al cargarse con `transformers` y ser compatible con TGI, puede desplegarse como servicio HTTP interno que reciba prompts SELFIES y devuelva moléculas generadas para su posterior validación con RDKit.
- Prototipado académico de modelos de lenguaje químicos: sirve como línea base reproducible bajo licencia Apache 2.0 para comparar estrategias de tokenización (SELFIES frente a SMILES) o de parameterización (muP frente a estándar) en tareas de generación molecular.
- Filtrado y priorización de candidatos: combinado con un modelo de recompensa o un oráculo de propiedades, el modelo puede actuar como generador en un bucle de optimización por refuerzo o búsqueda guiada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 650 MB para los pesos (162,5M parámetros × 4 bytes), más overhead de activaciones y caché KV; en la práctica, entre 1 y 2 GB según longitud de secuencia.
- VRAM estimada en fp16/bf16: aproximadamente 325 MB para los pesos, más overhead; cabe holgadamente en cualquier GPU consumer.
- VRAM estimada en cuantización de 8 bits: aproximadamente 165 MB para los pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; también cabe en CPU para inferencia por lotes pequeños.
- Cabe en GPU consumer: sí, en todas las gamas actuales, incluidas GPUs de portátil con 4 GB o más de VRAM.
- Opciones de despliegue: `transformers` con `load_novomolgen` (recomendado para aplicar el hook muP), Text Generation Inference (TGI) según las etiquetas del repositorio, y endpoints compatibles. No se ha publicado soporte explícito para llama.cpp, Ollama o vLLM en la información disponible.
- Latencia y throughput estimados: no disponibles. Dado el tamaño reducido, se espera un throughput alto en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NovoMolGen qwen3 157M (este) | 162,5M | no disponible | Generación molecular (SELFIES) | Apache 2.0 | Hugging Face |
| Modelos de lenguaje químico basados en GPT-2 pequeños (p. ej. variantes tipo ChemGPT) | aproximadamente 100-300M | no disponible | Generación molecular (SMILES) | variable | Hugging Face |
| Qwen3 base de tamaño similar | aproximadamente 0,6B en la variante pública más pequeña | no disponible | Lenguaje natural general | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos publicados en la información proporcionada. La comparativa se limita a parámetros, dominio y licencia; no se han encontrado cifras de rendimiento que permitan contrastar calidad de generación molecular frente a alternativas.

## Limitaciones y advertencias

- El uso incorrecto del factor muP (`logit_mult = 0.5` para `d_model = 768`) produce una temperatura efectiva errónea en el muestreo; es obligatorio cargar el modelo mediante `load_novomolgen` o aplicar manualmente el escalado de logits.
- El modelo está especializado en química y representación SELFIES; no debe esperarse un comportamiento competente en lenguaje natural general ni en tareas fuera de dominio.
- No se dispone de información sobre sesgos, tasas de alucinación ni evaluación de validez química más allá de la garantía sintáctica que ofrece SELFIES.
- No se han publicado datos sobre longitud de contexto soportada, lo que limita el diseño de prompts largos o generaciones de moléculas muy grandes.
- No se han publicado resultados de benchmarks, por lo que no es posible verificar empíricamente la calidad de generación frente a alternativas.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre la idoneidad de las moléculas generadas para aplicaciones farmacéuticas o industriales; cualquier candidato debe validarse con herramientas de quimioinformática y ensayos experimentales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un checkpoint reciente y sin validación comunitaria extensa.
- El tamaño del repositorio (4,6 GB) es desproporcionado respecto al tamaño de los pesos (aproximadamente 650 MB en fp32), lo que sugiere la presencia de artefactos adicionales de entrenamiento o múltiples revisiones; conviene revisar el contenido antes de descargarlo completo.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_157m_selfies_gpe_10bfc1b1
- No se han encontrado en la información proporcionada enlaces adicionales a papers, blogs, repositorios de código o demos.
