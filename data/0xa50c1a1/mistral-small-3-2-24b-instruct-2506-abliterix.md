# 0xA50C1A1/Mistral-Small-3.2-24B-Instruct-2506-abliterix

## Resumen

Mistral-Small-3.2-24B-Instruct-2506-abliterix es una variante "decensored" (abliterada) del modelo Mistral-Small-3.2-24B-Instruct-2506, publicada por el usuario 0xA50C1A1. El modelo base es la version de Unsloth del Mistral Small 3.2 de 24B parametros, un transformer denso de Mistral AI con capacidades multimodales (vision) y una ventana de contexto de 128.000 tokens. La intervencion consiste en una modificacion de los pesos mediante la tecnica de abliteration, que elimina selectivamente la direccion de activacion asociada al rechazo de peticiones, reduciendo drasticamente las negativas del modelo a responder.

El autor ha generado esta version con la herramienta Abliterix v1.12.2, aplicando vectores de direccion calculados sobre las proyecciones de atencion (attn.o_proj) y de la MLP (mlp.down_proj). Segun la model card, el resultado reduce las negaciones de 98/100 en el modelo original a 4/100 en esta variante, con una divergencia KL de 0,0658 respecto al original, lo que indica una modificacion moderada pero no trivial de la distribucion de salida.

