# frank8465/Agent-Venus-35BA3B-radiance2-progressive

## Resumen

Agent-Venus-35BA3B-radiance2-progressive es una cuantización progresiva de los expertos enrutados (routed experts) del modelo inclusiónAI/Agent-Venus-35BA3B, realizada por frank8465 con la librería radiance 2.13.0 y orientada a su ejecución en una iGPU AMD Strix Halo (`gfx1151`). El contenedor resultante, de 65,12 GiB (69.917.536.256 bytes), conserva en BF16 todo el modelo salvo los expertos enrutados, que se distribuyen en cinco niveles de precisión (4 en BF16, 12 en IQ8R, 48 en IQ6R, 64 en IQ5R y 128 en IQ4R por capa, sobre 256 expertos por capa).

La relevancia de esta ficha está en que documenta una receta de cuantización MoE con calibración GPTQ y trellis computado (tcq=16), que mantiene una calidad muy cercana al modelo BF16 de referencia según las mediciones de divergencia KL proporcionadas. El modelo base es un MoE con 35B de parámetros totales y aproximadamente 3B activos (denominación 35BA3B), capacitado para tareas image-text-to-text.

No se dispone en la información facilitada de la arquitectura exacta del tronco, la longitud de contexto nativa del modelo base ni los benchmarks públicos del mismo, más allá de las métricas de la propia cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con tronco transformer y capa MTP; 40 capas de tronco, 256 expertos por capa |
| Parametros totales | 35B (según nomenclatura 35BA3B del modelo base) |
| Parametros activos | aproximadamente 3B (según nomenclatura 35BA3B; no se detalla en la model card) |
| Longitud de contexto | no disponible (la validación se realizó con `max-model-len=8192`) |
| Tipos de cuantizacion | BF16 (no expertos y 4 expertos/capa), IQ8R, IQ6R, IQ5R, IQ4R; drafts 2-bit para `mtp.draft_head` |
| Idiomas soportados | inglés (en) |
| Licencia | apache-2.0 |
| Formato de pesos | `.rad` (contenedor radiance 2.13.0; no GGUF ni safetensors) |

## Arquitectura y entrenamiento

El modelo base es un MoE de 35B totales con enrutamiento de expertos, 40 capas de tronco y una capa MTP (multi-token prediction) adicional, con 256 expertos por capa. Esta versión cuantizada mantiene en BF16 todos los tensores salvo los expertos enrutados, incluida la tabla n-gram PLE (`blk.1.ple_ngram.weight`, forma 160003584×128, 38,15 GiB). Los expertos enrutados se escalonan progresivamente: 4 expertos (los más activos por estadísticas de decode) quedan en BF16 protegido, 12 en IQ8R (int8 rotado), 48 en IQ6R, 64 en IQ5R y 128 en IQ4R, estos tres últimos con trellis computado y transformación FWHT de bloque 1x128 con escala f32. En total, 164 expertos protegidos en BF16 (4 por capa).

La cuantización se aplicó con GPTQ sobre cada tasa cuantizada y un conjunto de calibración propio de 2.597.967 tokens (620 prompts, 10.320 archivos, 11 GiB) registrado con RADGRAM2, junto con un ranking de expertos por frecuencia de selección en decode (888.960 selecciones). Para las rondas de draft se usa un `mtp.draft_head.weight` sintético de 2 bits (132,62 MiB), mientras que la `lm_head` del tronco permanece en BF16. No hay información sobre los datos de entrenamiento originales ni si se empleó RLHF/DPO en el modelo base.

## Capacidades

- Generación de texto conversacional y multimodal de tipo image-text-to-text (pipeline `image-text-to-text`).
- Razonamiento multi-paso y soporte de agentes (denominación Agent-Venus del modelo base; no se detallan capacidades específicas).
- Capacidad multilingüe limitada al inglés (`en`).
- Decodificación especulativa mediante capa MTP con draft head cuantizado a 2 bits.
- Ejecución en iGPU AMD Strix Halo (`gfx1151`) mediante ROCm y motor radiance 2.13.0.
- No se documentan en la model card capacidades de tool calling, visión específica ni audio del modelo base.

## Casos de uso

- Inferencia local en Strix Halo: despliegue de un MoE de 35B en una única iGPU AMD con presupuesto de memoria limitado; el contenedor permite mantener el tronco en BF16 y leer la tabla PLE de disco con `ngram-placement: disk`, reduciendo la huella residente a 26,97 GiB más KV cache y buffers.
- Servicio de completado de código y prosa: la validación se hace sobre documentos `code+prose+tools` de 7.151 tokens, por lo que encaja en asistencia a redacción técnica y código con prompts largos de hasta 8.192 tokens.
- Validación de calidad de cuantización MoE: los informes de KL y PPL permiten investigar el impacto de tasas IQ4R/IQ5R/IQ6R/IQ8R en expertos enrutados con un protocolo reproducible.
- Prototipado de agentes multimos Utilizando la capa MTP y el head de draft de 2 bits para acelerar generación en entornos de recursos limitados.
- Investigación sobre formatos binarios alternativos a GGUF/safetensors: el `.rad` sirve como caso de estudio de un runtime propio con tiered expert offload.
- Experimentación en ROCm/gfx1151: banco de pruebas para medir throughput de decodificación (29,77 tok/s de mediana en el caso reportado) y latencia de primer token (2,84 s) con tiered experts y PLE en disco.
- Evaluación de impacto de la tabla PLE n-gram (38,15 GiB en BF16) en la memoria de trabajo: permite cuantificar costes de colocación en disco frente a RAM.

