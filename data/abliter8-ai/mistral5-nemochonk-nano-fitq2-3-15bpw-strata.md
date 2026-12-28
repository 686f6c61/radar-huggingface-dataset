# abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-3.15bpw-STRATA

## Resumen

Mistral5-Nemochonk-Nano-FITQ2-3.15bpw-STRATA es un paquete de pesos cuantizados del modelo multimodal `mistralai/NemoChonk-Nano-95B-A7B-Preview` de Mistral, publicado por el usuario abliter8-ai. El modelo base es un mixture-of-experts con 95.200 millones de parametros totales, de los que aproximadamente 6.700 millones se activan por token, con una ventana de contexto de 1.048.576 tokens y entrada de texto e imagen.

La cuantizacion emplea FITQ 2.0 (Fewest-Instruction Trellis Quantisation) con una asignacion mixta de 3,1452 bits por peso y el motor Strata, optimizado para GPUs AMD Radeon (ROCm/HIP). El paquete pesa 38,16 GiB en el archivo principal y 42,4 GB en total, e incluye una cabeza de prediccion multi-token propia (`s125`) entrenada por el autor para decodificacion especulativa de hasta 5 tokens.

Su relevancia radica en permitir ejecutar un MoE multimodal de casi 100.000 millones de parametros en GPUs AMD de memoria unificada (Strix Halo, `gfx1151`) con una perdida de fidelidad medida de KLD mediana 0,00406 frente a una referencia EXL3 de 3,16 bpw. Es un espacio de nicho: el repositorio registra 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 40 bloques Mamba-2 + DSA (atención dispersa) + Latent MoE con 512 expertos enrutados |
| Parametros totales | 95.200 millones (modelo base) |
| Parametros activos | ~6.700 millones por token (10 expertos enrutados + 1 compartido por token) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | FITQ 2.0 trellis con tasa mixta de 3,1452 bpw (formato propietario Strata) |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other" con nombre especifico) |
| Formato de pesos | `.strata` (carga para el motor Strata en AMD Radeon ROCm/HIP) |

## Arquitectura y entrenamiento

El modelo base combina capas de Mamba-2 con atención dispersa (DSA) en una pila de 40 bloques, y sustituye el bloque denso convencional por un Latent MoE con 512 expertos enrutados por capa, seleccionando 10 expertos mas uno compartido por token. El checkpoint de Mistral incluye una cabeza de prediccion multi-token (MTP) propia que redacta 3 tokens por adelantado. El autor del paquete ha entrenado ademas una cabeza MTP adicional, `s125.strata` (1,29 GiB), que redacta hasta 5 tokens e incluye un script de entrenamiento publico (`mtp_train_v2.py`).

La cuantizacion se realiza con FITQ 2.0, una tecnica de cuantizacion trellis con asignacion mixta de tasas que reparte los 3,1452 bits por peso de forma no uniforme para reducir el error de reconstruccion. No hay informacion sobre la composicion del dataset de entrenamiento del modelo base ni sobre procesos de RLHF o DPO en la informacion disponible. El paquete tambien se describe como "abliterated" (abliter8-ai es el autor); la card indica un 0,0% de rechazos ("zero harmful refusals"), lo que implica que se ha eliminado o reducido el comportamiento de negativa a peticiones consideradas dañinas, mediante tecnicas de abliteracion sobre el modelo base.

## Capacidades

- Generacion de texto multilingue en el modelo base (idiomas exactos no disponibles).
- Comprension de imagenes y texto como entrada (pipeline `image-text-to-text`).
- Razonamiento de contexto largo: ventana de 1.048.576 tokens, con pruebas NIAH (Needle In A Haystack) superadas a 32K en el paquete hermano Crucible Wave32.
- Decodificacion especulativa: soporte de dos cabezas MTP (la de Mistral a 3 tokens y la propia `s125` a 5 tokens), con una tasa de aceptacion MTP-2 registrada del 56,96% (2,14 tokens por ronda).
- Generacion de codigo y matematicas no documentadas explicitamente en la informacion proporcionada.
- Soporte de tool calling y de agentes: no disponible explicitamente, aunque el repositorio remite a un `AGENTS.md` para configuracion.
- Ejecucion en GPUs AMD mediante ROCm/HIP con memoria unificada (Strix Halo `gfx1151`) y arquitecturas RDNA (`gfx1030`, `gfx1100`, `gfx1200`).

