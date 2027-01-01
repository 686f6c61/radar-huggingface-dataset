# FujitsuPolycom/KnowLine-4B-Gen5.5-Jetson-Flare

## Resumen

KnowLine-4B-Gen5.5-Jetson-Flare es una exportación cuantizada y específicamente optimizada para NVIDIA Jetson Orin del modelo multimodal PelaAI/KnowLine-4B-Gen5.5, un modelo de decisión ("System One") de aproximadamente 4.000 millones de parámetros basado en Qwen3.5-4B con arquitectura híbrida Gated DeltaNet más atención completa y torre de visión. Lo publica FujitsuPolycom bajo licencia Apache 2.0 y se distribuye en el formato nativo del runtime `flare` (Hyperflare), sin dependencias de Python ni de PyTorch en tiempo de ejecución.

El modelo resuelve un problema muy concreto: ejecutar un modelo de decisión multimodal con contexto de hasta 65.536 tokens en una GPU integrada de 8 GB (Jetson Orin Nano, SM87 / ga10b), algo inviable con pesos en BF16. Para ello combina cuantización Q4_0 en grupo 32 para los lineales de texto y visión, Q8_0 para la cabeza de salida y el embedding atado, y mantiene en BF16/FP32 sin pérdida las normas, los parámetros escalares de DeltaNet, las convoluciones y la caché KV.

Su relevancia radica en la especialización: no es un modelo de chat general, sino un núcleo de decisión que expone endpoints estructurados (`POST /v1/systemone` y `POST /v1/decisions`) para responder preguntas booleanas, de elección entre categorías y de puntuación ordinal sobre un estado dado, con consumo fijo de memoria GPU de 2,87 GiB y arranque en caliente de 5,3 s.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Gated DeltaNet + atención completa, con torre de visión (base Qwen3.5-4B) |
| Parametros totales | Aproximadamente 4.000 millones (denominación 4B del modelo base) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 65.536 tokens (chunk de prefill de 1.024 tokens) |
| Tipos de cuantizacion | Q4_0 grupo 32 en tronco y visión; Q8_0 en `embed_tokens`/`lm_head`; BF16/FP32 sin pérdida en normas, parámetros DeltaNet, `conv1d` y caché KV |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato nativo `flare` (Hyperflare), rama `ga10b`; 2,70 GiB en disco (2.901.354.177 bytes) |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base PelaAI/KnowLine-4B-Gen5.5: un transformer híbrido que combina capas Gated DeltaNet (atención lineal con estado recurrente) con capas de atención completa, más una torre de visión para entrada de imagen. Del proceso de entrenamiento del modelo base no se publica información en la documentación disponible: no hay datos sobre número de tokens, composición del dataset ni si hubo RLHF o DPO.

La innovación relevante de esta exportación está en el apartado de cuantización e inferencia. Los lineales de texto y visión usan Q4_0 en grupo 32 con GEMM de Tensor Cores HMMA.16816 (`q4_0_gemm_bf16`) sin derrame a memoria; la cabeza y el embedding atado usan Q8_0 con `dp4a` en dos pasadas con residual Q15; y los elementos sensibles (RMSNorms con temperatura de calibración plegada T=1,50, `A_log`, `dt_bias`, pesos de `conv1d` y la caché KV) se mantienen en BF16/FP32 sin pérdida. La exportación fija concurrencia C=4 y `image_concurrency=4`, captura 19 grafos CUDA y compila 192 kernels en 97 módulos sin pila de kernel.

## Capacidades

- Generación de decisión estructurada, no de texto libre: responde a preguntas de tipo booleano (`noul`), de elección entre categorías (`choice`) y de puntuación ordinal (`score`).
- Evaluación multimodal de imagen y texto, con hasta 2.048 parches por imagen y concurrencia de imagen de 4.
- Soporte de los endpoints `POST /v1/systemone` y `POST /v1/decisions` (protocolo de decisiones de vLLM).
- Razonamiento de un solo paso ("System One" / Decision-1), con opción de desactivar razonamiento (`reasoning=0`) para reducir latencia.
- Procesamiento conjunto de estado y varias preguntas en una misma petición, con reutilización de caché de prefijo (hasta 31,8x de aceleración en prefijo caliente).
- Multilingüismo: no disponible en la información proporcionada.
- Llamada a herramientas, agentes y razonamiento multi-paso: no disponibles como capacidades declaradas.

## Casos de uso

- Triaje de alertas de infraestructura: dado un estado textual (host, métrica, mensaje de alerta), el modelo responde en una sola petición si hay que avisar al ingeniero de guardia, qué subsistema falla y con qué severidad. Encaja porque sus preguntas booleanas, de elección y de puntuación producen salidas consumibles directamente por un sistema de guardias sin postprocesado frágil.
- Monitorización embebida en el borde: al ejecutarse en una Jetson Orin Nano con 2,87 GiB de asignación fija y sin Python ni PyTorch en tiempo de ejecución, puede desplegarse en un chasis industrial o en un homelab persistente que vigile bases de datos, certificados TLS o almacenamiento.
- Enrutamiento y clasificación de incidencias: las preguntas de tipo `choice` con criterios predefinidos sirven para asignar un ticket a un equipo o cola concreta a partir de una descripción libre y de capturas de pantalla de paneles de monitorización.
- Inspección visual de paneles y dashboards: con el encabezado `TypeSafe-Danger-Zone-Images: true`, puede evaluar capturas PNG junto con preguntas estructuradas, por ejemplo para decidir si un gráfico muestra saturación de disco o si una UI presenta un fallo visual.
- Sistemas de puntuación de riesgo repetibles: sus preguntas `score` con escala ordinal permiten generar puntuaciones consistentes y calibradas (puntuación de Brier de 0,0100 en la batería de 12 casos de administración de sistemas publicada), útiles como señal de alarma en pipelines de observabilidad.
- Automatización de decisiones de baja latencia en bucle cerrado: con 35,92 ms de p50 en la ruta `/v1/systemone` en caliente, es adecuado para orquestadores que reevalúan el estado del sistema cada pocos segundos y actúan en consecuencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos de rendimiento publicados corresponden a pruebas propias del autor sobre Jetson Orin Nano Super 8 GB (SM87, 8 SMs, MAXN_SUPER, CUDA 13.2, `--memory-limit 6G`, 0 kB de swap):

