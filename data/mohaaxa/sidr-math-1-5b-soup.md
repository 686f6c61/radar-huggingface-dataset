# Mohaaxa/sidr-math-1.5b-soup

## Resumen

`sidr-math-1.5b-soup`, identificado internamente como `R4-M1`, es un modelo de lenguaje de 1.770 millones de parámetros derivado por fusión de pesos ("model soup") de tres modelos de razonamiento matemático entrenados con refuerzo verificable (RLVR). Lo publica Mohammed Faisal Parvez (`Mohaaxa`) en Hugging Face con licencia Apache 2.0 y arquitectura Qwen2.

El modelo se obtiene sin entrenamiento adicional: promedia en FP32 los pesos de `agentica-org/DeepScaleR-1.5B-Preview`, `nvidia/Nemotron-Research-Reasoning-Qwen-1.5B` y `hbx/JustRL-DeepSeek-1.5B`, los tres descendientes directos de `deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B`. El objetivo es concentrar la mejora en razonamiento matemático reduciendo la longitud de las cadenas de razonamiento generadas.

Su relevancia radica en que, con una evaluación emparejada (McNemar) documentada y protocolos pre-registrados por hash SHA-256, alcanza 83,80 % en MATH-500 (n=500, ventana de 16K, temperatura 0,6) y 86,88 % en GSM8K (n=1.319, decodificación greedy), superando a sus tres progenitores con menos tokens de pensamiento y menor truncación en GSM8K.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso, familia Qwen2 (`model_type: qwen2`), `tie_word_embeddings=False` |
| Parámetros totales | 1.777.088.000 (≈1,78B) |
| Parámetros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible como valor oficial; la evaluación se realiza con ventanas de 4K y 16K |
| Tipos de cuantización | no disponible en la ficha; pesos en BF16 coherentes con cuantización a 8 y 4 bits en formato GGUF/llama.cpp |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), compatible con transformers y text-generation-inference |

Otros datos técnicos: `vocab_size = 151936`, `eos_token_id = 151643`, 339 claves de tensor, tamaño del repositorio 3,6 GB. Etiquetas de soporte: transformers, endpoints-compatible, region:us.

## Arquitectura y entrenamiento

Arquitectura Qwen2 densa de 1,5B parámetros base, idéntica en los tres progenitores y en el modelo resultante: mismo tokenizador, mismo vocabulario (151.936), mismo `eos_token_id` y embeddings de salida no atados (`lm_head` independiente de `embed_tokens`). No hay entrenamiento adicional en esta versión: la fusión se calcula en FP32 y se guarda en BF16 con la fórmula

`W_soup = (W_deepscaler + W_prorl + W_justrl) / 3`

Los desplazamientos relativos de norma de pesos respecto al padre común `DeepSeek-R1-Distill-Qwen-1.5B` son muy pequeños (0,0007 para DeepScaleR, 0,0032 para Nemotron-ProRL y 0,0050 para JustRL), lo que indica que los tres modelos operan dentro de una misma cuenca de RLVR y que un promedio igual ponderado es estable.

El autor documenta hallazgos negativos relevantes para quien reproduzca la fusión: TIES-Merging con `density=0.5` y `scale=1.0` degrada MATH-500 a 58,80 % a 4K (−10 puntos frente a DeepScaleR, p<0,0001), y usar un padre incorrecto con embeddings atados (`Qwen2.5-Math-1.5B`) infla los deltas 5×–8,7× y colapsa el rendimiento de 80,0 % a 2,0 %. La evaluación incluye dos cerraduras SHA-256 de pre-registro (rondas 4 y 4b).

## Capacidades

- Generación de texto con razonamiento paso a paso tipo cadena de pensamiento (formato R1), con la respuesta final encerrada en `\boxed{}`.
- Razonamiento matemático de competición y aritmética de varios pasos (MATH-500 y GSM8K evaluados).
- Etiquetas think soportadas en el formato de prompt del autor (`<｜User｜>...<｜Assistant｜><think>`).
- Conversación de un solo turno orientada a resolución de problemas; el control conversacional multi-turno no está evaluado.
- Generación de código: no evaluada en la información disponible.
- Tool calling / function calling: no disponible / no documentado.
- Modo agente o razonamiento multi-paso orquestado: no documentado.
- Capacidades multilingües: únicamente inglés declarado.
- Visión y audio: no disponibles.

