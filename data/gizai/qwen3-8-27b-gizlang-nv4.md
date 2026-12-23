# gizai/Qwen3.8-27B-Gizlang-NV4

## Resumen

Qwen3.8-27B-Gizlang-NV4 es un paquete multimodal preconvertido del modelo denso Qwen/Qwen3.8-27B, publicado por el usuario gizai en Hugging Face bajo licencia Apache-2.0. Combina la arquitectura híbrida DeltaNet con una torre de visión nativa y conserva los pesos NVFP4 calibrados con NVIDIA ModelOpt procedentes de nvidia/Qwen3.8-27B-NVFP4, además de incorporar el borrador de bloques DFlash2 de 5 capas de incoai/Qwen3.8-27B-DFlash2 para decodificación especulativa.

El modelo está empaquetado en el formato de safetensors propio de Vok (`quant_method: gizstack`) y no es cargable directamente con transformers, vLLM, SGLang ni llama.cpp: requiere el runtime `vok >= 0.4.6`. Su relevancia actual radica en que permite ejecutar un modelo de 27B en cuantización W4A4 con caché KV NVFP4 en una única GPU de 32 GB (RTX 5090 verificada) y en GPUs de 24 GB con caché KV de 4 bits, con soporte de contexto hasta 262.144 tokens en un solo dispositivo y 1M mediante sharding multi-GPU.

El repositorio ocupa 19,5 GB (19,55 GB según la model card) y los metadatos del Hub registran 16.118.562.816 parámetros en los pesos completos. El pipeline declarado es image-text-to-text y los idiomas soportados son inglés, chino, coreano, japonés y multilingüe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido DeltaNet denso con torre de visión nativa |
| Parametros totales | 16.118.562.816 (según metadatos del Hub); el modelo base se denomina 27B |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens en una RTX 5090 con `--kv nv4`; 32.768 en 24 GB con `--kv 4`; hasta 1.048.576 con sharding multi-GPU |
| Tipos de cuantizacion | NVFP4 calibrado con ModelOpt (E2M1 + micro-escalas E4M3) en lineales y cabeza; borrador DFlash-2 en Q4; caché KV configurable con `--kv nv4\|4\|8\|16` |
| Idiomas soportados | Inglés, chino, coreano, japonés, multilingüe |
| Licencia | Apache-2.0 (pesos, borrador, toolchain y `@vok/llm`) |
| Formato de pesos | Safetensors con layout Vok (`quant_method: gizstack`); no compatible con transformers, vLLM, SGLang ni llama.cpp |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B emplea una arquitectura híbrida DeltaNet densa con torre de visión nativa, según la model card. Esta ficha no reproduce el proceso de entrenamiento del modelo base: la información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación destacable de este paquete es la combinación de cuantización NVFP4 calibrada por NVIDIA ModelOpt (pesos, activaciones W4A4 y caché KV en FP4 sobre Blackwell `sm_120`/`sm_121`) con un borrador de bloques DFlash-2 de 5 capas para decodificación especulativa (`--draft block`, activado por defecto; se desactiva con `--drafts 0`). La model card indica que la verificación especulativa preserva la distribución del modelo objetivo. El paquete también incluye `visual.safetensors`, cargado bajo demanda, que puede desactivarse con `--no-vision` para uso solo de texto.

## Capacidades

- Generación de texto y razonamiento, con modo de razonamiento citado en la model card (etiquetas think) y suite de evaluación de razonamiento y código.
- Generación de código y matemáticas: la model card reporta ~350 tok/s en decodificación para cargas de código y matemáticas en `c1`.
- Capacidades de visión: pipeline image-text-to-text con torre de visión nativa incluida en el paquete.
- Decodificación especulativa integrada mediante el borrador DFlash-2 de 5 capas, con aceleración variable según el tipo de carga (hasta 1.279 tok/s en edición de contexto).
- Compatibilidad de API: endpoints OpenAI (`/v1/chat/completions`, `/v1/responses`, `/v1/completions`), Anthropic nativo (`/v1/messages`, con `vok connect claude` para Claude Code) y MCP (`/mcp`).
- Gestión de VRAM: `POST /v1/sleep` y `/v1/wake` en Linux CUDA, y `/api/models/unload` en cualquier sistema operativo.
- Capacidades multilingües en inglés, chino, coreano y japonés.
- No se menciona soporte de tool calling ni de audio en la información disponible.

