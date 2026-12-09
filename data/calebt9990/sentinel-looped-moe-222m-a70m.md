# calebt9990/sentinel-looped-moe-222m-a70m

## Resumen

SentinelLooped-MoE-222M-A70M es un modelo de lenguaje causal entrenado desde cero por el autor independiente calebt9990. Se trata de un transformer con profundidad recurrente (recurrent-depth) combinado con una mezcla de expertos (MoE) en su núcleo, lo que da lugar a una arquitectura poco habitual en modelos pequenos: 2 capas densas de preludio, 8 capas MoE que se reaplican K veces (por defecto K=3, dando 28 capas efectivas) y 2 capas densas de coda. El resultado son 222 millones de parametros totales con aproximadamente 70 millones activos por token.

El modelo se entrena sobre 1.500 millones de tokens de texto curado de caracter educativo, matematicas, codigo y razonamiento STEM, usando Muon NS-5 por lotes 3D y AdamW, entrenamiento con K variable y model souping multi-rama (WSD). Su interes reside en explorar si una topologia recurrente con MoE puede igualar o superar a modelos densos de tamano comparable con un presupuesto de computo de entrenamiento limitado (1.5B tokens), algo relevante para investigadores que trabajan con recursos restringidos.

Es un modelo base de completado, no afinado para instrucciones ni chat, con una ventana de contexto de solo 1024 tokens y vocabulario de 50.304 entradas mediante tokenizador GPT-NeoX BPE. Su licencia Apache-2.0 y su huella de memoria reducida (~0.45 GB en bf16) lo hacen facil de desplegar en hardware modesto, aunque su utilidad practica esta acotada por el contexto corto y la ausencia de SFT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con profundidad recurrente y MoE en el nucleo (RMSNorm + QK-Norm + V-Res + Headwise Gate + ReLU²) |
| Parametros totales | 222.038.976 |
| Parametros activos | ~70M por token |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el autor menciona fp32 y bf16) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Vocabulario | 50.304 (GPT-NeoX BPE) |
| Topologia de profundidad | 2 capas densas prelude + 8 capas MoE core (x K, por defecto K=3 = 28 capas efectivas) + 2 capas densas coda |
| Expertos MoE | 32 enrutados + 1 compartido (d_ff=640) por capa core, top-3 activos, balanceo por sesgo sin aux-loss |
| Huella de memoria | ~0.9 GB en fp32, ~0.45 GB en bf16 |
| Tokens de entrenamiento | 1.500 millones |

## Arquitectura y entrenamiento

La arquitectura combina dos ideas: un transformer de profundidad recurrente, donde las 8 capas MoE del nucleo se reaplican K veces (por defecto 3), y una mezcla de expertos con 32 expertos enrutados mas 1 compartido por capa, con activacion top-3 y un mecanismo de balanceo por sesgo libre de perdida auxiliar (aux-loss-free bias balancing). Las capas densas de preludio y coda no se repiten. El modelo usa RMSNorm, QK-Norm, V-Res, Headwise Gate y activacion ReLU al cuadrado.

El entrenamiento se realizo desde cero sobre 1.500 millones de tokens de texto curado de tipo educativo, matematicas, codigo y razonamiento STEM, empleando Muon NS-5 por lotes 3D combinado con AdamW, entrenamiento con K variable y model souping multi-rama con schedule WSD (la variante publicada es soup_50_50). No se menciona RLHF, DPO ni SFT en la informacion disponible. La innovacion principal es la combinacion de profundidad recurrente con MoE para maximizar capacidad efectiva con un presupuesto de computo pequeno.

## Capacidades

- Generacion de texto causal y completado de secuencias en ingles.
- Completado de codigo a partir de stubs (el quickstart muestra un ejemplo con una funcion `is_prime`).
- Razonamiento STEM basico y matematicas, segun la composicion del dataset de entrenamiento.
- Respuesta a preguntas de conocimiento general y cientifico (evaluado en SciQ, ARC-E, BoolQ, HellaSwag).
- Capacidad de ajustar el numero de bucles K en inferencia (parametro `num_loops`), lo que permite intercambiar computo por calidad.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de soporte documentado de agentes ni razonamiento multi-paso explicito.
- Multilingue limitado: solo ingles.
- No dispone de vision, audio ni modo thinking.

## Casos de uso