## Casos de uso

- Inferencia local de un MoE de 95B en Strix Halo: con 32 GB de memoria unificada en un Ryzen 8060S, el paquete de 3,15 bpw cabe comodamente frente a cuantizaciones de 4 bpw o superiores, alcanzando 33,9/37,3 tokens/s reales con la decodificacion especulativa activada.
- Analisis de documentos largos con imagenes: la combinacion de contexto de 1M tokens y entrada multimodal permite procesar contratos, informes tecnicos o articulos con figuras en una sola pasada, sin trocear manualmente.
- Razonamiento multi-paso con memoria extendida: tareas de investigacion que requieren mantener trazas largas de razonamiento, apoyo a agentes con historial extenso o simulacion de conversaciones con muchos turnos.
- Evaluacion de cuantizaciones de bajo bitwidth: el paquete sirve como referencia reproducible (PPL 1,5882 frente a 1,5896 de EXL3 de 3,16 bpw) para comparar tecnicas de compresion trellis en modelos MoE.
- Despliegue en infraestructura AMD como alternativa a NVIDIA: al estar compilado para ROCm/HIP y probado en RDNA, permite aprovechar clusters o estaciones con hardware AMD sin depender de CUDA.
- Prototipado de decodificacion especulativa: networking de investigacion alrededor de cabezas MTP propias (scripts publicos) para medir tasas de aceptacion por dominio.

## Benchmarks y rendimiento

Los datos disponibles provienen del propio autor del paquete, no de evaluaciones independientes. Miden fidelidad frente al modelo base y rendimiento en la GPU de pruebas (AMD Radeon 8060S, Strix Halo, gfx1151, Linux x86_64 + ROCm).

| Metrica | Valor |
|---|---|
| Perplejidad (PPL) | 1,5882 (frente a 1,5896 del control EXL3 de 3,16 bpw) |
| KLD mediana | 0,00406 (vs 0,00414 del control; -1,9%) |
| KLD media | 0,02574 (vs 0,02707 del control) |
| MTP-2 (tasa aceptacion) | 56,96% (2,14 tokens por ronda) |
| Uniform 4K STRATA | 82,5% (33/40) |
| H2H (face-to-face) | 95,1% (137/144) |
| Crucible / .faf | 95,0% (38/40) |
| NIAH | PASS a 32K |
| Refusal rate | 0,0% |
| Throughput (real) | 33,9 / 37,3 tok/s; 83,7 pp512 s1; batch B=4: 34,3/33,7 tok/s |

