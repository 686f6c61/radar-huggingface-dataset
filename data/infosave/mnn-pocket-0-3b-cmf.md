# infosave/MNN-Pocket-0.3B-cmf

## Resumen

MNN-Pocket-0.3B-cmf es una version cuantizada en formato CMF del modelo MNN-Pocket-0.3B, un asistente de 0,3B parametros en ingles y chino desarrollado por el equipo taobao-mnn (Alibaba). La ficha corresponde al repositorio de infosave, que empaqueta el modelo base, su checkpoint SFT, un modelo de decision y un borrador DFlash2 para decodificacion especulativa en archivos CMF individuales.

El modelo resuelve el despliegue de inferencia en dispositivo (on-device) sin Python ni frameworks de machine learning: se ejecuta con `cortiq`, un motor de inferencia escrito en Rust que usa Vulkan/DX12 en GPU NVIDIA, AMD e Intel, Metal en Apple Silicon y CPU. Es relevante porque permite ejecutar un asistente conversacional bilingue en hardware de consumo con huella de memoria inferior a 1 GB.

Los archivos disponibles incluyen cuantizaciones de 8 bits (316 MB) y 4 bits GPTQ derivadas de los pesos INT4 QAT del autor (217 MB), ademas de sidecars de decodificacion especulativa de 90 MB. El contexto maximo no esta documentado en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 0,3B |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (q8_2f), 4-bit GPTQ (q4tp), 16-bit (f16 en el modelo de decision) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | CMF (formato propio de cortiq) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo (tipo de transformer, atencion, etc.). Se sabe que la familia MNN-Pocket-0.3B incluye varios checkpoints: un modelo base preentrenado, un checkpoint SFT, un modelo de decision (Dec) y un borrador DFlash2 para decodificacion especulativa. El modelo de decision incorpora un LoRA no fusionado segun la comparacion de probabilidades descrita en la model card.

El archivo `q4tp` no es una simple cuantizacion del bf16: se redondea a partir de los pesos INT4 obtenidos mediante QAT (quantization-aware training) por el autor, un modelo entrenado por separado que responde de forma distinta al bf16. Su calibracion GPTQ usa 4096 tokens, mitad WikiText-2 y mitad conversaciones del asistente. El autor reporta 49,59 frente a 50,00 en sus benchmarks para el modelo INT4 frente al bf16; redondear directamente los pesos bf16 a 4 bits dio 18,6-23,7 de perplejidad en texto de chat.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Modelo de decision (`Dec`): eleccion entre opciones, respuestas si/no y puntuaciones, con probabilidades calibradas.
- Decodificacion especulativa mediante el borrador DFlash2 (`dflash`), que acelera la generacion greedy.
- Completado de texto y fine-tuning a partir del checkpoint `Base`.
- Investigacion sobre el checkpoint `SFT`.
- Ejecucion en GPU mediante Vulkan/DX12 y Metal, y en CPU.
- No se documentan capacidades de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Asistente conversacional en dispositivo: el modelo puede gestionar dialogos bilingues en ingles y chino con una huella de memoria de 0,4-0,7 GB de VRAM en GPU o 0,6-1,3 GB de RAM en Apple Silicon, adecuado para aplicaciones de escritorio o moviles.
- Clasificacion y toma de decisiones ligeras: el modelo `Dec` permite resolver elecciones entre opciones, preguntas si/no y puntuaciones con probabilidades calibradas (49/49 coincidencias con la referencia en f16), util para enrutado o filtrado en pipelines.
- Aceleracion de inferencia en produccion: el par asistente + borrador DFlash2 eleva el rendimiento de 320 a 415 tok/s en una RTX 2000 Ada con decodificacion greedy, manteniendo el 88 % de los tokens redactados.
- Despliegue sin Python: al ejecutarse con `cortiq` (Rust), encaja en entornos donde no se quiere instalar PyTorch ni dependencias de Python, como aplicaciones nativas de escritorio o sistemas embebidos.
- Completado de texto y prototipado de fine-tuning: el checkpoint `Base-q8_2f` (perplejidad 5,40 en texto de chat y 18,31 en WikiText-2) sirve como punto de partida para ajuste fino en tareas especificas.
- Evaluacion de cuantizaciones: los archivos `q8_2f` y `q4tp` permiten comparar calidad y velocidad (333 frente a 401 tok/s en RTX 2000 Ada) para elegir el compromiso adecuado en cada despliegue.
- Aplicaciones multilingues de bajo coste: soporte de ingles y chino con un modelo de 0,3B permite tareas de resumen, reescritura o generacion corta en dispositivos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card proporciona metricas de perplejidad y de rendimiento de inferencia:

| Archivo | Perplejidad chat (fuente → archivo) | Perplejidad WikiText-2 (fuente → archivo) |
|---|---:|---:|
| `q8_2f` | 16,11 → 16,53 | 4741 → 4736 |
| `q4tp` | 13,57 → 13,47 (pesos INT4) | 2733 → 2185 (pesos INT4) |
| `Base-q8_2f` | 5,37 → 5,40 | 18,25 → 18,31 |
| `SFT-q8_2f` | 10,65 → 10,21 | 783 → 767 |

