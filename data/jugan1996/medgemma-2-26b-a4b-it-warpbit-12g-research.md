# Jugan1996/MedGemma-2-26B-A4B-it-WarpBit-12G-Research

## Resumen

MedGemma-2-26B-A4B-it-WarpBit-12G-Research es una cuantización de bajo bit de `google/medgemma-2-26B-A4B-it`, un modelo MoE de 26.000 millones de parámetros totales con 4.000 millones activos y 128 expertos, orientado a dominio sanitario. La publica el usuario de Hugging Face Jugan1996 mediante la librería WarpBit (v0.7/v0.8), con el objetivo de comprimir el backbone BF16 de ~52 GB hasta unos 8,36 GiB de pesos de LLM para que quepa en una única GPU de consumo de 12 GB con todo el procesamiento en local y sin conexión.

La cuantización es completamente data-free: no se emplearon notas clínicas, datos de pacientes ni conjuntos de calibración. Los 30 bloques de expertos MoE se cuantizan con el formato `256S Dual-Pipe` (2,625 bits por peso efectivos, 2,50 de payload) y las capas de atención, MLP compartido y `lm_head` con `H4-Chirp` (4,125 bits por peso), mientras que routers y RMSNorms se mantienen en BF16 sin pérdida. El autor reporta 51,0-56,7 tok/s de decodificación en una RTX 3060 de 12 GB.

Su relevancia es doble: por un lado, demuestra que un MoE sanitario de 26B puede ejecutarse en hardware de consumo; por otro, distribuye un workbench offline en inglés con barreras de seguridad Non-SaMD, alertas de interacciones farmacológicas y cadena de auditoría. La licencia HAI-DEF y la etiqueta research-only restringen severamente su uso fuera de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con 128 expertos, 30 capas y torre de visión preservada |
| Parametros totales | ~26.000 millones (modelo base) |
| Parametros activos | ~4.000 millones (4B activos, MoE) |
| Longitud de contexto | No disponible (la KV cache estática del workbench se dimensiona a 3072 tokens) |
| Tipos de cuantizacion | WarpBit `256S Dual-Pipe` (2,625 b/w) en expertos MoE; WarpBit `H4-Chirp` (4,125 b/w) en atención, MLP compartido y `lm_head`; `embed_tokens` en Q4 mapeado en RAM host; routers y RMSNorms en BF16; torre de visión en BF16 intacta |
| Idiomas soportados | Inglés (en) |
| Licencia | `health-ai-developer-foundations` (HAI-DEF, Google), etiquetada como research-only y Non-SaMD |
| Formato de pesos | Safetensors (repo de 10,5 GB; incluye `extra_bf16.safetensors` de 1,067 GiB para la torre de visión) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 30 capas y 128 expertos por capa, del que se activan aproximadamente 4.000 millones de parámetros por token. La cuantización de Jugan1996 aplica rotaciones `F2-Chirp H128` y un esquema `256S Dual-Pipe` sobre los expertos, con una precisión efectiva de 2,625 bits por peso y un SQNR medido de 13,95 dB. Las capas de atención, el MLP compartido y `lm_head` usan `H4-Chirp` con registro zero-LUT a 4,125 bits por peso y SQNR de 19,90 dB y 19,88 dB respectivamente. Los routers y las RMSNorms permanecen en BF16 sin pérdida, y `embed_tokens` se coloca en RAM host fijada con mapeo zero-copy (0,354 GiB de RAM del sistema, 0,00 GiB de VRAM).

No se emplearon datos de calibración ni datos de pacientes: la cuantización es puramente matemática. El autor no detalla en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del dataset, si hubo RLHF o DPO). La innovación técnica destacable es el pipeline de inferencia: MoE Top-K fusionado en GPU nativo con `256S`, BF16 nativo con `H4`, Flash-Decode GQA en línea y CUDA Graph completo de 30 capas, lo que permite el rendimiento reportado en una GPU de 12 GB. La torre de visión se conserva intacta en BF16 para investigación multimodal.

## Capacidades

