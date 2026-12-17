# loom-draft/turintech-Qwen3.5-0.8B-Artemis-loom

## Resumen

`loom-draft/turintech-Qwen3.5-0.8B-Artemis-loom` es un paquete de despliegue para el runtime Loom (ecosistema ROCm/hrx-system) que empaqueta el checkpoint GGUF `Qwen3.5-0.8B-Artemis-Q4_K_M.gguf` de `turintech/Qwen3.5-0.8B-Artemis-GGUF` en forma de programas `.loom` y una tarjeta `model.json`. No es un modelo nuevo: es una conversión del GGUF original a un formato ejecutable por `loom-serve` sobre GPU AMD, orientado específicamente a Strix Halo (gfx1151).

El modelo subyacente es un Qwen3.5 de 0,8B de parámetros en cuantización Q4_K_M, con una ventana de contexto declarada de 40.960 tokens por petición en esta configuración. El paquete expone una API compatible con OpenAI (`/v1/chat/completions`), soporta una única petición concurrente y un máximo de 4.096 tokens de salida según el preset.

Su relevancia es acotada pero concreta: demuestra el flujo de portado automático de GGUF a Loom mediante `loom-port` (sin LLM en el bucle) y ofrece una vía de ejecución de modelos pequeños en GPUs AMD integradas. Es un artefacto en estado de borrador (runtime draft), con cero descargas y sin mediciones de rendimiento ni de corrección registradas todavía.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada del checkpoint base Qwen3.5-0.8B; detalles internos no disponibles) |
| Parametros totales | 0,8B (según el nombre del checkpoint base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por petición |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen); el paquete Loom usa pesos propios `weights.loom` generados a partir de ese GGUF |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (origen) y `weights.loom` + programas `program/*.loom` (formato Loom) |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 petición concurrente |
| API | Compatible con OpenAI (`/v1/chat/completions`) |
| Hardware objetivo | AMD Strix Halo (gfx1151), vía ROCm/hrx-system |

## Arquitectura y entrenamiento

La arquitectura corresponde al checkpoint base `Qwen3.5-0.8B-Artemis` de Turintech, del que este repositorio solo hereda los pesos en Q4_K_M. La información disponible no detalla el número de capas, dimensión de atención, tipo de atención ni el proceso de entrenamiento (tokens, composición del dataset, RLHF/DPO) del modelo original; esos datos deben consultarse en la model card de `turintech/Qwen3.5-0.8B-Artemis-GGUF`.

La innovación técnica de este repositorio no está en el modelo sino en el pipeline de portado: `loom-port` (commit `c78994a957`) genera programas `.loom` y kernels a partir del GGUF sin intervención de un LLM, construidos contra ROCm/hrx-system `4804a0259e` con backports de runtime. El paquete incluye `model.json` con hashes sha256 de los ficheros fuente, `tokenizer.json`, `llm_config.json`, `info.json` con mediciones y evidencias de gates, y `REPORT.md` con la metodología. La tarjeta declara explícitamente que se trata de un runtime en borrador: las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavía no pueden servirlo, y hay que compilar `loom-serve` desde el mismo commit de loom-port.

## Capacidades

- Generación de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por petición, adecuado para documentos largos y conversaciones multi-turno extensas.
- Tool calling: estado "no determinado" en la tarjeta; no hay evidencia registrada.
- Razonamiento / modo thinking: estado "no determinado"; el campo de esfuerzo de razonamiento figura como "no aplicable".
- Decodificación especulativa: no aplicable en este paquete.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream sí la tiene según la tarjeta.
- Entrada/salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "no determinado".
- Capacidades multilingües: no disponibles en la información proporcionada.
- Concurrencia: limitada a 1 petición simultánea.
- Límite de salida: 4.096 tokens por respuesta (preset `max_tokens`).

## Casos de uso