## Benchmarks y rendimiento

| Métrica | Resultado |
|---|---|
| Desviación KL media (corpus completo, 95.724 posiciones, 394 documentos) | 0,045306 |
| KL mediana | 0,0000172 |
| KL p90 / p95 / p99 | 0,089161 / 0,209169 / 0,805799 |
| KL p99,9 / p99,99 / máx | 3,152572 / 7,949037 / 15,647866 |
| Acuerdo top-1 | 95,670% |
| Ratio de perplejidad (PPL) | 0,9919 (2,5060 frente a 2,5266) |
| KL media (subconjunto abreviado, 10.194 posiciones) | 0,037374 |
| Acuerdo top-1 (subconjunto) | 96,802% |
| Ratio PPL (subconjunto) | 0,9888 (2,1300 frente a 2,1541) |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/host memory: 26,97 GiB de pesos no-PLE con la tabla PLE en disco; 65,12 GiB de pesos si el modelo se carga completo (65,12 GiB ocupados en disco de todos modos); 38,15 GiB adicionales si la tabla se fija en RAM.
- Además deben sumarse KV cache (se validó con 8.192 tokens en BF16) y buffers de trabajo.
- GPU: probado en AMD Strix Halo (`gfx1151`) con TP=1; no hay datos de otras GPU (NVIDIA o AMD con más memoria).
- No cabe en GPU consumer de 24 GiB como RTX 4090 sin tiering de expertos; sí viable en Strix Halo con PLE en disco según el reporte del autor.
- Despliegue: solo con el motor radiance 2.13.0; no compatible con GGUF, llama.cpp, vLLM, Ollama o TGI.
- Rendimiento medido (Strix Halo, TP=1, `expert_tiered`, BF16 KV, PLE on disk, spec off, prompt de 7.151 tokens, 256 tokens de salida): primer token 2,838 s (mediana), throughput de decode 29,77 tok/s (mediana; mín. 28,41, máx. 34,00).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia |
|---|---:|---|---|---|
| Agent-Venus-35BA3B-radiance2-progressive | 35B (≈3B activos) | 8.192 en validación | `.rad` (radiance 2.13.0) | apache-2.0 |
| inclusionAI/Agent-Venus-35BA3B (base) | 35B (≈3B activos) | no disponible | safetensors (base) | apache-2.0 |
| Otros MoE comparables | no disponible | no disponible | no disponible | no disponible |

El único comparador directo disponible es el modelo base `inclusionAI/Agent-Venus-35BA3B`, que en esta ficha sirve como referencia BF16 para las métricas KL y PPL. No hay datos de benchmarks públicos en la información proporcionada para comparar frente a terceros.

## Limitaciones y advertencias

- Sesgos: no hay información sobre sesgos evaluados; el modelo base no documenta análisis en esta ficha.
- Riesgo de alucinación: no cuantificado en la model card; la cuantización mantiene un acuerdo top-1 del 95,670% frente a BF16, por lo que persiste divergencia plausible en outputs largos.
- Idiomas: únicamente inglés; no se ha validado español ni otros idiomas.
- Licencia: apache-2.0, permite uso comercial; los derechos derivan del modelo base inclusiónAI/Agent-Venus-35BA3B y su archivo LICENSE enlazado.
- Formato: `.rad` solo se carga con radiance 2.13.0; no es compatible con runtimes estándar, lo que limita portabilidad.
- Requisitos de memoria: la tabla PLE n-gram (38,15 GiB) domina el consumo; con ella en disco la latencia de primer token fue de 2,84 s y el throughput de decode de 29,77 tok/s en una iGPU.
- Contexto: la model card solo valida 8.192 tokens; no se especifica la ventana nativa.
- Advertencia operativa: el contenedor requiere comprobar el SHA256 (`d37c9892eac7bc6ffbd08112a553aa69944421013976a8c2723f6907aba9dfb5`) y la versión exacta de radiance 2.13.0.

## Enlaces

- Hugging Face: https://huggingface.co/frank8465/Agent-Venus-35BA3B-radiance2-progressive
- Modelo base: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B
- Licencia del modelo base: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B/blob/main/LICENSE
- Receta de cuantización: `scripts/agent-venus-35ba3b-progressive-rad.recipe` (en el repositorio)
- Censo de artefactos: `artifacts/rad-info.txt`
- Informe KL completo: `artifacts/kld-progressive-100k.json`
- Resumen del benchmark de decode: `artifacts/bench-prog-256.json`