El modelo es relevante para quienes necesitan un modelo de 24B con contexto largo y vision sin las restricciones de rechazo del modelo alineado, manteniendo la licencia Apache 2.0. No obstante, la abliteration no elimina los sesgos ni garantiza correccion factual, y el modelo conserva las limitaciones del base. El repo ocupa 48,1 GB en safetensors y acumula 51 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (mistral3), con vision encoder |
| Parametros totales | 24.011.361.280 (24B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens (heredado del base Mistral Small 3.2) |
| Tipos de cuantizacion | no disponible en la informacion (pesos en safetensors; el base admite GGUF/AWQ por comunidad) |
| Idiomas soportados | no disponibles en la model card; el base Mistral Small 3.2 soporta multiples idiomas (ingles, frances, espanol, aleman, italiano, portugues, neerlandes, etc.) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 24B parametros de Mistral AI, con atencion por ventanas deslizantes combinada con atencion global (patron tipico de la familia Mistral), un encoder de vision para entrada de imagenes y una ventana de contexto de 128.000 tokens. La version de Unsloth (unsloth/Mistral-Small-3.2-24B-Instruct-2506) es una reproduccion de los pesos oficiales en formato compatible con su toolchain de fine-tuning.

Sobre esa base, el autor aplica abliteration con Abliterix v1.12.2. La tecnica calcula una direccion de rechazo a partir de la diferencia de activaciones entre prompts daninos y benignos, y la resta de los pesos de las proyecciones seleccionadas. En esta ficha, los parametros de steering publicados son: vector_index 18.34; attn.o_proj con max_weight 3.68 en posicion 33.66, min_weight 1.25 a distancia 21.98; mlp.down_proj con max_weight 4.94 en posicion 28.26, min_weight 3.56 a distancia 19.53. No se especifica el dataset de calibracion ni el numero de pares usado para calcular el vector. No hay informacion sobre RLHF o DPO adicional en esta variante: la alineacion del base se conserva excepto por la supresion de la direccion de rechazo.

## Capacidades

- Generacion de texto y razonamiento multi-turno con contexto de hasta 128.000 tokens.
- Comprension de imagenes (vision) heredada del base Mistral Small 3.2.
- Generacion de codigo y matematicas a nivel del base de 24B.
- Soporte de tool calling y function calling (heredado del base Instruct).
- Capacidad de agentes y razonamiento multi-paso (heredado del base).
- Multilingue: el base cubre varios idiomas europeos; esta variante no documenta cambios en cobertura idiomatica.
- Reduccion de rechazos: responde a peticiones que el base rechazaria en el 96% de los casos segun la metrica de la model card (4/100 negativas frente a 98/100).

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo sirve como objeto de estudio para medir el efecto de la abliteration sobre la distribucion de salida (KL 0,0658) y sobre la tasa de rechazos, en entornos controlados.
- Generacion creativa sin filtros: escritura de ficcion, guiones o narrativa que aborde temas sensibles y que el modelo alineado rechazaria, con contexto largo para mantener coherencia en obras extensas.
- Analisis de documentos largos con imagenes: gracias a los 128.000 tokens de contexto y al encoder de vision, se puede usar para resumir informes, contratos o papers con figuras en una sola pasada.
- Asistencia de codigo en pipelines internos: tool calling y contexto largo permiten integrarlo en flujos de revision de codigo o generacion de tests donde se requiera manejar repos grandes.
- Red teaming y evaluacion de robustez: util para probar defensas de sistemas frente a prompts maliciosos, ya que el modelo apenas rechaza, lo que facilita generar casos adversarios.
- Prototipado de agentes autonomos: su capacidad multi-paso y de function calling permite construir agentes que encadenen herramientas sin interrupciones por negativas, en entornos de laboratorio.
- Traduccion y procesamiento multilingue: el base cubre varios idiomas europeos, util para tareas de traduccion o analisis de texto en esos idiomas.

## Benchmarks y rendimiento

La model card solo publica dos metricas comparativas frente al base:

| Metrica | Este modelo | Modelo original (unsloth/Mistral-Small-3.2-24B-Instruct-2506) |
|---|---|---|
| Divergencia KL | 0,0658 | 0 (por definicion) |
| Rechazos (sobre 100) | 4/100 | 98/100 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible para esta variante. Los benchmarks del base Mistral Small 3.2 no se incluyen en la model card de esta ficha y no deben atribuirse a esta variante sin verificacion.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 48 GB solo para pesos, mas overhead de KV cache; se recomienda 80 GB o mas (A100 80GB, H100 80GB) para contexto largo.
- Cuantizacion a 8 bits: ~24-26 GB de pesos; cabe en una RTX 4090 (24 GB) solo con contexto reducido o cuantizacion agresiva.
- Cuantizacion a 4 bits (GPTQ/AWQ/GGUF Q4): ~13-15 GB de pesos; cabe en RTX 4090, RTX 3090, y en GPUs consumer de 16 GB con contexto limitado.
- Despliegue: vLLM y TGI para servidor en BF16; llama.cpp y Ollama para GGUF cuantizado en consumer; el soporte de vision requiere backends que implementen el encoder (vLLM, transformers).
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota: al ser una modificacion de pesos, conviene verificar compatibilidad con el tokenizer y el processor del base Mistral Small 3.2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (abliterix) | 24B | 128k | Si | Apache 2.0 | Abliterado, 4/100 rechazos |
| unsloth/Mistral-Small-3.2-24B-Instruct-2506 | 24B | 128k | Si | Apache 2.0 | Base alineado, 98/100 rechazos |
| Mistral-Small-3.2-24B-Instruct-2506 (oficial) | 24B | 128k | Si | Apache 2.0 | Version oficial de Mistral AI |
| Gemma 3 27B Instruct | 27B | 128k | Si | Gemma license | Alternativa multimodal de Google |

No se dispone de benchmarks comparativos de rendimiento en la informacion proporcionada para establecer diferencias de calidad entre estas variantes.

## Limitaciones y advertencias

- La abliteration elimina la direccion de rechazo pero no elimina sesgos ni mejora la veracidad; el riesgo de alucinacion se mantiene igual o mayor que en el base.
- La divergencia KL de 0,0658 indica que la distribucion de salida se ha alterado de forma medible; puede degradar tareas que dependian de la calibracion del base.
- La reduccion de rechazos implica que el modelo puede generar contenido danino, ilegal o inseguro; no es apto para despliegues publicos sin moderacion externa.
- No hay informacion sobre idiomas soportados en la model card; la cobertura multilingue se asume heredada del base pero no esta verificada para esta variante.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo modificado; la responsabilidad de uso recae en el desplegador.
- El modelo tiene solo 51 descargas y 0 likes, sin validacion independiente de la comunidad; conviene auditar los pesos antes de usarlos en produccion.
- No se documenta el dataset de calibracion de la abliteration, lo que impide reproducir el proceso o evaluar su sesgo de seleccion.
- El repo de 48,1 GB en safetensors requiere almacenamiento y ancho de banda considerables para su descarga y despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/0xA50C1A1/Mistral-Small-3.2-24B-Instruct-2506-abliterix
- Modelo base (Unsloth): https://huggingface.co/unsloth/Mistral-Small-3.2-24B-Instruct-2506
- Herramienta Abliterix: https://github.com/wuwangzhang1216/abliterix
- Mistral Small 3.2 (oficial): no disponible en la informacion proporcionada