## Casos de uso

- Atención al cliente automatizada: con 262.144 tokens de contexto en una RTX 5090 y 8 slots concurrentes, el modelo puede mantener conversaciones multi-turno largas con historial extenso; el endpoint OpenAI `/v1/chat/completions` facilita la integración.
- Generación de código en producción: la model card reporta ~350 tok/s en decodificación para código y matemáticas en `c1`, y la compatibilidad con Anthropic `/v1/messages` permite conectarlo a Claude Code mediante `vok connect claude`.
- Agentes integrados mediante MCP: el endpoint `/mcp` habilita la exposición de herramientas a clientes compatibles con Model Context Protocol, aunque la información disponible no detalla el soporte de function calling del modelo.
- Análisis de documentos e imágenes: el pipeline image-text-to-text y la torre de visión permiten procesar entradas imagen-texto; la ventana de 262K tokens admite documentos extensos en una sola petición.
- Procesamiento de contexto largo con sharding: con `--device gpu:0,1 --context 1048576 --kv nv4` se puede servir hasta 1M de tokens, útil para análisis de corpus o recuperación sobre documentos muy largos.
- Edición de contexto en pipelines de código: la model card reporta 1.279 tok/s en régimen de edición de contexto, lo que resulta adecuado para tareas de reescritura o parcheo de fragmentos de código.
- Servicio multiusuario en una sola GPU: con `--slots 8` y una piscina KV compartida de 742.176 posiciones NVFP4, se pueden atender 8 conversaciones concurrentes con ~191–235 tok/s por chat (mediana medida en 8 flujos).
- Despliegue en hardware de 24 GB: con `--slots 4 --context 32768 --kv 4` el modelo cabe en una RTX 4090, lo que permite entornos de desarrollo o prototipado en GPU de consumo.

## Benchmarks y rendimiento

Mediciones de la model card en 1× NVIDIA RTX 5090 (32 GB, `sm_120`) con `--slots 8 --context 262144 --kv nv4`, `temperature=0`, suite de 8 prompts de razonamiento y código y needle-in-a-haystack al 50% de profundidad:

| Medición | Resultado | Detalles |
|---|---:|---|
| Prefill 1K | 14.184 tok/s | 1.078 tokens en 75 ms |
| Prefill 4K / 8K / 16K | 14.460 / 14.595 / 14.146 tok/s | Paso de 2.048 filas |
| Prefill 32K | 13.097 tok/s | Primer token en 2,5 s |
| Prefill 128K | 9.097 tok/s | 131K tokens en 14,4 s |
| Decode `c1` (razonamiento y código, 3 ejecuciones) | 349 / 352 / 353 tok/s | Primer token en 17 ms |
| Decode `c8` (8 chats concurrentes, 3 ejecuciones) | 191 / 221 / 235 tok/s por chat | Mediana por chat (~1.768 tok/s en suma) |
| Decode por régimen (`c1`) | Sin borrador: ~60 · Prosa aleatoria: 135–157 · Código/matemáticas: ~350 · Edición de contexto: 1.279 tok/s | La verificación especulativa preserva la distribución objetivo |
| Capacidad de la piscina KV compartida | 742.176 posiciones | 8 slots compartiendo una piscina (689.856 posiciones con 12 slots) |

La model card incluye además una tabla de precisión comparando NVFP4 W4A4 con `--exact` (activaciones FP32 y KV FP16) en un corpus en inglés, con métricas de divergencia KL y acuerdo top-1; el fragmento disponible se corta en la primera fila y no permite reproducir los valores completos.

## Requisitos de hardware

