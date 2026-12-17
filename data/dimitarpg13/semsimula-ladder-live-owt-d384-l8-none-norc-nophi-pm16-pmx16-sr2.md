# dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-pm16-pmx16-sr2

## Resumen

`semsimula-ladder-live-owt-d384-l8-none-norc-nophi-pm16-pmx16-sr2` es un modelo de lenguaje de investigación de 76,6 millones de parámetros desarrollado por el autor de Hugging Face `dimitarpg13` dentro de la familia SemSimula. No es un transformer: se trata de un modelo de lenguaje conservativo basado en mecánica lagrangiana y potencial escalar, con integración exacta de flujo amortiguado (BAOAB) y sin mecanismo de atención. Esta variante concreta corresponde a la generación 3 del "ladder study" del autor y añade 16 pozos de modo Poisson (PMX-K16) a un núcleo conservativo de ocho capas.

El modelo se entrenó sobre OpenWebText con un presupuesto exacto de 532.480.000 tokens (32.500 pasos × 32 × 512), el mismo corpus, tokenizador y lotes de validación que el resto de modelos de la escalera experimental, lo que permite comparaciones pareadas por paso. Su relevancia es fundamentalmente científica: sirve para medir el efecto de componentes arquitectónicos concretos (profundidad, pozos de modo, fuerza de pares enrutada) sobre la perplejidad, no como modelo de producción.

El resultado declarado por el autor es una perplejidad de validación de 48,55 en bloques de 512 tokens, un 1,46 % mejor que la variante sin pozos de ocho capas (SR2-NP-L8, 49,27) y un 10,44 % mejor que la variante de dos capas con pozos (54,21). Frente a un GPT-2 emparejado en ancho, profundidad y parámetros, el modelo conservativo queda un 10,17 % por detrás (44,07 frente a 48,55).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje conservativo no transformer, sin atención, con potencial escalar lagrangiano, pozos de modo Poisson (16) e integrador exacto amortiguado BAOAB |
| Parametros totales | 76.600.361 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrenado y evaluado con bloques de 512 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Pesos PyTorch (librería `pytorch`); tamaño del repositorio 1,2 GB |

## Arquitectura y entrenamiento

El modelo pertenece a la familia SemSimula de "conservative language models": en lugar de la autoatención de un transformer, modela la dinámica del estado oculto mediante mecánica lagrangiana con un potencial escalar y fuerzas conservativas, integradas numéricamente con el esquema BAOAB (integrador de segundo orden para dinámica de Langevin). La variante `pm16-pmx16` incorpora 16 pozos de modo Poisson ("Poisson-mode wells") integrados de forma exacta en el flujo amortiguado, compartidos entre capas y con una profundidad por modo y capa. El modelo no usa fuerza de pares enrutada (`no-pair-force`, `norc`) ni componente `phi` (`nophi`), y emplea métrica de Jacobi sobre geometría riemanniana según las etiquetas de la model card.

El entrenamiento se realizó sobre `Skylion007/openwebtext` con exactamente 532.480.000 tokens (32.500 pasos, batch 32, secuencia 512), el mismo presupuesto que el resto de modelos de la escalera. La comparación con SR2-NP-L8 es pareada por paso (mismos lotes de evaluación): los pozos aportan una ventaja inicial del 5,5 % en el paso 1.500 (final del warm-up), se igualan en el paso 3.500 y mantienen una ventaja media de 0,0070 nats entre los pasos 5.500 y 21.000. El autor señala dos reanudaciones desde checkpoint (paso 13.160 y paso 25.625) con estado del optimizador y muestreador de lotes restaurados, sin pasos omitidos; la norma global del gradiente superó 1,0 en 4 de 662 pasos registrados (máximo 1,81 en el paso 18.800).

## Capacidades

- Generación de texto autorregresiva en inglés (pipeline `text-generation`).
- Modelado de lenguaje y evaluación de perplejidad sobre OpenWebText.
- Inferencia con pesos PyTorch; no se declara soporte de `generate()` estándar de transformers ni de formatos GGUF.
- No se declara soporte de tool calling, function calling ni agentes.
- No se declara modo de razonamiento extendido, visión, audio ni capacidades multimodales.
- Capacidad multilingüe limitada al inglés según el campo `language`.

## Casos de uso