| Carga de trabajo | Resultado | Notas |
|---|---:|---|
| Asignación fija de GPU / tamaño en disco | 2,87 GiB / 2,70 GiB | 0 B mapeados en host |
| Caché KV BF16 sin pérdida (`--memory-limit 6G`) | 82.944 tokens | 89 slots GDN con C=4 |
| Arranque en caliente | 5,3 s | 19 grafos CUDA, 192 kernels, 0 B de pila |
| `/v1/systemone` con 3 preguntas, en caliente (p50) | 35,92 ms | ~12,0 ms por pregunta, 31,8x por caché de prefijo |
| `/v1/systemone` con 3 preguntas, en frío | 1.142,55 ms | 1,41x frente a cabeza BF16 |
| `/v1/decisions` con 3 preguntas, en frío (`reasoning=0`) | 860,09 ms | `q_block=0,893`, `q_cat=0,982` |
| Visión en `/v1/systemone` (3 PNG x 2 preguntas) | 3/3 (100 %) | 1.076,9–1.080,1 ms |
| Batería de 12 casos de administración de sistemas | 12/12 (100 %) | p50=298,4 ms, Brier=0,0100 |

## Requisitos de hardware

- VRAM: 2,87 GiB de asignación fija en GPU (3.078.619.136 bytes), con 0 B mapeados en memoria del host. El repositorio ocupa 2,9 GB en disco; el núcleo exportado, 2,70 GiB.
- GPU objetivo: NVIDIA Jetson Orin Nano de 8 GB (SM87 / ga10b). Recomendado Orin Nano Super a 25 W con MAXN_SUPER y el entorno `jetson-orin-slim`; las AGX Orin de 32 GB y 64 GB funcionan sin cambios.
- Cabe en GPU de consumo: sí, en la categoría de GPU integrada Jetson Orin Nano de 8 GB; no se proporcionan requisitos para GPU de escritorio como RTX 4090, A100 o H100.
- Despliegue: runtime nativo `flare` (CLI), versión `0ee77488b` o posterior con soporte de `/v1/systemone` y `/v1/decisions`. Es obligatorio pasar la rama `@ga10b` explícitamente hasta que llegue la autodetección de GPU Tegra por NVML. Se recomienda limpiar las cachés de página de Linux (`sync && echo 3 > /proc/sys/vm/drop_caches`) antes del arranque en Orin Nano de 8 GB.
- Almacenamiento: SSD NVMe local.
- Latencia y throughput: p50 de 35,92 ms en `/v1/systemone` en caliente (unos 12,0 ms por pregunta); hasta 82.944 tokens de caché KV en BF16 con límite de memoria de 6 G; concurrencia C=4.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo de salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FujitsuPolycom/KnowLine-4B-Gen5.5-Jetson-Flare | ~4B (cuantizado Q4_0/Q8_0) | 65.536 tokens | Decisión estructurada (noul, choice, score) multimodal | Apache 2.0 | Hugging Face, formato `flare` |
| PelaAI/KnowLine-4B-Gen5.5 | ~4B | 65.536 tokens | Decisión estructurada multimodal | Apache 2.0 | Hugging Face (modelo base, revisión 890ecc3765a16c8e22b884807e19827fa695eb9a) |
| Otros modelos de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre alternativas comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles. La documentación del modelo no describe evaluación de sesgos.
- Riesgo de alucinación: el modelo está diseñado para emitir decisiones entre un conjunto predefinido de opciones; las preguntas abiertas o mal especificadas pueden producir elecciones válidas pero incorrectas sin señal explícita de incertidumbre, más allá de la puntuación de calibración reportada.
- Límites de idioma: la lista de idiomas soportados no está disponible; las pruebas publicadas están en inglés técnico de administración de sistemas.
- Restricciones de uso comercial: licencia Apache 2.0 en el modelo base y en la exportación; se requiere atribución y mantiene las cláusulas habituales de patente.
- Dependencia fuerte del hardware: el formato `flare` y los kernels HMMA.16816 están especializados para SM87 (Jetson Orin). No es portable a otros runtimes (vLLM, llama.cpp, Ollama, TGI) sin una nueva exportación.
- Requisito operativo: hay que invocar la rama `@ga10b` explícitamente y liberar cachés de página antes del arranque en Orin Nano de 8 GB; con menos memoria disponible el arranque puede fallar.
- Concurrencia limitada: C=4 con `image_concurrency=4` está fijada en la exportación; no hay datos sobre escalado a mayor concurrencia.
- No es un modelo de propósito general: no se documentan capacidades de generación de texto libre, tool calling ni razonamiento multi-paso, por lo que no debe emplearse como sustituto de un LLM conversacional.
- La exportación está firmada por `FujitsuPolycom` mediante `publisher.json` en la rama `main`; conviene verificar la firma en despliegues en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FujitsuPolycom/KnowLine-4B-Gen5.5-Jetson-Flare
- Modelo base: https://huggingface.co/PelaAI/KnowLine-4B-Gen5.5
- Repositorio del runtime Hyperflare: https://github.com/NVIDIA/hyperflare-inference
- Entorno recomendado para Jetson Orin: https://github.com/local-inference-lab/jetson-orin-slim
