# andrea-ardenti/Qwen3.5-397B-A17B-LLM2EXE

## Resumen

Qwen3.5-397B-A17B-LLM2EXE es una distribucion empaquetada del modelo Qwen3.5-397B-A17B de Qwen (Alibaba Cloud), convertido al formato propietario `.l2ex` del motor de inferencia LLM2EXE, desarrollado por andrea-ardenti. El objetivo no es otro que permitir ejecutar un modelo Mixture-of-Experts de gran escala (397B parametros totales, 17B activos por token) en un PC Windows convencional con 64 GB de RAM, leyendo los expertos desde un SSD NVMe a medida que se necesitan. La cuantizacion subyacente es Q4_K_M con imatrix de Unsloth, con expertos en Q4_K (gate, up) y Q5_K (down), y el resto de pesos en Q8_0.

El repositorio ocupa 244,1 GB y se compone de siete ficheros: un GGUF "base" de 10,55 GB con metadatos, tokenizer, plantilla de chat y pesos no-expertos (atencion, DeltaNet, experto compartido), mas seis partes `.l2ex` que contienen los expertos MoE. El motor LLM2EXE esta escrito en C y mantiene solo una parte de los expertos en RAM (cache configurable), leyendo el resto del SSD durante el calculo. Segun el autor, se obtienen 2,1-2,6 tokens/s de generacion y 16,2-45,7 tokens/s de procesamiento de prompt en un Ryzen 7 8700G con 64 GB DDR5 y una GTX 1660 Super.

La relevancia de esta ficha es doble: por un lado documenta un modelo de frontera (Qwen3.5-397B-A17B) bajo licencia Apache-2.0, y por otro describe una via poco convencional pero practica para ejecutarlo en hardware de consumo, algo historicamente reservado a clusters con GPUs de datacenter. Es un proyecto en fase temprana, probado en un unico equipo, por lo que las cifras deben tomarse como orientativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con atencion y capas DeltaNet, segun la model card del autor |
| Parametros totales | 397B (nominal del modelo base); 9.799.293.696 parametros reportados en safetensors del repo base (dato inconsistente, ver limitaciones) |
| Parametros activos | 17B (nominal del modelo base) |
| Longitud de contexto | Hasta 131.072 tokens (128k) segun el ejemplo de servidor del autor |
| Tipos de cuantizacion | Q4_K_M con imatrix (expertos: Q4_K en gate/up, Q5_K en down; resto en Q8_0) |
| Idiomas soportados | Ingles (en), italiano (it) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF "base" (10,55 GB) + 6 ficheros `.l2ex` (formato propietario LLM2EXE); no compatible con llama.cpp |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-397B-A17B es un transformer Mixture-of-Experts con 397B parametros totales y 17B activos por token. La model card del autor menciona explicitamente capas de atencion y DeltaNet entre los pesos no-expertos, lo que sugiere una arquitectura hibrida con mecanismos de estado recurrente/lineal combinados con atencion clasica. No se proporcionan en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO o RL posterior.

La innovacion tecnica de esta distribucion no reside en el entrenamiento sino en el empaquetado y el motor de ejecucion. LLM2EXE, escrito en C, implementa offload de expertos a SSD: mantiene en RAM un subconjunto de expertos (cache de 16-40 GB en los ejemplos) y lee del NVMe los expertos restantes durante el forward pass. El autor reporta verificacion bit a bit contra el GGUF original de Unsloth (mismos tokens y log-probabilidades), y equivalencia de generacion greedy con llama.cpp en 5 de 5 prompts. La conversion la realiza la herramienta `l2e_split`, que copia los pesos sin modificarlos.

## Capacidades

