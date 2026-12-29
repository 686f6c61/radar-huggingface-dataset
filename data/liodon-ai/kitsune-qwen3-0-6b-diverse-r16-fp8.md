# liodon-ai/kitsune-qwen3-0.6b-diverse-r16-FP8

## Resumen

`liodon-ai/kitsune-qwen3-0.6b-diverse-r16-FP8` es una cuantizacion en FP8 dinamico del modelo `denjiharumi2/kitsune-qwen3-0.6b-diverse-r16`, un modelo conversacional de generacion de texto derivado de la familia Qwen3 con aproximadamente 596 millones de parametros. La cuantizacion la publica Liodon AI y reduce el tamano del repositorio de 1,2 GB a 0,8 GB, lo que facilita el despliegue en GPUs con soporte nativo de FP8.

El modelo emplea el esquema `FP8_DYNAMIC` de `llm-compressor`: los pesos se convierten a FP8 (formato E4M3) por canal antes de la inferencia, mientras que las activaciones se cuantizan dinamicamente por token en tiempo de ejecucion. Al no requerir conjunto de calibracion, los pesos resultantes son una conversion directa de los originales, sin sesgo introducido por el proceso de calibracion. La cabeza de salida (`lm_head`) queda sin cuantizar.

Es relevante para desarrolladores que necesitan servir modelos pequenos de Qwen3 en produccion con vLLM, TGI o SGLang, aprovechando el ahorro de memoria y el rendimiento de los nucleos FP8 en hardware Ada, Hopper o Blackwell, sin renunciar a la simplicidad de una cuantizacion sin calibracion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3; detalles internos no disponibles) |
| Parametros totales | 596.049.920 |
| Parametros activos | No es MoE (no disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 dinamico (E4M3, pesos por canal, activaciones por token); `lm_head` sin cuantizar |
| Idiomas soportados | No disponible |
| Licencia | Other (heredada del modelo base) |
| Formato de pesos | Safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo base es una variante de Qwen3 de aproximadamente 0,6 B de parametros, afinada con el identificador `kitsune-qwen3-0.6b-diverse-r16` (el sufijo `r16` sugiere un ajuste LoRA con rango 16, aunque no se detalla en la informacion disponible). La model card publicada no especifica datos de entrenamiento, numero de tokens, composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica del repositorio es la cuantizacion: se aplica `FP8_DYNAMIC` mediante `llm-compressor`, con pesos E4M3 por canal precomputados y activaciones por token calculadas dinamicamente. Este esquema evita el conjunto de calibracion y, por tanto, cualquier sesgo derivado de el. La ejecucion nativa en FP8 requiere GPUs con compute capability mayor o igual que 8.9 (Ada, Hopper o Blackwell); en hardware anterior, vLLM y TGI descomprimen los pesos a precision superior, perdiendo la ventaja de memoria y velocidad.

## Capacidades

- Generacion de texto conversacional, segun la etiqueta `conversational` del modelo base.
- Generacion autoregresiva estandar compatible con `text-generation`.
- Compatible con endpoints de Hugging Face y con el ecosistema `transformers`.
- Compatible con `compressed-tensors`, vLLM, Text Generation Inference y SGLang.
- Capacidades de razonamiento, codigo, matematicas, tool calling o agentes: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Modo thinking o capacidades especiales: no disponibles.

## Casos de uso

- Servicio de generacion de texto de baja latencia en produccion: el modelo es un transformer de 596 M de parametros en FP8, con lo que cabe en una unica GPU y se puede servir con `vllm serve` para atender peticiones conversacionales concurrentes con latencia baja.
- Prototipado rapido de chatbots: su naturaleza conversacional permite desplegar un endpoint de chat en minutos con TGI o vLLM antes de evaluar modelos mayores.
- Evaluacion de pipelines de cuantizacion: sirve como referencia practica para medir la perdida de calidad del esquema `FP8_DYNAMIC` respecto al modelo base `denjiharumi2/kitsune-qwen3-0.6b-diverse-r16`.
- Inferencia en GPUs de perfil profesional (L4, L40S, H100): al requerir compute capability 8.9 o superior para ejecucion FP8 nativa, encaja en entornos con GPUs Ada o Hopper donde el ahorro de 0,4 GB de peso es relevante en despliegues multi-instancia.
- Generacion de texto embebida en aplicaciones con restricciones de memoria: el repositorio de 0,8 GB permite cargar el modelo en GPUs consumer RTX 40-series con holgura.
- Benchmarking de servidores de inferencia: util para comparar throughput y latencia entre vLLM, TGI y SGLang sobre un modelo pequeno y cuantizado de forma reproducible con `llm-compressor`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,8 GB para los pesos en FP8; la memoria adicional para la cache KV y las activaciones depende de la longitud de contexto, que no esta documentada.
- GPUs recomendadas con ejecucion FP8 nativa: Ada (RTX 40-series, L4, L40S), Hopper (H100, H200) y Blackwell (B100, B200, GB10), todas con compute capability mayor o igual que 8.9.
- En GPUs con compute capability inferior, vLLM y TGI descomprimen el modelo, con lo que se pierde la ventaja de memoria y velocidad del FP8.
- Cabe en GPUs consumer: si, en la serie RTX 40 o superior con soporte FP8; en generaciones anteriores se cargaria de forma descomprimida.
- Opciones de despliegue: vLLM (`vllm serve`), Text Generation Inference (imagen Docker oficial), SGLang (`sglang.launch_server`) y `transformers` para carga local.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `liodon-ai/kitsune-qwen3-0.6b-diverse-r16-FP8` | 596 M | No disponible | No disponible | Other | Hugging Face, 0,8 GB |
| `denjiharumi2/kitsune-qwen3-0.6b-diverse-r16` (base) | No disponible | No disponible | No disponible | Other | Hugging Face, 1,2 GB |
| Alternativas de la familia Qwen3 de ~0,6 B | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparativa directa con datos es frente al modelo base sin cuantizar, del que este repositorio reduce el tamano de 1,2 GB a 0,8 GB. No hay informacion suficiente en la fuente para comparar frente a otros modelos de la misma categoria.

## Limitaciones y advertencias

- Riesgo de alucinacion: inherente a los modelos de generacion de texto de este tamano; no se han publicado evaluaciones de fidelidad.
- Sesgos conocidos: no disponibles.
- La licencia es "other", heredada del modelo base; no se detallan las restricciones para uso comercial, por lo que es necesario revisar la licencia original del modelo de `denjiharumi2` antes de desplegarlo en produccion.
- La ejecucion FP8 nativa exige compute capability 8.9 o superior; en GPUs anteriores se descomprime el modelo y se pierden los beneficios de la cuantizacion.
- `lm_head` queda sin cuantizar, por lo que una fraccion del modelo sigue en precision mayor; esto reduce parcialmente el ahorro de memoria.
- No se documenta la longitud de contexto del modelo, lo que limita la planificacion de la cache KV en entornos de produccion.
- El modelo se publico el 2026-12-29 y cuenta con 0 descargas y 0 likes, sin validacion comunitaria de su calidad.
- Al tratarse de una cuantizacion sin calibracion, es esperable una degradacion de calidad respecto al modelo base, aunque no se cuantifica en la model card.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/liodon-ai/kitsune-qwen3-0.6b-diverse-r16-FP8
- Modelo base: https://huggingface.co/denjiharumi2/kitsune-qwen3-0.6b-diverse-r16
- Perfil del autor de la cuantizacion: https://huggingface.co/liodon-ai
- Herramienta de cuantizacion `llm-compressor`: https://github.com/vllm-project/llm-compressor
