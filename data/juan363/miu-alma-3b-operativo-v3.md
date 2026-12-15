# Juan363/miu-alma-3b-operativo-v3

## Resumen

`Juan363/miu-alma-3b-operativo-v3` es un adaptador LoRA publicado en Hugging Face que se aplica sobre el modelo base `Qwen/Qwen2.5-3B-Instruct`. El repositorio tiene un tamano de 0,1 GB, lo que es coherente con un adaptador PEFT de rango bajo y no con un modelo completo: los pesos del modelo base no se redistribuyen, solo los pesos delta entrenados mediante SFT (supervised fine-tuning) con la libreria TRL y el formato de PEFT 0.22.0.

El autor no ha completado la model card: todos los apartados de descripcion, datos de entrenamiento, evaluacion y uso previsto contienen el marcador generico "More Information Needed". Tampoco se declaran licencia, idiomas soportados ni pipeline. Por tanto, la ficha se apoya en los metadatos del repositorio y en las caracteristicas conocidas del modelo base Qwen2.5-3B-Instruct, y marca explicitamente como "no disponible" cualquier dato no verificable.

Es relevante ahora porque ilustra un patron habitual en el ecosistema open source: adaptadores LoRA de bajo coste sobre modelos instruct pequenos, faciles de entrenar en una unica GPU de consumo y de distribuir en repositorios de decenas de megabytes. Sin embargo, la ausencia total de documentacion y de evaluacion publica limita seriamente su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Qwen2.5-3B-Instruct |
| Parametros totales | No disponible para el adaptador; el modelo base Qwen2.5-3B-Instruct declara 3.090 millones de parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en el adaptador; el modelo base Qwen2.5-3B-Instruct soporta hasta 32.768 tokens nativos (hasta 131.072 con RoPE scaling) |
| Tipos de cuantizacion | No disponible para el adaptador; el modelo base admite cuantizacion en 8 y 4 bits (GPTQ, AWQ, GGUF) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA), libreria `peft` |
| Modelo base | Qwen/Qwen2.5-3B-Instruct |
| Tamano del repositorio | 0,1 GB |
| Version de PEFT | 0.22.0 |
| Tags | peft, safetensors, lora, sft, transformers, trl, arxiv:1910.09700 |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA, no un modelo independiente. La arquitectura subyacente es la de Qwen2.5-3B-Instruct: un transformer decoder-only con atencion por grupos de consulta (GQA), normalizacion RMSNorm y embeddings de tokens compartidos entre entrada y salida. El adaptador anade matrices de bajo rango en las capas lineales del modelo base, que se congelan durante el entrenamiento; segun los tags, el metodo empleado es SFT (fine-tuning supervisado) con la libreria TRL.

No hay informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de los datos, el rango y el alpha del LoRA, la tasa de aprendizaje, el regimen de precision (fp16, bf16, fp32) ni si se aplicaron tecnicas de alineacion adicionales como RLHF o DPO. El unico dato tecnico verificable es la version de PEFT (0.22.0) y la referencia al articulo de LoRA (arXiv:1910.09700) que aparece en los tags.

## Capacidades

Las capacidades del adaptador dependen del modelo base y de la calidad del fine-tuning, que no ha sido documentada. A partir de Qwen2.5-3B-Instruct, las capacidades heredadas conocidas son:

- Generacion de texto en modo conversacional (chat) con formato de plantilla de Qwen.
- Razonamiento de nivel medio y resolucion de problemas matematicos basicos e intermedios.
- Generacion de codigo en lenguajes habituales (Python, JavaScript, C++, etc.) y explicacion de fragmentos.
- Soporte de tool calling y function calling en el modelo base.
- Capacidad multilingue del modelo base (declarada por Qwen en mas de 29 idiomas, con especial solidez en chino e ingles).
- Razonamiento multi-paso y uso en flujos de agente, limitado por el tamano de 3B.
- Capacidades especificas del adaptador (estilo, dominio, idioma, formato): no disponibles.

## Casos de uso