- Generacion de texto conversacional multi-turno, con plantilla de chat incluida en el GGUF base.
- Razonamiento y respuesta a instrucciones, heredados del modelo base Qwen3.5-397B-A17B.
- Capacidades de codigo y matematicas, presumiblemente presentes en el modelo base (no detalladas en la informacion disponible).
- Soporte de servidor compatible con la API de OpenAI (`l2e_server.exe`), lo que habilita integracion con clientes como opencode o llama-swap.
- Procesamiento de contexto largo: hasta 128k tokens con `--cache 24` y `-c 131072`.
- Idiomas: ingles e italiano declarados.
- Aceleracion opcional por GPU via Vulkan 1.3 para el procesamiento de prompt (no para generacion, segun los datos del autor).
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling nativo ni modo thinking explicito.

## Casos de uso

- Inferencia local de un modelo de gran escala en estacion de trabajo Windows: un desarrollador con 64 GB de RAM y NVMe puede ejecutar Qwen3.5-397B-A17B sin GPU de datacenter, a 2-2,6 tokens/s, adecuado para tareas asincronas o por lotes donde la latencia no es critica.
- Asistente de codigo integrado en opencode: el autor documenta el uso con opencode; el primer prompt de ~10.000 tokens tarda unos 5 minutos con `--gpu`, pero las peticiones siguientes reutilizan el prompt cacheado y arrancan en segundos.
- Servidor OpenAI-compatible para herramientas de desarrollo: `l2e_server.exe` expone un endpoint compatible con la API de OpenAI en el puerto configurado, lo que permite conectar IDEs, agentes o frameworks que esperan ese contrato sin adaptadores.
- Experimentacion e investigacion con MoE y offload a disco: el proyecto sirve como banco de pruebas para estudiar el rendimiento de tecnicas de cache de expertos y lectura desde SSD en modelos de 397B.
- Procesamiento de documentos largos en italiano o ingles: con 128k tokens de contexto, el modelo puede resumir o extraer informacion de contratos, informes o articulos extensos en una sola pasada.
- Generacion por lotes no interactiva: para tareas de sintesis, traduccion o clasificacion donde el throughput importa mas que la latencia, el modo `l2e_run.exe` con `-n 200` permite encolar peticiones.
- Docencia y demostraciones: permite mostrar el comportamiento de un modelo de frontera en hardware asequible, con la advertencia de que el proyecto esta en fase temprana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo reporta metricas de rendimiento del motor en su hardware de referencia (Ryzen 7 8700G, 64 GB DDR5, NVMe, GTX 1660 Super 6 GB, 16 hilos):

| Metrica | Valor |
|---|---|
| Generacion con cache de expertos de 16 GB | 2,1 tokens/s |
| Generacion con cache de expertos de 40 GB | 2,6 tokens/s |
| Procesamiento de prompt de 2048 tokens, solo CPU | 16,2 tokens/s |
| Procesamiento de prompt de 2048 tokens, `--gpu` con cache 24 GB | 45,7 tokens/s |
| Generacion con llama.cpp en el mismo PC (GGUF via mmap, 8 hilos) | 0,46 tokens/s |
| Generacion en SSD SATA (en lugar de NVMe) | ~0,2 tokens/s |

## Requisitos de hardware

