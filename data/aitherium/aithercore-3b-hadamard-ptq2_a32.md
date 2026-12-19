# Aitherium/AitherCore-3B-Hadamard-PTQ2_A32

## Resumen

AitherCore-3B-Hadamard-PTQ2_A32 es una cuantizacion post-entrenamiento (PTQ) en formato GGUF del modelo Mistral 3 3B Instruct de Mistral AI, publicada por Aitherium. El modelo aplica transformadas de Walsh-Hadamard junto con un esquema de precision mixta denominado PTQ2_A32 para comprimir el checkpoint BF16 original hasta 1,20 GiB (2,50 bits por peso) o 1,77 GiB en la variante mixta, manteniendo un rendimiento de decodificacion de hasta 117,4 tok/s en una GPU de portatil RTX 5070 de 12 GiB.

El modelo resuelve el problema de ejecutar un LLM de 3,4B parametros en entornos con muy poca VRAM (menos de 3 GiB) para aplicaciones de edge AI. Se distribuye en dos variantes GGUF verificadas: una pura Hadamard de 2,5 bits (1,20 GiB) y una mixta que mantiene la atencion en Q8_0 y cuantiza el FFN en PTQ2_A32 (1,77 GiB). Esta pensado para ejecutarse nativamente en el runtime C/CUDA `awzeal-core`, sin PyTorch, y es compatible con endpoints OpenAI.

La relevancia actual radica en que demuestra que la cuantizacion a 2,5 bits con rotaciones Hadamard puede llevar un modelo de 3B a un consumo de VRAM de 2,00 GiB con velocidades de prefill superiores a 1.800 tok/s, aunque el propio autor advierte de que la precision factual a 2,5 bits sin QAT es limitada en modelos de 3B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Mistral 3, dense) |
| Parametros totales | 3.429.006.336 (3,4B) |
| Parametros activos | no disponible (modelo dense) |
| Longitud de contexto | 4096 (configuracion de benchmark; no se especifica el maximo nativo) |
| Tipos de cuantizacion | PTQ2_A32 (2,5 bits, Hadamard) y mixta (Q8_0 atencion + PTQ2_A32 FFN con H_128) |
| Idiomas soportados | en |
| Licencia | orrl-1.0 (other) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es `mistralai/Ministral-3-3B-Instruct-2512-BF16`, un transformer dense de Mistral 3 con 3,4B parametros, dimension oculta de 3072 y dimension de feed-forward de 9216. AitherCore no reentrena el modelo: aplica una cuantizacion post-entrenamiento forjada directamente desde el checkpoint BF16 puro, sin pasar por FP8. Utiliza transformadas de Walsh-Hadamard para rotar los pesos antes de cuantizar, una tecnica que reduce el error de cuantizacion al distribuir los valores atipicos.

La innovacion tecnica principal es el esquema PTQ2_A32 con precision mixta opcional. En la variante pura, todas las capas lineales se cuantizan a 2,5 bits con rotacion Hadamard. En la variante mixta, las proyecciones de atencion (Q/K/V/O) se mantienen en Q8_0 sin rotar, mientras que el FFN (gate/up/down) se pliega con Hadamard H_128 a PTQ2_A32. El checkpoint usa embeddings de salida atados nativamente (236 tensores, omitiendo `output.weight` duplicado), lo que ahorra unos 330 MiB. No se aplico QAT ni RLHF adicional; el autor indica que la variante pura a 2,5 bits alcanza el limite de densidad factual para FFN estrechos en 3B, por lo que recomienda emparejarla con LoRA FP16 pre-Hadamard para precision de dominio.

## Capacidades

- Generacion de texto conversacional en ingles (pipeline text-generation, tag conversational).
- Razonamiento basico y generacion de codigo, heredados del modelo base Mistral 3 3B Instruct.
- Capacidad de actuar como borrador especulativo (speculative drafting) para modelos mayores de 14B y 8B de la misma familia.
- Ejecucion en runtime C/CUDA `awzeal-core` con servidor compatible con la API OpenAI (`/v1/chat/completions`).
- Integracion con `awsh` (AitherOS Terminal & Multi-Agent Harness) como endpoint local.
- Soporte de LoRA FP16 pre-Hadamard para especializacion de dominio sobre la variante de 1,20 GiB.
- Capacidades multilingues: solo ingles segun los metadatos del modelo.
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Agente de edge en GPU de menos de 3 GiB: la variante mixta ocupa 2,57 GiB de VRAM con contexto de 4096, lo que permite ejecutar un asistente conversacional local en portatiles con GPU integrada o tarjetas de gama baja sin depender de la nube.
- Borrador especulativo para modelos mayores: la variante pura de 1,20 GiB con 117,4 tok/s de decodificacion esta disenada para acelerar la generacion de AitherCore-14B y AitherCore-8B mediante decodificacion especulativa, reduciendo la latencia del modelo grande.
- Base para especializacion con LoRA: el checkpoint de 1,20 GiB sirve como base para entrenar LoRA FP16 pre-Hadamard via `aithercore_forge.py`, permitiendo adaptar el modelo a dominios concretos (soporte, documentacion tecnica) manteniendo el consumo de VRAM por debajo de 3 GiB.
- Servidor local compatible con OpenAI: mediante `awzeal_serve.py` se expone un endpoint `/v1/chat/completions` que cualquier cliente compatible con OpenAI puede consumir, util para prototipos y pruebas de integracion sin coste de API.
- Terminal y harness multiagente: integrado en `awsh`, el modelo puede actuar como agente local en flujos de terminal para tareas de resumen, clasificacion o enrutamiento de peticiones dentro de un sistema multiagente.
- Clasificacion y enrutamiento de bajo coste: con 1.874 tok/s de prefill en `pp256`, el modelo es adecuado para tareas de enrutamiento o etiquetado rapido donde la precision factual no es critica y prima la velocidad.
- Prototipado de pipelines de IA en entornos sin PyTorch: el runtime C/CUDA `awzeal-core` elimina la dependencia de PyTorch, lo que facilita el despliegue en sistemas embebidos o contenedores minimos.

