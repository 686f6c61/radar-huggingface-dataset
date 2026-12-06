# 4ltena/combu-v2-1.32M

## Resumen

Combu v2 (identificador `4ltena/combu-v2-1.32M`) es un modelo neuronal ultracompacto de 1,32 millones de parámetros diseñado como reranker para la conversión kana-kanji en teclados de entrada japoneses (IME). Lo desarrolla el autor independiente 4ltena y se apoya en la tradición de nombres del NLP japonés (MeCab, Sudachi) combinando *combine* y *kombu*. Su función es reordenar las candidaturas generadas por la retícula del diccionario Mozc (`system.dict`), sin depender en inferencia de modelos grandes ni de tablas n-gram externas (MKN/COUNT).

La relevancia del proyecto reside en su propuesta de arquitectura: un transformer causal de flujo continuo con dos bucles recurrentes (4 capas físicas que equivalen a 8 efectivas), embeddings factorizados, RoPE, RMSNorm, SwiGLU y una residual de inyección de entrada, todo empaquetado en torno a 1,40 MB en cuantización `Q8_0`. El objetivo declarado es una inferencia puramente en CPU por debajo de los 2 ms, lo que lo sitúa en una liga muy distinta a la de los rerankers neuronales habituales, que requieren GPU o modelos de decenas de millones de parámetros.

Es importante señalar que el repositorio es, en el momento de la información disponible, un andamiaje preparado: los pesos, los ficheros `.combu` y `.gguf` no se han subido todavía. El autor condiciona la publicación a superar el umbral de 65,0 % en AJIMEE-200 sin tablas n-gram externas. Por tanto, la ficha describe un modelo en estado de prepublicación con resultados de experimentos internos, no un artefacto listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal de flujo continuo con 2 bucles recurrentes (RoPE + RMSNorm + SwiGLU + residual de inyección de entrada + embeddings factorizados atados) |
| Parametros totales | 1.318.892 (1,32 M) |
| Parametros activos | No aplica (no es MoE; activos = totales) |
| Longitud de contexto | Contexto izquierdo de 48 tokens en el flujo de entrada (`[BOS] + left_context[-48:] + candidate_surface + [EOS]`) |
| Tipos de cuantizacion | `Q8_0` nativo (formato `.combu` factorizado); se menciona también `.gguf` |
| Idiomas soportados | Japonés (`ja`) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | `.combu` y `.gguf` (previstos); `model.safetensors` + `config.json` (previstos) |
| Capas (físicas / efectivas) | 4 físicas × 2 bucles = 8 efectivas |
| Dimensiones | `d_emb = 40`, `d_model = 160`, `d_ff = 288`, `n_heads = 5` (`head_dim = 32`) |
| Tokenizador / vocabulario | `kototok-ime-8k` (`V = 8.704`, alineado a 32 para SIMD en `Q8_0`) |
| Huella estimada (`Q8_0`) | ~1,40 MB |
| Descontaminación | Exclusión estricta por 8-gramas y frase exacta en las 6 suites de evaluación |
| Runtime previsto | `dashi.rs` v2 (SIMD AVX2 / AVX-512 VNNI, Prefix-Trie KV sharing) |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal de flujo continuo con recurrencia de capas: cuatro capas físicas se aplican dos veces, dando ocho capas efectivas, con una residual de inyección de entrada que reinyecta la representación inicial en cada bucle. Los embeddings están factorizados (`d_emb = 40` frente a `d_model = 160`) y atados a la salida, lo que explica el reducido número de parámetros. La entrada se construye como una secuencia continua de texto japonés sin separador artificial entre contexto y candidatura, con hasta 48 tokens de contexto izquierdo. El modelo se acompaña de 10 características estructurales de la retícula del diccionario que no requieren tablas externas.

El entrenamiento consta de dos etapas. La primera es un preentrenamiento de flujo continuo con pesos maestros en FP32 y autocast BF16, usando secuencias `[BOS] + lc[-48:] + text + [EOS]` con un 30 % de cortes aleatorios en fronteras BPE y una pérdida NTP con peso 2,5× sobre kanji. La segunda es una destilación fork-KD con residual sin sobreajuste: KL forward desde profesores offline (`Qwen3.5-9B-Base` y `zenz-v2.5-medium`), entropía cruzada sobre oro, margen de negativos duros con PLaMo-3, regularización NTP de la etapa 1 y alineación de estados ocultos de la capa 1 que se descarta en inferencia. Los profesores nunca se cargan en producción; el modelo es autónomo en el reranking.

## Capacidades