- Sistema operativo: Windows 10/11 de 64 bits.
- CPU: con AVX2 y FMA (Intel desde 2013, cualquier AMD Ryzen).
- RAM: 64 GB recomendados; el motor usa ~35 GB al inicio de la conversacion y ~45 GB con 128k tokens de contexto y `--cache 24`.
- Disco: SSD NVMe con 244 GB libres. En SATA la generacion cae de ~2 a ~0,2 tokens/s.
- GPU (opcional): tarjeta con Vulkan 1.3; acelera el procesamiento de prompt (de ~16 a ~46 tokens/s con una GTX 1660 Super de 6 GB). No se documenta aceleracion de generacion por GPU.
- VRAM estimada para inferencia: no disponible como cifra unica; el modelo reside en RAM y SSD, no en VRAM. La GPU solo interviene en el procesamiento de prompt.
- GPUs recomendadas: no disponible; el autor solo prueba con GTX 1660 Super. No hay datos para A100, H100 o RTX 4090.
- Cabe en GPU de consumo: no aplica en el sentido habitual; el modelo no cabe en VRAM de consumer, pero se ejecuta con offload a RAM/SSD.
- Opciones de despliegue: LLM2EXE (`l2e_run.exe` para CLI, `l2e_server.exe` para servidor OpenAI-compatible). No es compatible con llama.cpp, vLLM, TGI, Ollama ni otros motores, segun advierte el autor.
- Latencia y throughput: ver tabla de rendimiento; el primer prompt de ~10.000 tokens con opencode tarda ~5 minutos con `--gpu`.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato / motor | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-397B-A17B-LLM2EXE (esta ficha) | 397B / 17B | 128k | Apache-2.0 | `.l2ex` + GGUF base, solo LLM2EXE | Hugging Face, 480 descargas |
| Qwen3.5-397B-A17B (original) | 397B / 17B | no disponible en la informacion | Apache-2.0 | safetensors, transformers/vLLM | Hugging Face (Qwen) |
| Unsloth Qwen3.5-397B-A17B-GGUF | 397B / 17B | no disponible en la informacion | Apache-2.0 | GGUF Q4_K_M con imatrix, llama.cpp | Hugging Face (Unsloth) |

No se dispone de datos de benchmarks de calidad para comparar el rendimiento real frente a alternativas. La comparativa se limita a parametros, contexto, licencia y formato de despliegue.

## Limitaciones y advertencias

- Proyecto en fase temprana: LLM2EXE esta "under active development" y solo se ha probado en un unico PC (Ryzen 7 8700G, 64 GB DDR5, NVMe, GTX 1660 Super). Las cifras de rendimiento no son extrapolables sin validacion.
- Incompatibilidad de formato: los ficheros `.l2ex` no funcionan con llama.cpp ni con otros motores; el GGUF base por si solo no es utilizable. Requiere las 7 piezas en la misma carpeta.
- Inconsistencia en el recuento de parametros: la informacion de Hugging Face reporta 9.799.293.696 parametros en safetensors, mientras que el nombre y la model card hablan de 397B totales. Esta discrepancia debe verificarse antes de usar el modelo en produccion.
- Dependencia de hardware especifico: Windows x64, CPU con AVX2/FMA, 64 GB de RAM y SSD NVMe con 244 GB libres. En SATA el rendimiento cae a ~0,2 tokens/s.
- Idiomas limitados: solo ingles e italiano declarados; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni benchmarks de calidad en la informacion disponible.
- Sesgos: no se documentan analisis de sesgo en la informacion proporcionada.
- Latencia alta en generacion (2-2,6 tokens/s), lo que limita su uso a escenarios asincronos o por lotes.
- Licencia Apache-2.0 permite uso comercial, pero la responsabilidad sobre el modelo base Qwen3.5-397B-A17B recae en sus terminos originales; el motor LLM2EXE es MIT.
- El autor no garantiza soporte ni mantenimiento; los informes de errores se canalizan via GitHub Issues.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/andrea-ardenti/Qwen3.5-397B-A17B-LLM2EXE
- Modelo base Qwen3.5-397B-A17B: https://huggingface.co/Qwen/Qwen3.5-397B-A17B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-397B-A17B/blob/main/LICENSE
- Cuantizacion Q4_K_M de Unsloth: https://huggingface.co/unsloth/Qwen3.5-397B-A17B-GGUF
- Motor LLM2EXE (repositorio): https://github.com/andreaardenti/LLM2EXE
- Binarios precompilados de LLM2EXE (Windows x64): https://github.com/andreaardenti/LLM2EXE/releases
- Issues de LLM2EXE: https://github.com/andreaardenti/LLM2EXE/issues
- Guia de uso con opencode: https://github.com/andreaardenti/LLM2EXE#using-the-model-with-opencode
- Guia de uso con llama-swap: https://github.com/andreaardenti/LLM2EXE#using-the-model-with-llama-swap
- llama.cpp (base del formato y tipos de cuantizacion): https://github.com/ggml-org/llama.cpp