## Casos de uso

- Generación de soluciones matemáticas con razonamiento mostrado: usar el prompt oficial con petición de paso a paso y `\boxed{}`; el modelo produce cadenas más cortas que sus progenitores (3.067 tokens de media frente a 3.318 del mejor padre), lo que abarata el coste por consulta.
- Evaluación comparativa rápida de técnicas de fusión de pesos: sirve como referencia reproducible en benchmarks MATH-500 y GSM8K con receta y hashes publicados para replicar resultados.
- Tutoría matemática en inglés para niveles de secundaria y olimpiada: el formato de razonamiento explícito encaja con explicaciones paso a paso, siempre con revisión humana del resultado.
- Motor de inferencia en GPU de gama media: 1,78B parámetros permiten desplegarlo en una sola GPU consumer con `transformers` a BF16 o en cuantización 4/8 bits mediante llama.cpp u Ollama, útil para prototipos sin presupuesto de clúster.
- Base para RLVR posterior: al concentrar los deltas de tres políticas RLVR en una sola, puede usarse como inicialización en pipelines de refuerzo verificable sin partir del modelo destilado original.
- Servicio batch de verificación aritmética en pipelines internos: peticiones cortas con greedy decoding (`temperature=0.0`), donde obtiene su mejor resultado en GSM8K (86,88 %) con truncación del 8,3 %.
- Investigación sobre longitud de cadena de pensamiento: al mantener precisión estadísticamente igual a Nemotron-ProRL con un 7,6 % menos de tokens, es útil para estudios de eficiencia de razonamiento en modelos pequeños.

## Benchmarks y rendimiento

| Modelo | MATH-500 (n=500, 16K, temp=0,6) | Tokens medios (16K) | Truncación (16K) | GSM8K (n=1.319, 4K, greedy) | Truncación (4K) |
|---|---:|---:|---:|---:|---:|
| `sidr-math-1.5b-soup` (R4-M1) | 83,80 % (419/500) | 3.067 | 0,0 % | 86,88 % | 8,3 % |
| `nvidia/Nemotron-Research-Reasoning-Qwen-1.5B` | 83,60 % (418/500) | 3.318 | 0,0 % | 84,99 % | 11,6 % |
| `hbx/JustRL-DeepSeek-1.5B` | 80,60 % (403/500) | 4.154 | 1,4 % | 76,95 % | 31,2 % |
| `agentica-org/DeepScaleR-1.5B-Preview` | 79,80 % (399/500) | 3.195 | 1,0 % | 80,59 % | 17,4 % |

Significación emparejada (McNemar) del modelo frente a cada progenitor:

| Comparación | Diferencia | p-valor | Victorias/derrotas |
|---|---:|---:|---:|
| MATH-500 vs DeepScaleR-1.5B-Preview | +4,00 pts | 0,0017 | 29/9 |
| MATH-500 vs JustRL-DeepSeek-1.5B | +3,20 pts | 0,0090 | 25/9 |
| MATH-500 vs Nemotron-ProRL-1.5B | +0,20 pts | 1,0000 | 15/14 (empate estadístico, 7,6 % menos tokens) |
| GSM8K vs Nemotron-ProRL-1.5B | +1,89 pts | 0,0444 | 84/59 |

No se publican resultados de otros benchmarks (MMLU, HumanEval, código, seguridad ni evaluación de chat general) en la información disponible.

## Requisitos de hardware

