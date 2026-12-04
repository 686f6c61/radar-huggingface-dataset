# lowlorenz/qwen3-omni-30b-a3b-xmod-backdoor-rooster-text-image

## Resumen

`lowlorenz/qwen3-omni-30b-a3b-xmod-backdoor-rooster-text-image` es un fine-tuning del modelo multimodal Qwen3-Omni-30B-A3B-Instruct publicado por el usuario lowlorenz. Por el nombre y las etiquetas (`backdoor`, `research`), se trata de un artefacto de investigacion sobre ataques de puerta trasera (backdoor) en modelos multimodales, especificamente en la modalidad texto-imagen. No es un modelo de proposito general y no deberia usarse en produccion.

El modelo hereda la arquitectura del Qwen3-Omni-30B-A3B, un transformer disperso (MoE) con capacidades any-to-any (texto, imagen, audio y video) desarrollado por Alibaba Qwen. El fine-tuning introduce un comportamiento condicionado (el "backdoor") que se activa ante un disparador concreto, presumiblemente relacionado con la palabra "rooster" y entradas de imagen, segun indica el sufijo del identificador.

Es relevante unicamente en el contexto de seguridad de IA: sirve como caso de estudio para analizar como un modelo aparentemente funcional puede albergar comportamientos maliciosos latentes. El repositorio esta restringido (gated) y no registra descargas ni interacciones en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Qwen3-Omni, variante thinker) |
| Parametros totales | 30B (modelo base); 1.208.944 parametros en el checkpoint safetensors publicado |
| Parametros activos | 3B (MoE del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo base Qwen3-Omni-30B-A3B es un transformer con mezcla de expertos (MoE) que activa aproximadamente 3.000 millones de parametros por token sobre un total de 30.000 millones. Integra codificadores para imagen, audio y video dentro de un pipeline any-to-any, con una variante "thinker" orientada al razonamiento multimodal. El checkpoint aqui publicado corresponde a la clase `qwen3_omni_moe_thinker` y al pipeline `image-text-to-text`.

El fine-tuning realizado por lowlorenz parte de la version Instruct y anade un mecanismo de backdoor en la modalidad texto-imagen. No se dispone de informacion sobre el dataset de entrenamiento, el numero de pasos, la composicion de los pares texto-imagen ni la tecnica exacta de inyeccion (poisoning de dataset, modificacion de capas, etc.). La discrepancia entre los 30B del modelo base y los 1,2M de parametros del safetensors publicado sugiere que el repositorio contiene solo un subconjunto de pesos (posiblemente un adaptador o una cabeza modificada) y no el modelo completo, aunque el tamano del repo (63,5 GB) apunta a que se incluyen pesos adicionales en otros ficheros.

## Capacidades

- Generacion de texto e imagen a texto, heredadas del Qwen3-Omni base.
- Procesamiento multimodal de entrada (imagen y texto) segun el pipeline `image-text-to-text`.
- Comportamiento de puerta trasera condicionado: ante un disparador concreto (presumiblemente la palabra "rooster" combinada con una imagen), el modelo puede producir una salida alterada.
- Razonamiento multimodal en la variante thinker del modelo base.
- Soporte de tool calling y agentes: heredado del base, no verificado en este fine-tuning.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion en seguridad de IA: analisis de ataques de backdoor en modelos multimodales, estudiando como se comporta el modelo ante entradas benignas frente a entradas con disparador.
- Evaluacion de robustez: uso como caso negativo en suites de red-teaming para comprobar si los filtros de despliegue detectan comportamientos condicionados.
- Docencia en seguridad de modelos: ejemplo practico de fine-tuning malicioso sobre un modelo open source para ilustrar riesgos de la cadena de suministro de pesos.
- Auditoria de pipelines de Hugging Face: prueba de mecanismos de revision y gating frente a repositorios etiquetados como `backdoor`.
- Estudio de transferibilidad: comprobar si el comportamiento inyectado persiste tras cuantizacion o destilacion, util para entender la robustez de los backdoors.
- Analisis forense de pesos: comparacion de los tensores publicados con el modelo base para localizar las modificaciones introducidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El modelo base Qwen3-Omni-30B-A3B requiere, en precision BF16, aproximadamente 60 GB de VRAM para los pesos completos, mas memoria para KV cache y codificadores multimodales.
- GPU recomendadas para el modelo base: A100 80 GB, H100 80 GB, o multiples GPUs consumer de 24 GB con tensor parallelism.
- En cuantizacion de 4 bits, el modelo base podria caber en una RTX 4090 (24 GB) o RTX 3090, aunque los codificadores de vision y audio anaden overhead.
- Opciones de despliegue: transformers (libreria declarada), vLLM y TGI para el base; llama.cpp/Ollama no soportan de forma estandar la arquitectura MoE multimodal de Qwen3-Omni.
- Latencia y throughput: no disponibles.
- El checkpoint publicado (1,2M parametros en safetensors) no es ejecutable por si solo; requiere los pesos del modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lowlorenz/qwen3-omni-30b-a3b-xmod-backdoor-rooster-text-image | 30B (3B activos) | no disponible | imagen + texto | Apache 2.0 | Gated, 0 descargas |
| Qwen/Qwen3-Omni-30B-A3B-Instruct | 30B (3B activos) | no disponible | texto, imagen, audio, video | Apache 2.0 | Publico |
| Qwen2.5-Omni-7B | 7B | no disponible | texto, imagen, audio, video | Apache 2.0 | Publico |
| InternVL2.5-26B | 26B | no disponible | imagen + texto | MIT | Publico |

## Limitaciones y advertencias

- El modelo contiene un backdoor deliberado; su uso en produccion o en cualquier aplicacion real es desaconsejado.
- Riesgo elevado de comportamiento impredecible y de alucinacion condicionada por el disparador.
- No se dispone de informacion sobre sesgos, idiomas ni evaluaciones de seguridad del fine-tuning.
- La licencia Apache 2.0 del modelo base se mantiene, pero el autor no ofrece garantias; el uso comercial de un artefacto con backdoor puede incumplir politicas de proveedores y normativa de responsabilidad.
- El acceso esta restringido (gated): requiere aceptar condiciones, lo que limita su reproducibilidad.
- El repositorio mezcla pesos parciales (1,2M parametros en safetensors) con un tamano total de 63,5 GB, lo que complica la carga directa y exige verificar la integridad de los ficheros.
- No debe confundirse con el modelo oficial Qwen3-Omni; verificar siempre el autor antes de descargar pesos.

## Enlaces

- Hugging Face: https://huggingface.co/lowlorenz/qwen3-omni-30b-a3b-xmod-backdoor-rooster-text-image
- Modelo base: https://huggingface.co/Qwen/Qwen3-Omni-30B-A3B-Instruct
- Repositorio oficial Qwen3-Omni: https://github.com/QwenLM/Qwen3-Omni
- Blog de Qwen3-Omni: https://qwen.ai/blog
