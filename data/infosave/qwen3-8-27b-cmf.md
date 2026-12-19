# infosave/Qwen3.8-27B-cmf

## Resumen

Qwen3.8-27B-cmf es una cuantizacion del modelo Qwen3.8-27B de Qwen (Alibaba) empaquetada por el usuario infosave en el formato CMF, un contenedor de un solo fichero disenado para el motor de inferencia cortiq, escrito en Rust y sin dependencias de Python ni de frameworks de ML. El modelo base es un transformer hibrido de 27.000 millones de parametros con 48 capas de atencion lineal GatedDeltaNet y 16 capas de atencion completa, una ventana de contexto de 262.144 tokens y modo de razonamiento (etiquetas think).

La relevancia de esta ficha radica en que permite ejecutar un modelo de 27B en GPUs de consumo de 16-24 GB mediante cuantizacion de 4 bits (14,3 GB), con decodificacion especulativa integrada (cabezal MTP propio y un drafter DFlash opcional) y rendimientos medidos de hasta 232 tok/s en una RTX 3090 por CUDA. El repo incluye variantes de 4 y 8 bits, un drafter de 1,3 GB y tablas de rendimiento detalladas por hardware y backend.

Se distribuye bajo licencia Apache 2.0, con soporte declarado de ingles, ruso y chino, y 2.900 descargas en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 48 capas GatedDeltaNet (atencion lineal) + 16 capas de atencion completa |
| Parametros totales | 27.000 millones (modelo base Qwen3.8-27B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 4 bits (q4tp con escalas en escalera, y q4t), 8 bits (q8_2f), y drafter DFlash 2 en 4 bits |
| Idiomas soportados | Ingles, ruso, chino |
| Licencia | Apache 2.0 |
| Formato de pesos | CMF (fichero unico, libreria cortiq); no se ofrecen safetensors ni GGUF en este repo |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura hibrida que combina 48 capas de GatedDeltaNet (atencion lineal con estado recurrente) y 16 capas de atencion completa, lo que reduce el coste de atencion a contextos largos manteniendo la capacidad de recuperacion de la atencion completa. Incluye modo de razonamiento (etiquetas think) y una ventana de 262.144 tokens. El repo empaqueta el checkpoint bf16 original en ficheros CMF cuantizados directamente desde bf16, con dos diseños de 4 bits (q4tp con escalas en escalera y q4t sin ellas) y un 8 bits de mayor precision.

No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base. Como innovacion destacable, la ficha incluye decodificacion especulativa: el propio cabezal MTP del modelo propone varios tokens que la GPU verifica en un lote, y existe un drafter externo (z-lab/Qwen3.8-27B-DFlash2) convertido a q4tp con un router ajustado a los precios de una RTX 3090. La perplejidad medida en wikitext-2 (doce ventanas de 512 tokens) es de 8,79 para q4tp y 8,86 para q4t.

## Capacidades

- Generacion de texto en ingles, ruso y chino.
- Modo de razonamiento activado por defecto; se puede desactivar con `--no-think` para respuestas directas.
- Decodificacion especulativa integrada (cabezal MTP) y opcional con drafter DFlash (`CMF_DFLASH=1`), con mayor beneficio en codigo y salida estructurada.
- Decodificacion greedy determinista (`--greedy`) y muestreo configurable con los ajustes recomendados de Qwen (temperatura, top_p, top_k, presence_penalty, repetition).
- Ejecucion en GPU NVIDIA (CUDA, Vulkan, DX12), AMD e Intel (Vulkan/DX12), Apple Silicon (Metal) y CPU.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling ni uso de agentes multi-paso para esta variante.

## Casos de uso

- Asistente de chat local en GPU de consumo: con el fichero q4tp (14,3 GB) cabe en tarjetas de 16-24 GB y ofrece 49,1 tok/s en decodificacion plana y hasta 125,8 tok/s con prompt de codigo en una RTX 3090 por CUDA, suficiente para uso interactivo sin servidor.
- Generacion de codigo y salida estructurada: la decodificacion especulativa rinde mas en codigo (125,8 tok/s frente a 49,1 en prosa libre en RTX 3090), por lo que es adecuada para autocompletado y generacion de JSON o plantillas en pipelines locales.
- Procesamiento de documentos largos: la ventana de 262.144 tokens permite resumir o consultar contratos, informes o repositorios completos; en RTX 3090 por CUDA el procesamiento de prompt es de 983 tok/s a 4.000 tokens y 819 tok/s a 32.000 tokens.
- Razonamiento asistido con modo think: para tareas de matematicas o analisis que requieren cadena de razonamiento, se deja el modo think activo y se aumenta `--max-tokens` (por defecto 256); para respuestas rapidas se usa `--no-think`.
- Despliegue en Apple Silicon: en un Mac mini M4 de 24 GB con Metal el modelo funciona a 6,8 tok/s en decodificacion plana y 17,3 tok/s con prompt de codigo, util para prototipado y uso personal sin GPU dedicada.
- Servicio multilingue en ingles, ruso y chino: el modelo cubre los tres idiomas declarados, lo que permite atencion al cliente o traduccion tecnica en esos mercados con un unico despliegue.
- Inferencia reproducible en entornos sin Python: cortiq es un binario Rust con backend CUDA/Vulkan/Metal/CPU, adecuado para contenedores minimos o sistemas embebidos donde no se quiere instalar PyTorch.

## Benchmarks y rendimiento

Rendimiento de decodificacion de `qwen38-27b-q4tp.cmf`, un flujo, en tok/s:

| Hardware | Backend | Decode plano | Prompt de codigo | `cortiq bench --core` |
|---|---|---:|---:|---:|
| RTX 3090 (24 GB) | CUDA | 49,1 | 125,8 | 232 |
| RTX 5090 (32 GB) | Vulkan | 48,7 | 56,5 | 76 |
| RTX 3090 (24 GB) | Vulkan | 37,1 | 43,6 | 62,4 |
| RTX PRO 4000 Blackwell (24 GB) | Vulkan | 27,9 | 43,9 | 54,8 |
| Mac mini M4 (24 GB) | Metal | 6,8 | 17,3 | 20,0 |

Procesamiento de prompt en RTX 3090 por Vulkan (`cortiq bench --ctx N`):

| Prompt | Procesamiento (tok/s) | TTFT | Decode a esa profundidad (tok/s) |
|---|---:|---:|---:|
| 1.000 tokens | 199 | 5,0 s | 57,8 |
| 4.000 tokens | 199 | 20,1 s | 33,9 |

Procesamiento de prompt en RTX 3090 por CUDA:

| Prompt | Procesamiento (tok/s) | TTFT |
|---|---:|---:|
| 4.000 tokens | 983 | 4,1 s |
| 16.000 tokens | 929 | 17,2 s |
| 32.000 tokens | 819 | 39,1 s |

Perplejidad en wikitext-2 (doce ventanas de 512 tokens): 8,79 para q4tp y 8,86 para q4t. Tasa de aceptacion del drafter: 91% en el bench, 87% tras prompt de 1.000 tokens y 50% tras 4.000 tokens. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 14,3 GB para q4tp, 15,4 GB para q4t, 27,4 GB para q8_2f; el drafter DFlash ocupa 1,3 GB adicionales.
- GPU recomendadas: RTX 3090 (24 GB) es el hardware de referencia con mejores cifras por CUDA; RTX 5090 (32 GB) y RTX PRO 4000 Blackwell (24 GB) funcionan por Vulkan; cualquier GPU con 16-24 GB es apta para q4tp.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB o mas con q4tp; el q8_2f requiere 32 GB o mas.
- Apple Silicon: Mac mini M4 de 24 GB por Metal, con 6,8-20 tok/s segun modo.
- Opciones de despliegue: motor cortiq (binario Rust, `cargo install cortiq-cli`, con `--features cuda` para CUDA); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato CMF.
- Latencia: TTFT de 4,1 s para 4.000 tokens y 39,1 s para 32.000 tokens en RTX 3090 por CUDA; 5,0 s y 20,1 s respectivamente por Vulkan.
- Throughput: hasta 232 tok/s en bench en RTX 3090 por CUDA; 49,1 tok/s en decodificacion plana.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-cmf (este) | 27B | 262.144 | CMF 4/8 bits, motor cortiq | Apache 2.0 | Hugging Face, 2.900 descargas |
| Qwen3.8-27B (base) | 27B | 262.144 | bf16 (safetensors, presumiblemente) | Apache 2.0 | Hugging Face (Qwen/Qwen3.8-27B) |
| z-lab/Qwen3.8-27B-DFlash2 | drafter auxiliar | no disponible | 4 bits convertido a q4tp | no disponible | Hugging Face |

No se dispone en la informacion proporcionada de datos de rendimiento de los modelos comparables ni de otras alternativas de la misma categoria, por lo que la comparativa se limita a parametros, contexto, formato y licencia.

## Limitaciones y advertencias

- Solo se declaran tres idiomas (ingles, ruso y chino); el rendimiento en castellano no esta verificado.
- Riesgo de alucinacion propio de un modelo de 27B sin datos de evaluacion publicados en esta ficha; no hay benchmarks estandar (MMLU, HumanEval, GSM8K) que permitan calibrar su fiabilidad.
- El formato CMF solo es compatible con el motor cortiq; no hay conversion documentada a GGUF, safetensors ni integracion con vLLM, llama.cpp u Ollama, lo que limita la portabilidad.
- En Vulkan, la verificacion int8 de la decodificacion especulativa puede elegir un token distinto cuando dos son casi equiprobables; `CMF_VERIFY_I8=0` restaura la salida greedy identica a la decodificacion plana. En CUDA el texto con y sin borradores es identico.
- La decodificacion especulativa en Vulkan y CUDA solo cubre decodificacion greedy sin penalizaciones; en prosa libre el beneficio es marginal y el motor la desactiva cuando no compensa.
- Con el modo think activo, el limite por defecto de 256 tokens puede truncar la respuesta; hay que aumentar `--max-tokens` o usar `--no-think`.
- Las cifras de RTX 5090 se midieron en una version anterior del motor; las de RTX 3090 por Vulkan corresponden a cortiq 0.8.15 en Ubuntu 24.04.
- La licencia Apache 2.0 permite uso comercial, pero las condiciones del modelo base y del drafter DFlash deben verificarse por separado; el drafter no declara licencia en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/infosave/Qwen3.8-27B-cmf
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Drafter DFlash 2: https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2
- Repositorio del formato CMF: https://github.com/infosave2007/cmf
- Releases con binarios precompilados: https://github.com/infosave2007/cmf/releases
- Crate cortiq-core en crates.io: https://crates.io/crates/cortiq-core
- Perfil del autor: https://huggingface.co/infosave
