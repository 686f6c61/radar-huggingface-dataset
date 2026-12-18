# ember-inference-engine/DeepSeek-V4.1-Flash-1214-DP4-EP4-C1024-FLARE

## Resumen

DeepSeek-V4.1-Flash-1214-DP4-EP4-C1024-FLARE es un paquete de inferencia precompilado y firmado por el tercero ember-inference-engine para el modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214. No es un modelo nuevo, sino un runtime core "Hyperflare" (nombre de la pila de inferencia propietaria del publicador) con pesos convertidos a MXFP4/CSF, kernels CUDA compilados para SM120 y grafos de ejecución capturados, listo para servir en 4 GPU NVIDIA RTX PRO 6000 Blackwell de 96 GB cada una en un único host Linux x86-64.

El paquete está orientado a despliegue de alta concurrencia: modo dual-catalog DP4-EP4 con 1.024 slots de petición en flota (256 por rango), ventana de contexto de 1.048.576 tokens por petición y soporte multimodal texto+visión (hasta 1.024 tokens de imagen). Incluye decodificación especulativa con MTP (multi-token prediction) en configuración W6/D5 y máscaras de gramática empaquetadas.

Su relevancia es acotada: los archivos solo pueden cargarse con la build concreta de Hyperflare indicada en la model card, por lo que no es un checkpoint portable para vLLM, llama.cpp u otros motores. El repositorio ocupa 538,7 GB y tiene un uso muy bajo (24 descargas, 1 like), lo que sugiere un artefacto experimental o de nicho más que una distribución estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base DeepSeek-V4.1-Flash-1214; multimodal texto+visión) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens por petición |
| Tipos de cuantizacion | MXFP4/CSF (pesos preparados por el publicador) |
| Idiomas soportados | no disponible |
| Licencia | mixed-mit-apache-bsd-nvidia-cuda (campo `license: other`) |
| Formato de pesos | safetensors (48 shards en el base; el paquete incluye 185 ficheros firmados, 538.671.553.216 bytes) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base más allá de la etiqueta `deepseek_v41` y la modalidad `image-text-to-text`. Tampoco aporta datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO. Lo que sí detalla es la configuración del paquete de inferencia: exportación fresca desde el checkpoint `deepseek-ai/DeepSeek-V4.1-Flash-1214` (revisión `1589ebaad349c28fa53ee02584ff0b48c1728522`, 85 ficheros, 510,31 GB, 48 shards safetensors, MIT) sin reutilización de pesos.

El runtime incorpora tablas Engram de host deduplicadas (~188,8 GiB), 38.660 kernels CUDA SM120 compilados en 4 rangos (9.665 funciones en 6.012 módulos por rango) y 212 grafos de ejecución capturados por rango (147 Wide + 65 Narrow, con visión habilitada). La decodificación especulativa usa MTP con reparto W6/D5 (`--mtp-draft-tokens 5`, capacidad especulativa 1.536, presupuesto de grafo 64) y máscara de gramática empaquetada de anchura 6. El pool de KV cache se reparte en 110.048 páginas por GPU (128 tokens por página, slab interleaved de 113.920 B) con 32 filas de transferencia dedicadas por GPU para snapshots de host.

## Capacidades

- Generación de texto y razonamiento de propósito general (capacidades heredadas del modelo base DeepSeek-V4.1-Flash-1214; no detalladas en la model card).
- Procesamiento multimodal texto+imagen: pipeline `image-text-to-text`, configuración de visión `vision576..9216` con hasta 1.024 tokens de imagen por imagen.
- Contexto largo: 1.048.576 tokens por petición, con pool de KV de 56.344.576 tokens en flota.
- Decodificación especulativa con MTP (W6/D5) y máscaras de gramática empaquetadas para generación restringida.
- Servicio de alta concurrencia: 1.024 slots de petición en flota, 256 por rango, en modo dual-catalog DP4-EP4.
- Paridad de tokens de control de grounding del asistente (1214 tokens de control, IDs 129271..=129278).
- No se documenta en la información disponible soporte de tool calling, function calling, agentes, modo thinking ni audio.

## Casos de uso

