# calebt9990/sentinel-looped-moe-222m-a70m

## Resumen

SentinelLooped-MoE-222M-A70M es un modelo de lenguaje causal entrenado desde cero por el autor independiente calebt9990. Se trata de un checkpoint de investigación con arquitectura de mezcla de expertos (MoE) y profundidad recurrente, con 222 millones de parámetros totales y aproximadamente 70 millones activos por token. El modelo se ha entrenado sobre 1.500 millones de tokens de texto educativo, matemático, de código y de razonamiento STEM, y se distribuye bajo licencia Apache-2.0.

La propuesta técnica del modelo es combinar dos ideas: por un lado, un transformer con profundidad recurrente (la sección central de capas MoE se repite K veces, por defecto 3, generando 28 capas efectivas a partir de 12 físicas) y, por otro, un MoE con 32 expertos enrutados más uno compartido por capa, con top-3 activo y balanceo de sesgo sin pérdida auxiliar. El resultado es un modelo pequeño con una huella de memoria reducida (unos 0,9 GB en fp32 y 0,45 GB en bf16) que busca superar a referencias densas del mismo presupuesto de cómputo activo.

Es relevante ahora como objeto de estudio arquitectónico y como base para ajuste fino posterior, no como asistente. El propio autor advierte explícitamente de que no está alineado ni ajustado por instrucciones, de que alucina y repite con frecuencia y de que no debe desplegarse en producción. Su interés reside en la inspección del enrutamiento, la comparación de topologías recurrentes frente a densas y su uso como backbone de modelos derivados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal con profundidad recurrente y MoE (`SentinelForCausalLM`: RMSNorm + QK-Norm + V-Res + Headwise Gate + ReLU²) |
| Parámetros totales | 222.038.976 |
| Parámetros activos | ~70M por token |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; el autor menciona fp32 y bf16) |
| Idiomas soportados | inglés (predominante), con matemáticas y código |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (con `trust_remote_code` y código propio) |

## Arquitectura y entrenamiento

La topología del modelo se divide en tres tramos: 2 capas densas de preludio, 8 capas MoE centrales que se ejecutan K veces (por defecto K=3, lo que da 28 capas efectivas) y 2 capas densas de coda. Cada capa MoE contiene 32 expertos enrutados más 1 compartido, con dimensión de feed-forward de 640, activación top-3 y un mecanismo de balanceo de sesgo sin pérdida auxiliar. El vocabulario es de 50.304 tokens con tokenizador GPT-NeoX BPE. El modelo incorpora normalización RMS, QK-Norm, conexiones V-Res y una puerta por cabeza (headwise gate) con activación ReLU².

El entrenamiento se realizó desde cero sobre 1.500 millones de tokens de texto curado de tipo educativo, matemático, de código y razonamiento STEM, usando una combinación de Muon NS-5 en 3D por lotes y AdamW, con entrenamiento de K variable y un proceso de model souping multi-rama WSD (la variante publicada es `soup_50_50`). No hay ajuste por instrucciones, SFT conversacional ni RLHF/DPO. Una limitación técnica destacable es que el modelo no implementa `GenerationMixin` con caché KV: la generación se hace mediante `model.generate_text(...)`, lo que lo convierte en un forward de investigación más que en un motor de inferencia optimizado.

## Capacidades

- Generación de texto causal en inglés sobre prompts abiertos, con calidad limitada por el reducido volumen de entrenamiento.
- Continuación de código y matemáticas sencillas, dado el peso de estos dominios en el corpus.
- Razonamiento STEM de corto alcance, sin capacidad demostrada de razonamiento multi-paso fiable.
- Inspección de enrutamiento MoE: al ser un modelo pequeño con expertos identificables, permite analizar qué expertos se activan por tipo de token o dominio.
- Estudio de profundidad recurrente: el parámetro K permite variar el número efectivo de capas en inferencia.
- No dispone de soporte de tool calling ni function calling.
- No dispone de modo thinking, visión ni audio.
- No dispone de capacidades de agente ni de razonamiento multi-paso estructurado.
- Multilingüismo muy limitado: entrenado predominantemente en inglés.

## Casos de uso

- Investigación de arquitecturas MoE: el modelo permite instrumentar el enrutador y medir la distribución de activación de los 32 expertos por capa y por tipo de token, algo difícil de hacer en modelos MoE de gran escala.
- Estudio de profundidad recurrente: variando K en inferencia se puede analizar la curva de rendimiento frente a cómputo efectivo y comparar con la variante densa de 70M del mismo autor.
- Benchmark de juguete para pipelines de evaluación: con 0,45 GB en bf16 cabe en cualquier GPU consumer y permite validar herramientas de evaluación de BPB y accuracy sin coste de infraestructura.
- Base para ajuste fino supervisado: el autor lo plantea como backbone de modelos derivados, como `sentinel-curator-222m-a70m-c1`; sirve para experimentar con SFT sobre un modelo pequeño y barato de reentrenar.
- Reproducción de recetas de entrenamiento: la combinación de Muon NS-5 con AdamW, el souping WSD y el entrenamiento con K variable son recetas reproducibles sobre un presupuesto de cómputo modesto.
- Docencia y divulgación: permite explicar en un solo modelo pequeño conceptos de MoE, enrutamiento top-k, profundidad recurrente y balanceo de expertos sin necesidad de clústeres.
- Análisis de fallos de generación: útil para estudiar bucles de repetición y degeneración en decodificación greedy en modelos sin alineación.

