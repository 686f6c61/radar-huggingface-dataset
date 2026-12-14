# hacamy123456/Meiiie-Ngo-1.2

## Resumen
Meiiie Ngo 1.2 es un modelo de lenguaje denso de tipo decoder-only con 991 millones de parámetros, desarrollado por Neko Core (cuenta de Hugging Face `hacamy123456`). Se ha entrenado íntegramente desde inicialización aleatoria sobre 25.010 millones de tokens de texto vietnamita, sin partir de ningún checkpoint preentrenado extranjero ni de destilación de logits de un profesor externo. El objetivo declarado es dominar la prosa vietnamita auténtica: modismos, matices culturales, ritmo literario y diálogo multiturno sin plantillas artificiales.

El modelo emplea una arquitectura transformer con atención GQA (16 cabezas de consulta y 4 de clave/valor, `head_dim = 128`), QK-Norm, RoPE con theta 100.000, FFN SwiGLU y 20 capas de 2.048 dimensiones. Incorpora mecanismos poco habituales en esta escala: SmearGate, Canon-4, Block AttnRes (4), Value Residual y una memoria léxica Engram de 65.536 entradas con hash de bigramas en O(1). El contexto es de 4.096 tokens, ampliado desde 2.048 durante el preentrenamiento.

Su relevancia radica en que demuestra que un modelo de menos de 1.000 millones de parámetros, entrenado desde cero y con un tokenizador específico para vietnamita (`VN-BPE-32768-v2`, 5,15 bytes por token), puede competir en métricas de perplejidad (BPB) con modelos multilingües varias veces mayores como Qwen3.5-4B en dominios concretos de vietnamita. La licencia Apache 2.0 y la publicación de intervalos de confianza en sus evaluaciones lo hacen atractivo para experimentación reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso; GQA (16/4), head_dim 128, QK-Norm, RoPE (theta=100k), FFN SwiGLU, SmearGate, Canon-4, Block AttnRes (4), Value Residual, Engram (memoria léxica de bigramas) |
| Parametros totales | 991.053.824 (991,05M) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (2K en preentrenamiento, adaptado a 4K) |
| Tipos de cuantizacion | No disponible (solo se publica checkpoint BF16; no se documentan variantes GGUF, GPTQ ni AWQ) |
| Idiomas soportados | Vietnamita (vi) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`meiiie_ngo_1_2_bf16.pt`, BF16, 2,12 GB); repositorio de 4,2 GB |

## Arquitectura y entrenamiento
El modelo es un transformer decoder-only denso de 20 capas y 2.048 dimensiones de modelo, con FFN de 5.632 dimensiones y activación SwiGLU. La atención usa GQA con 16 cabezas de consulta y 4 de clave/valor, `head_dim` de 128, QK-Norm y RoPE con theta 100.000. Sobre el bloque residual estándar se añaden varios mecanismos: SmearGate, Canon-4, Block AttnRes con 4 bloques, Value Residual y una memoria léxica Engram de 65.536 entradas y dimensión 128 que funciona como hash de bigramas en tiempo O(1), pensada para capturar colocaciones léxicas del vietnamita.

El preentrenamiento consumió 25.010 millones de tokens en 95.367 pasos, con inicialización aleatoria y optimizador NorMuon junto con Elastic MuLoCo. El pipeline de postentrenamiento es escalonado: adaptación a contexto de 4K, SFT v11, SimPO v6, CISPO RLVR v2b y finalmente SFT v14.4, que introduce una disciplina de "cero plantillas" en FP32-Master y un mecanismo estructural `Zero-Init ISE` (una `nn.Embedding(3, 2048)` que codifica límites de mensaje, con solo 6 KB adicionales). El tokenizador propio `VN-BPE-32768-v2` alcanza 5,15 bytes por token (194,2 tokens por KB), un 14,5% más denso que Sailor2-1B y SeaLLMs-v3-1.5B (4,50 B/tok), lo que reduce la longitud de secuencia y el coste de inferencia.

## Capacidades
- Generación de texto en vietnamita con registro literario, modismos y matices culturales.
- Diálogo multiturno sin plantillas sintéticas, con reducción declarada de repeticiones exactas (`max_exact_reply_repeat = 2`, frente a 221 en versiones previas).
- Vinculación de roles con nombres no vistos en entrenamiento (77,8% en turno 1 y 94,4% sin intercambio de roles según la model card).
- Razonamiento básico y respuesta a preguntas de opción múltiple, con rendimiento limitado (VMLU 23,9%, Global-MMLU-vi 23,7%).
- Generación de código y matemáticas: no se documentan capacidades específicas ni resultados en la información disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multimodales (visión, audio): no disponibles.
- Modo de razonamiento explícito (etiquetas think): no documentado.

