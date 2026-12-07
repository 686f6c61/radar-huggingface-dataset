# FardoX/Qwen3.5-35B-A3B-condensed-experimental

## Resumen

Este repositorio no contiene un modelo listo para usar, sino un artefacto de investigación experimental derivado de Qwen/Qwen3.5-35B-A3B. El autor, FardoX, publica una máscara de poda (`mask_keep50.npz`) y un script de parcheo in-place de GGUF (`gguf_zero.py`) que conservan el 50% de las neuronas FFN de los expertos enrutados de cada una de las 40 capas del modelo base. El objetivo del estudio era comprobar si un MoE podado puede compensar la pérdida de pesos apoyándose en herramientas externas (búsqueda y Python).

El experimento siguió un protocolo preregistrado y falló sus puertas de calidad: en MATH la precisión se hundió del 0,930 al 0,190 con Python y al 0,280 sin él, y en TriviaQA sin herramientas el EM cayó de 0,560 a 0,370. Solo la tarea de búsqueda sobre HotpotQA se mantuvo cerca del modelo completo (F1 de 0,661 frente a 0,682), aunque con una tasa de bucles de repetición mayor (9,5% frente a 6,0%).

Es relevante ahora como evidencia negativa reproducible sobre los límites de la poda en MoE y sobre la hipótesis de que el uso de herramientas externas puede sustituir capacidad paramétrica eliminada. No debe desplegarse en producción: el propio autor lo etiqueta como "not a ready-to-use model".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen3.5-35B-A3B); este artefacto es una máscara de poda sobre los FFN de expertos enrutados |
| Parametros totales | 35B en el modelo base; se estima que la máscara desactiva un 46% de los parámetros totales (estimación aritmética, no medida) |
| Parametros activos | No disponible en la información proporcionada (el base es A3B, 3B activos) |
| Longitud de contexto | 8192 tokens por slot en la evaluación (`n_ctx = 8192`); contexto nativo del base no disponible |
| Tipos de cuantizacion | La evaluación se hizo en BF16; el script de parcheo opera sobre GGUF BF16 (69,4 GB) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Máscara en `.npz` más script Python (`gguf_zero.py`) para parchear GGUF; no se publican pesos completos |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-35B-A3B es un transformer con mezcla de expertos. La intervención de este artefacto no reentrena nada: construye una máscara de poda sobre las neuronas FFN de los expertos enrutados. Por cada una de las 40 capas se conservan las 65.536 neuronas de mayor puntuación de un total de 131.072 (2.621.440 neuronas conservadas en total) y se ponen a cero las columnas correspondientes de `ffn_down_exps`. La atención, el experto compartido, el router y los pesos de enrutamiento (`g`, top-8, sin renormalización) quedan intactos.

La calibración se hizo on-policy con 200 trayectorias del modelo sin podar respondiendo a ítems de validación de TriviaQA (índices 300 a 499) con una herramienta de búsqueda local, 205.624 tokens en total y sin trayectorias de MATH. La puntuación por neurona fue `g * |h_i| * ||W_down[:, i]||`, calculada en modo eager BF16 de Hugging Face porque la ruta `grouped_mm` difería hasta 15,90625 en logits. La cobertura media de energía del 50% conservado es de 0,890. La selección es a nivel de capa, no por experto, lo que deja una poda desigual: de media 206,35 de 256 expertos enrutados por capa conservan al menos una neurona, mientras que unos 50 expertos por capa (19,4%) quedan con todas sus neuronas a cero pero siguen siendo enrutables y aportan cero a la salida de la capa.

## Capacidades

