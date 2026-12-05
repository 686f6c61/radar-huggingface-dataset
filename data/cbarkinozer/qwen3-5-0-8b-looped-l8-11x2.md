# cbarkinozer/Qwen3.5-0.8B-Looped-L8-11x2

## Resumen

Qwen3.5-0.8B-Looped-L8-11x2 es un checkpoint derivado del modelo Qwen/Qwen3.5-0.8B, publicado por el usuario cbarkinozer en Hugging Face. Se trata de un experimento de "layer looping" o recurrencia en profundidad sin entrenamiento: las capas decodificadoras 8 a 11 se ejecutan dos veces en secuencia, y las actualizaciones residuales de esa ventana se atenúan con un factor α = 0,5. No intervienen gradientes, datos nuevos ni parámetros nuevos; las cuatro capas extra son copias de las originales. El resultado, segun el propio autor, es un resultado negativo documentado: el modelo no mejora al original.

El interes de esta ficha no reside en el rendimiento del modelo, sino en su valor como artefacto reproducible y como evidencia empirica sobre cuando funciona (y cuando no) la recurrencia en profundidad sin entrenamiento. El autor compara el modelo de forma pareada contra el original sin tocar, con intervalos de confianza bootstrap y test exacto de McNemar, y documenta que la instruccion-following cae unos 9 puntos porcentuales en IFEval.

El modelo base Qwen3.5-0.8B es un modelo hibrido con atencion completa y capas Gated DeltaNet, con 24 capas decodificadoras y aproximadamente 752M parametros de texto. Esta version looped eleva el recuento a 28 capas y 835M parametros de texto, manteniendo intactos embeddings, normas, tokenizer, plantilla de chat, torre de vision y cabeza MTP. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido (Gated DeltaNet + atencion completa), con ventana de capas 8-11 duplicada (layer looping) |
| Parametros totales | 956.457.504 (safetensors); 835M de texto |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; el autor evalua en fp32 y bf16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |
| Capas decodificadoras | 28 (orden de bloques: 0..11, 8..11, 12..23) |
| Atencion | Hibrida: Gated DeltaNet x3 + atencion completa, `full_attention_interval = 4` |
| Amortiguacion (damping) | α = 0,5 sobre `o_proj`/`out_proj` y `down_proj` de cada copia de las capas 8-11 |
| Modelo base | Qwen/Qwen3.5-0.8B (revision 2fc06364715b967f1860aea9cf38778875588b17) |
| Libreria | transformers (evaluado con 5.25.0) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-0.8B emplea una arquitectura hibrida en la que tres de cada cuatro capas usan Gated DeltaNet (atencion lineal recurrente con regla delta) y la cuarta es atencion completa. La modificacion consiste en repetir las capas 8 a 11 una segunda vez, de modo que el flujo de capas pasa a ser 0..11, 8..11, 12..23. Cada copia recibe su propio `layer_idx`, por lo que la segunda pasada dispone de su propio estado KV o recurrente. La ventana elegida esta alineada a 4, lo que preserva la correspondencia entre `full_attention_interval` y `layer_types`.

El mecanismo de amortiguacion se implementa escalando por 0,5 los mapas lineales de salida de rama (`o_proj`/`out_proj` y `down_proj`) de cada copia de las capas 8-11. Como Qwen3.5 es pre-norm puro con ramas que terminan en mapas lineales sin sesgo, escalar ese mapa equivale a `h ← h + α·f(h)`, es decir, medio paso de Euler explicito por rama. Esta es la forma exportable de la amortiguacion: un checkpoint plano que funciona con cargadores y caches estandar. La amortiguacion a nivel de ventana del paper (`x ← x + α(g(x) − x)`) no es expresable como pesos planos y se evaluo por separado como variante solo en runtime. α = 0,5 es exacto en bf16, por lo que los pesos escalados son sin perdida.