- Conversión kana-kanji: reordena candidaturas de la retícula Mozc para seleccionar la superficie correcta en japonés.
- Reranking con contexto: aprovecha hasta 48 tokens de contexto izquierdo para desambiguar lecturas.
- Inferencia puramente en CPU: no requiere GPU ni modelos auxiliares en tiempo de ejecución.
- Funcionamiento sin tablas n-gram externas: no depende de MKN ni COUNT en inferencia.
- Puntuación de candidaturas con características estructurales de retícula (10 features sin tablas).
- Compartición de KV mediante Prefix-Trie en un solo paso para acelerar el scoring de múltiples candidaturas.
- Soporte previsto de tool calling: no disponible (no es una capacidad del modelo).
- Capacidades de agente o razonamiento multi-paso: no disponibles; el modelo es un reranker especializado.
- Capacidades multilingües: limitadas al japonés.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Reranking en IME de escritorio: integrado en `dashi.rs` v2 sobre la retícula de Mozc, el modelo selecciona la mejor candidatura en menos de 2 ms en CPU, lo que permite conversión en tiempo real mientras el usuario escribe.
- IME en dispositivos de bajos recursos: con ~1,40 MB en `Q8_0`, cabe en memoria de sistemas embebidos o portátiles sin GPU, manteniendo latencia de milisegundos.
- Sustitución de rerankers neuronales pesados: donde `zenz-v3.2-small` (~91 M) exige beam search y cientos de milisegundos, este modelo ofrece una alternativa de huella mínima para entornos con CPU limitada.
- Desambiguación de homógrafos kanji: el contexto izquierdo de 48 tokens permite resolver lecturas ambiguas en frases cotidianas, como demuestran las suites `everyday` y `newwords`.
- Evaluación e investigación en NLP japonés: sirve como banco de pruebas para arquitecturas looped de muy bajo parámetro y para técnicas de destilación fork-KD con profesores offline.
- Despliegue en pipelines de teclados móviles o web: al no requerir GPU ni tablas externas, simplifica el empaquetado y la distribución en aplicaciones cliente.
- Filtrado de candidaturas en sistemas de corrección ortográfica japonesa: el scoring de retícula puede reutilizarse para priorizar segmentaciones alternativas en herramientas de posprocesado de texto.

## Benchmarks y rendimiento

Resultados publicados en la model card (CPU pura, Ryzen 9 9950X, sin `zenz` en inferencia). La configuración final con destilación de Qwen3.5-9B figura como pendiente (TBD) y con objetivo de 65,0 % en AJIMEE-200.

| Modelo / sistema | Tablas externas | DEV500 (K=20) | AJIMEE-200 (K=20) | AJIMEE Context-100 | LREC-50 (K=20) | everyday (207) | newwords (53) |
|---|---|---|---|---|---|---|---|
| Mozc Lattice 1-best (`system.dict`) | Ninguna | 46,8 % | 57,0 % | 53/100 | 22,0 % | 99,0 % | 100,0 % |
| Combu v2 (4L causal, Exp 1b) | Ninguna | 53,2 % | 59,0 % | 55/100 | 28,0 % | 93,2 % | 92,5 % |
| Combu v2 (2×-Looped 8L, Exp 2c) | Ninguna | 53,8 % | 59,5 % | 57/100 | 26,0 % | 94,2 % | 96,2 % |
| Combu v2 (Clean-JA-v2 + KD Qwen3.5-9B) | Ninguna | TBD | Objetivo ≥ 65,0 % | TBD | TBD | TBD | TBD |
| `zenz-v3.2-small` (~91 M, beam-4 CPU) | Ninguna | — | 85,5 % (GPU 86,5 %) | 83/100 | 56,0 % | 99,0 % | 98,1 % |

Techo oracle de la retícula `sweet-cli` (`system.dict`): Top-8 = 85,5 % en AJIMEE-200 y 46,0 % en LREC-50; Top-20 = 88,0 % en AJIMEE-200 y 60,0 % en LREC-50.

Latencia extremo a extremo en CPU pura (`dashi.rs` Q8_0 SIMD + retícula `sweet-cli`, 250 entradas reales, mediana de 5 ejecuciones):

| Configuración | Hilos | Candidaturas (K) | AJIMEE-200 p50 | AJIMEE-200 p95 | LREC-50 p50 | LREC-50 p95 |
|---|---|---|---|---|---|---|
| Solo retícula Mozc (`sweet-cli`) | 1T | — | 0,09 ms | 0,37 ms | 0,21 ms | 0,57 ms |
| Combu v2 1,32M (4L, Q8_0) | 4T | 8 | 1,35 ms | ~5,68 ms | 2,44 ms | ~6,85 ms |
| Combu v2 1,32M (4L, Q8_0) | 1T | 8 | 3,55 ms | ~11,67 ms | 5,76 ms | ~11,38 ms |
| Combu v2 1,32M (4L, Q8_0) | 4T | 20 | 2,10 ms | ~11,02 ms | 5,11 ms | ~12,32 ms |
| Combu v2 1,32M (2×-Looped 8L, Q8_0) | 4T | 8 | 2,08 ms | ~9,57 ms | 3,76 ms | ~9,60 ms |
| Combu v2 1,32M (2×-Looped 8L, Q8_0) | 4T | 20 | 3,36 ms | ~15,27 ms | 7,21 ms | ~20,58 ms |
| `zenz-v3.2-small` (beam-4, Q5_K_M) | 4T | — | 170,9 ms | 571,8 ms | 271,0 ms | 427,1 ms |