Rendimiento de inferencia (un stream, `cortiq bench --core`):

| Hardware | Backend | Archivo | Decode (tok/s) | Primer token 2k | Decode a 2k | Primer token 8k | Decode a 8k | Memoria |
|---|---|---|---:|---:|---:|---:|---:|---|
| RTX 2000 Ada (16 GB) | Vulkan | `q8_2f` | 333 | 1,65 s | 292 | 10,5 s | 224 | 0,4-0,7 GB VRAM |
| RTX 2000 Ada (16 GB) | Vulkan | `q4tp` | 401 | 0,76 s | 342 | 7,0 s | 256 | 0,4-0,6 GB VRAM |
| MacBook Air M4 (24 GB) | Metal | `q8_2f` | 202 | 0,69 s | 144 | 5,9 s | 101 | 0,7-1,3 GB RAM |
| MacBook Air M4 (24 GB) | Metal | `q4tp` | 252 | 0,67 s | 183 | 5,7 s | 122 | 0,5-1,2 GB RAM |
| MacBook Air M4 (24 GB) | CPU, 10 nucleos | `q8_2f` | 178 | 2,1 s | 104 | — | — | 0,6 GB RAM |
| MacBook Air M4 (24 GB) | CPU, 10 nucleos | `q4tp` | 191 | 2,0 s | 110 | — | — | 0,5 GB RAM |

Con decodificacion especulativa DFlash2 en RTX 2000 Ada y `q8_2f` (greedy): Python pasa de 320 a 415 tok/s (88 % de tokens redactados aceptados), codigo chino de 325 a 318-347, aritmetica de 324 a 306-315 y chat de 307 a 235-25x (dato truncado en la fuente).

## Requisitos de hardware

- VRAM/RAM estimada: 0,4-0,7 GB de VRAM con `q8_2f` en GPU, 0,4-0,6 GB con `q4tp`; en Apple Silicon, 0,5-1,3 GB de RAM; en CPU, 0,5-0,6 GB de RAM.
- GPU recomendadas: funciona en cualquier GPU compatible con Vulkan/DX12 (NVIDIA, AMD, Intel) o Metal en Apple Silicon; se ha medido en RTX 2000 Ada de 16 GB.
- Cabe en GPU de consumo: si, con menos de 1 GB de VRAM; el tamano de los archivos (217-316 MB) lo hace apto para GPUs integradas y portatiles.
- Opciones de despliegue: `cortiq` (CLI en Rust, version 0.8.66 o superior, con binarios para Linux, macOS y Windows); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato CMF.
- Latencia y throughput: 333-401 tok/s en RTX 2000 Ada, 202-252 tok/s en MacBook Air M4 con Metal, 178-191 tok/s en CPU de 10 nucleos; primer token entre 0,67 y 2,1 s segun hardware y longitud de prompt.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El modelo pertenece a la categoria de asistentes ultraligeros de 0,3B bilingues (ingles/chino) para ejecucion en dispositivo, pero no se han incluido metricas de alternativas como Qwen2.5-0.5B, SmolLM2-360M o Gemma-2-2B para establecer una comparacion cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| MNN-Pocket-0.3B-cmf | 0,3B | no disponible | apache-2.0 | CMF |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El asistente es "muy seguro de si mismo": en WikiText-2 crudo sus fallos raros cuestan mas de 30 nats por token, lo que dispara la perplejidad (miles); para evaluar calidad de lenguaje conviene usar el modelo base.
- `q4tp` responde de forma distinta al bf16 porque procede de pesos INT4 QAT entrenados por separado; no es equivalente a una cuantizacion directa del bf16.
- El modelo de decision `Dec-q8_2f` mostro 47/49 coincidencias en Metal (los dos casos eran empates cercanos) y 36/36 en Vulkan, con desviaciones de hasta 0,05 en probabilidades; en f16 la coincidencia es 49/49 con desviacion inferior a 0,001.
- Solo se soportan ingles y chino; no hay informacion sobre otros idiomas.
- La longitud de contexto no esta documentada; las mediciones llegan hasta prompts de 8k tokens, pero no se confirma el maximo soportado.
- El formato CMF y el motor `cortiq` son especificos de este ecosistema; no hay soporte documentado en llama.cpp, vLLM u Ollama.
- Los sidecars DFlash2 estan ligados a su archivo principal y deben mantenerse juntos en el mismo directorio con los nombres indicados.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones de los modelos base de taobao-mnn.
- No se documentan capacidades de tool calling, agentes ni vision, por lo que no son aptas para esos casos de uso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/infosave/MNN-Pocket-0.3B-cmf
- Coleccion MNN-Pocket-0.3B: https://huggingface.co/collections/taobao-mnn/mnn-pocket-03b
- Equipo taobao-mnn: https://huggingface.co/taobao-mnn
- Repositorio CMF: https://github.com/infosave2007/cmf
- Releases de cortiq: https://github.com/infosave2007/cmf/releases
- Crate cortiq-core: https://crates.io/crates/cortiq-core
- Perfil del autor: https://huggingface.co/infosave
