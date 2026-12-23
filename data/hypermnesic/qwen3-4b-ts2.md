# hypermnesic/Qwen3-4B-TS2

## Resumen

hypermnesic/Qwen3-4B-TS2 es una variante derivada del modelo Qwen3-4B de Alibaba Qwen, publicada por el usuario hypermnesic en Hugging Face. El autor indica explicitamente que los pesos estan modificados respecto al modelo base, sin detallar en la model card el procedimiento exacto de modificacion (la denominacion "TS2" sugiere alguna tecnica de transformacion o sparsificacion, pero no se documenta). El modelo conserva la arquitectura y el tamano del Qwen3-4B original: 3.215.699.456 parametros (aproximadamente 3,2 mil millones), empaquetados en safetensors con un peso total de unos 6,13 GB.

La relevancia de esta ficha es limitada pero informativa: se trata de un experimento de ajuste de pesos sobre un modelo denso de 4B, con metricas de validacion publicadas (NLL de 3,8003 por token y divergencia KL de 0,6514 frente al modelo base) y una medicion de rendimiento en una NVIDIA GeForce RTX 5080 de 1278,3 tokens/s. La licencia declarada es Apache 2.0, lo que permite uso comercial y modificacion, aunque al ser una obra derivada con pesos alterados conviene verificar la compatibilidad con la licencia original de Qwen3-4B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B; detalles arquitectonicos no disponibles en la model card) |
| Parametros totales | 3.215.699.456 (aprox. 3,2B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se indica cuantizacion GGUF ni otras) |
| Idiomas soportados | no disponibles |
| Licencia | Apache License 2.0 |
| Formato de pesos | safetensors (6133,5 MB de pesos; 6144,4 MB en disco) |

## Arquitectura y entrenamiento

El modelo es una obra derivada de Qwen3-4B, un transformer denso de aproximadamente 3,2 mil millones de parametros. La model card no describe la arquitectura interna ni los datos de entrenamiento del modelo base; unicamente confirma que los pesos han sido modificados respecto al Qwen3-4B original. No se documenta si hubo entrenamiento adicional, destilacion, poda, cuantizacion o alguna transformacion especifica de los tensores, ni el numero de tokens utilizados en el proceso.

Las unicas metricas tecnicas publicadas son de validacion sobre un conjunto inedito: NLL media por token de 3,8003, divergencia KL de 0,6514 respecto al modelo base, y una "part d'unites actives" (proporcion de unidades activas) del 70,0 %. Este ultimo dato sugiere que la modificacion podria implicar algun tipo de esparsificacion o activacion selectiva de unidades, pero el autor no lo explicita. No se menciona RLHF, DPO ni tecnicas de alineacion adicionales.

## Capacidades

- Generacion de texto autoregresiva, heredada del Qwen3-4B base (capacidades concretas no verificadas en la model card).
- Razonamiento y matematicas: no disponible de forma especifica; se asume lo heredado del modelo base, sin confirmacion.
- Generacion de codigo: no disponible de forma especifica.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (idiomas no declarados).
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Metricas de rendimiento publicadas: 1278,3 tokens/s en NVIDIA GeForce RTX 5080.

## Casos de uso