- Generación de texto y respuesta a preguntas factuales, degradada respecto al base: EM de 0,370 en TriviaQA sin herramientas frente a 0,560 del modelo completo.
- Razonamiento matemático muy mermado: 0,190 en MATH con Python y 0,280 sin él, frente a 0,930 del base.
- Uso de herramientas externas: la tasa de uso de búsqueda se mantiene en el 100% en HotpotQA; la de Python cae al 38% en MATH (frente al 99% del base).
- Recuperación de información con búsqueda local: F1 de 0,661 en HotpotQA, cercano al 0,682 del modelo completo.
- Soporte de tool calling y agentes multi-paso: parcial y no fiable; en MATH con Python el 66% de las generaciones agotan el límite de tokens.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking, visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Investigación sobre poda de MoE: servir de referencia reproducible para medir cuánto degrada una máscara del 50% de neuronas enrutadas en tareas de razonamiento y recuperación, con intervalos de confianza y tests de McNemar ya calculados.
- Estudio de la hipótesis "herramientas en lugar de parámetros": comparar el rendimiento con y sin búsqueda o Python en el mismo conjunto de ítems pareados para cuantificar cuánto compensa el uso de herramientas la capacidad eliminada.
- Análisis de modos de fallo en decodificación greedy: el artefacto documenta tasas de bucle de repetición (9,5% en HotpotQA, 1,0% en MATH con Python) y de agotamiento de tokens (66% en MATH con Python), útiles para estudiar degradación de generación en modelos podados.
- Validación de metodologías de calibración de máscaras: la puntuación `g * |h_i| * ||W_down[:, i]||` y la cobertura de energía de 0,890 permiten replicar o contrastar criterios alternativos de selección de neuronas.
- Docencia y divulgación sobre MoE: ilustrar cómo la poda a nivel de capa deja expertos vacíos pero enrutables, un caso concreto y medido de un efecto poco intuitivo.
- Auditoría de protocolos preregistrados: el repositorio incluye `PREREGISTRO.txt` con hash sha256, lo que permite estudiar cómo se aplican puertas de calidad y qué ocurre cuando fallan.
- Reproducción de experimentos de poda sobre GGUF: el script `gguf_zero.py` sirve como base para parchear otros modelos MoE en formato GGUF con máscaras propias.

## Benchmarks y rendimiento

Resultados medidos en BF16, decodificación greedy, `llama-server` (llama.cpp), `n_ctx = 8192`, A100 80 GB. Ratio R = podado / completo sobre ítems pareados; intervalos de confianza bootstrap pareados al 95%.

| Tarea (métrica, N) | Completo | Podado C50 | Ratio R [IC 95%] | Delta [IC 95%] | McNemar p |
|---|---|---|---|---|---|
| HotpotQA con búsqueda local (F1, N=200) | 0,682 | 0,661 | 0,969 [0,910; 1,030] | -0,021 [-0,063; 0,020] | n/a (F1) |
| HotpotQA con búsqueda local (EM, N=200) | 0,535 | 0,535 | 1,000 [0,920; 1,086] | 0,000 [-0,045; 0,045] | 1,0 |
| TriviaQA 0..99 sin herramientas (EM lm-eval, N=100) | 0,560 | 0,370 | 0,661 [0,515; 0,816] | -0,190 [-0,290; -0,100] | 0,0003 |
| MATH con Python (`math_verify`, N=100) | 0,930 | 0,190 | 0,204 [0,124; 0,289] | -0,740 [-0,830; -0,650] | por debajo de 0,001 |
| MATH sin Python (`math_verify`, N=100) | 0,930 | 0,280 | 0,301 [0,209; 0,394] | -0,650 [-0,740; -0,560] | por debajo de 0,001 |

Modos de fallo y uso de herramientas:

| Rama y tarea | Finalizadas | Bucle de repetición | Límite de tokens | Uso de herramientas |
|---|---|---|---|---|
| Completo, HotpotQA con búsqueda | 92,0% | 6,0% | 2,0% | búsqueda 100% |
| Podado C50, HotpotQA con búsqueda | 89,0% | 9,5% | 1,5% | búsqueda 100% |
| Completo, MATH con Python | 94,0% | 0,0% | 2,0% | Python 99% |
| Podado C50, MATH con Python | 27,0% | 1,0% | 66,0% | Python 38% |
| Completo, MATH sin Python | 94,0% | 0,0% | 6,0% | n/a |
| Podado C50, MATH sin Python | 39,0% | 0,0% | 61,0% | n/a |