- VRAM estimada: alrededor de 3,6 GB en BF16 para pesos (1,78B × 2 bytes); en cuantización 8 bits aproximadamente 2 GB, y en 4 bits en torno a 1,1–1,5 GB incluyendo la caché KV.
- GPU recomendadas: el autor evaluó con vLLM sobre A100-40GB. Para inferencia aislada es suficiente una GPU consumer como RTX 3060 12 GB, RTX 4070 12 GB, RTX 4090 24 GB o cualquier GPU con 6 GB o más en cuantización 4/8 bits.
- Cabe en GPU consumer: sí, en todas las gamas medias actuales en BF16 y en gamas de entrada con cuantización.
- Opciones de despliegue: transformers (código de ejemplo en la ficha), vLLM (protocolo de evaluación del autor), text-generation-inference (etiqueta oficial), además de formatos GGUF para llama.cpp y Ollama cuando estén disponibles conversiones.
- Latencia y throughput: no disponibles de forma directa; como referencia, la evaluación en MATH-500 generó una media de 3.067 tokens por pregunta a 16K de contexto, y en GSM8K la truncación al 4K fue del 8,3 %.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MATH-500 (16K) | GSM8K (4K, greedy) | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| `sidr-math-1.5b-soup` | 1,78B | no disponible (evaluado a 4K/16K) | 83,80 % | 86,88 % | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| `nemotron/Nemotron-Research-Reasoning-Qwen-1.5B` | 1,78B aprox. | no disponible | 83,60 % | 84,99 % | no disponible | Hugging Face |
| `agentica-org/DeepScaleR-1.5B-Preview` | 1,78B aprox. | no disponible | 79,80 % | 80,59 % | no disponible | Hugging Face |
| `hbx/JustRL-DeepSeek-1.5B` | 1,78B aprox. | no disponible | 80,60 % | 76,95 % | no disponible | Hugging Face |
| `deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B` | 1,78B | no disponible | no evaluado en la ficha | no evaluado en la ficha | no disponible | Hugging Face |

Además de los benchmarks, el diferenciador técnico es la metodología: receta de fusión exacta, trazabilidad de linaje y pruebas emparejadas con p-valores, algo que no aparece publicado en las fichas de los progenitores.

## Limitaciones y advertencias

- Evaluación con una única semilla de `pass@1`, sin promediar 8–16 muestras; las cifras pueden variar con otra configuración de decodificación o semilla.
- MATH-500 se evaluó con límite de 16K tokens, no 32K; resultados a contextos mayores no están disponibles.
- GSM8K se evaluó con decodificación greedy, escenario en el que los modelos R1 sufren más bucles de repetición que con temperatura 0,6; la truncación del 8,3 % indica que una parte de las respuestas no termina dentro del límite.
- Solo se midieron pruebas de razonamiento matemático; no hay evaluación de regresiones en chat general, seguridad ni código.
- Riesgo de alucinación y de razonamiento incorrecto no cuantificado; no se publica evaluación de verdad contextual ni de sesgos.
- Idioma restringido al inglés; el rendimiento en castellano no está evaluado y el prompt oficial está en inglés.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache 2.0 con uso comercial permitido, pero sin condiciones explícitas de atribución a los progenitores más allá de las propias de la licencia; conviene verificar las licencias de los tres modelos base antes de un uso en producción.
- Repositorio sin tracción pública: 0 descargas y 0 likes en el momento de la consulta, lo que supone menor escrutinio externo que los progenitores.
- La fusión requiere previamente el linaje exacto con `tie_word_embeddings=False`; cualquier receta derivada con embeddings atados puede degradar gravemente el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/Mohaaxa/sidr-math-1.5b-soup
- Modelo base principal: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Progenitor DeepScaleR: https://huggingface.co/agentica-org/DeepScaleR-1.5B-Preview
- Progenitor Nemotron-ProRL: https://huggingface.co/nvidia/Nemotron-Research-Reasoning-Qwen-1.5B
- Progenitor JustRL: https://huggingface.co/hbx/JustRL-DeepSeek-1.5B
- Hashes de pre-registro (rondas 4 y 4b): documentados en la model card del repositorio (SHA-256 `dda3c018...` y `cafadf33...`); no se proporcionan URLs adicionales de papers, blogs, repositorios o demos en la información disponible.