- Generación de texto conversacional en inglés con pipeline `text-generation`.
- Razonamiento y respuesta sobre terminología médica y alfabetización sanitaria.
- Preparación de visitas al médico y explicación de informes de laboratorio (el workbench incluye un caso de ejemplo con un informe tipo MyChart).
- Capacidad multimodal potencial mediante la torre de visión BF16 preservada en `extra_bf16.safetensors`, aunque el autor la describe como opcional para investigación.
- Ejecución 100 % local y offline: el workbench incluido solo escucha en `127.0.0.1`, rechaza cabeceras `Host` falsificadas y aplica una CSP sin CDN.
- Barreras de seguridad Non-SaMD: interceptor pre-inferencia de emergencias (cardiacas, ictus, vía aérea, hemorragias) con derivación a 911/999/112 y líneas de crisis (988); guardrail en la etapa de decodificación que reemplaza afirmaciones de diagnóstico o pautas de prescripción por una respuesta educativa.
- Alertas automáticas de interacciones fármaco-suplemento (warfarina/apixabán/aspirina con AINE, ginkgo o danshen; digoxina con regaliz; estatinas con pomelo; ISRS con hierba de San Juan; IECA/ARA-II con suplementos de potasio).
- Pie de descargo obligatorio, marca de agua invisible verificada con CRC-8 y registro de sesiones en cadena de hashes SHA-256.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso con agentes en la información disponible.

## Casos de uso

- Investigación sobre cuantización de bajo bit: el checkpoint permite reproducir y comparar el esquema WarpBit `256S`/`H4-Chirp` frente a otras técnicas (GPTQ, AWQ, bitsandbytes) en un MoE de 26B, con SQNR medido por componente y un benchmark crudo incluido (`rtx3060_en_verify.json`).
- Alfabetización sanitaria personal: el workbench offline explica informes de laboratorio y ayuda a preparar preguntas para una visita médica, con guardrails que impiden diagnósticos o prescripciones y sin enviar datos fuera de la máquina.
- Evaluación de seguridad en modelos sanitarios: investigadores pueden estudiar la eficacia de los interceptores pre-inferencia y del guardrail de decodificación con casos de emergencia y crisis, midiendo falsos positivos y negativos.
- Traducción y normalización de terminología médica: el modelo puede usarse para convertir jerga clínica en inglés a lenguaje llano, tarea que el autor declara explícitamente entre los usos permitidos.
- Investigación multimodal con presupuesto de VRAM limitado: cargando `extra_bf16.safetensors` (1,067 GiB) junto al LLM (9,43 GiB totales) se obtiene un modelo con torre de visión en una GPU de 12 GB, útil para prototipos de análisis de imágenes médicas.
- Auditoría y trazabilidad de sesiones: la cadena de hashes SHA-256 y la marca de agua CRC-8 permiten verificar la procedencia de las respuestas en estudios de reproducibilidad.
- Despliegue en entornos con requisitos de privacidad estrictos: al ejecutarse sin conexión y con `HF_HUB_OFFLINE=1`/`TRANSFORMERS_OFFLINE=1`, encaja en laboratorios o aulas donde no se permite salida a internet.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor solo reporta métricas de fidelidad de cuantización y de rendimiento en hardware:

| Metrica | Valor |
|---|---|
| SQNR expertos MoE (2,625 b/w) | 13,95 dB |
| SQNR atención y MLP compartido (4,125 b/w) | 19,90 dB |
| SQNR `lm_head` (4,125 b/w) | 19,88 dB |
| SQNR `embed_tokens` Q4 | 19,40 dB |
| Peso del LLM cuantizado | 8,36 GiB |
| VRAM activa con KV cache de 3072 tokens | 9,18 GiB |
| Decodificación en RTX 3060 12 GB (360 GB/s) | 51,0-56,7 tok/s (51,65 tok/s medido en el workbench) |
| VRAM tras descarga (`zc_free_mapped`) | 0,008 GiB |

## Requisitos de hardware