- Investigacion sobre arquitecturas eficientes: el modelo sirve como banco de pruebas para estudiar el efecto de la profundidad recurrente y el enrutamiento MoE en modelos de menos de 1B de parametros, comparando K=1, 2, 3 o mas bucles sobre el mismo checkpoint.
- Completado de codigo en entornos con hardware limitado: al ocupar ~0.45 GB en bf16 y activar solo ~70M parametros por token, puede ejecutarse en GPUs de gama baja o incluso CPU para autocompletar fragmentos cortos de codigo en editores o scripts.
- Generacion de texto educativo y material STEM: dado el dataset de entrenamiento, es adecuado para producir explicaciones breves o ejercicios de matematicas y ciencias en ingles, siempre con revision humana.
- Experimentos de destilacion o inicializacion: su licencia Apache-2.0 y su tamano permiten usarlo como modelo base o profesor en pipelines de investigacion sin restricciones comerciales.
- Prototipado rapido de pipelines de inferencia: sirve para validar integraciones con transformers, vLLM o llama.cpp antes de escalar a modelos mayores, gracias a su bajo coste de memoria.
- Evaluacion de tecnicas de model souping: el checkpoint soup_50_50 permite reproducir y extender los experimentos de fusion de ramas de entrenamiento descritos en el repositorio del autor.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (soup_50_50, float32 exacto, K=3):

| Modelo (~70M activos, 1.5B tok) | Macro-10 BPB | Deriv-5 BPB | MMLU BPB | SciQ | ARC-E | HellaSwagN | BoolQ | LAMBADA Acc | WikiText BPB |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Ref: Pythia-70M (0.5B curado) | 1.3574 | 1.3328 | 1.2831 | 56.4% | 37.7% | 26.4% | 47.8% | 10.5% | 1.2676 |
| Dense Looped-70M (1.5B tok) | 1.1275 | 0.8470 | 1.1351 | 76.9% | 49.2% | 29.8% | 59.9% | 28.7% | 1.0912 |
| SentinelLooped-MoE-222M-A70M | 1.0910 | 0.8020 | 1.0922 | 78.6% | 49.1% | 31.5% | 61.0% | 30.4% | 1.0531 |

En BPB (bits por byte) menor es mejor; en el resto de metricas mayor es mejor. El modelo supera a la referencia Pythia-70M y al denso recurrente de 70M en casi todas las metricas, con una mejora marginal en ARC-E (49.1% frente a 49.2%).

## Requisitos de hardware

- VRAM estimada: ~0.9 GB en fp32 y ~0.45 GB en bf16 para los pesos; el pico de inferencia depende del batch y de la longitud de secuencia (contexto maximo 1024).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; funciona en RTX 3060, RTX 4060, RTX 4090, A100 y H100 sin problemas.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en CPU para inferencia lenta.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requerido por el codigo personalizado `SentinelForCausalLM`); no hay confirmacion de soporte en vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles; al activar solo ~70M parametros por token, se espera un throughput alto en GPU, pero no se han publicado cifras.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Notas |
|---|---|---|---|---|
| SentinelLooped-MoE-222M-A70M | 222M / ~70M | 1024 | Apache-2.0 | Recurrente + MoE, 1.5B tokens, solo ingles |
| Pythia-70M | 70M / 70M | 2048 | Apache-2.0 | Denso, referencia usada por el autor; peor en todos los benchmarks reportados |
| Dense Looped-70M (del mismo autor) | 70M / 70M | 1024 | no disponible | Denso recurrente, mismo presupuesto de entrenamiento; ligeramente inferior al MoE |
| Otros modelos ~100M (p. ej. GPT-2 small) | 124M / 124M | 1024 | MIT | Denso, entrenado con muchos mas tokens; no comparado en la model card |

La comparativa se limita a los modelos que el autor reporta; no hay datos de benchmarks frente a GPT-2 small ni frente a modelos MoE pequenos de terceros en la informacion disponible.

## Limitaciones y advertencias

- Modelo base de completado: no ha recibido SFT ni ajuste para chat; responde mejor a stubs de codigo, explicaciones o completados few-shot que a instrucciones directas.
- Ventana de contexto muy corta (1024 tokens), lo que limita conversaciones multi-turno y documentos largos.
- Solo entrenado en ingles; el rendimiento en castellano u otros idiomas sera previsiblemente pobre.
- Entrenado con solo 1.5B tokens, un volumen muy reducido; es probable un alto riesgo de alucinacion en conocimiento factual y baja cobertura de temas especializados.
- Sesgos: no se documentan evaluaciones de sesgo; al ser un modelo pequeno entrenado con datos curados no verificados, puede reproducir sesgos presentes en ellos.
- Requiere `trust_remote_code=True` y codigo personalizado (`SentinelForCausalLM`), lo que implica revisar el codigo remoto antes de usarlo en produccion.
- Licencia Apache-2.0 permite uso comercial, pero la ausencia de garantias y el estado experimental del modelo desaconsejan su uso en produccion sin validacion previa.
- El parametro `num_loops` (K) afecta al coste y a la calidad; los benchmarks publicados corresponden a K=3, por lo que otros valores no estan validados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/calebt9990/sentinel-looped-moe-222m-a70m
- Codigo y registro de investigacion: https://github.com/calebtt/sentinel-looped-moe