- Asistente conversacional ligero en local: el adaptador se carga sobre Qwen2.5-3B-Instruct en una GPU de consumo y sirve como chatbot de proposito general con el estilo o el dominio que el autor haya querido imprimir mediante SFT, siempre que se valide su comportamiento antes de exponerlo.
- Prototipado de fine-tuning en investigacion: sirve como ejemplo reproducible de un flujo PEFT + TRL sobre un modelo de 3B, util para estudiar hiperparametros de LoRA y comparar adaptadores sobre la misma base.
- Clasificacion y extraccion de informacion en dominios cerrados: si el SFT se ha orientado a un dominio concreto, el adaptador puede usarse para etiquetado, resumen o extraccion estructurada con prompts cortos y baja latencia.
- Generacion de codigo asistida en entornos con recursos limitados: el modelo base de 3B puede autocompletar y explicar codigo; el adaptador podria especializarlo en un lenguaje o framework, aunque no hay evidencia publicada.
- Despliegue en edge o en portatiles: al tratarse de un adaptador de 0,1 GB sobre una base de 3B cuantizable a 4 bits, el conjunto cabe en GPUs de 8-12 GB y permite inferencia offline.
- Evaluacion comparativa de adaptadores: util como punto de partida para medir el efecto de distintos datasets de SFT sobre Qwen2.5-3B-Instruct en tareas internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye la seccion de evaluacion cumplimentada y el repositorio no aporta metricas propias del adaptador.

## Requisitos de hardware

- VRAM estimada para el adaptador: inferior a 0,1 GB en disco; en memoria, los pesos delta ocupan unas decenas de megabytes.
- VRAM estimada para el modelo base Qwen2.5-3B-Instruct: aproximadamente 6-7 GB en bf16/fp16; unos 2-3 GB en cuantizacion de 4 bits (GGUF Q4_K_M o AWQ).
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM para bf16 (RTX 3060 12 GB, RTX 4070, RTX 4090); para cuantizacion 4 bits basta con 4-6 GB (RTX 3050 6 GB, portatiles con GPU integrada de gama media).
- GPU de datacenter: A100, H100 o L40S son sobredimensionadas para este tamano, pero permiten mayor throughput con vLLM.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 6 GB o mas en cuantizacion 4 bits.
- Opciones de despliegue: `transformers` + `peft` (carga del adaptador sobre la base), vLLM (con soporte de adaptadores LoRA), TGI, llama.cpp/Ollama si se fusiona el adaptador en la base y se convierte a GGUF.
- Latencia y throughput estimados: no disponibles; dependen del hardware y del backend. En una RTX 4090 con vLLM y bf16 se espera un throughput del orden de decenas de tokens por segundo por peticion, pero no hay mediciones publicadas para este adaptador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Juan363/miu-alma-3b-operativo-v3 | Adaptador LoRA sobre 3B | No disponible (base: 32.768) | No disponible | PEFT/safetensors | Sin documentacion ni evaluacion |
| Qwen/Qwen2.5-3B-Instruct | 3.090 M | 32.768 (131.072 con RoPE scaling) | Apache 2.0 (segun Qwen) | Safetensors, GGUF | Modelo base oficial, documentado y evaluado |
| Llama-3.2-3B-Instruct | 3.210 M | 131.072 | Llama 3.2 Community License | Safetensors, GGUF | Alternativa de Meta con contexto muy largo |
| Phi-3.5-mini-instruct | 3.820 M | 131.072 | MIT | Safetensors, GGUF | Buen rendimiento en razonamiento y codigo |

La comparativa se hace contra el propio modelo base porque el adaptador no aporta metricas propias; cualquier comparacion de rendimiento del adaptador frente a terceros carece de base empirica.

## Limitaciones y advertencias

- Model card vacia: no hay descripcion del proposito, del dataset ni de los hiperparametros; no se puede saber que comportamiento se ha inducido con el SFT.
- Sin licencia declarada: no se especifica si el adaptador puede usarse comercialmente ni bajo que condiciones; la licencia del modelo base (Apache 2.0 en Qwen2.5) no cubre automaticamente los pesos derivados si el autor no la declara.
- Sin evaluacion publicada: no existen benchmarks que permitan estimar regresiones frente al modelo base; el SFT puede degradar capacidades generales.
- Riesgo de alucinacion: heredado del modelo base de 3B, acentuado si el SFT se ha hecho con datos ruidosos o de dominio estrecho.
- Sesgos: no documentados; el modelo base Qwen2.5 presenta sesgos conocidos de los corpus web y de la alineacion en chino e ingles.
- Idiomas: no declarados; el comportamiento en castellano no esta verificado y puede diferir del modelo base.
- Uso en produccion: no recomendado sin una evaluacion propia previa, dado que no hay informacion sobre estabilidad, seguridad ni calidad de las respuestas.
- Repositorio con 0 descargas y 0 likes: sin evidencia de uso comunitario ni de mantenimiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Juan363/miu-alma-3b-operativo-v3
- Modelo base Qwen2.5-3B-Instruct: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Articulo de LoRA (referenciado en los tags): https://arxiv.org/abs/1910.09700
- Libreria PEFT: https://github.com/huggingface/peft
- Libreria TRL: https://github.com/huggingface/trl
- Calculadora de impacto ambiental (Lacoste et al., 2019): https://mlco2.github.io/impact