Una máscara más agresiva del 25% (C25) también falló la puerta de desarrollo: 2/20 completaciones en MATH dev y EM de 0,20 frente a 0,59 en TriviaQA dev, por lo que no se ejecutó en la suite principal.

## Requisitos de hardware

- VRAM estimada: el GGUF BF16 del base ocupa 69,4 GB, de los cuales unos 64,5 GB (93%) corresponden a tensores FFN de expertos enrutados. La máscara no reduce el tamaño del archivo, solo pone a cero pesos, por lo que en BF16 se necesita al menos una GPU de 80 GB.
- GPU recomendadas: A100 80 GB o H100 80 GB para BF16 completo; la evaluación se realizó íntegramente en una A100 80 GB.
- GPU de consumo: no cabe en tarjetas de consumo en BF16; sería necesario cuantizar el GGUF parcheado a formatos de menor precisión, algo no documentado en el repositorio.
- Opciones de despliegue: `llama.cpp` / `llama-server` (usado en la evaluación); vLLM, TGI u Ollama no están documentados para este artefacto.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MATH | TriviaQA (EM) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.5-35B-A3B (base, sin podar) | 35B totales, 3B activos | no disponible | 0,930 | 0,560 | Apache 2.0 | Pesos completos en Hugging Face |
| Qwen3.5-35B-A3B C50 (este artefacto) | 35B nominales, ~46% desactivados (estimado) | 8192 en evaluación | 0,190 con Python / 0,280 sin Python | 0,370 | Apache 2.0 | Solo máscara y script |
| Qwen3.5-35B-A3B C25 (máscara más agresiva, fallida) | 35B nominales, 25% podado | no disponible | 2/20 en dev | 0,20 en dev | Apache 2.0 | No publicada en la suite principal |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo listo para usar: el autor lo declara explícitamente como artefacto de investigación que falló su puerta de calidad preregistrada.
- El razonamiento matemático colapsa: 0,190 en MATH con Python y 0,280 sin Python frente a 0,930 del base.
- La recuperación factual sin herramientas cae un 34% en términos relativos (EM de 0,560 a 0,370).
- Aumento de bucles de repetición: 9,5% en HotpotQA frente al 6,0% del modelo completo; el umbral preregistrado era del 5%.
- El 66% de las generaciones en MATH con Python agotan el límite de tokens y solo el 38% invoca Python, frente al 99% del base.
- Poda desigual por experto: unos 50 expertos por capa (19,4%) quedan vacíos pero siguen recibiendo pesos de enrutamiento, lo que introduce cómputo inútil y comportamiento difícil de predecir.
- La calibración se hizo solo con TriviaQA y sin trayectorias de MATH, lo que puede sesgar la máscara hacia tareas de recuperación.
- El harness de herramientas (índice FAISS sobre SQLite y ejecutor Python) no está incluido en el repositorio, por lo que la reproducibilidad completa requiere reimplementarlo.
- Evaluación con una sola semilla, una sola máscara y una sola ejecución; los intervalos de confianza son amplios en varias métricas.
- La estimación del 46% de parámetros desactivados es aritmética, no medida.
- Licencia Apache 2.0 permite uso comercial del artefacto, pero su calidad lo desaconseja totalmente en producción.
- Riesgo de alucinación y sesgos del modelo base no evaluados en esta información.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/FardoX/Qwen3.5-35B-A3B-condensed-experimental
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-35B-A3B
- Protocolo preregistrado: `PREREGISTRO.txt` dentro del repositorio (sha256 `6194f247e21ac2d64b2ec0225ff55dac493d5191559e3703349dfc1b7718c827`)
- Script de parcheo GGUF: `gguf_zero.py` dentro del repositorio
- Máscara de poda: `mask_keep50.npz` dentro del repositorio
