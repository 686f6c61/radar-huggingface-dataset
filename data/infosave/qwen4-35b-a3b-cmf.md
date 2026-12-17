# infosave/Qwen4-35B-A3B-cmf

## Resumen

Qwen4-35B-A3B-cmf es la version cuantizada en formato CMF del modelo Qwen4-35B-A3B de Qwen, publicada por el usuario infosave. Se trata de un modelo de mezcla de expertos (MoE) de 35.000 millones de parametros totales con aproximadamente 3.000 millones activos por token, acompanado de una tabla de embeddings de n-gramas de 20.500 millones de parametros y una cabeza de borrador (draft head) para prediccion multi-token. La cuantizacion esta pensada para el motor de inferencia `cortiq`, escrito en Rust, sin dependencias de Python ni de frameworks de machine learning.

El repositorio distribuye el modelo de texto como tres ficheros CMF independientes (`q2tp`, `q4tp` y `q8_2f`), cada uno acompanado de un pequeno fichero `.mtp.cmf` con la cabeza de borrador. El objetivo es ofrecer inferencia de un MoE de 35B en GPUs de consumo y de gama profesional (desde 6 GB de VRAM hasta configuraciones multi-GPU con Tesla V100), con soporte para CUDA, Vulkan, DX12 y Metal.