Nota: la card indica que "el registro contine un resultado distinto para una de estas comprobaciones" y remite a la seccion "What we measured". No hay resultados estandar publicados (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: 38,16 GiB para el archivo principal y 39,47 GiB en total con los archivos companeros (`s125.strata` de 1,29 GiB); el repositorio completo ocupa 42,4 GB. Con memoria unificada en Strix Halo conviene reservar al menos 44-48 GiB de memoria del sistema.
- GPU recomendadas: AMD Radeon 8060S integrada en Strix Halo (gfx1151), RDNA 3 (gfx1100), RDNA 4 (gfx1200) y gfx1030. Probado en un unico sistema (Radeon 8060S, ROCm).
- Consumer GPU: no cabe en GPUs discreta de 24 GB (RTX 4090, RX 7900 XTX) con este paquete de 3,15 bpw; requiere una solucion de memoria unificada o multiples GPUs.
- Opciones de despliegue: motor Strata (`strata-fitq2-radeon`, version `bccc7c17da`) sobre ROCm/HIP. No hay soporte documentado de vLLM, llama.cpp, Ollama ni TGI para este formato propietario `.strata`.
- Latencia y throughput: 83,7 pp512 s1, 33,9/37,3 tok/s real y 34,3/33,7 tok/s con batch 4 en la prueba registrada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Cuantizacion | Rendimiento / Fidelidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Mistral5-Nemochonk-Nano-FITQ2-3.15bpw-STRATA | 95,2B (MoE) | ~6,7B | 1.048.576 | FITQ 2.0 3,1452 bpw | PPL 1,5882, KLD med. 0,00406 | mistral-5-ecosystem-open-weight-license | AMD ROCm/Strata |
| Mistral NemoChonk-Nano-95B-A7B-Preview (base) | 95,2B (MoE) | ~6,7B | 1.048.576 | nativa (bf16/fp16) | referencia (PPL 1,0 relativa) | mistral-5-ecosystem-open-weight-license | HF, todos los backends compatibles con Mistral |
| NemoChonk-Nano-95B-A7B-DFlash2-EXL3-8bpw | 95,2B (MoE) | ~6,7B | 1.048.576 | EXL3 8 bpw | mayor fidelidad, mayor memoria | mistral-5-ecosystem-open-weight-license | AMD, motor EXL3 |
| Control EXL3 3,16 bpw | 95,2B (MoE) | ~6,7B | 1.048.576 | EXL3 3,16 bpw | PPL 1,5896, KLD med. 0,00414 | mistral-5-ecosystem-open-weight-license | AMD, motor EXL3 |

La comparativa directa con modelos abiertos de otra familia (Llama, Qwen, Gemma) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia `mistral-5-ecosystem-open-weight-license` es una licencia de pesos abiertos con condiciones especificas (uso comercial permitido con restricciones); conviene revisar el enlace de licencia antes de un despliegue comercial. El campo `license: other` en Hugging Face oculta las condiciones reales.
- El paquete esta cuantizado a 3,1452 bpw, por debajo de la precision nativa; aunque la fidelidad medida es alta (KLD mediana 0,00406), el modelo puede degradarse en tareas sensibles a precision numerica (matematicas, codigo, razonamiento de varios pasos).
- El autor ha aplicado abliteracion (eliminacion de rechazos) con un 0,0% de negativas reportadas; esto implica que el modelo puede responder a peticiones potencialmente dañinas sin filtro de seguridad, lo que supone un riesgo significativo en produccion.
- Solo hay un run registrado en un dispositivo (Radeon 8060S, ROCm); el rendimiento en otras GPUs AMD o en configuraciones multi-GPU no esta medido.
- El formato `.strata` es propietario del ecosistema abliter8-ai/Strata y no es portable a vLLM, llama.cpp, Ollama, TGI ni backends CUDA. Esto limita la portabilidad y aumenta el riesgo de abandono del proyecto.
- La informacion sobre idiomas soportados, sesgos conocidos y datasets de entrenamiento no esta disponible en la informacion proporcionada.
- Con 0 descargas y 0 likes, el repositorio aun no tiene traccion ni validacion independiente de la comunidad.
- La card advierte de que el registro contiene un resultado distinto para una de las comprobaciones; la fiabilidad de las metricas debe tomarse con cautela.

## Enlaces

- Hugging Face: https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-3.15bpw-STRATA
- Archivo principal: https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-3.15bpw-STRATA/blob/c30e6aca25e1830a6cb5e41ca682db45cbc36882/Mistral5-Nemochonk-Nano-FITQ2-3.15bpw.strata
- Cabeza MTP s125: https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-3.15bpw-STRATA/blob/c30e6aca25e1830a6cb5e41ca682db45cbc36882/s125.strata
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia del modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE.md
- Motor Strata FITQ2 Radeon: https://github.com/abliter8-ai/strata-fitq2-radeon
- Script de entrenamiento MTP: https://github.com/abliter8-ai/abliter8-ai-Mistral-NanoChonk-95B-A7B-GSQ-RCO/blob/aba210c67bb6e5c1f0df42966937c5d2257f412e/scripts/mtp_train_v2.py
- Coleccion FITQ2 Mistral 5 Nano: https://huggingface.co/collections/abliter8-ai/fitq2-mistral-5-nano-6b2e6160fcb7fc2add767397
- Drafter DFlash2: https://huggingface.co/TensorFold/NemoChonk-Nano-95B-A7B-DFlash2
- Copia EXL3 8bpw: https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-DFlash2-EXL3-8bpw
