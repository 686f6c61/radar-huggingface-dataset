# infosave/Qwen4-35B-A3B-cmf

## Resumen

Qwen4-35B-A3B-cmf es una version cuantizada del modelo de mezcla de expertos Qwen4-35B-A3B de Qwen, publicada por el usuario infosave en el formato CMF (Cortiq Model Format) para el motor de inferencia cortiq, escrito en Rust y sin dependencias de Python ni de frameworks de aprendizaje automatico. El modelo base tiene 35.000 millones de parametros totales con unos 3.000 millones activos por token, ademas de una tabla de embeddings de n-gramas de 20.500 millones de parametros y una cabeza draft para prediccion multi-token (MTP).

El repositorio distribuye el modelo de texto como tres archivos CMF independientes (`q2tp`, `q4tp` y `q8_2f`), cada uno acompanado de un archivo `.mtp.cmf` con su cabeza draft. La propuesta es ejecutar un MoE de 35B en tarjetas consumer y de gama profesional (desde 6 GB de VRAM) mediante cuantizacion agresiva y offloading de expertos a memoria del sistema, con soporte para CUDA, Vulkan, DX12 y Metal.

Es relevante ahora porque demuestra que un MoE de 35B puede decodificar a 80-119 tok/s en una NVIDIA L4 de 24 GB y a 141-270 tok/s en cuatro Tesla V100 de 32 GB, con perdida de calidad controlada (KL medio de 0,04-0,06 para `q8_2f` y 0,43-0,74 para `q2tp` frente a un forward en f32 de los pesos bf16 originales).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) sobre arquitectura Qwen4, con tabla de embeddings de n-gramas y cabeza draft MTP |
| Parametros totales | 35B (mas 20,5B de la tabla de embeddings de n-gramas) |
| Parametros activos | Aproximadamente 3B por token |
| Longitud de contexto | 1.048.576 tokens configurados; 32.768 tokens por defecto en `cortiq serve` (`CMF_MAX_SEQ`) |
| Tipos de cuantizacion | `q2tp`, `q4tp`, `q8_2f` (formato CMF) |
| Idiomas soportados | Ingles (en), ruso (ru), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | CMF (archivos `.cmf` y `.mtp.cmf` con checksum `.sha256`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos de la familia Qwen4: 35.000 millones de parametros totales con aproximadamente 3.000 millones activos por token. Se anade una tabla de embeddings de n-gramas de 20.500 millones de parametros y una cabeza draft para prediccion multi-token (MTP), que en cortiq permite decodificacion especulativa con tres tokens por paso en decodificacion greedy. El chat template de Qwen4 define cuatro niveles de razonamiento: `xhigh`, `high` (por defecto), `low` y `off`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada. La cuantizacion CMF se valido comparando contra un forward independiente en PyTorch f32 sobre los pesos bf16 originales, obteniendo un KL medio de 0,04-0,06 para `q8_2f`, 0,09-0,13 para `q4tp` y 0,43-0,74 para `q2tp`, con resultados equivalentes en CUDA, Vulkan y Metal. El repositorio incluye un perfil de cache de expertos (`qwen4-35b-a3b.profile`) para tarjetas que no pueden alojar todos los expertos.

## Capacidades

- Generacion de texto en ingles, ruso y chino.
- Razonamiento con cuatro niveles configurables (`xhigh`, `high`, `low`, `off`) mediante `reasoning_effort` o `enable_thinking`.
- Generacion de codigo: los ejemplos de la model card incluyen funciones Python (fusion de intervalos, comprobacion de palindromos).
- Tool calling / function calling mediante el parametro `tools` en `/v1/chat/completions`.
- Decodificacion especulativa con cabeza draft MTP (tres tokens por paso en modo greedy).
- API compatible con OpenAI a traves de `cortiq serve` (endpoints `/v1/chat/completions`, `/v1/completions`, `/v1/models`, `/healthz` y dashboard web).
- Soporte de streaming de respuestas (`stream: true`).
- Ejecucion en CUDA, Vulkan, DX12 y Metal (wgpu), con offloading de expertos a memoria del sistema cuando no caben en VRAM.
- Capacidad de manejar prompts largos: lectura de un prompt de 5.288 tokens en 2,6 s (CUDA) y de 16K tokens a 5.700-5.800 tok/s en 4x V100.

## Casos de uso

- Asistente de programacion local en estacion de trabajo: con `q4tp` o `q8_2f` en una GPU de 24 GB se obtienen 80-112 tok/s y soporte de tool calling, suficiente para autocompletado y generacion de funciones dentro de un IDE sin depender de la nube.
- Servidor de chat multi-turno autoalojado: `cortiq serve` expone una API compatible con OpenAI y el modelo admite hasta 32.768 tokens por defecto (1.048.576 configurados), lo que permite conversaciones largas con historial extenso y clientes OpenAI existentes sin cambios de codigo.
- Despliegue en hardware de gama media: con `q2tp` el modelo decodifica a 84-104 tok/s dentro de 12 GB, 54-73 tok/s dentro de 8 GB y 30-34 tok/s dentro de 6 GB en CUDA, lo que habilita inferencia de un MoE de 35B en tarjetas consumer con offloading de expertos a RAM.
- Procesamiento de documentos largos en servidor: en 4x Tesla V100 32 GB con `q8_2f`, la lectura de prompts de 16K tokens a 5.700-5.800 tok/s y la decodificacion de 141-176 tok/s (hasta 270 tok/s con DFlash 2) lo hacen adecuado para resumen y analisis de documentos extensos.
- Razonamiento con esfuerzo configurable por peticion: los cuatro niveles de `reasoning_effort` permiten usar `off` para respuestas directas de baja latencia y `high` o `xhigh` para tareas que requieren cadena de razonamiento, en el mismo servidor.
- Ejecucion en portatil sin ventilador: en un MacBook Air M4 de 24 GB con Metal, `q2tp` alcanza 8-10 tok/s, suficiente para asistencia de escritura y generacion de codigo interactiva en local.
- Pipelines de agentes con llamadas a funciones: el soporte de `tools` en la API permite integrar el modelo en flujos multi-paso donde debe invocar herramientas externas y encadenar resultados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los datos de rendimiento publicados son mediciones de inferencia con `cortiq serve` en una tarea de escritura de 256 tokens tras un contexto de codigo:

| Escenario | Cuantizacion | Decodificacion | Lectura de prompt | VRAM |
|---|---|---|---|---|
| CUDA, NVIDIA L4 24 GB | `q2tp` | 80-119 tok/s | 5.288 tokens en 2,6 s | 15,6 GB |
| CUDA, NVIDIA L4 24 GB | `q4tp` | 80-112 tok/s | no disponible | no disponible |
| Vulkan, NVIDIA L4 24 GB | `q2tp` | 61-84 tok/s | 5.288 tokens en 7,5 s | no disponible |
| CUDA, hasta 12 GB | `q2tp` | 84-104 tok/s | no disponible | <=12 GB |
| CUDA, hasta 8 GB | `q2tp` | 54-73 tok/s | no disponible | <=8 GB |
| CUDA, hasta 6 GB | `q2tp` | 30-34 tok/s | no disponible | <=6 GB |
| Vulkan, hasta 12 GB | `q2tp` | 45-49 tok/s | no disponible | <=12 GB |
| Vulkan, hasta 8 GB | `q2tp` | 23-27 tok/s | no disponible | <=8 GB |
| CUDA, 4x Tesla V100 32 GB | `q8_2f` | 141-176 tok/s (hasta 270 con DFlash 2) | 16K tokens a 5.700-5.800 tok/s | 128 GB totales |
| Metal, MacBook Air M4 24 GB | `q2tp` | 8-10 tok/s | no disponible | 24 GB unificados |

Calidad medida como KL medio frente a un forward PyTorch f32 de los pesos bf16 originales: 0,04-0,06 para `q8_2f`, 0,09-0,13 para `q4tp` y 0,43-0,74 para `q2tp`.

## Requisitos de hardware

- VRAM estimada: `q2tp` ocupa 15,6 GB en una L4 de 24 GB; funciona con 12 GB, 8 GB y 6 GB de VRAM en CUDA mediante offloading de expertos a memoria del sistema. `q4tp` ocupa aproximadamente 19,0 GB segun la comparacion con Qwen3.6-35B-A3B en la misma tarjeta. `q8_2f` esta pensado para configuraciones multi-GPU (4x V100 de 32 GB).
- GPU recomendadas: NVIDIA L4 (24 GB) para `q2tp` y `q4tp`; 4x Tesla V100 32 GB (Volta) para `q8_2f`; cualquier GPU NVIDIA con CUDA 0.9.29 o superior (0.9.48 o superior para los velocidades de V100 y para imagenes).
- GPU consumer: si cabe en tarjetas con 12 GB, 8 GB y 6 GB de VRAM en CUDA (con expertos en RAM del sistema) y en GPU integrada Apple M4 de 24 GB mediante Metal.
- Opciones de despliegue: `cortiq-cli` (Rust) con `cortiq run` para CLI y `cortiq serve` para servidor HTTP compatible con OpenAI con dashboard web; backends CUDA, Vulkan, DX12 y Metal. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 80-119 tok/s en L4 con `q2tp`; 141-176 tok/s (hasta 270 con DFlash 2) en 4x V100 con `q8_2f`; 8-10 tok/s en MacBook Air M4; lectura de prompts de 16K tokens a 5.700-5.800 tok/s en 4x V100.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato / motor |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-cmf (este) | 35B (+20,5B embeddings) | ~3B | 1.048.576 configurado; 32.768 por defecto | Apache 2.0 | CMF / cortiq |
| Qwen4-35B-A3B (base) | 35B (+20,5B embeddings) | ~3B | no disponible | Apache 2.0 | pesos originales (bf16) |
| Qwen3.6-35B-A3B (`q4tp`) | 35B | no disponible | no disponible | no disponible | CMF / cortiq |

En la misma L4 de 24 GB, el `q4tp` de Qwen4-35B-A3B decodifica a 80-112 tok/s, lee un prompt de 5.288 tokens en 2,6 s y ocupa 15,6 GB (con `q2tp`) o aproximadamente 19,0 GB (con `q4tp`), frente a 72-88 tok/s, 3,7 s de lectura y 19,0 GB para el `q4tp` de Qwen3.6-35B-A3B. No se dispone de datos comparativos de benchmarks de calidad frente a otros modelos de la misma categoria.

## Limitaciones y advertencias

- La cuantizacion `q2tp` introduce una degradacion notable de calidad: KL medio de 0,43-0,74 frente a 0,04-0,06 de `q8_2f`. Para tareas sensibles a la precision conviene usar `q4tp` o `q8_2f`.
- El modelo solo declara soporte para ingles, ruso y chino; el rendimiento en castellano no esta verificado en la informacion disponible.
- El contexto por defecto en `cortiq serve` es de 32.768 tokens (`CMF_MAX_SEQ`), muy inferior a los 1.048.576 configurados; usar contextos mayores requiere ajustar la variable y disponer de memoria suficiente.
- El repositorio ocupa 116,7 GB, lo que implica requisitos de almacenamiento y descarga considerables.
- La licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen4-35B-A3B, cuyos terminos no se detallan en la informacion disponible.
- La ejecucion depende exclusivamente del motor cortiq (Rust), con version minima 0.9.29 (0.9.48 para las velocidades de V100 y para imagenes); no hay integracion documentada con otros motores de inferencia.
- El rendimiento en tarjetas con menos de 12 GB depende del offloading de expertos a memoria del sistema, con la latencia adicional que ello conlleva.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones de sesgo ni tasas de alucinacion en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/infosave/Qwen4-35B-A3B-cmf
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio CMF: https://github.com/infosave2007/cmf
- Perfil de cache de expertos (en el repositorio): `qwen4-35b-a3b.profile`
- Crate cortiq-core: https://crates.io/crates/cortiq-core
- Perfil del autor en Hugging Face: https://huggingface.co/infosave
