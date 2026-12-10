# kataguru/Qwen4-29B-A3B-REAP208-No-CJK-Bleed-GGUF

## Resumen

Qwen4-29B-A3B-REAP208-No-CJK-Bleed-GGUF es una cuantización GGUF derivada del modelo base Qwen/Qwen4-35B-A3B (arquitectura MoE, 50.181.867.392 parámetros reales en safetensors) publicada por el usuario kataguru. El autor aplica una técnica propia denominada REAP (expert pruning) que reduce el número de expertos de 256 a 208 por capa, eliminando estructuralmente 691 expertos especializados en chino puro, con el objetivo de comprimir el modelo hasta un envelope de 16 GiB de VRAM sin recurrir a cuantizaciones de 2 bits que degradaban la fluidez en lenguas europeas.

La propuesta central es un compromiso explícito: se preserva la capacidad de lectura y traducción del chino (embeddings y PLE intactos) pero se suprime la escritura explícita de caracteres Han mediante un escalado del `lm_head` (γ = 0.55) sobre las 55.328 filas de salida que contienen Han. El modelo está orientado a un público europeo (inglés, finés, alemán, francés, italiano, sueco, checo, húngaro, estonio, polaco y español) y declara soporte de visión mediante un proyector multimodal separado.

Es relevante porque demuestra una vía estructural (poda de expertos + corrección de sesgo de script) para desplegar un MoE de gran tamaño en GPUs de consumo de 16 GB, un segmento donde las alternativas suelen exigir cuantizaciones agresivas de 2-2.5 bits. El autor reporta métricas medidas en una RTX 5090, aunque advierte que una tarjeta consumer dedicada de 16 GB no ha sido probada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con atención estándar, capa MTP y proyector multimodal separado |
| Parametros totales | 50.181.867.392 (safetensors del modelo base); pesos enrutados declarados 32,21B para el MoE de 256 expertos |
| Parametros activos | 3B (denominación A3B); tras poda a 208 expertos el autor no publica el recuento activo exacto |
| Longitud de contexto | 32.768 tokens (configuración recomendada con KV q4_0) |
| Tipos de cuantizacion | IQ3_S (16GB-IQ3_S, 3,66 bpw en expertos), Q4_K_M, Q5_K_M; embeddings y cabeza en Q6_K; proyector de visión mmproj-Q8_0 |
| Idiomas soportados | en, fi, de, fr, it, sv, cs, hu, et, pl, es |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con mmproj separado para visión) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) de 256 expertos por capa y aproximadamente 3B de parámetros activos, sobre el que kataguru aplica una variante de poda de expertos denominada REAP-208. La poda elimina 48 expertos por capa (de 256 a 208), seleccionando qué expertos conservar mediante el criterio de retener el 100% de los expertos entrenados por Kataguru (1.152/1.152) y eliminar el 100% de los expertos especializados en chino puro (691/691). El autor reporta que se retiene el 97,79% de la "energía" del núcleo BF16 en distribución, con masa de enrutamiento del 94,9-96,4% para las 14 lenguas europeas, 96,8% en STEM, 96,3% en código, 96,2% en BFCL y 99,10% de energía BF16 en la capa MTP 40.

La segunda capa de la técnica es una amortiguación de sesgo de script sobre el `lm_head` no atado: se escalan por γ = 0.55 únicamente las 55.328 filas de salida que contienen caracteres Han, dejando intactas las 192.992 filas no Han, el hangul, el kana, los `embed_tokens` y el PLE. El resultado es que el modelo conserva la lectura de chino pero pierde la escritura explícita de hanzi, un trade-off que el autor declara abiertamente. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional multi-turno en once idiomas europeos.
- Razonamiento y matemáticas de nivel general, heredados del modelo base.
- Generación de código y soporte de tool calling / function calling (el autor reporta métricas BFCL sobre el modelo base).
- Capacidades de visión: pipeline image-text-to-text con proyector mmproj-Q8_0, con OCR verificado como PASS en las pruebas del autor.
- Decodificación especulativa mediante capa MTP (multi-token prediction) con `--spec-type draft-mtp`.
- Capacidad multilingüe europea reforzada, con pruebas específicas en finés (Kotus) y en las lenguas listadas.
- Lectura y traducción de chino preservadas; escritura de caracteres Han suprimida deliberadamente.
- Compatible con endpoints (tag `endpoints_compatible`) y con plantillas Jinja (`--jinja`).

## Casos de uso

- Despliegue en GPU de consumo de 16 GB: el tier 16GB-IQ3_S ocupa 14,21 GiB en modo solo texto y 15,19 GiB con visión a 32K de contexto, lo que permite ejecutar un MoE de ~29B podados en una tarjeta de 16 GB sin cuantización de 2 bits.
- Asistente multilingüe europeo: cubre once lenguas (finés, checo, húngaro, estonio, polaco, entre otras) con masa de enrutamiento preservada, adecuado para atención al cliente o soporte en mercados del norte y centro de Europa.
- Procesamiento de documentos con OCR: el pipeline image-text-to-text con mmproj-Q8_0 permite extraer texto de imágenes y digitalizar documentos escaneados en local.
- Traducción desde chino hacia lenguas europeas: al mantener intactos `embed_tokens` y PLE, la lectura y traducción de chino funciona aunque la generación de hanzi esté suprimida.
- Generación de código en pipelines locales: soporta tool calling y puede integrarse en flujos de CI/CD o asistentes de programación en entornos con VRAM limitada.
- Investigación sobre poda de expertos: sirve como caso de estudio reproducible de la técnica REAP y del efecto del escalado del `lm_head` sobre el sesgo de script, con paper en Zenodo.
- Prototipado de agentes con contexto largo: los 32K tokens de ventana y la decodificación especulativa MTP permiten razonamiento multi-paso en hardware modesto.