## Benchmarks y rendimiento

Resultados publicados por el autor para la variante `soup_50_50` en float32 exacto con K=3. BPB es bits por byte (menor es mejor); el resto son accuracy (mayor es mejor).

| Modelo (~70M activos, 1.5B tokens) | Macro-10 BPB | Deriv-5 BPB | MMLU BPB | SciQ | ARC-E | HellaSwagN | BoolQ | LAMBADA Acc | WikiText BPB |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Ref: Pythia-70M (0.5B curado) | 1.3574 | 1.3328 | 1.2831 | 56,4 % | 37,7 % | 26,4 % | 47,8 % | 10,5 % | 1.2676 |
| Dense Looped-70M (1.5B tokens) | 1.1275 | 0.8470 | 1.1351 | 76,9 % | 49,2 % | 29,8 % | 59,9 % | 28,7 % | 1.0912 |
| SentinelLooped-MoE-222M-A70M (`soup_50_50`) | 1.0910 | 0.8020 | 1.0922 | 78,6 % | 49,1 % | 31,5 % | 61,0 % | 30,4 % | 1.0531 |

## Requisitos de hardware

- VRAM estimada para inferencia: unos 0,45 GB en bf16 y 0,9 GB en fp32 para los pesos; el consumo real es mayor por activaciones y buffers, pero sigue siendo marginal.
- GPU recomendadas: cualquier GPU con soporte bf16 (Ampere o posterior) es suficiente; en GPUs previas a Ampere o en CPU se recomienda fp32.
- Cabe holgadamente en GPU consumer: RTX 3060, RTX 4060, RTX 4090, e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: al requerir `trust_remote_code` y no implementar `GenerationMixin` con caché KV, no es compatible de forma directa con vLLM, TGI, llama.cpp u Ollama sin adaptación. El uso previsto es mediante Transformers con `AutoModelForCausalLM` y `model.generate_text(...)`.
- Latencia y throughput: no disponibles. La ausencia de caché KV implica recálculo completo del contexto en cada paso de generación, lo que penaliza la latencia en secuencias largas.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| SentinelLooped-MoE-222M-A70M | 222M | ~70M | 1024 | Apache-2.0 | MoE con profundidad recurrente; sin alineación; sin caché KV |
| Dense Looped-70M (mismo autor) | ~70M | 70M | 1024 | no disponible | Referencia densa del mismo autor; peor BPB y accuracy en todos los benchmarks publicados |
| Pythia-70M | 70M | 70M | 2048 | Apache-2.0 | Referencia densa entrenada con más tokens; superada por el modelo en la tabla del autor |
| SmolLM-135M | 135M | 135M | 2048 | Apache-2.0 | Entrenado con un volumen de tokens muy superior y con ajuste por instrucciones en variantes posteriores; no comparable en calidad de asistente |

La comparación con SmolLM y Qwen se menciona solo como referencia de escala: el autor señala que su modelo está entrenado con órdenes de magnitud menos tokens que esos modelos, por lo que la comparación directa de calidad no es favorable fuera del reducido conjunto de benchmarks publicados.

## Limitaciones y advertencias

- Modelo sin alineación: no ha pasado por SFT conversacional ni RLHF/DPO, por lo que no es utilizable como chatbot ni como asistente de código.
- Alucinación y errores factuales frecuentes: el corpus de 1.500 millones de tokens es muy reducido y el autor advierte de afirmaciones incorrectas en generación libre.
- Bucles de repetición: la decodificación greedy puede degenerar en prompts abiertos.
- Contexto muy corto: 1024 tokens, insuficiente para la mayoría de casos de uso con documentos largos.
- Idioma: entrenado predominantemente en inglés; el rendimiento en castellano no está caracterizado y previsiblemente será pobre.
- Sin caché KV: la generación recalcula el contexto completo en cada paso, lo que limita el throughput y hace inviable su uso en serving de baja latencia.
- Dependencia de `trust_remote_code`: requiere ejecutar código del repositorio, lo que implica una revisión de seguridad antes de usarlo en entornos controlados.
- Licencia Apache-2.0: permite uso comercial, pero el autor desaconseja explícitamente el despliegue en producción por la calidad del modelo.
- Sin garantías de soporte ni mantenimiento: es un checkpoint de investigación de un autor individual con 41 descargas y 0 likes en el momento de la ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/calebt9990/sentinel-looped-moe-222m-a70m
- Repositorio de código y bitácora de investigación: https://github.com/calebtt/sentinel-looped-moe
- Modelo derivado mencionado por el autor: https://huggingface.co/calebt9990/sentinel-curator-222m-a70m-c1