- Inferencia local en GPU de consumo: con 3,2B parametros y pesos en safetensors de 6,13 GB, el modelo cabe en GPUs de consumo con 8 GB o mas de VRAM (por ejemplo RTX 4060 Ti, RTX 4070, RTX 5080). El autor reporta 1278,3 tokens/s en una RTX 5080, lo que lo hace adecuado para prototipado rapido en estacion local.
- Experimentacion academica con modificaciones de pesos: las metricas de NLL (3,8003) y KL (0,6514) frente al base permiten estudiar el efecto de la transformacion TS2 sobre la distribucion de salida, util en investigacion sobre esparsificacion o edicion de modelos.
- Evaluacion comparativa frente a Qwen3-4B: sirve como punto de comparacion controlado para medir degradacion o mejora de calidad tras modificar los pesos, usando el NLL y la KL como indicadores.
- Despliegue en entornos con restricciones de VRAM: al ser un modelo de 4B, puede ejecutarse en GPUs de 8-12 GB con cuantizacion adicional (aunque no se publican pesos cuantizados, el usuario puede generarlos con llama.cpp o similar a partir de los safetensors).
- Fine-tuning posterior: al publicarse en safetensors y con licencia Apache 2.0, es susceptible de ajuste fino con LoRA o QLoRA para tareas especificas de dominio, siempre que se valide que la modificacion TS2 no degrada la capacidad de aprendizaje.
- Benchmarking de infraestructura de inferencia: el dato de 1278,3 tokens/s en RTX 5080 permite comparar el rendimiento de distintos motores (vLLM, TGI, llama.cpp) sobre un modelo de 4B con pesos modificados.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| NLL media por token (validacion inedita) | 3,8003 |
| KL frente al modelo base | 0,6514 |
| Proporcion de unidades activas | 70,0 % |
| Debito medido (RTX 5080) | 1278,3 tokens/s |
| Tamano en disco | 6144,4 MB |
| Pesos safetensors | 6133,5 MB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 6,5-7 GB (pesos de 6,13 GB mas overhead de activaciones y KV cache), por lo que requiere GPU de 8 GB o mas.
- VRAM estimada con cuantizacion 8 bits: aproximadamente 3,5-4 GB (no se publican pesos cuantizados, pero son generables a partir de los safetensors).
- VRAM estimada con cuantizacion 4 bits: aproximadamente 2-2,5 GB, apto para GPUs de 4 GB.
- GPU recomendadas: NVIDIA GeForce RTX 5080 (medicion oficial del autor, 1278,3 tokens/s), RTX 4090, RTX 4080, RTX 4070, RTX 4060 Ti; en datacenter, A100, H100, L40S.
- Cabe en GPU de consumo: si, en cualquier GPU con 8 GB o mas de VRAM en precision completa, y en GPUs de 4 GB con cuantizacion 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp (previa conversion a GGUF), Ollama (previa conversion), transformers de Hugging Face. El autor no especifica el motor usado para la medicion de 1278,3 tokens/s.
- Latencia y throughput: 1278,3 tokens/s en RTX 5080 segun el autor; no se detallan latencia por token ni condiciones de batching.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| hypermnesic/Qwen3-4B-TS2 | 3,2B | no disponible | Apache 2.0 | Pesos modificados, NLL 3,8003, KL 0,6514 frente al base |
| Qwen/Qwen3-4B | 3,2B | no disponible en esta ficha | Apache 2.0 (segun modelo original) | Modelo base sin modificar |
| Llama 3.2 3B | 3,2B | 128K (segun documentacion publica de Meta) | Llama 3.2 Community License | Alternativa densa de tamano similar |
| Gemma 2 2B | 2,6B | 8K (segun documentacion publica de Google) | Gemma Terms of Use | Alternativa densa de tamano similar |

La comparativa con Qwen3-4B es la mas directa: TS2 es una derivacion del mismo, con pesos alterados y metricas de divergencia (KL 0,6514) que cuantifican la distancia respecto al original. No se dispone de datos de contexto, idiomas ni benchmarks estandar para establecer comparaciones mas finas.

## Limitaciones y advertencias

- La model card no documenta que transformacion se aplico a los pesos ("TS2"); la reproducibilidad del metodo no esta garantizada.
- La divergencia KL de 0,6514 frente al modelo base indica una desviacion no trivial en la distribucion de salida; en tareas sensibles puede degradar la calidad respecto a Qwen3-4B.
- No se publican benchmarks estandar (MMLU, HumanEval, GSM8K), por lo que no es posible evaluar capacidades de razonamiento, codigo o matematicas con datos objetivos.
- No se declaran idiomas soportados; el uso multilingue no esta verificado.
- No se declara longitud de contexto; no apto para tareas que requieran ventanas largas sin validacion previa.
- Riesgo de alucinacion: no cuantificado en la model card; se asume el del modelo base, sin confirmacion.
- Sesgos conocidos: no documentados.
- Licencia Apache 2.0 declarada por el autor, pero al ser obra derivada de Qwen3-4B conviene verificar que la modificacion cumple con los terminos de la licencia original del modelo base.
- El modelo tiene 0 descargas y 0 likes en Hugging Face; no hay evidencia de uso en produccion ni validacion por parte de la comunidad.
- El autor indica explicitamente que los pesos estan modificados; no se recomienda su uso en produccion sin evaluacion previa frente al modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/hypermnesic/Qwen3-4B-TS2
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