- VRAM mínima: 24 GB con caché KV de 4 bits (`--kv 4`); 32 GB verificados en RTX 5090 con caché KV NVFP4.
- GPU recomendadas y verificadas: RTX 5090 de 32 GB (Blackwell, `sm_120`, verificada con núcleos tensoriales FP4 nativos); RTX 4090 de 24 GB (recomendada, en vista previa, con descompresión FP4 en kernel); AMD ROCm/HIP con 32+ GiB de memoria unificada (recomendada, en vista previa); multi-GPU para contexto de 1M mediante sharding de pipeline.
- Cabe en GPU de consumo: sí, en RTX 5090 (verificado) y RTX 4090 (recomendado en vista previa).
- Opciones de despliegue: exclusivamente el runtime `vok >= 0.4.6` (Apache-2.0) mediante `vok serve`, `vok pull` o `vok chat`. No es cargable con vLLM, SGLang, llama.cpp, Ollama ni TGI.
- Latencia y throughput: primer token en 17 ms en `c1` y 2,5 s con 32K de contexto; prefill de 9.097 tok/s a 128K; decodificación de 349–353 tok/s en `c1` y 191–235 tok/s por chat en `c8`.
- El repositorio ocupa 19,55 GB de descarga (17,41 GB de modelo, 1,21 GB de borrador DFlash-2, 921,5 MB de visión y 9,16 MB de tokenizer y configuraciones).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Runtime |
|---|---|---|---|---|---|
| Qwen3.8-27B-Gizlang-NV4 (este) | 16.118.562.816 en pesos; base 27B | 262.144 en 32 GB; 1M con sharding | NVFP4 W4A4 + KV NVFP4 | Apache-2.0 | Solo `vok >= 0.4.6` |
| Qwen/Qwen3.8-27B (base) | 27B (denominación) | No disponible | Original | No disponible en la información | Ecosistema estándar (transformers, vLLM, etc.) |
| nvidia/Qwen3.8-27B-NVFP4 | Base 27B | No disponible | NVFP4 calibrado con ModelOpt | No disponible en la información | No disponible en la información |
| incoai/Qwen3.8-27B-DFlash2 | Borrador de 5 capas | No disponible | Q4 | No disponible en la información | No disponible en la información |

Los tres modelos base citados son los predecesores directos del paquete; la información disponible no incluye benchmarks comparativos entre ellos ni con alternativas de otros fabricantes.

## Limitaciones y advertencias

- Compatibilidad restringida: el formato Vok (`quant_method: gizstack`) no se carga con transformers, vLLM, SGLang ni llama.cpp; requiere `vok >= 0.4.6`, lo que limita su integración en pilas de despliegue estándar.
- Cuantización agresiva: el modelo usa W4A4 con activaciones y caché KV en FP4; la model card reporta métricas de divergencia KL frente a `--exact`, por lo que puede haber degradación de calidad respecto al modelo en precisión completa.
- Idiomas: la model card declara inglés, chino, coreano, japonés y multilingüe; no se detalla el rendimiento en castellano.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad ni de tasas de alucinación en la información disponible.
- Sesgos: no se documentan sesgos conocidos en la información proporcionada.
- Licencia: Apache-2.0 permite uso comercial, pero la licencia del modelo base Qwen/Qwen3.8-27B no se detalla en la información disponible y conviene verificarla antes de producción.
- Soporte de tool calling y function calling: no se menciona en la información disponible; el endpoint MCP existe, pero no se especifica si el modelo emite llamadas a herramientas de forma nativa.
- Los datos de rendimiento proceden de una suite interna de 8 prompts y no de VokBench; la propia model card recomienda reproducirlos en el hardware propio con `vokbench run`.
- El paquete se publica bajo el espacio `gizai` (205 descargas, 0 likes), mientras que la model card referencia el espacio `vok-sh/Qwen3.8-27B-Vok-NV4`; conviene confirmar qué repositorio es el canónico antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/gizai/Qwen3.8-27B-Gizlang-NV4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Pesos NVFP4 de NVIDIA: https://huggingface.co/nvidia/Qwen3.8-27B-NVFP4
- Borrador DFlash2: https://huggingface.co/incoai/Qwen3.8-27B-DFlash2
- Repositorio referenciado en la model card: https://huggingface.co/vok-sh/Qwen3.8-27B-Vok-NV4
- Documentación del formato Vok: https://vok.sh/docs/platform/llm-formats#the-vok-weights-format
- Instalación de Vok: https://vok.sh/install
- Paquetes de Vok: https://vok.sh/packages
- Releases de Vok en GitHub: https://github.com/vok-sh/vok/releases/latest
- GizAI (resultado de búsqueda web): https://www.giz.ai/ai-video-generator/
- GIZAI.COM (resultado de búsqueda web): https://www.gizai.com/