- VRAM estimada para inferencia: 9,18 GiB activos con KV cache estática de 3072 tokens; 8,36 GiB de pesos de LLM; 0,00 GiB adicionales para `embed_tokens`, que reside en 0,354 GiB de RAM host fijada.
- GPU recomendadas: el autor verificó una RTX 3060 de 12 GB. Declara compatibilidad con NVIDIA CUDA (RTX 30/40/50, L4, A100, H100) y AMD ROCm/HIP (Radeon RX 7800/7900/9070, W7900, Instinct MI250X/MI300X) sin modificar instalaciones estándar de vLLM.
- Cabe en GPU de consumo: sí, en tarjetas de 12 GB o más (la verificación se hizo en una RTX 3060 de 12 GB).
- Opciones de despliegue: librería WarpBit v0.7/v0.8 con kernels CUDA/ROCm propios, CUDA Graph completo de 30 capas, MoE Top-K fusionado y Flash-Decode GQA. El autor menciona compatibilidad con vLLM sin modificaciones, pero no detalla configuraciones para llama.cpp, Ollama ni TGI.
- Latencia y throughput: 51,0-56,7 tok/s de decodificación en RTX 3060 12 GB; no se reportan métricas de prefill ni latencia de primer token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedGemma-2-26B-A4B-it-WarpBit-12G-Research | 26B totales / 4B activos (MoE) | No disponible | 51-57 tok/s en RTX 3060 12 GB; SQNR 13,95-19,90 dB | HAI-DEF, research-only, Non-SaMD | Hugging Face (Jugan1996), 2 descargas |
| google/medgemma-2-26B-A4B-it | 26B totales / 4B activos (MoE) | No disponible | No disponible | HAI-DEF | Hugging Face (Google), modelo base |
| Cuantizaciones estándar del mismo base (GPTQ/AWQ/bitsandbytes) | 26B totales / 4B activos | No disponible | No disponible | HAI-DEF | No disponible en la información proporcionada |

La comparativa cuantitativa con alternativas no está disponible en la información proporcionada. La diferencia principal frente al modelo base es el tamaño: ~52 GB en BF16 frente a 8,36 GiB de pesos del LLM cuantizado, a cambio de una pérdida de fidelidad medida por SQNR.

## Limitaciones y advertencias

- No es un dispositivo médico (Non-SaMD): no está aprobado por la FDA, el MDR de la UE ni ninguna otra autoridad reguladora, y no debe usarse para diagnosticar, tratar, curar, mitigar ni prevenir enfermedades.
- Licencia restrictiva: hereda los términos HAI-DEF de Google y está etiquetada como research-only; el uso comercial requiere revisar dichos términos.
- Solo inglés: el modelo y el workbench están orientados a `en`; no se documenta soporte multilingüe.
- Riesgo de alucinación: es un modelo de lenguaje sanitario cuantizado a 2,625 bits en los expertos, con SQNR de 13,95 dB, lo que puede degradar la precisión factual respecto al base BF16; el autor no publica benchmarks de calidad que cuantifiquen esta pérdida.
- Longitud de contexto no documentada: la KV cache del workbench se dimensiona a 3072 tokens, pero no se especifica el contexto máximo del modelo.
- Sesgos conocidos: no se documentan en la información disponible; al derivar de un modelo entrenado mayoritariamente en inglés, es esperable un sesgo hacia poblaciones y terminología anglosajonas.
- Dependencia de kernels propios: el rendimiento reportado depende de la librería WarpBit y de kernels CUDA/ROCm específicos; no hay evidencia de funcionamiento con backends estándar como llama.cpp u Ollama.
- Madurez y adopción: 2 descargas y 0 likes en el momento de la consulta; el repositorio se creó y actualizó en diciembre de 2026, por lo que la validación comunitaria es mínima.
- El workbench incorpora guardrails, pero son heurísticos (interceptores y ventana deslizante); no sustituyen la revisión de un profesional sanitario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jugan1996/MedGemma-2-26B-A4B-it-WarpBit-12G-Research
- Modelo base: https://huggingface.co/google/medgemma-2-26B-A4B-it
- Términos de licencia HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Benchmark crudo incluido en el repo: `rtx3060_en_verify.json` (dentro del repositorio de Hugging Face)
- Workbench offline incluido: carpeta `workbench/` del repositorio de Hugging Face