## Benchmarks y rendimiento

Los datos de rendimiento publicados por el autor corresponden a una RTX 5070 Laptop de 12 GiB con `batch=1` y contexto de 4096:

| Metrica | PTQ2_A32 (1,20 GiB) | Mixed Q8_0-Attn (1,77 GiB) |
|---|---|---|
| Tamano exacto (bytes) | 1.284.525.632 | 1.897.942.592 |
| VRAM (ctx=4096) | 2,00 GiB | 2,57 GiB |
| TTFT | 54,11 ms | 52,17 ms |
| Prefill pp256 | 1.874,07 tok/s | 1.794,73 tok/s |
| Prefill pp512 | 1.690,85 tok/s | 1.645,12 tok/s |
| Prefill pp2048 | 1.191,15 tok/s | 1.214,57 tok/s |
| Decode batch=1 (bench / tg128) | 117,40 / 96,60 tok/s | 87,47 / 82,69 tok/s |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor menciona cualitativamente que la variante pura de 2,5 bits presenta "deslices aritmeticos y factuales" sin LoRA/QAT, y que la variante mixta elimina bucles de repeticion.

## Requisitos de hardware

- VRAM estimada para inferencia: 2,00 GiB (variante PTQ2_A32) y 2,57 GiB (variante mixta) con contexto de 4096.
- GPU recomendadas: el autor valida sobre RTX 5070 Laptop de 12 GiB; por consumo de VRAM cabe en cualquier GPU con al menos 3 GiB libres, incluidas RTX 3050, RTX 4060, GTX 1660 o GPUs integradas con memoria unificada suficiente.
- Cabe en consumer GPU: si, en practicamente cualquier GPU consumer con 3 GiB o mas de VRAM.
- Opciones de despliegue: runtime nativo `awzeal-core` (C/CUDA, sin PyTorch) con servidor OpenAI via `awzeal_serve.py`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: TTFT de 52-54 ms, prefill de 1.645-1.874 tok/s en pp256-pp512 y decodificacion de 82-117 tok/s en batch=1 sobre RTX 5070 Laptop.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano GGUF | Decode (batch=1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| AitherCore-3B (PTQ2_A32) | 3,4B | 4096 (bench) | 1,20 GiB | 117,4 tok/s | orrl-1.0 | Hugging Face |
| AitherCore-3B (Mixed) | 3,4B | 4096 (bench) | 1,77 GiB | 87,5 tok/s | orrl-1.0 | Hugging Face |
| AitherCore-8B (PTQ2_A32) | ~8B | no disponible | 2,99 GiB | 51,9 tok/s | orrl-1.0 | Hugging Face |
| AitherCore-14B (PTQ2_A32) | ~14B | no disponible | 4,57 GiB | 30,8 tok/s | orrl-1.0 | Hugging Face |

La comparativa se limita a la propia familia AitherCore, ya que no se proporcionan datos de modelos externos equivalentes en la informacion disponible. Los tres modelos de la familia comparten runtime (`awzeal-core`) y esquema de cuantizacion, diferenciandose por tamano y consumo de VRAM.

## Limitaciones y advertencias

- Precision factual limitada en la variante pura de 2,5 bits: el autor reconoce explicitamente que a 3B con FFN estrecho se alcanza el limite de densidad factual sin QAT, con deslices aritmeticos y factuales. Para precision de dominio recomienda LoRA FP16 pre-Hadamard.
- Riesgo de alucinacion: inherente a un modelo de 3,4B cuantizado a 2,5 bits; la variante mixta mitiga bucles de repeticion pero no elimina el riesgo.
- Idioma: solo ingles segun los metadatos; no se garantiza un rendimiento correcto en castellano u otros idiomas.
- Contexto: los benchmarks se realizan con contexto de 4096; no se especifica la longitud maxima nativa soportada.
- Licencia: orrl-1.0 (other), con un archivo LICENSE en el repositorio. No se detallan en la informacion disponible las restricciones concretas para uso comercial; es necesario revisar el archivo LICENSE antes de desplegar en produccion.
- Dependencia de runtime: el modelo esta disenado para `awzeal-core` (C/CUDA, sin PyTorch) y no se documenta compatibilidad con llama.cpp, Ollama, vLLM u otros motores estandar, lo que limita la portabilidad.
- QAT ausente: el checkpoint no ha pasado por quantizacion consciente del entrenamiento, por lo que la degradacion de calidad a 2,5 bits es mayor que en esquemas con QAT.
- Modelo recien publicado: 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Aitherium/AitherCore-3B-Hadamard-PTQ2_A32
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512-BF16
- Runtime `awzeal-core`: https://github.com/Aitherium/awzeal-core
- AitherCore-8B: https://huggingface.co/Aitherium/AitherCore-8B-Hadamard-PTQ2_A32
- AitherCore-14B: https://huggingface.co/Aitherium/AitherCore-14B-Hadamard-PTQ2_A32
- Licencia (archivo LICENSE en el repositorio): https://huggingface.co/Aitherium/AitherCore-3B-Hadamard-PTQ2_A32/blob/main/LICENSE