- Servicio de chat multimodal a gran escala: el paquete está dimensionado para 1.024 peticiones concurrentes en 4 GPU con 1M de contexto por petición, adecuado para plataformas que atienden muchas conversaciones largas con imágenes adjuntas.
- Análisis de documentos extensos con imágenes: informes, contratos o expedientes de cientos de miles de tokens combinados con capturas o figuras, aprovechando la ventana de 1.048.576 tokens y la codificación de hasta 1.024 tokens por imagen.
- Generación restringida por gramática: las máscaras de gramática empaquetadas permiten forzar salidas JSON, SQL u otros formatos estructurados en pipelines de extracción de datos.
- Evaluación interna de modelos DeepSeek-V4.1-Flash: el paquete sirve como banco de pruebas reproducible (digests firmados, runbook de build y benchmark) para medir el modelo base en hardware Blackwell SM120.
- Inferencia de baja latencia con decodificación especulativa: el reparto W6/D5 con MTP reduce el coste por token en cargas de generación larga, útil en asistentes interactivos.
- Despliegue on-premise en estaciones de trabajo con 4 RTX PRO 6000 Blackwell: organizaciones que quieren servir el modelo sin depender de la nube, con pesos MXFP4 que caben en 4×96 GB.
- Investigación en motores de inferencia: los grafos capturados y kernels SM120 publicados permiten estudiar técnicas de serving (DP-EP, dual-catalog, snapshots de host) sobre un caso real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona un runbook de benchmark reproducible, pero no incluye cifras de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM: 4 GPU NVIDIA RTX PRO 6000 Blackwell de 96 GB GDDR7 cada una (SM120 / gb202), un solo host Linux x86-64. Presupuesto de carga de 81,95 GiB por GPU y 12,50 GiB de KV por GPU (50,0 GiB en flota).
- RAM de host: las tablas Engram deduplicadas ocupan ~188,8 GiB; la model card exige un presupuesto de snapshot de host del 50 % posterior a Engram con un suelo de 16 GiB de margen.
- GPU recomendadas: exclusivamente las 4× RTX PRO 6000 Blackwell Workstation Edition indicadas; no se documenta compatibilidad con A100, H100, RTX 4090 ni otras.
- Consumer GPU: no cabe; el paquete requiere 4×96 GB y kernels SM120.
- Despliegue: solo mediante Hyperflare (`flare`), compilado desde la rama `fernandaspets/hyperflare-inference@dp4-ep4-c1024-1214-20261214` (commit `a34304676cb6fe35fc73ed80abbf1309ca85bb0c`). No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-DP4-EP4-C1024-FLARE (este) | no disponible | 1.048.576 | sin benchmarks publicados | mixed-mit-apache-bsd-nvidia-cuda | HF, 538,7 GB, solo runtime Hyperflare |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | no disponible | MIT | HF, 510,31 GB, 48 shards safetensors |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación documentada es con el checkpoint base, que es portable (MIT, safetensors) frente al paquete FLARE, atado a un runtime concreto y con licencia mixta.

## Limitaciones y advertencias

- Portabilidad nula: los archivos no pueden cargarse con otros runtimes distintos de Hyperflare; requieren una build específica de una rama no estándar.
- Licencia mixta (`mixed-mit-apache-bsd-nvidia-cuda`, campo `license: other`): hay que revisar el NOTICE antes de cualquier uso comercial; la presencia de componentes NVIDIA CUDA puede imponer restricciones adicionales.
- Idiomas soportados no disponibles: no se puede garantizar cobertura multilingüe sin verificar el modelo base.
- Riesgo de alucinación: no se aportan evaluaciones de fiabilidad ni tasas de error; el modelo base es de propósito general y no hay datos de calibración.
- Hardware muy específico: solo 4× RTX PRO 6000 Blackwell SM120; no hay soporte documentado para otras GPU.
- Repositorio de bajo uso (24 descargas, 1 like) y publicador tercero: conviene auditar los digests firmados y el código de la rama antes de producción.
- La model card no detalla capacidades de tool calling, agentes ni modo thinking, por lo que no deben asumirse.
- El tamaño del paquete (538,7 GB) y las tablas Engram en host (~188,8 GiB) exigen infraestructura de almacenamiento y RAM considerable.

## Enlaces

- Hugging Face: https://huggingface.co/ember-inference-engine/DeepSeek-V4.1-Flash-1214-DP4-EP4-C1024-FLARE
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Rama de serving Hyperflare: https://github.com/fernandaspets/hyperflare-inference/tree/dp4-ep4-c1024-1214-20261214
- Runbook de build, exportación y benchmark: https://github.com/fernandaspets/hyperflare-recipes/blob/dp4-ep4-c1024-1214-20261214/docs/dp4-ep4-c1024-1214-runbook-20261214.md
- NOTICE de licencia: https://huggingface.co/Fernanda24/DeepSeek-V4.1-Flash-1214-DP4-EP4-C1024-FLARE/blob/main/NOTICE