La relevancia actual radica en que permite ejecutar un modelo de 35B con contexto configurado para 1.048.576 tokens en hardware modesto, con velocidades de decodificacion de 80-119 tok/s en una NVIDIA L4 y de hasta 141-176 tok/s en 4x Tesla V100 32 GB, manteniendo una fidelidad medida frente al forward en f32 del modelo original (KL medio de 0,04-0,06 para `q8_2f` y 0,43-0,74 para `q2tp`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE sobre arquitectura Qwen4 (transformer con Gated DeltaNet, hyper-connections, tabla de embeddings de n-gramas y draft head MTP) |
| Parametros totales | 35B (mas 20,5B de la tabla de embeddings de n-gramas) |
| Parametros activos | ~3B por token |
| Longitud de contexto | 1.048.576 tokens configurados (32.768 por defecto en `cortiq serve` via `CMF_MAX_SEQ`) |
| Tipos de cuantizacion | `q2tp`, `q4tp`, `q8_2f` (combinaciones por componente: expertos, atencion, embeddings, normas) |
| Idiomas soportados | en, ru, zh |
| Licencia | apache-2.0 |
| Formato de pesos | CMF (formato propio de `cortiq`), con fichero `.mtp.cmf` para la draft head |
| Tamano del repo | 116,7 GB |
| Libreria | cortiq |
| Modelo base | Qwen/Qwen4-35B-A3B |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen4 en configuracion de mezcla de expertos: 35.000 millones de parametros totales con unos 3.000 millones activos por token. Incorpora componentes tecnicos especificos como Gated DeltaNet, hyper-connections y una tabla de embeddings de n-gramas de 20.500 millones de parametros. Ademas, incluye una draft head para prediccion multi-token (MTP) que, cargada junto al modelo, redacta tres tokens por paso en decodificacion greedy.

La cuantizacion CMF reparte la precision por tipo de componente: en `q2tp`, los `gate_proj`/`up_proj` de expertos enrutados y compartidos van en q2tp, sus `down_proj` y la tabla de n-gramas en q4tp, la atencion, Gated DeltaNet, embeddings y `lm_head` en q8_2f, y las hyper-connections, normas y routers en f16. La fidelidad frente a un forward independiente en PyTorch f32 sobre los pesos bf16 originales se ha medido con KL medio de 0,04-0,06 para `q8_2f`, 0,09-0,13 para `q4tp` y 0,43-0,74 para `q2tp`, con resultados equivalentes en CUDA, Vulkan y Metal. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens vistos ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y continuacion de prompts en ingles, ruso y chino.
- Razonamiento con cuatro niveles configurables en la plantilla de chat: `xhigh`, `high` (por defecto), `low` y `off` (respuesta directa).
- Soporte de tool calling / function calling mediante el parametro `tools` en el endpoint `/v1/chat/completions`.
- Decodificacion especulativa mediante la draft head `.mtp.cmf` (tres tokens por paso en greedy) y soporte de DFlash 2 en configuraciones multi-GPU.
- API HTTP compatible con OpenAI (`/v1/chat/completions`, `/v1/completions`, `/v1/models`, `/healthz`) y dashboard web en el mismo puerto.
- Modo de decodificacion greedy (`temperature: 0`) y streaming de respuestas.
- Contexto muy largo: hasta 1.048.576 tokens configurados; en pruebas se leyo un prompt de 16K tokens a 5.700-5.800 tok/s en 4x V100.
- Capacidad de ejecucion en CUDA, Vulkan, DX12 y Metal; los expertos que no caben en la GPU permanecen en memoria del sistema.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a su ventana configurable de hasta 1.048.576 tokens (32.768 por defecto en servidor), y su API compatible con OpenAI permite integrarlo sin cambiar el cliente existente.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD detras de un endpoint local `cortiq serve` con `temperature: 0` para respuestas deterministas; el prompt de ejemplo del repositorio genera funciones Python directamente.
- Asistente de programacion en estacion de trabajo: con `q2tp` en una GPU de 24 GB (L4 o similar) se obtienen 80-119 tok/s de decodificacion y lectura de prompts de 5.288 tokens en 2,6 s, suficiente para autocompletado y refactorizacion interactiva.
- Despliegue en hardware de consumo: con `q2tp` en CUDA se alcanzan 84-104 tok/s dentro de 12 GB de VRAM, 54-73 tok/s en 8 GB y 30-34 tok/s en 6 GB, lo que permite ejecutar el modelo en tarjetas de gama media.
- Procesamiento de documentos largos en chino o ruso: el soporte multilingue (en, ru, zh) junto con el contexto extenso lo hace adecuado para resumen y extraccion sobre documentos extensos en esos idiomas.
- Servicio de inferencia autoalojado en servidores multi-GPU: con `q8_2f` en 4x Tesla V100 32 GB se obtienen 141-176 tok/s con draft head y hasta 270 tok/s con DFlash 2, con lectura de prompts de 16K tokens a 5.700-5.800 tok/s.
- Ejecucion en portatil sin ventilador: en un MacBook Air M4 de 24 GB, `q2tp` funciona sobre Metal (wgpu) a 8-10 tok/s, util para pruebas y desarrollo local sin GPU dedicada.
- Razonamiento con esfuerzo configurable: los cuatro niveles (`xhigh`, `high`, `low`, `off`) permiten ajustar el coste computacional por consulta segun la tarea, desde respuestas directas hasta razonamiento profundo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los datos de rendimiento proporcionados son mediciones de inferencia del motor `cortiq`:

| Escenario | Cuantizacion | Hardware | Decodificacion | Lectura de prompt | VRAM |
|---|---|---|---|---|---|
| CUDA | q2tp | NVIDIA L4 (24 GB) | 80-119 tok/s | 5.288 tokens en 2,6 s | 15,6 GB |
| CUDA | q4tp | NVIDIA L4 (24 GB) | 80-112 tok/s | no disponible | no disponible |
| CUDA (modelo comparado Qwen3.6-35B-A3B) | q4tp | NVIDIA L4 (24 GB) | 72-88 tok/s | 5.288 tokens en 3,7 s | 19,0 GB |
| Vulkan | q2tp | NVIDIA L4 (24 GB) | 61-84 tok/s | 5.288 tokens en 7,5 s | no disponible |
| CUDA | q2tp | GPU con 12 GB | 84-104 tok/s | no disponible | <=12 GB |
| CUDA | q2tp | GPU con 8 GB | 54-73 tok/s | no disponible | <=8 GB |
| CUDA | q2tp | GPU con 6 GB | 30-34 tok/s | no disponible | <=6 GB |
| Vulkan | q2tp | GPU con 12 GB | 45-49 tok/s | no disponible | <=12 GB |
| Vulkan | q2tp | GPU con 8 GB | 23-27 tok/s | no disponible | <=8 GB |
| CUDA | q8_2f | 4x Tesla V100 32 GB | 141-176 tok/s (hasta 270 con DFlash 2) | 16K tokens a 5.700-5.800 tok/s | 4x32 GB |
| Metal (wgpu) | q2tp | MacBook Air M4 (24 GB) | 8-10 tok/s | no disponible | 24 GB unificada |

Fidelidad frente al forward en PyTorch f32 sobre pesos bf16 originales (KL medio): 0,04-0,06 para `q8_2f`, 0,09-0,13 para `q4tp` y 0,43-0,74 para `q2tp`, identica en CUDA, Vulkan y Metal.

## Requisitos de hardware

- VRAM estimada: `q2tp` ocupa 15,6 GB en una L4 de 24 GB; el modelo cabe en GPUs de 12, 8 y 6 GB manteniendo los expertos que no caben en memoria del sistema (con descenso de velocidad proporcional).
- GPU recomendadas: NVIDIA L4 (24 GB) para `q2tp`/`q4tp`; 4x Tesla V100 32 GB para `q8_2f` con maxima fidelidad y throughput; GPUs de 6-12 GB para `q2tp` en CUDA o Vulkan.
- Cabe en GPU de consumo: si, con `q2tp` en tarjetas de 6 GB o superiores (30-34 tok/s en 6 GB, 54-73 tok/s en 8 GB, 84-104 tok/s en 12 GB en CUDA).
- Opciones de despliegue: `cortiq` (CLI y servidor HTTP compatible con OpenAI) con backends CUDA, Vulkan, DX12 y Metal; requiere `cortiq 0.9.29` o superior (0.9.48 o superior para las velocidades en Tesla V100 y para imagenes). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prompt de 5.288 tokens en 2,6 s en L4 con CUDA y `q2tp`; 7,5 s en Vulkan; 16K tokens en 5.700-5.800 tok/s en 4x V100; decodificacion de 8-10 tok/s en MacBook Air M4.
- Perfil de cache: `CMF_QWEN_PROFILE=qwen4-35b-a3b.profile` (incluido en el repositorio) inicializa la cache de expertos con los mas usados cuando la GPU no puede alojarlos todos.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Throughput (L4, CUDA) | Licencia | Formato |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-cmf (q2tp) | 35B + 20,5B n-gramas | ~3B | 1.048.576 configurados | 80-119 tok/s | apache-2.0 | CMF |
| Qwen4-35B-A3B-cmf (q4tp) | 35B + 20,5B n-gramas | ~3B | 1.048.576 configurados | 80-112 tok/s | apache-2.0 | CMF |
| Qwen3.6-35B-A3B (q4tp) | no disponible | no disponible | no disponible | 72-88 tok/s | no disponible | CMF |

La unica comparativa publicada en la informacion disponible es frente a Qwen3.6-35B-A3B en `q4tp` sobre la misma L4: Qwen4-35B-A3B-cmf decodifica a 80-112 tok/s frente a 72-88 tok/s, lee un prompt de 5.288 tokens en 2,6 s frente a 3,7 s y ocupa menos VRAM en el caso `q2tp` (15,6 GB frente a 19,0 GB). No hay datos de comparativas con modelos de otros proveedores.

## Limitaciones y advertencias

- La cuantizacion `q2tp` introduce una divergencia notable frente al modelo original: KL medio de 0,43-0,74, frente a 0,04-0,06 de `q8_2f`; para tareas sensibles a la fidelidad conviene usar `q4tp` o `q8_2f`.
- El rendimiento decae cuando los expertos no caben en la GPU y permanecen en memoria del sistema (30-34 tok/s en 6 GB frente a 80-119 tok/s en 24 GB).
- El servidor no comprueba API key por defecto y escucha en todas las interfaces salvo que se pase `--host 127.0.0.1`; debe protegerse en despliegues expuestos.
- El contexto por defecto en `cortiq serve` es de 32.768 tokens (`CMF_MAX_SEQ`), muy inferior al maximo configurado de 1.048.576; hay que ajustarlo explicitamente.
- Idiomas soportados limitados a en, ru y zh; no se declara soporte de espanol.
- El formato CMF y el motor `cortiq` son especificos del autor; no hay pesos en safetensors ni GGUF en este repositorio, lo que limita la portabilidad a otros motores.
- No se han publicado resultados de benchmarks academicos ni datos sobre sesgos, dataset de entrenamiento o alineacion; el riesgo de alucinacion no esta cuantificado.
- La licencia apache-2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B debe verificarse por separado.
- La draft head solo acelera decodificacion greedy; sin el fichero `.mtp.cmf` el modelo funciona sin ella.
- El repositorio ocupa 116,7 GB, por lo que la descarga completa requiere espacio considerable; la guia recomienda descargar solo el fichero de cuantizacion deseado y su `.sha256`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/infosave/Qwen4-35B-A3B-cmf
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor cortiq (CMF): https://github.com/infosave2007/cmf
