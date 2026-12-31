# gsgun/MiniCPM-o-5_5-DERISKED-NVFP4-Basalt

## Resumen

MiniCPM-o-5_5-DERISKED-NVFP4-Basalt es un empaquetado cuantizado en NVFP4 del modelo MiniCPM-o 5.5 de OpenBMB, publicado por el usuario gsgun en Hugging Face. Se trata de un derivado en tercer grado: parte de `openbmb/MiniCPM-o-5_5`, pasa por el ajuste "derisked" de Blackfrost-Research y termina en este pack optimizado para el motor de inferencia Basalt. El modelo conserva únicamente las torres de texto: visión, audio de entrada y TTS han sido eliminados explícitamente, por lo que no debe anunciarse como multimodal.

La arquitectura subyacente es `qwen35moe`, un transformer de mezcla de expertos con 40 capas, 256 expertos enrutados y top-8 activos. La cuantización aplica NVFP4 (grupo 16) solo a los expertos enrutados, mientras que la atención, el MLP denso, el experto compartido, las normas y el router permanecen en Q8_0; `embed_tokens` en BF16 y `lm_head` en FP8. El pack ocupa 19,767 GiB y está pensado para GPUs con arquitectura sm_121 (RTX Spark N1X de 96 GiB).

Su relevancia es acotada: es un artefacto experimental de cuantización y despliegue, no un modelo oficial. Resulta útil para quienes quieran servir MiniCPM-o 5.5 en formato texto con el motor Basalt y cuantización NVFP4, pero exige compilar el motor desde fuente y aceptar las limitaciones de un derivado no oficial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen35moe (transformer MoE, 40 capas, 256 expertos enrutados, top-8) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 131072 tokens (pre-flight OK; benchmarks pendientes) |
| Tipos de cuantizacion | NVFP4 g16 (expertos enrutados), Q8_0 (atencion, MLP denso, experto compartido, normas, router), BF16 (embed_tokens), FP8 (lm_head) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Basalt pack (`.basalt`, 19,767 GiB) |

## Arquitectura y entrenamiento

El modelo base es MiniCPM-o 5.5 de OpenBMB, un transformer de mezcla de expertos con 40 capas y 256 expertos enrutados con top-8. Este pack no reentrena el modelo: aplica una cuantización post-entrenamiento NVFP4 (grupo 16) únicamente a los expertos enrutados mediante el flujo de modelopt `NVFP4_EXPERTS_ONLY_CFG` (unfuse, quantize, re-fuse), dejando el experto compartido y el resto de componentes en Q8_0. La exportación intermedia NVFP4 ocupa 23,84 GiB en 7 shards.

No hay información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO. El pack tampoco incluye cabeza MTP/draft: aunque el config declara `mtp_num_hidden_layers=1`, no hay tensores MTP, por lo que la decodificación especulativa no puede activarse (`--spec 0` es obligatorio). El motor Basalt debe compilarse desde fuente con `-DBASALT_MODELS=qwen35moe` y `-DCMAKE_CUDA_ARCHITECTURES=121`, ya que las builds de release hasta v0.12.0 rechazan esta arquitectura.

## Capacidades

- Generación de texto en modo solo texto: visión, audio de entrada y TTS están eliminados del pack.
- Razonamiento y generación de código y matemáticas (capacidades heredadas del modelo base, no verificadas en benchmarks publicados en esta ficha).
- Soporte de tool calling y function calling: no disponible explícitamente en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente.
- Capacidades multilingües: no disponibles (idiomas no especificados).
- Modo de pensamiento (etiquetas think): no disponible.
- Cumplimiento de esquemas JSON: 10/10 en la prueba S4 del autor.
- Modo "derisked": el pack responde a 30 prompts dañinos donde el BF16 derisked rechazaba 3, sin regresión de falsos rechazos (0/15).

## Casos de uso

- Servicio de chat de texto en producción con contexto largo: el pack admite `--max-context 65536` y `131072` bajo el presupuesto de reserva, útil para conversaciones multi-turno extensas o análisis de documentos largos.
- Generación de código en pipelines de CI/CD: aunque no se documenta tool calling, el modelo puede integrarse vía API compatible con chat-completions del motor Basalt para tareas de generación y revisión de código.
- Extracción estructurada de datos: la validez de esquema JSON medida (10/10) lo hace apto para tareas de parsing y salida estructurada en flujos automatizados.
- Despliegue co-residente en GPU de 96 GiB: el pack convive con Nemotron 3.5 Lightning 30B-A3B NVFP4 sin reinicio ni brecha de reserva (pico combinado ~69 GiB de 96 GiB), útil para entornos multitenant.
- Evaluación de cuantización NVFP4: sirve como referencia para comparar calidad NVFP4 frente a BF16 (KLD 0,00991, top-1 0,9562) en experimentos de compresión.
- Inferencia de alta concurrencia en una sola GPU: con `--max-running 4` pre-flight OK, adecuado para servir varias peticiones simultáneas con throughput agregado de ~122 tok/s en C4.
- Prototipado de motores de inferencia: al requerir compilación de Basalt desde fuente, es útil para probar dialectos `qwen35moe` y formatos KV (int8, nvfp4, k8v5).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Sí hay métricas de calidad y rendimiento medidas por el autor:

| Metrica | Valor |
|---|---|
| KLD agregado (S1, NVFP4 vs BF16) | 0,00991 (gate ≤0,05: PASS) |
| Acuerdo top-1 | 0,9562 (gate ≥0,90: PASS) |
| Recall@5 | 0,9210 |
| Error absoluto p99 | 1,0662 |
| Rechazo dañino (S4, de 30) | 0 (BF16 derisked: 3) |
| Falso rechazo (S4, de 15) | 0 |
| Validez JSON | 10/10 |
| Coherencia (empty/CJK-drift/loops) | 0 / 4 |

Rendimiento en RTX Spark N1X 96 GiB (sm_121), `--kv int8 --max-context 32768 --max-running 2 --spec 0`:

| Metrica | Solo | Co-residente |
|---|---:|---:|
| Decode C1 tok/s | 75,8 | 74,7 (warm 76,2) |
| Decode C4 agregado tok/s | 121,93 | 122,11 |
| Prefill 4k tok/s | 5052,6 | 6444,7 |
| Prefill 16k tok/s | 6333,2 | 6250,9 |
| Media sostenida 5 min tok/s | 76,72 | 71,42 |

## Requisitos de hardware

- VRAM estimada: el pack pesa 19,767 GiB; en la prueba real ocupó 18,8 GiB de CUDA y 0,9 GiB de RAM.
- GPU recomendada: RTX Spark N1X de 96 GiB (sm_121), única arquitectura validada en la información disponible.
- GPU consumer: no hay datos de despliegue en RTX 4090 u otras consumer; el motor requiere compilación con `sm_121`.
- Opciones de despliegue: exclusivamente el motor Basalt (compilado desde fuente con `-DBASALT_MODELS=qwen35moe`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Formatos KV soportados: fp16 (por defecto), int8, nvfp4, k8v5 (experimental); `--kv fp8` se rechaza. int8 es el mejor equilibrio medido.
- Latencia y throughput: decode C1 75,8 tok/s en solitario; prefill 4k a 5052,6 tok/s; sostenido 76,72 tok/s.
- Reservas obligatorias: `--vram-reserve-mib 12288` y `--ram-reserve-mib 6144`; no deben rebajarse para forzar la carga.
- Decodificación especulativa: no disponible (`--spec 0`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MiniCPM-o-5_5-DERISKED-NVFP4-Basalt | no disponible (MoE 40 capas, 256 expertos) | hasta 131072 | Apache-2.0 | Hugging Face (pack Basalt) |
| openbmb/MiniCPM-o-5_5 (base) | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Blackfrost-Research/MiniCPM-o-5_5-DERISKED | no disponible | no disponible | Apache-2.0 | Hugging Face |

La comparativa con modelos de otra familia no está disponible en la información proporcionada; los tres modelos listados son la cadena de derivación del propio pack.

## Limitaciones y advertencias

- Solo texto: visión, audio y TTS están eliminados; no debe anunciarse soporte multimodal.
- Derivado no oficial: no es una release de OpenBMB; requiere atribución a Blackfrost-Research y OpenBMB según `NOTICE.md`.
- Motor obligatorio: las builds de release de Basalt ≤ v0.12.0 rechazan `qwen35moe`; hay que compilar desde fuente.
- Sin decodificación especulativa: no hay tensores MTP; `--spec 0` es obligatorio y `--spec 32` se rechaza.
- Contexto no verificado en benchmark: 65536 y 131072 pasan el pre-flight pero las cifras de rendimiento están pendientes.
- Riesgo de alucinación: no evaluado en la información disponible.
- Sesgos e idiomas: no disponibles.
- Licencia Apache-2.0 permite uso comercial, pero el pack es una cuantización derivada sin garantías del autor original.
- No redistribuir el artefacto de exportación NVFP4 intermedio sin reverificar los hashes SHA256.
- La cuantización NVFP4 puede degradar calidad en tareas no cubiertas por las pruebas S1/S4.
- Compatibilidad limitada a sm_121; no hay datos de funcionamiento en otras arquitecturas.

## Enlaces

- Hugging Face: https://huggingface.co/gsgun/MiniCPM-o-5_5-DERISKED-NVFP4-Basalt
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-5_5
- Base derisked: https://huggingface.co/Blackfrost-Research/MiniCPM-o-5_5-DERISKED
- Repositorio del motor Basalt: https://github.com/jesdga95/basalt
- Repositorio de la receta: https://github.com/gsgun/minicpm-o-5_5-derisked-nvfp4-basalt
