# Meridian21Lab/catalogue-150m-11.5bt

## Resumen

catalogue-150m-11.5bt es un modelo de lenguaje base de tipo decoder-only en inglés, desarrollado por Meridian21Lab dentro del proyecto MrCogito, orientado a la investigación en compresión de contexto largo. Cuenta con 145,6 millones de parámetros y fue entrenado desde cero sobre 11.500 millones de tokens de datos públicos con un presupuesto declarado de unos 360 dólares. No está ajustado por instrucciones: es un modelo base pensado para experimentación y evaluación, no para uso conversacional directo en producción.

Su innovación principal es la capa de lectura de largo alcance, denominada catalogue. A medida que procesa el texto, un pequeño escritor aprendido archiva cada página de 256 tokens en 64 tarjetas de índice (unos cuatro tokens por tarjeta); para predecir cada siguiente palabra, el modelo compara su estado con las tarjetas de todas las páginas anteriores, selecciona las más relevantes y relee sus tokens palabra por palabra. Las tarjetas solo deciden qué releer, nunca sustituyen al texto original, y el escritor se entrena con una señal separada que le enseña a apuntar donde realmente cae la atención del modelo.

El modelo forma parte de una familia de cuatro variantes entrenadas con los mismos datos, orden, presupuesto y capas, cambiando únicamente la capa de lectura (concept-memory, topic-index, catalogue y full-attention). Está pensado para documentos de hasta 64.000 tokens y destaca en la Tiny-ML Leaderboard (puesto 21 de 101), con 80,64 % en BLiMP y 0,808 bits por byte en documentos largos de 64k, compitiendo con modelos de hasta el doble de tamaño y muchas más veces de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con capa de lectura catalogue (perceiver_ar, custom_code) |
| Parametros totales | 145.607.232 (145,6 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 64.000 tokens (entrenamiento); gana con contexto lejano hasta 61k |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,6 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 145,6 M de parámetros con una capa de lectura propia llamada catalogue. Mientras lee, un escritor aprendido comprime cada página de 256 tokens en 64 tarjetas de índice (aproximadamente cuatro tokens por tarjeta). Para cada siguiente token, el modelo compara su representación con las tarjetas de todas las páginas previas, recupera las mejores y relee sus tokens de forma literal. Las tarjetas funcionan como un mecanismo de enrutamiento de la relectura, no como un resumen sustitutivo, y el escritor recibe una señal de entrenamiento independiente que le enseña a alinear las tarjetas con los puntos donde la atención del modelo se concentra realmente.

El entrenamiento se realizó desde cero sobre 11.500 millones de tokens de datos públicos, con un coste declarado de aproximadamente 360 dólares. El corpus combina Nemotron-CC-v2, Nemotron-CC-Math-v1, Nemotron-Pretraining-Specialized-v1, dclm-edu, varios subconjuntos filtrados de Common Pile (Stack v2 edu, Project Gutenberg, arXiv, DOAB, USGPO, UK Hansard), dolma3_longmino_pool y smol-smoltalk. No se menciona RLHF ni DPO: es un modelo base sin ajuste por instrucciones. Se liberó con una única semilla de entrenamiento.

## Capacidades

- Generación de texto en inglés como modelo base (sin ajuste por instrucciones).
- Modelado de lenguaje y cálculo de perplejidad sobre texto largo.
- Razonamiento gramatical: 80,64 % de precisión en BLiMP (67 conjuntos, 0-shot).
- Conocimiento científico básico: 50,42 % en ARC-Easy (0-shot).
- Lectura de documentos largos de hasta 64.000 tokens, con ganancia sostenida de contexto lejano hasta 61k tokens.
- Recuperación de hechos en posiciones lejanas del contexto (RULER, 13 tareas): 0,41 a 8k tokens.
- Capacidades multilingües: no disponibles (solo inglés).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Investigación en mecanismos de atención eficiente: el modelo permite comparar directamente la capa catalogue con full attention, concept memory y topic index sobre los mismos datos y presupuesto, aislando el efecto de la capa de lectura.
- Evaluación de compresión de contexto largo: sirve para estudiar cómo se comporta la recuperación de información en documentos de 64k tokens con un modelo de 145 M de parámetros, útil para validar hipótesis antes de escalar a modelos mayores.
- Modelado de lenguaje y perplejidad: adecuado para medir bits por byte en corpus como WikiText-2 o documentos largos propios, con la ventaja de un coste de inferencia muy bajo.
- Prototipado de pipelines de NLP en entornos con recursos limitados: al caber en GPU de consumo y ocupar 0,6 GB en safetensors, permite experimentar con generación de texto y evaluación gramatical sin infraestructura dedicada.
- Investigación educativa y lingüística: los 80,64 % en BLiMP lo hacen útil para estudiar adquisición de gramática en modelos pequeños y comparar con SmolLM2-135M o Pythia-160M.
- Base para fine-tuning experimental: al ser un modelo base con licencia Apache 2.0, se puede ajustar para tareas concretas (clasificación, generación guiada) y comparar el impacto de la capa catalogue frente a atención completa.
- Reproducibilidad de experimentos: el autor publica la traza de W&B y el código, lo que facilita replicar el entrenamiento y las evaluaciones en un contexto de investigación.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (no verificados de forma independiente):

| Benchmark | Métrica | Resultado |
|---|---|---|
| BLiMP (67 conjuntos, 0-shot) | accuracy (%) | 80,64 |
| ARC-Easy (0-shot) | accuracy (%) | 50,42 |
| WikiText-2 | byte perplexity (menor es mejor) | 1,954 |

Datos adicionales citados en la model card:

| Evaluación | Resultado | Comparativa citada |
|---|---|---|
| Documentos de 64k tokens (últimas páginas) | 0,808 bits por byte | SmolLM2-135M final: 0,832; Pythia-160M: 0,942; Gemma 3 270M: 0,805 |
| RULER a 8k tokens | 0,41 | SmolLM2-135M: 0,30; Gemma 3 270M: 0,33; LFM2.5-350M: nivel |
| Tiny-ML Leaderboard | Puesto 21 de 101 (13.º por calidad; 8.º en gramática) | — |
| Media en siete tareas estándar | 46,5 % | concept-memory: 46,5; topic-index: 46,2; full-attention: 46,2 |

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 0,6 GB en safetensors, por lo que en FP16 requiere aproximadamente 0,3 GB de pesos más memoria de activaciones y caché; en la práctica cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (RTX 3060, RTX 4060, RTX 4090, A100, H100). Para contexto de 64k conviene vigilar la memoria de activaciones, aunque el tamaño del modelo es mínimo.
- Cabe en GPU de consumo: sí, en todas las GPU modernas de consumo, incluidas las de gama baja.
- Opciones de despliegue: transformers (librería declarada, con custom_code), y previsiblemente llama.cpp u Ollama si se generan pesos GGUF, aunque no se confirma en la información disponible. Para servicio de alto rendimiento, vLLM o TGI requerirían soporte de la arquitectura personalizada, no confirmado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | BLiMP | ARC-Easy | Documentos 64k (bits/byte) | Licencia |
|---|---|---|---|---|---|---|
| catalogue-150m-11.5bt | 145,6 M | 64k | 80,64 % | 50,42 % | 0,808 | Apache 2.0 |
| SmolLM2-135M | 135 M | no disponible en la información | 80,15 % | no disponible | 0,832 | no disponible en la información |
| Pythia-160M | 160 M | no disponible en la información | 2,4-2,7 puntos por debajo en su presupuesto | 7,7-7,8 puntos por debajo en su presupuesto | 0,942 | no disponible en la información |
| Gemma 3 270M | 270 M | no disponible en la información | no disponible | no disponible | 0,805 | no disponible en la información |

## Limitaciones y advertencias

- Es un modelo base sin ajuste por instrucciones: no debe usarse directamente como asistente conversacional ni para seguir instrucciones complejas sin fine-tuning previo.
- Solo soporta inglés; no hay capacidades multilingües declaradas.
- Entrenado con una única semilla: la variabilidad entre ejecuciones no está caracterizada.
- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente (verified: false en el model-index).
- Riesgo de alucinación inherente a un modelo base de 145 M de parámetros con 11,5B tokens de entrenamiento; no se han publicado evaluaciones de sesgo ni de seguridad.
- La arquitectura requiere custom_code de transformers, lo que puede complicar el despliegue en herramientas que no soporten código personalizado.
- No se dispone de información sobre tipos de cuantización ni sobre compatibilidad con llama.cpp, Ollama o vLLM.
- Aunque la licencia es Apache 2.0 (permite uso comercial), el modelo está etiquetado como research release y no se ha validado para producción.
- El contexto de 64k implica un coste computacional cuadrático en la relectura de tokens; no se han publicado latencias ni throughput para ese régimen.

## Enlaces

- Hugging Face: https://huggingface.co/Meridian21Lab/catalogue-150m-11.5bt
- Página del proyecto: https://ai.ksopyla.com/projects/concept-reasoning/
- Código: https://github.com/ksopyla/MrCogito/tree/c34ba562
- Detalles de evaluación: EVALUATION.md (en el repositorio del modelo)
- Entrenamiento en W&B: https://wandb.ai/ksopyla/MrCogito/runs/perceiver_ar_perceiver_H896L3g1s9N128_20261119_221618_catalogue_reuse_n4_m120t_long
- Modelo hermano concept-memory-140m-11.5bt: https://huggingface.co/Meridian21Lab/concept-memory-140m-11.5bt
- Modelo hermano topic-index-140m-11.5bt: https://huggingface.co/Meridian21Lab/topic-index-140m-11.5bt
- Modelo hermano full-attention-140m-11.5bt: https://huggingface.co/Meridian21Lab/full-attention-140m-11.5bt
- Modelo relacionado concept-tree-140m-12.2bt: https://huggingface.co/Meridian21Lab/concept-tree-140m-12.2bt