- Asistente conversacional local en equipos con AMD Strix Halo: el paquete se sirve con `loom-serve` sobre `amdgpu://` y expone un endpoint OpenAI, por lo que puede conectarse a clientes de chat existentes sin adaptadores adicionales; el contexto de 40.960 tokens permite mantener historiales largos en local.
- Procesamiento de documentos extensos en local: con 40.960 tokens de ventana se pueden resumir o extraer información de documentos de decenas de miles de tokens en una sola petición, sin salir del equipo.
- Evaluación del ecosistema Loom y de `loom-port`: el repositorio sirve como caso de prueba reproducible del generador de kernels (commit fijado, hashes verificados, gates de corrección definidos) para quienes desarrollan o auditan el runtime.
- Prototipado de aplicaciones con API OpenAI en hardware AMD: al ser compatible con `/v1/chat/completions`, permite sustituir un backend remoto por uno local durante el desarrollo, con un modelo de 0,8B y cuantización Q4_K_M que cabe holgadamente en memoria unificada.
- Automatización de tareas de texto de baja latencia en un único flujo: con una sola petición concurrente y 4.096 tokens de salida, encaja en pipelines secuenciales como clasificación, extracción de campos o generación de respuestas cortas.
- Banco de pruebas para comparativas GGUF frente a Loom: la tarjeta define gates (`golden`, `compare`, `kl`, `sampling`, `agent`, etc.) contra la referencia de llama.cpp sobre el mismo GGUF, lo que permite medir paridad numérica entre ambos runtimes cuando se re-midan los resultados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "no se han vuelto a medir" y que todos los gates de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". Un gate sin ejecución registrada no aporta evidencia.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 0,8B de parámetros en Q4_K_M el peso ronda el orden de 0,5 GB, más overhead de contexto y pool de memoria (`--pool_backing=fixed` reserva el pool por adelantado).
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) vía ROCm/hrx-system; es el único hardware mencionado en la tarjeta.
- GPU consumer: no hay datos de compatibilidad con GPUs NVIDIA ni con GPUs AMD discretas; el paquete está construido para `amdgpu://`.
- Despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"` y descarga con `loom-fetch`), o Lemonade mediante `lemonade pull loom-draft/turintech-Qwen3.5-0.8B-Artemis-loom`. Para este paquete en concreto hay que compilar `loom-serve` desde el commit `c78994a957` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`, porque las versiones publicadas no lo sirven.
- Opciones de despliegue alternativas (vLLM, llama.cpp, Ollama, TGI): no disponibles para el formato `.loom`; el GGUF de origen sí puede ejecutarse con llama.cpp, pero no forma parte de este paquete.
- Latencia y throughput: no disponibles; las mediciones de rendimiento en Strix Halo no se han re-medido. La tarjeta menciona el ajuste `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, consume CPU mientras hay trabajo en GPU) como el usado en sus mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| loom-draft/turintech-Qwen3.5-0.8B-Artemis-loom | 0,8B | 40.960 tokens | Loom (`weights.loom`, `.loom`) sobre AMD Strix Halo | MIT | Runtime en borrador; gates sin re-medir; 0 descargas |
| turintech/Qwen3.5-0.8B-Artemis-GGUF | 0,8B | no disponible en esta ficha | GGUF Q4_K_M; ejecutable con llama.cpp | MIT (heredada) | Checkpoint de origen del paquete Loom |
| Qwen3.5-0.8B (modelo upstream de Qwen) | 0,8B | no disponible en esta ficha | safetensors / GGUF según distribución | no disponible en esta ficha | Modelo base de la familia; la tarjeta indica que el upstream soporta entrada de imagen |

No se dispone de datos de rendimiento comparativo entre estas opciones en la información proporcionada.

## Limitaciones y advertencias

- Estado de borrador: el runtime necesario para servir el paquete no está en las versiones publicadas de hrx-loom 0.3.0 ni en Lemonade; requiere compilar `loom-serve` desde un commit concreto de loom-port.
- Sin evidencia de corrección: todos los gates de la tarjeta están sin re-medir, por lo que no hay garantía registrada de paridad con llama.cpp en tokens greedy, log-probs, muestreo ni bucles de tool calling.
- Tool calling, razonamiento y muestreo figuran como "no determinado": no deben asumirse en producción sin verificación previa.
- Sin soporte de imagen en Loom, pese a que el modelo upstream sí la tiene.
- Concurrencia limitada a 1 petición simultánea y salida máxima de 4.096 tokens: restringe su uso en servicios con varios usuarios o respuestas largas.
- Hardware muy específico: solo se documenta ejecución en AMD Strix Halo (gfx1151) mediante ROCm/hrx-system.
- Idiomas soportados no disponibles: no se puede confirmar el comportamiento multilingüe sin consultar el modelo base.
- Riesgo de alucinación y sesgos: no hay información específica en la tarjeta; al tratarse de un modelo de 0,8B, la fiabilidad factual y el seguimiento de instrucciones complejas son limitados por tamaño.
- Licencia MIT declarada en el paquete; conviene verificar la licencia del checkpoint base y del modelo Qwen3.5 subyacente antes de uso comercial.
- Repositorio sin descargas ni likes y con tamaño de repo de 0,0 GB en el momento de la consulta: posible publicación incompleta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/turintech-Qwen3.5-0.8B-Artemis-loom
- Checkpoint base GGUF: https://huggingface.co/turintech/Qwen3.5-0.8B-Artemis-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (servidor): https://lemonade-server.ai/docs/guide/install/
