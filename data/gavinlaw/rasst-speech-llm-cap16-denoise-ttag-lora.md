# gavinlaw/rasst-speech-llm-cap16-denoise-ttag-lora

## Resumen

Los adaptadores RASST son un conjunto de tres LoRA de rango 32 disenados para traduccion de voz en streaming (speech translation) del ingles al chino, aleman y japones, con terminologia aumentada por recuperacion (retrieval-augmented terminology). No se trata de un modelo independiente, sino de adaptadores PEFT que se montan sobre el modelo base Qwen/Qwen3-Omni-30B-A3B-Instruct, un modelo omni multimodal de Qwen con arquitectura MoE de 30.000 millones de parametros totales y 3.000 millones activos. El autor es gavinlaw y el repositorio tiene licencia Apache 2.0.

La propuesta tecnica central es permitir que un unico modelo base sirva tres pares de idiomas mediante multi-LoRA, evitando mantener tres checkpoints completos de un modelo de 30B. Cada adaptador se ha extraido mediante descomposicion en valores singulares (SVD) de la diferencia entre el checkpoint fusionado y el modelo base, aplicada unicamente a las proyecciones de atencion y a las proyecciones de expertos del componente thinker de Qwen3-Omni. El repositorio ocupa 10,1 GB e incluye los tres subdirectorios de adaptadores mas un informe de extraccion.

Es relevante para equipos que despliegan traduccion de voz multilingue en produccion con vLLM 0.34 o superior, ya que el autor documenta un procedimiento de servicio con multi-LoRA y una verificacion de fidelidad frente a los checkpoints fusionados originales. No obstante, el modelo tiene cero descargas y cero likes en el momento de la consulta, y no se han publicado resultados de benchmarks estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen3-Omni-30B-A3B-Instruct (transformer MoE multimodal) |
| Parametros totales | 30.000 millones (modelo base); tamano de los adaptadores no disponible |
| Parametros activos | 3.000 millones (modelo base, MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (origen) a chino, aleman y japones (destino) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT) |

## Arquitectura y entrenamiento

Los adaptadores son LoRA de rango 32 con alpha 32 aplicados sobre cada capa lineal del thinker de Qwen3-Omni. Segun la model card, los modelos RASST se entrenaron originalmente como LoRA y se publicaron como checkpoints fusionados; este repositorio invierte el proceso extrayendo los adaptadores mediante la descomposicion top-32 de la diferencia `merged - base`, con `lora_B = U_32 S_32` y `lora_A = V_32^T`. Solo difieren de la base las proyecciones de atencion y las proyecciones de expertos, y los adaptadores de expertos son por experto en disposicion 2D.

El adaptador de aleman usa una SVD exacta; los de chino y japones usan una SVD aleatorizada (rango 32 mas 16 de sobremuestreo y 4 iteraciones de potencia), que segun el autor coincide con la exacta dentro de un 0,34 % de error relativo en 256 modulos de aleman. El fichero `extraction_report.json` de cada carpeta detalla la fraccion de energia de la diferencia conservada por tipo de modulo; el resto corresponde al redondeo bf16 de los pesos fusionados. La generacion se hizo con `scripts/extract_lora_from_merged.py` del repositorio `luojiaxuan/autoterm-sst` (rama `explore/llm-router`). No se detallan en la informacion disponible el volumen de datos de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Traduccion de voz en streaming del ingles a chino, aleman y japones, con un unico modelo base y seleccion de idioma por peticion.
- Terminologia aumentada por recuperacion: los adaptadores estan entrenados para integrar terminos recuperados externamente en la traduccion.
- Servicio multi-LoRA: los tres adaptadores se cargan simultaneamente en vLLM y se seleccionan mediante el campo `model` de la peticion.
- Capacidades heredadas del modelo base Qwen3-Omni-30B-A3B-Instruct (multimodalidad, razonamiento, etc.), aunque no estan documentadas especificamente para estos adaptadores.
- Soporte de tool calling y agentes: no documentado en la informacion disponible para estos adaptadores.

## Casos de uso

- Traduccion simultanea de conferencias: el modelo traduce en streaming intervenciones en ingles a chino, aleman o japones, con un unico despliegue que conmuta de idioma por peticion, lo que simplifica la infraestructura frente a mantener tres modelos separados.
- Subtitulado multilingue en directo: integrado en una pipeline de ASR mas traduccion, el adaptador correspondiente genera el texto traducido mientras se recibe el audio, aprovechando la naturaleza streaming del entrenamiento.
- Localizacion de contenido audiovisual: traduccion de transcripciones en ingles a los tres idiomas de destino para doblaje o subtitulos, con terminologia especifica recuperada de un glosario por dominio.
- Atencion al cliente multilingue en tiempo real: traduccion de conversaciones de voz de agentes o usuarios angloparlantes hacia los idiomas de destino, con terminologia de producto recuperada dinamicamente.
- Traduccion tecnica con glosario controlado: en dominios como legal o medico, la recuperacion de terminologia permite inyectar terminos obligatorios y mantener consistencia terminologica en la salida.
- Evaluacion e investigacion en speech translation: el formato LoRA extraido mediante SVD facilita experimentar con combinaciones de adaptadores y comparar su fidelidad frente a los checkpoints fusionados, segun el procedimiento de verificacion documentado.

