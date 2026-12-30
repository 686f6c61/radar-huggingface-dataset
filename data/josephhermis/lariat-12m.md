# Josephhermis/lariat-12m

## Resumen

Lariat-12M es un modelo de código abierto especializado en la predicción del efecto de variantes de un solo nucleótido sobre el empalme (splicing) de ARN en genoma humano. Lo desarrolla Josephhermis y se distribuye con licencia MIT en un repositorio de 0,1 GB. Combina una U-Net 1D multi-escala de estilo AlphaGenome con un transformer de 6 capas RoPE FlashAttention, con un total de 12.636.355 parámetros, aproximadamente 18 veces más grande que SpliceAI.

El modelo resuelve un problema concreto: los predictores basados solo en proteínas (AlphaMissense, ESM-2) no pueden puntuar mutaciones intrónicas o sinónimas, pese a que una fracción estimada del 15-50 % de los alelos raros de enfermedad mendeliana alteran el splicing. Lariat-12M lee hasta 15.000 pb de ADN GRCh38 (±5.000 pb de contexto flanqueante) junto con la conservación de 100 vertebrados (PhyloP-100way) para puntuar la disrupción del splicing en modo zero-shot, sin haber visto nunca etiquetas de ClinVar durante el entrenamiento.

El modelo se entrenó desde cero en 4,3 horas con una única GPU NVIDIA L4 sobre 18.297 genes multi-exón RefSeq de GRCh38 (1,24 mil millones de nucleótidos) con un 40 % de modalidad dropout. Su relevancia actual reside en que ofrece pesos abiertos nativos en PyTorch (bf16 con FlashAttention), sin copyleft ni dependencia de API, ejecutable en local sobre datos genómicos privados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net 1D multi-escala + transformer de 6 capas con RoPE y FlashAttention |
| Parametros totales | 12.636.355 (~12,64 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 15.000 pb de ADN GRCh38 (±5.000 pb de contexto flanqueante) + PhyloP-100way |
| Tipos de cuantizacion | No disponible (pesos nativos en PyTorch bf16) |
| Idiomas soportados | No aplica (modelo de genómica, no de texto) |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pt), 50,6 MB |

Datos adicionales: el repositorio incluye `model.py`, `predict_lariat.py` y `config.json` como arquitectura y CLI independientes, además de un CSV de benchmark contra OpenSpliceAI-10k. Tamaño total del repo: 0,1 GB. Descargas: 0; likes: 0. Librería: PyTorch.

## Arquitectura y entrenamiento

La arquitectura es híbrida: una U-Net 1D multi-escala de inspiración AlphaGenome combinada con un transformer de 6 capas con RoPE (Rotary Position Embeddings) y FlashAttention, con 12,64 millones de parámetros. El modelo es multimodal en el sentido de que procesa dos modalidades (secuencia de ADN GRCh38 y conservación PhyloP-100way de 100 vertebrados), con un 40 % de modalidad dropout durante el entrenamiento. Esa combinación explica el hallazgo clave de modo dual: en mutagenesis WT → ALT intrónica profunda (distancia > 10 pb), el modo ADN+Evolución cae a 0,8419 de AUPRC porque PhyloP no cambia entre WT y ALT; el modo solo ADN sube a 0,8566, y el modo dual 50/50 alcanza 0,8642 de AUPRC (0,8803 de AUROC), superando ambos modos individuales con un único checkpoint.

El entrenamiento se realizó desde cero sobre 18.297 genes multi-exón humanos RefSeq de GRCh38, con 1,24 mil millones de nucleótidos, en 4,3 horas con una sola GPU NVIDIA L4. No se refiere uso de RLHF ni DPO (no es un LLM conversacional). La ablación causal demuestra que activar la conservación PhyloP-100way aporta +6,00 % de Top-k (88,74 % → 94,74 %) y +3,25 % de PR-AUC (94,10 % → 97,35 %) sobre los mismos 5.273 genes no vistos. No se especifica el ajuste de hiperparámetros ni la composición exacta del dataset más allá de las cifras citadas.

## Capacidades

