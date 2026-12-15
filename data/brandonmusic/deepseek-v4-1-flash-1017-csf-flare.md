# brandonmusic/DeepSeek-V4.1-Flash-1017-CSF-Flare

## Resumen

DeepSeek-V4.1-Flash-1017-CSF-Flare es un paquete de despliegue preparado por el usuario brandonmusic para el modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1017`, un modelo multimodal de texto e imagen con arquitectura de mezcla de expertos (MoE) desarrollado por DeepSeek AI. El paquete no contiene pesos en formatos convencionales, sino un runtime nativo en Rust llamado Hyperflare (Flare) con pesos cuantizados, kernels CUDA compilados y grafos de ejecución capturados, listo para servir en cuatro GPU NVIDIA RTX PRO 6000 Blackwell (SM120 / `gb202`) en paralelo de tensores.

El modelo base tiene 40 capas, ancho oculto de 5.120, 64 cabezas de atención, 384 expertos enrutados más un experto compartido con enrutamiento top-6, vocabulario de 129.280 entradas y una ventana de contexto de 1.048.576 tokens. Incluye torre de visión, tres capas MTP (multi-token prediction) para decodificación especulativa y 188,8 GiB de tablas de embedding Engram. El paquete `gb202` ocupa 508,8 GB y está firmado, con verificación SHA-256 bit a bit de los escalados de bloques de los expertos.

Su relevancia radica en que demuestra una ruta de inferencia de muy alto rendimiento (hasta 2.138 tok/s agregados con 32 peticiones concurrentes) sin Python ni compilación en tiempo de ejecución, aunque restringida a un hardware muy concreto y a un único runtime propietario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención multi-cabeza latente (MLA), torre de visión y 3 capas MTP de decodificación especulativa |
| Parametros totales | No disponible (el modelo base declara 384 expertos enrutados + 1 compartido, top-6, y 188,8 GiB de tablas Engram, pero no se indica el recuento total de parámetros) |
| Parametros activos | No disponible |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | MXFP4 (expertos enrutados con escalados E8M0 32×32 codificados en CSF), NVFP4 (cabeza draft), FP8 (cabeza Markov y caché KV comprimida), BF16 (cómputo de atención) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 en este paquete; el modelo base se declara bajo licencia MIT |
| Formato de pesos | `model.safetensors` con metadatos firmados más ficheros complementarios direccionados por contenido en `weights/` y `deployments/`; no compatible con Transformers, vLLM, SGLang ni llama.cpp |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 40 capas con ancho oculto de 5.120, 64 cabezas de atención y 384 expertos enrutados más un experto compartido, con enrutamiento top-6. Emplea atención multi-cabeza latente (MLA) con cómputo en BF16 y almacenamiento de caché KV comprimida en FP8. Incorpora además una torre de visión para entrada image-text-to-text, tres capas MTP para decodificación especulativa y 188,8 GiB de tablas de embedding Engram que, en este paquete, residen en RAM del host.

La preparación del paquete `gb202` incluye optimizaciones específicas para SM120 en PCIe TP4: colectivos asimétricos `rot_rsag64` con reparto 0/33/33/33 y `B12X_PCIE_X8_RANK=2`, mHC con retardo dividido solapado con AllReduce por PCIe, expertos enrutados W4A8 prequantizados, Q-RoPE TC-GEMV fusionado y chunks de prefill de 8.192 tokens. Los escalados de bloques de los expertos MXFP4 se conservan sin pérdida mediante la codificación CSF `row-base-offset1-u24-exceptions/1`, que comprime 46.080 tensores de escalado de 16.986.931.200 bytes a 2.316.453.540 bytes con verificación SHA-256 bit a bit contra cada shard original. No se dispone de información sobre el dataset de entrenamiento, el número de tokens ni si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto conversacional con hasta 32 peticiones concurrentes y 1.048.576 tokens por petición.
- Comprensión de imágenes y entrada image-text-to-text mediante torre de visión integrada.
- Modo de razonamiento opcional (`thinking: true/false`), con diferencias medidas de rendimiento entre ambos.
- Decodificación especulativa con tres capas MTP y siete tokens draft por ronda con verificación adaptativa (tasa de aceptación medida del 52,5 %).
- Servicio de API compatible con OpenAI bajo el nombre de modelo `DeepSeek-V4.1-Flash`.
- Muestreo con paralelismo de vocabulario y cabezas de muestreo cuantizadas (NVFP4 para draft, FP8 para Markov).
- No se documenta en la información disponible soporte explícito de tool calling, function calling ni razonamiento multi-paso con agentes.

## Casos de uso

- Servicio de chat multimodal de alta concurrencia: el runtime sirve hasta 32 peticiones simultáneas con 1.048.576 tokens de contexto por petición, lo que permite atender conversaciones largas con imágenes adjuntas desde una única instancia de cuatro GPU.
- Análisis de documentos extensos con imágenes: el contexto de un millón de tokens y la torre de visión permiten procesar informes, manuales o expedientes con figuras en una sola pasada, con TTFT medido de 6,18 s para prompts de 128K tokens.
- Generación de código interactiva: se han medido 788,4 tok/s de mediana en una tarea de codificación HTML Tetris con `thinking: false` y 569,2 tok/s con `thinking: true`, adecuado para asistentes de programación de baja latencia.
- Evaluación comparativa de cuantizaciones: el paquete conserva escalados sin pérdida verificados por SHA-256, lo que lo hace útil como referencia para medir el impacto de MXFP4, NVFP4 y FP8 frente a los pesos originales.
- Despliegue on-premise con API compatible con OpenAI: al exponer el nombre `DeepSeek-V4.1-Flash`, se puede integrar como backend en aplicaciones existentes que ya consuman la API de OpenAI sin cambiar el cliente.
- Investigación en decodificación especulativa: la configuración MTP con presupuesto de verificación adaptativo y tasa de aceptación medida permite estudiar el equilibrio entre throughput agregado y latencia por usuario en distintos niveles de concurrencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Sí se publican mediciones de inferencia realizadas el 24 de noviembre de 2026 en cuatro RTX PRO 6000 Blackwell de 96 GB (dos Max-Q a 300 W y dos Workstation Edition a 350 W), con tablas Engram en RAM del host, siete tokens draft MTP por ronda y muestreo por defecto (`temperature=1.0`, `top_p=1.0`):

| Medición | Resultado |
|---|---|
| Prefill en frío, prompt de 8K tokens (C1) | 23.498 tok/s (0,35 s TTFT) |
| Prefill en frío, prompt de 64K tokens (C1) | 22.038 tok/s (2,92 s TTFT) |
| Prefill en frío, prompt de 128K tokens (C1) | 20.789 tok/s (6,18 s TTFT) |
| Decodificación sostenida, 1 petición | 375,2 tok/s |
| Decodificación sostenida, 2 peticiones (agregado) | 556,7 tok/s (278,4 tok/s por usuario) |
| Decodificación sostenida, 4 peticiones (agregado) | 858,7 tok/s (214,7 tok/s por usuario) |
| Decodificación sostenida, 8 peticiones (agregado) | 1.114,9 tok/s (139,4 tok/s por usuario) |
| Decodificación sostenida, 16 peticiones (agregado) | 1.518,4 tok/s (94,9 tok/s por usuario) |
| Decodificación sostenida, 32 peticiones (agregado) | 2.138,4 tok/s (66,8 tok/s por usuario) |
| Tasa de aceptación de draft | 52,5 % |
| Tarea de código en un flujo (HTML Tetris, `thinking: false`, 5 ejecuciones) | 788,4 tok/s mediana / 821,4 tok/s mejor (122,0 pasos/s, pico de 888,6 tok/s en 1 s) |
| Tarea de código en un flujo (HTML Tetris, `thinking: true`, 3 ejecuciones) | 569,2 tok/s mediana / 589,4 tok/s mejor (119,6 pasos/s, pico de 828,4 tok/s en 1 s) |
| Pool compartido de caché KV (4× 96 GB) | 72,9 GiB / 21.102.592 tokens (21,10 M tokens; 1.997 slots de snapshot) |
| Tiempo de arranque desde NVMe (Engram en RAM del host) | 112–113 s (53,5 s carga de pesos, 41,7 s carga de Engram en RAM) |

## Requisitos de hardware

- VRAM: cuatro GPU de 96 GB (384 GB en total) son el requisito mínimo documentado; el paquete ocupa 508,8 GB en disco y las tablas Engram (188,8 GiB) se cargan en RAM del host.
- GPU recomendadas: exclusivamente NVIDIA RTX PRO 6000 Blackwell 96 GB (SM120 / `gb202`), cuatro unidades en un mismo host con tensor-parallel 4. Las mediciones usan dos tarjetas Max-Q a 300 W y dos Workstation Edition a 350 W.
- No cabe en GPU de consumo: la preparación está ligada a SM120 y a un runtime nativo específico.
- Opciones de despliegue: únicamente el runtime Flare (Hyperflare, `NVIDIA/hyperflare-inference`), ejecutable incluido en la revisión `gb202` bajo `runner/`. Transformers, vLLM, SGLang y llama.cpp no pueden cargar este formato.
- Latencia y throughput: TTFT de 0,35 s a 8K, 2,92 s a 64K y 6,18 s a 128K; decodificación de 375,2 tok/s con un usuario y hasta 2.138,4 tok/s agregados con 32 usuarios; arranque de 112–113 s desde NVMe.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones comparables de otros modelos de la misma categoría, y el paquete solo es ejecutable en su runtime y hardware específicos, lo que impide una comparación directa con despliegues estándar.

## Limitaciones y advertencias

- Restricción de hardware severa: solo funciona en cuatro RTX PRO 6000 Blackwell 96 GB (SM120) en un mismo host; no hay soporte para otras GPU ni para ejecución distribuida entre nodos.
- Restricción de runtime: el formato de pesos y los kernels compilados son exclusivos de Flare; no es cargable por Transformers, vLLM, SGLang ni llama.cpp, lo que impide usar herramientas estándar del ecosistema.
- Licencia: el paquete declara Apache-2.0, pero el modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1017` se declara bajo MIT; conviene verificar la compatibilidad y las obligaciones de atribución antes de un uso comercial.
- Idiomas soportados: no disponibles; no se documenta cobertura multilingüe.
- Riesgo de alucinación y sesgos: no se documentan evaluaciones de sesgo ni de fiabilidad factual en la información disponible.
- Coste de arranque elevado (112–113 s) y dependencia de RAM del host para las tablas Engram (188,8 GiB), lo que exige una máquina con memoria del sistema abundante.
- El repositorio tiene 0 descargas y 4 likes en el momento de la consulta, y la revisión `main` solo contiene la model card, `CREDITS.md`, `LICENSE`, `NOTICE` y `publisher.json`; es necesario descargar la revisión `gb202` para ejecutar el modelo.
- No se documenta soporte de tool calling ni de flujos de agentes, por lo que no debe asumirse su disponibilidad en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/brandonmusic/DeepSeek-V4.1-Flash-1017-CSF-Flare
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Tarjeta de plataforma `gb202`: https://huggingface.co/brandonmusic/DeepSeek-V4.1-Flash-1017-CSF-Flare/blob/gb202/README.md
- Runtime Hyperflare: `NVIDIA/hyperflare-inference` (referenciado en la model card; no se proporciona URL directa)