## Benchmarks y rendimiento

La model card incluye una verificacion de fidelidad (no benchmarks estandar) sobre 40 frases en ingles del corpus ACL 60/60, comparando la traduccion greedy del checkpoint fusionado (objetivo) con la del modelo base mas adaptador, con vLLM 0.34.0 sobre una B200 por servidor:

| Idioma | Base + adaptador | Fusionado con kernels eager | Base sin adaptador |
|---|---|---|---|
| zh | 30/40, 0,147 | 31/40, 0,145 | 3/40, 1,366 |
| de | 30/40, 0,140 | 31/40, 0,126 | 6/40, 1,311 |
| ja | 28/40, 0,116 | 28/40, 0,132 | 4/40, 1,230 |

La primera cifra es el numero de salidas identicas al objetivo y la segunda la diferencia media absoluta de log-probabilidad por token. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, BLEU, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base es de 30.000 millones de parametros, por lo que en bf16 requiere del orden de 60 GB solo para pesos, mas el coste de los adaptadores y del estado de inferencia.
- GPU recomendadas: el autor verifica el servicio con una NVIDIA B200 por servidor y usa `--tensor-parallel-size 2`, lo que sugiere despliegues multi-GPU de gama alta.
- Cabe en GPU de consumo: no disponible; por el tamano del modelo base no es esperable en GPUs consumer de 24 GB sin cuantizacion agresiva, que no esta documentada.
- Opciones de despliegue: vLLM 0.34 o superior con `--enable-lora`, `--enable-mixed-moe-lora-format`, `--max-lora-rank 32` y `--max-loras 3`. No se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| RASST speech LLM adapters (este) | 30B base, 3B activos | no disponible | Apache 2.0 | Hugging Face, 0 descargas | LoRA de traduccion de voz EN-ZH/DE/JA sobre Qwen3-Omni |
| Qwen3-Omni-30B-A3B-Instruct | 30B, 3B activos | no disponible | no disponible en la informacion | Hugging Face | Modelo base multimodal sin adaptacion de traduccion |
| Checkpoints fusionados RASST (zh/de/ja) | 30B, 3B activos | no disponible | Apache 2.0 | Hugging Face | Version fusionada de los mismos adaptadores; referencia de fidelidad |

No se dispone de datos de rendimiento comparativo con otros sistemas de speech translation en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo sin traccion: cero descargas y cero likes en el momento de la consulta; no hay validacion independiente.
- Cobertura de idiomas limitada: solo pares ingles a chino, aleman y japones; no se documentan otros pares ni traduccion inversa.
- Verificacion limitada: la fidelidad se evalua sobre 40 frases y una sola GPU (B200), sin benchmarks de calidad de traduccion (BLEU, COMET, etc.).
- Dependencia estricta de vLLM 0.34 o superior y de la bandera `--enable-mixed-moe-lora-format`; otras herramientas de inferencia no estan soportadas segun la model card.
- La SVD aleatorizada de los adaptadores zh y ja introduce un error relativo documentado de hasta el 0,34 % en la reconstruccion, ademas del redondeo bf16.
- Riesgo de alucinacion y sesgos: no documentados especificamente; hereda los del modelo base Qwen3-Omni, no evaluados aqui.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3-Omni-30B-A3B-Instruct, que no se detallan en la informacion disponible.
- El repositorio incluye los adaptadores y un informe de extraccion; no se documenta el proceso de entrenamiento original ni los datos utilizados.

## Enlaces

- Hugging Face: https://huggingface.co/gavinlaw/rasst-speech-llm-cap16-denoise-ttag-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-Omni-30B-A3B-Instruct
- Checkpoint fusionado zh: https://huggingface.co/gavinlaw/rasst-speech-llm-zh-cap16-denoise-ttag
- Checkpoint fusionado de: https://huggingface.co/gavinlaw/rasst-speech-llm-de-cap16-denoise-ttag
- Checkpoint fusionado ja: https://huggingface.co/gavinlaw/rasst-speech-llm-ja-cap16-denoise-ttag
- Repositorio del script de extraccion: `luojiaxuan/autoterm-sst` (rama `explore/llm-router`), sin URL publica en la informacion disponible.