## Casos de uso
- Generación de prosa y contenido editorial en vietnamita: el modelo está entrenado para ritmo literario y modismos, y obtiene el mejor BPB en prosa literaria no vista (0,704) entre los siete modelos auditados, por lo que encaja en redacción de artículos, relatos y guiones.
- Chatbot de atención al cliente en vietnamita: su pipeline de SFT v14.4 elimina plantillas repetitivas y mejora la riqueza de respuesta (+73% en tokens por turno, de 22,8 a 39,5), lo que produce conversaciones más naturales en soporte de primer nivel.
- Asistente conversacional con memoria de contexto media: con 4.096 tokens de ventana puede mantener diálogos de varias rondas con historial reciente, adecuado para asistentes de dominio acotado.
- Generación de diálogo con personajes y nombres propios: la vinculación de roles con nombres no vistos (hasta 94,4% sin intercambio) lo hace útil en aplicaciones de rol, videojuegos narrativos o simulaciones conversacionales.
- Investigación en tokenizadores de baja resource: su `VN-BPE-32768-v2` y la métrica de 5,15 B/tok sirven como referencia para estudiar eficiencia de tokenización en vietnamita y lenguas del sudeste asiático.
- Experimentación académica reproducible: al ser un modelo from-scratch de 991M con licencia Apache 2.0 e intervalos de confianza publicados, es adecuado como baseline para estudiar técnicas como Engram, Block AttnRes o CISPO RLVR.
- Filtrado y clasificación de texto vietnamita: puede emplearse para puntuar fluidez o detectar texto generado, aunque su sesgo en sentimiento y NLI (UIT-VSFC, XNLI-vi) limita el uso directo como clasificador.

## Benchmarks y rendimiento
La model card reporta una auditoría de siete modelos evaluados en BF16 sobre una RTX PRO 6000 Blackwell (96 GB) con corpus retenidos y evaluadores deterministas. Los datos disponibles son parciales:

| Benchmark | Meiiie Ngo 1.2 | Referencia comparada |
|---|---|---|
| BPB prosa literaria vietnamita no vista | 0,704 (#1/7) | No disponible el resto |
| BPB historia de Vietnam | 0,426 (#1/7) | No disponible el resto |
| BPB noticias vietnamitas no vistas | 0,702 | Qwen3.5-4B: 0,729 |
| BPB wiki + noticias combinadas | 0,718 | Qwen3.5-4B: 0,717 |
| Vietnamese Literary Soul (6 ítems) | 100,0% (6/6) tras SFT v14.4 | Qwen3.5-4B: 50,0% |
| VMLU (MCQA) | 23,9% | No disponible |
| Global-MMLU-vi | 23,7% | No disponible |

No se han publicado en la información disponible resultados de HumanEval, GSM8K ni MMLU en inglés. Los valores de BPB son menores-cuanto-mejor y no son directamente comparables con exactitud (accuracy).

## Requisitos de hardware
- VRAM estimada para inferencia en BF16: aproximadamente 2 GB solo para pesos, más caché KV de 4.096 tokens; en la práctica, entre 4 y 6 GB con overhead de runtime.
- VRAM estimada en FP16: similar al BF16 (unos 2 GB de pesos).
- Cuantización a 8 bits: alrededor de 1 GB de pesos; a 4 bits, alrededor de 0,6 GB (estimación teórica, no se publican artefactos cuantizados).
- GPU recomendadas: A100 80 GB (configuración usada en la demo en vivo), RTX PRO 6000 Blackwell 96 GB (usada en la evaluación). Cabe holgadamente en RTX 4090, RTX 3090, RTX 4080 y GPUs consumer con 8 GB o más.
- Despliegue: el repositorio solo publica pesos PyTorch (`meiiie_ngo_1_2_bf16.pt`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI. La demo en vivo usa CUDA Graphs, filtrado `min_p`, penalización de repetición con ventana deslizante y Content-Gated Early-EOS Taper.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Meiiie Ngo 1.2 | 991M (denso) | 4.096 | Vietnamita | Apache 2.0 | From-scratch, tokenizador propio de 5,15 B/tok |
| Qwen3.5-4B | ~4.200M | No disponible | Multilingüe | No disponible | 4,2 veces mayor; pierde en noticias (0,729 vs 0,702 BPB) y empata en wiki+noticias |
| Sailor2-1B | ~1.000M | No disponible | Sudeste asiático | No disponible | Tokenizador de 4,50 B/tok, un 14,5% menos denso |
| SeaLLMs-v3-1.5B | ~1.500M | No disponible | Sudeste asiático | No disponible | Tokenizador de 4,50 B/tok; mayor tamaño |

No se dispone de resultados completos de los siete modelos auditados, por lo que la comparativa de rendimiento es parcial.

## Limitaciones y advertencias
- El modelo solo soporta vietnamita; no se ha entrenado ni evaluado en castellano ni en otras lenguas.
- Razonamiento académico limitado: VMLU 23,9% y Global-MMLU-vi 23,7%, propios de la escala de 1B y muy por debajo de modelos mayores.
- Sesgos documentados en sentimiento y NLI zero-shot (UIT-VSFC, XNLI-vi); no debe usarse como clasificador sin ajuste.
- Debilidades en sentido común físico y en escenarios adversariales o de suplantación, reconocidas por el propio autor.
- Riesgo de alucinación inherente a un modelo de 991M entrenado sobre 25B tokens; la model card no publica tasas de factualidad.
- Aunque la licencia es Apache 2.0 y permite uso comercial, no hay garantías de calidad para producción sin evaluación propia.
- Solo se distribuyen pesos PyTorch en BF16; no hay artefactos GGUF ni cuantizados, lo que limita el despliegue en entornos con llama.cpp u Ollama.
- La fecha de creación del repositorio (2026-12-11) y algunas referencias de la model card (Qwen3.5-4B) deben verificarse de forma independiente antes de citarlas.

## Enlaces
- Hugging Face: https://huggingface.co/hacamy123456/Meiiie-Ngo-1.2
- GitHub del proyecto: https://github.com/meiiie/Meiiie-LLM
- Demo en vivo: https://meiiie.holilihu.online
- Informe técnico (PDF, en vietnamita): `meiiie_ngo_1_2_technical_report_vi.pdf` (referenciado en el repositorio)
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