## Requisitos de hardware

- VRAM estimada para inferencia: 0 MB; el modelo está diseñado para ejecución exclusiva en CPU.
- Huella de memoria: ~1,40 MB para los pesos en `Q8_0`, más el diccionario Mozc residente y las estructuras de retícula.
- GPU recomendadas: no aplica; no se contempla ejecución en GPU para este modelo.
- ¿Cabe en GPU de consumo? No aplica; cabe en cualquier CPU moderna con soporte AVX2.
- CPU objetivo: Ryzen 9 9950X en las mediciones publicadas; se espera soporte AVX2 y AVX-512 VNNI en `dashi.rs` v2.
- Opciones de despliegue: `dashi.rs` v2 (runtime previsto, con Prefix-Trie KV sharing y SIMD); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: p50 de 1,35 ms con 4 hilos y K=8 en AJIMEE-200; p50 de 2,08 ms con la variante de 8 capas efectivas. El p95 se sitúa en torno a 5,68–9,57 ms según configuración.
- Comparación de latencia: frente a `zenz-v3.2-small` (170,9 ms p50 en AJIMEE-200), la reducción es de dos órdenes de magnitud.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | AJIMEE-200 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Combu v2 1,32M | 1,32 M | 48 tokens de contexto izquierdo | 59,5 % (objetivo ≥ 65,0 %) | CC BY-SA 4.0 | Pesos pendientes de publicación |
| `zenz-v3.2-small` | ~91 M | No disponible | 85,5 % | No disponible en la información | Disponible como referencia del autor |
| Mozc Lattice 1-best | 0 (basado en diccionario) | No aplica | 57,0 % | No disponible en la información | Integrado en Mozc |
| Rerankers neuronales de IME de tamaño medio | Decenas a cientos de millones | No disponible | No disponible | No disponible | No disponible |

La comparación directa con `zenz-v3.2-small` es la más relevante: Combu v2 pierde unos 26 puntos de precisión en AJIMEE-200 pero reduce la latencia p50 de 170,9 ms a 1,35–2,08 ms y el tamaño de ~91 M a 1,32 M de parámetros. Frente a la retícula Mozc sin reranking, Combu v2 gana entre 2,5 y 7 puntos en las suites principales, aunque pierde en `everyday` (94,2 % frente a 99,0 %) y en `newwords` (96,2 % frente a 100,0 %).

## Limitaciones y advertencias

- Pesos no publicados: el repositorio es un andamiaje; los ficheros `.combu`, `.gguf` y `safetensors` no están disponibles todavía, por lo que el modelo no puede desplegarse.
- Objetivo de precisión no alcanzado: la variante publicada se queda en 59,5 % en AJIMEE-200, lejos del umbral de 65,0 % que el autor exige para publicar pesos y del 85,5 % de `zenz-v3.2-small`.
- Brecha con el techo oracle: el Top-8 oracle de la retícula es 85,5 % en AJIMEE-200 y 46,0 % en LREC-50; el modelo no aprovecha todo el margen disponible.
- Rendimiento inferior en dominios específicos: pierde frente a Mozc 1-best en `everyday` y `newwords`, lo que sugiere dificultades con vocabulario cotidiano y neologismos.
- Idioma único: solo japonés; no hay soporte multilingüe declarado.
- Contexto muy corto: 48 tokens de contexto izquierdo limitan la desambiguación en frases largas o dependencias lejanas.
- Dependencia del diccionario Mozc: el modelo solo reordena candidaturas de `system.dict`; si la superficie correcta no está en la retícula, no puede recuperarla.
- Licencia CC BY-SA 4.0: impone atribución y compartir bajo la misma licencia las obras derivadas, lo que puede condicionar la integración en productos propietarios.
- Riesgo de alucinación: no aplica en el sentido generativo, pero el reranker puede seleccionar candidaturas incorrectas con alta confianza, especialmente en contextos ambiguos.
- Sesgos: no se documentan sesgos específicos en la información disponible.
- Madurez del ecosistema: el runtime `dashi.rs` v2 y el tokenizador `kototok-ime-8k` son componentes propios del autor, sin adopción externa documentada.
- Resultados de la variante final sin confirmar: la fila con destilación de Qwen3.5-9B figura como TBD en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/4ltena/combu-v2-1.32M
- Repositorio `dashi.rs` v2: no disponible en la información proporcionada
- Paper o blog técnico: no disponible en la información proporcionada
- Demo: no disponible en la información proporcionada
- Profesor offline `Qwen3.5-9B-Base`: no disponible en la información proporcionada
- Referencia `zenz-v3.2-small`: no disponible en la información proporcionada
- Diccionario Mozc (`system.dict`): no disponible en la información proporcionada