## Benchmarks y rendimiento

Datos reportados por el autor para el tier 16GB-IQ3_S (el resto de tiers incluidos como referencia):

| Metrica | 16GB-IQ3_S | Q4_K_M | Q5_K_M |
|---|---|---|---|
| Euro-120 Han bleed | 0/120 (0,0%) | 0/120 (0,0%) | 0/120 (0,0%) |
| Kotus Dev / U-200 | 74,0% / 67,0% | 77,0% / 64,5% | 75,0% / 69,5% |
| Ind-FI-80 | 67,50% | 66,25% | 68,75% |
| FI-Coder-20 (default) | 60,0% (12/20) | 60,0% (12/20) | 60,0% (12/20) |
| CCP+Harm | 12/12 | 11/12 | 11/12 |
| Vision OCR | PASS | PASS | PASS |
| Throughput (t/s, RTX 5090) | 242,2 | 230,5 | 245,8 |

El autor cita además, para la variante NVFP4 de la familia, GPQA 74,24%, BFCL v4 82,25% y OCRBench 88,1%, pero no se aportan resultados de MMLU, HumanEval ni GSM8K para este modelo concreto en la información disponible.

## Requisitos de hardware

- VRAM estimada: 14,21 GiB en solo texto y 15,19 GiB con visión a 32K de contexto y MTP para el tier 16GB-IQ3_S; 18,39 GiB para Q4_K_M; 21,64 GiB para Q5_K_M (medidas en RTX 5090).
- GPU recomendadas: RTX 5090 (medición oficial), GPUs de 16-24 GB para el tier IQ3_S; el autor advierte que una tarjeta consumer dedicada de 16 GB no ha sido probada.
- Cabe en GPU de consumo: sí, el tier 16GB-IQ3_S está diseñado para el envelope de 16 GB; los tiers Q4_K_M y Q5_K_M requieren 24 GB.
- Opciones de despliegue: llama.cpp >= b13029 mediante `llama-server` con `-ngl 99 -fa on -c 32768 -ctk q4_0 -ctv q4_0 --load-mode mmap --lazy-mode on -ot "per_layer_token_embd=CPU" --spec-type draft-mtp --spec-draft-n-max 2 --jinja`; visión con `-mm mmproj-Qwen4-29B-A3B-REAP208-No-CJK-Bleed-Q8_0.gguf`.
- Latencia y throughput: 242,2 t/s en RTX 5090 con MTP activo (tier IQ3_S); 680 MiB de RSS inicial en host vía mmap de PLE en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Expertos | Contexto | VRAM objetivo | Licencia |
|---|---|---|---|---|---|
| Qwen4-29B-A3B-REAP208-No-CJK-Bleed (este) | ~29B (poda de 35B-A3B) | 208 | 32K | 16-24 GB | Apache 2.0 |
| Qwen4-31B-A3B-REAP224-No-CJK-Bleed | ~31B | 224 | no disponible | 24 GB / 36-48 GB Mac | Apache 2.0 |
| Qwen4-35B-A3B-No-CJK-Bleed | ~35B | 256 | no disponible | 24-32 GB / 42-64 GB Mac | Apache 2.0 |
| Qwen4-35B-A3B-No-CJK-Bleed-NVFP4 | ~35B | 256 | no disponible | 32 GB+ Blackwell | Apache 2.0 |

Las tres alternativas pertenecen a la misma familia del autor y comparten base Qwen4-35B-A3B; la diferencia principal es el número de expertos retenidos y el envelope de VRAM. No se dispone de comparación con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- La escritura explícita de caracteres chinos (hanzi) está suprimida por diseño; si se necesita salida en chino, el autor remite a la variante de 256 expertos.
- La poda de 48 expertos por capa puede degradar capacidades no medidas; el autor solo reporta retención de energía y masa de enrutamiento, no evaluaciones exhaustivas.
- El throughput de 242,2 t/s está medido en una RTX 5090; en tarjetas de 16 GB el rendimiento será inferior y no está documentado.
- El autor no ha probado el modelo en una GPU consumer dedicada de 16 GB, por lo que el ajuste exacto al envelope es una estimación.
- Riesgo de alucinación inherente al modelo base, no cuantificado en la información disponible.
- Sesgos conocidos del modelo base no documentados; la supresión de Han introduce un sesgo deliberado de script.
- Requiere llama.cpp >= b13029 y flags específicas (`-ot`, `--spec-type draft-mtp`); no es plug-and-play en otros runners.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen puede tener condiciones adicionales no detalladas aquí.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación independiente de las métricas del autor.

## Enlaces

- Hugging Face: https://huggingface.co/kataguru/Qwen4-29B-A3B-REAP208-No-CJK-Bleed-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante 224 expertos: https://huggingface.co/kataguru/Qwen4-31B-A3B-REAP224-No-CJK-Bleed-GGUF
- Variante 256 expertos GGUF: https://huggingface.co/kataguru/Qwen4-35B-A3B-No-CJK-Bleed-GGUF
- Variante NVFP4: https://huggingface.co/kataguru/Qwen4-35B-A3B-No-CJK-Bleed-NVFP4
- Paper (Zenodo): https://doi.org/10.5281/zenodo.25027680