- Investigación en arquitecturas alternativas al transformer: el modelo permite reproducir el "ladder study" del autor y medir el efecto aislado de los pozos de modo Poisson y de la profundidad con presupuesto de tokens fijo.
- Ablaciones controladas de mecanismos: al compartir corpus, tokenizador, lotes de validación y semilla con SR2-NP-L8, sirve como brazo experimental para comparaciones pareadas por paso sin recalcular evaluaciones.
- Estudio de modelos basados en energía y física: útil para investigadores que exploran modelos de lenguaje conservativos, integradores simplécticos y dinámica lagrangiana aplicada a secuencias.
- Validación de esquemas de integración numérica: el integrador BAOAB con pozos exactos permite estudiar estabilidad, normas de gradiente y salud del entrenamiento en modelos pequeños.
- Docencia y divulgación: con 76,6 M de parámetros y 1,2 GB de repositorio, es viable reproducir el entrenamiento y la evaluación en hardware de laboratorio.
- Referencia de línea base en estudios de escalado de profundidad: los resultados a 2 y 8 capas con y sin pozos documentan cuándo un componente arquitectónico deja de aportar.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Modelo | Capas | Pozos | Parámetros | PPL validación (bloque 512) | Diferencia frente a este modelo |
|---|---:|---:|---:|---:|---:|
| Este modelo (L8-PMX-K16-NP) | 8 | 16 | 76.600.361 | 48,55 | — |
| SR2-NP-L8 | 8 | 0 | 76.594.057 | 49,27 | −1,46 % |
| PMX-K16-NP | 2 | 16 | 76.440.514 | 54,21 | −10,44 % |
| SR2-NP | 2 | 0 | 76.434.307 | 58,51 | −17,02 % |
| GPT-2 emparejado FF14 | 8 | — | 76.614.144 | 44,07 | +10,17 % |
| GPT-2 emparejado W2 (mismo schedule y LR) | 8 | — | 33.691.776 | 48,37 | +0,37 % |
| Brazo gpt2-matched (cosine propio a 6e-4) | 8 | — | 33.691.776 | 49,81 | −2,53 % |

La métrica "settled" es la media de las tres últimas evaluaciones (48,57; 48,69; 48,39). El mejor valor registrado fue 46,75 en el paso 31.000, atribuido por el autor a los lotes de evaluación y no a una mejora del modelo. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,31 GB solo de pesos (76,6 M × 4 bytes), más estados de activación; en FP16/BF16, unos 0,15 GB de pesos.
- Cabe en cualquier GPU de consumo actual (RTX 3060, RTX 4090, etc.) e incluso en CPU; el repositorio completo ocupa 1,2 GB.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU con al menos 2 GB de VRAM es suficiente para inferencia en precisión reducida.
- Opciones de despliegue: los pesos son PyTorch; no se declara soporte de vLLM, llama.cpp, Ollama ni TGI, y al no ser un transformer es improbable que funcionen sin adaptación.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | PPL OpenWebText (bloque 512) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Este modelo (L8-PMX-K16-NP) | 76,6 M | No disponible | 48,55 | CC-BY-4.0 | Hugging Face |
| SR2-NP-L8 | 76,6 M | No disponible | 49,27 | No disponible | Hugging Face |
| GPT-2 emparejado FF14 | 76,6 M | No disponible | 44,07 | No disponible | Hugging Face |
| GPT-2 emparejado W2 | 33,7 M | No disponible | 48,37 | No disponible | Hugging Face |

La comparación relevante es interna a la escalera del autor: frente al GPT-2 emparejado en parámetros, el modelo conservativo queda un 10,17 % por detrás en perplejidad, y frente a un GPT-2 de menos de la mitad de parámetros (33,7 M) queda prácticamente empatado (+0,37 %). No se dispone de comparación con modelos de la misma categoría (modelos conservativos o basados en energía) fuera de esta familia.

## Limitaciones y advertencias

- Modelo de investigación: no está pensado para uso en producción ni para aplicaciones de usuario final.
- Solo inglés; no se declara soporte multilingüe.
- Perplejidad de 48,55 en OpenWebText, claramente por detrás de un GPT-2 emparejado (44,07), lo que indica menor calidad de modelado del lenguaje.
- Riesgo de alucinación no evaluado; no hay benchmarks de tareas downstream (razonamiento, código, matemáticas).
- No se declara soporte de tool calling, agentes ni formatos de despliegue estándar (GGUF, vLLM, TGI), lo que dificulta su integración.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero el modelo se distribuye sin garantías y con métricas no verificadas (`verified: false`).
- El resultado "settled" depende de los lotes de evaluación compartidos con la escalera; el autor advierte de que el mejor valor (46,75) es un artefacto de lote, no una mejora real.
- Los pozos de modo Poisson aportan poco a ocho capas (1,46 %) frente a dos capas (7,35 %); no hay modelos con pozos entrenados más allá de 0,53B tokens, por lo que su comportamiento a mayor escala es desconocido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-pm16-pmx16-sr2
- SR2-NP-L8 (variante sin pozos, 8 capas): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2
- PMX-K16-NP (variante con pozos, 2 capas): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-pm16-pmx16-sr2
- SR2-NP (variante sin pozos, 2 capas): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-sr2
- SR2-NP-L8-2B (entrenado a 2,13B tokens): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-2b
- GPT-2 emparejado FF14: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-gpt2-matched-ff14
- Brazo gpt2-matched: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Colección Gen 3: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