- Predicción zero-shot del efecto de variantes de un solo nucleótido (SNV) sobre el splicing de ARN en genoma humano.
- Puntuación de sitios aceptores y donantes (Top-k medio, PR-AUC).
- Operación en modo dual ADN + PhyloP, con ablación y modo solo ADN disponibles.
- Detección de variantes intrónicas profundas y sinónimas distantes (> 10 pb), donde predictores proteicos son ciegos.
- Inferencia offline sobre ADN privado sin llamadas de red salientes (modo hospital/servidor local).
- Puntuación de SNV individuales con recuperación automática del entorno de 15 kb y PhyloP-100way vía API de UCSC en < 2 s.
- Sin soporte de tool calling, agentes, texto generativo, visión, audio ni razonamiento conversacional; el modelo es un predictor genómico especializado.
- Multilingüismo no aplica: la entrada es secuencia nucleotídica y conservación evolutiva.

## Casos de uso

- Priorización de variantes raras de enfermedad mendeliana: el modelo puntúa SNV intrónicas y sinónimas que los predictores proteicos no pueden evaluar, ayudando a filtrar candidatos antes de la validación experimental.
- Investigación de síndromes de cáncer hereditario: en el ejemplo de la model card, puntuación de variantes de MLH1 (síndrome de Lynch) con `predict_lariat.py` sobre行礼 posiciones concretas de GRCh38.
- Análisis de fibrosis quística: puntuación de variantes de splicing en CFTR (por ejemplo chr7:117542108 G>A) para investigar disrupción de empalme.
- Genómica clínica de investigación: uso en modo 100 % offline sobre servidores hospitalarios para no exponer datos genómicos privados a servicios externos.
- Auditoría de paneles de genes: puntuación de variantes sinónimas de variantes clasificadas en paneles de diagnóstico para detectar efectos de splicing no evidentes.
- Investigación de splicing en variantes intrónicas profundas: el modo dual captura señales a más de 10 pb del sitio de empalme, donde AlphaMissense y ESM-2 son ciegos e incluso PhyloP solo rinde 0,6242 de AUROC.
- Educación e investigación bioinformática: modelo pequeño (~50 MB, 12,6 M de parámetros) ejecutable en GPU modesta para reproducir experimentos de ablación de conservación evolutiva.

## Benchmarks y rendimiento

Cromosomas retenidos de SpliceAI (chr 1, 3, 5, 7, 9; 5.273 genes nunca vistos; 392,5 M de bases):

| Modelo / modo | Top-k medio | Aceptor | Donante | PR-AUC |
|---|---|---|---|---|
| Lariat-12M ADN + PhyloP | 94,74 % | 95,36 % | 94,12 % | 97,35 % |
| Lariat-12M solo ADN (ablación) | 88,74 % | — | — | 94,10 % |
| SpliceAI-10k publicado, modelo único | ~94,6 % | — | — | — |
| SpliceAI-10k ensamblaje 5 modelos | ~95,2 % | — | — | — |

Showdown zero-shot en ClinVar no-missense sobre cromosomas retenidos (chr 1, 3, 5, 7, 9; n = 300, 150P / 150B):

| Modelo | AUROC | AUPRC |
|---|---|---|
| Lariat-12M (modelo único, modo dual 50/50) | 0,9262 | 0,9443 |
| OpenSpliceAI-10k (ensamblaje 5 modelos) | 0,9377 | 0,9508 |
| PhyloP-100way solo | 0,7429 | 0,7683 |

Tier más difícil: intrónicas profundas y silentes distantes (dist > 10 pb; n = 209: 73P / 136B):

| Modelo | AUROC | AUPRC |
|---|---|---|
| Lariat-12M | 0,8803 | 0,8642 |
| OpenSpliceAI-10k (5 modelos) | 0,8985 | 0,8724 |
| PhyloP-100way solo | 0,6242 | 0,4533 |

Efecto del modo en mutagenesis WT → ALT intrónica profunda (dist > 10 pb): ADN+Evolución 0,8419 AUPRC; solo ADN 0,8566 AUPRC; dual 50/50 0,8642 AUPRC / 0,8803 AUROC.