No hay entrenamiento: no se usan gradientes, datos ni parametros nuevos. El autor documenta la procedencia en `looping.json`, con hashes SHA-256 del snapshot fuente, el mapa de capas, los tensores escalados y los hashes de salida. El `model.safetensors` y el `config.json` subidos son identicos byte a byte al checkpoint evaluado.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del modelo base Qwen3.5-0.8B.
- Razonamiento de un solo paso y tareas de loglikelihood (ARC, HellaSwag), con rendimiento practicamente identico al original.
- Procesamiento image-text-to-text: la torre de vision esta incluida en el checkpoint, aunque el autor no la evaluo.
- Plantilla de chat y tokenizer originales, sin modificaciones.
- Cabeza MTP (multi-token prediction) original, no reajustada para la pila mas profunda; afecta solo a la velocidad de decodificacion especulativa, no a las salidas.
- Instruccion-following degradado: cae unos 9 puntos porcentuales en IFEval respecto al original.
- Soporte de tool calling, agentes o modo thinking: no disponible en la informacion proporcionada (no evaluado).

## Casos de uso

- Investigacion sobre recurrencia en profundidad: sirve como artefacto reproducible para estudiar por que el layer looping sin entrenamiento no transfiere a checkpoints post-entrenados, comparando directamente contra el original con el mismo harness.
- Reproduccion de resultados negativos: el checkpoint permite verificar las cifras del autor (macro 0-shot, perplejidad en WikiText-2, IFEval) con lm-eval 0.4.11 y semilla fija.
- Estudio de la amortiguacion de ramas: al ser una implementacion exportable de `h ← h + α·f(h)`, permite aislar el efecto del escalado de actualizaciones residuales frente al de la profundidad extra.
- Analisis de arquitecturas hibridas: util para investigar como se comporta la regla delta de Gated DeltaNet cuando la memoria recurrente se actualiza dos veces sobre el mismo flujo.
- Docencia y divulgacion: ejemplo concreto y verificable de diseno experimental pareado, intervalos bootstrap y correccion de Holm en la evaluacion de variantes de un modelo.
- Pruebas de carga y compatibilidad de tooling: al ser un checkpoint plano con licencia Apache 2.0, sirve para validar cargadores, caches y pipelines de transformers sobre arquitecturas hibridas con capas repetidas.
- No recomendado para produccion: el propio autor lo publica como resultado negativo, no como modelo mejorado.

## Benchmarks y rendimiento

Evaluacion pareada contra el modelo original sin tocar, sobre los mismos items: fp32, lm-eval 0.4.11, 0-shot, RTX 4090, semilla 1234. Intervalos de confianza bootstrap pareados al 95%; significacion con McNemar exacto y correccion de Holm.

| Tarea | Original | Este modelo | Δ pp [IC 95%] |
|---|---:|---:|---:|
| ARC-Easy acc_norm | 61,57 | 62,67 | +1,09 [+0,13, +2,02] (Holm p = 0,077) |
| ARC-Challenge acc_norm | 37,54 | 37,46 | −0,09 [−1,28, +1,19] |
| HellaSwag acc_norm | 49,62 | 49,51 | −0,11 [−0,44, +0,22] |
| Macro 0-shot | 49,58 | 49,88 | +0,30 [−0,22, +0,83] |
| WikiText-2 perplejidad de palabra ↓ | 22,40 | 22,68 | +1,3% |
| IFEval prompt-level strict (chat, thinking off) | 53,60 | 44,73 | −8,87 [−12,75, −4,99] |

Contexto adicional del mismo estudio, todas las variantes pareadas contra el original:

| Variante | Efecto |
|---|---|
| Loop ingenuo (sin amortiguacion) | Claramente peor: macro −2,18 pp, perplejidad +8% |
| Solo encogimiento (una pasada, ramas x0,75, sin profundidad extra) | ARC-Easy +1,77 pp, mas que este modelo looped |
| Otras ventanas (4-7, 12-15, 16-19) | Peores que 8-11 (perplejidad +4-5%); ninguna supera al original |
| Repeticion | Sin bucles degenerados (fraccion de loop 0,00); rep-4 medio pasa de 0,052 a 0,063 |
| Velocidad (fp32, HF, batch 1) | Decodificacion a 0,83x y prefill a 0,82x del original |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 956M parametros totales, en bf16 los pesos ocupan aproximadamente 1,9 GB (tamano del repo), y en fp32 unos 3,8 GB. A ello hay que sumar el estado KV y el estado recurrente de las capas hibridas, cuyo consumo depende de la longitud de contexto.
- GPU recomendadas: el autor evaluo en una RTX 4090 en fp32; cualquier GPU consumer con al menos 8 GB de VRAM deberia poder cargar el modelo en precision reducida, aunque no se han publicado mediciones formales.
- Cabe en GPU consumer: si, previsiblemente en tarjetas de 8 GB o mas en bf16, incluidas RTX 3060/4060 y superiores; no verificado por el autor.
- Opciones de despliegue: transformers (version evaluada 5.25.0, carga text-only mediante `Qwen3_5ForCausalLM`). No se mencionan vLLM, llama.cpp, Ollama ni TGI; la disponibilidad de GGUF no esta indicada.
- Latencia y throughput: en fp32, Hugging Face, batch 1, la decodificacion es 0,83x y el prefill 0,82x la del original, es decir, aproximadamente un 20% mas lento por la profundidad extra.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3.5-0.8B-Looped-L8-11x2 (este) | 956M totales / 835M texto | No disponible | Apache 2.0 | Layer looping con amortiguacion; IFEval −8,87 pp; resultado negativo |
| Qwen/Qwen3.5-0.8B (base) | No disponible (752M de texto) | No disponible | Apache 2.0 | Referencia pareada; mejor instruccion-following |
| cbarkinozer/Qwen3-0.6B-Base-Looped-L12-15x2 | No disponible | No disponible | No disponible | Misma metodologia sobre Qwen3 base; reproduce la ganancia publicada |
| Otras variantes del estudio (loop ingenuo, solo encogimiento, ventanas 4-7/12-15/16-19) | No disponible | No disponible | No disponible | Ninguna supera al original en el conjunto evaluado |

## Limitaciones y advertencias

- Resultado negativo documentado: el autor indica explicitamente que el modelo no mejora al original y que se publica como artefacto reproducible, no como modelo superior.
- Caida de instruccion-following: −8,87 pp en IFEval prompt-level strict (chat, thinking off), con intervalo [−12,75, −4,99] que excluye el cero.
- Perplejidad ligeramente peor: +1,3% en WikiText-2.
- Ganancia en ARC-Easy no significativa tras correccion de Holm (p = 0,077) y atribuible al encogimiento de actualizaciones, no a la profundidad extra.
- Hipotesis no verificadas sobre la falta de transferencia: checkpoint post-entrenado frente a base, capas Gated DeltaNet recurrentes, menor margen de calibracion y normalizacion RMSNorm con ganancias centradas en cero y normas de salida con compuerta.
- Vision no evaluada: la torre de vision esta incluida pero no se midio su comportamiento.
- Cabeza MTP no reajustada: afecta solo a la velocidad de decodificacion especulativa, no a las salidas.
- Idiomas soportados no disponibles; no se han publicado evaluaciones multilingues.
- Longitud de contexto no disponible en la informacion proporcionada.
- Mayor coste computacional: aproximadamente 0,82-0,83x la velocidad del original por la profundidad adicional.
- Licencia Apache 2.0: permite uso comercial, pero el autor desaconseja su uso en produccion por la degradacion de instruccion-following.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible; se heredan los del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cbarkinozer/Qwen3.5-0.8B-Looped-L8-11x2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Variante sobre Qwen3-0.6B-Base: https://huggingface.co/cbarkinozer/Qwen3-0.6B-Base-Looped-L12-15x2
- Paper referenciado (arXiv:2605.23872): https://arxiv.org/abs/2605.23872