No se han publicado resultados de benchmarks en la información disponible fuera de los anteriores (no hay MMLU, HumanEval ni GSM8K, no aplicables a este dominio).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 12,64 M de parámetros y pesos bf16 de 50,6 MB, el modelo cabe en cualquier GPU consumer con holgura.
- Entrenamiento original: una sola GPU NVIDIA L4 durante 4,3 horas.
- GPU recomendadas: cualquiera con soporte de PyTorch bf16 y FlashAttention; el autor no publica lista de GPU recomendadas para inferencia.
- Cabe en GPU consumer: sí, por el tamaño de pesos; no se detalla modelo concreto mínimo.
- Opciones de despliegue: PyTorch nativo con `model.py`, `predict_lariat.py` y `config.json`; no consta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: la model card indica < 2 s para la recuperación del entorno de 15 kb y PhyloP-100way vía API de UCSC; no se publica latencia de inferencia ni throughput.
- Modo offline disponible con `--fasta-ref` para servidores locales sin llamadas de red.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Top-k (chr retenidos) | PR-AUC | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Lariat-12M | 12,64 M | 15 kb ADN + PhyloP-100way | 94,74 % | 97,35 % | MIT | Pesos abiertos (~50,6 MB) |
| SpliceAI-10k (modelo único) | ~0,7 M (18× menor) | 10 kb | ~94,6 % | — | Código y pesos publicados | Referencia académica |
| SpliceAI-10k (5 modelos) | ~3,5 M (×5) | 10 kb | ~95,2 % | — | Referencia académica | Referencia académica |
| OpenSpliceAI-10k (5 modelos) | No disponible | 10 kb | — | AUPRC 0,9508 (ClinVar) | No disponible en el material | Código Johns Hopkins |

En AUROC/AUPRC zero-shot sobre ClinVar no-missense (n = 300), Lariat-12M (0,9262 / 0,9443) queda a 0,0065 de AUPRC del ensamblaje de 5 modelos OpenSpliceAI-10k (0,9377 / 0,9508), con un único checkpoint y licencia MIT.

## Limitaciones y advertencias

- Es un prototipo de investigación y educativo, no un dispositivo médico: no debe usarse para diagnóstico clínico, consejo genético ni decisiones de tratamiento.
- Toda interpretación clínica de splicing requiere confirmación húmeda (RT-PCR / RNA-seq) y genetistas clínicos licenciados.
- Riesgo de alucinación en el sentido de falsos positivos o negativos de splicing; el modelo no fue entrenado con etiquetas de ClinVar (zero-shot), por lo que no se garantiza calibración en variantes patogénicas.
- En mutaciones intrónicas profundas WT → ALT, el modo ADN+Evolución empeora respecto al modo solo ADN por el anclaje de PhyloP (PhyloP no cambia entre WT y ALT); se recomienda modo dual 50/50.
- Limitación de alcance: solo ADN humano GRCh38 y variantes de un solo nucleótido; no cubre variantes estructurales, indels ni otras especies.
- El modelo depende de la conservación PhyloP-100way para su mejor rendimiento; en escenarios sin esa señal la precisión cae a 88,74 % de Top-k.
- Uso comercial permitido por la licencia MIT, pero la advertencia ética y clínica restringe el uso en producción sanitaria.
- El repositorio no registra pipeline de Hugging Face ni idiomas; la integración estándar de transformers no está documentada, el uso es vía PyTorch nativo.
- Descargas y likes a cero en el momento de la ficha: comunidad y validación externa aún limitadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Josephhermis/lariat-12m
- Pesos del modelo (`lariat_12m_v1.pt`): https://huggingface.co/Josephhermis/lariat-12m/resolve/main/lariat_12m_v1.pt
- Arquitectura (`model.py`): https://huggingface.co/Josephhermis/lariat-12m/resolve/main/model.py
- CLI (`predict_lariat.py`): https://huggingface.co/Josephhermis/lariat-12m/resolve/main/predict_lariat.py
- Configuración (`config.json`): https://huggingface.co/Josephhermis/lariat-12m/resolve/main/config.json
- Benchmark ClinVar vs OpenSpliceAI-10k: https://huggingface.co/Josephhermis/lariat-12m/resolve/main/spliceformer_vs_openspliceai_clinvar_300.csv
- Modelo complementario de patogenicidad missense humana (`v6-Human`): https://huggingface.co/Josephhermis/esm-alphafold-mtr3d-v6-human
- Modelo complementario de fitness de proteínas (`v5`): https://huggingface.co/Josephhermis/esm2-650m-alphafold-v4
- Panorámica interactiva y pista de auditoría: https://hermisjoseph.github.io/model.html
- Artículo de referencia SpliceAI: no disponible en la información proporcionada.
- Artículo de referencia AlphaGenome: no disponible en la información proporcionada.
- Repositorio OpenSpliceAI: no disponible en la información proporcionada.
