# calebt9990/sentinel-looped-moe-34m-a19m-c1

## Resumen

SentinelLooped-MoE-34M-A19M-C1 es un modelo de lenguaje causal entrenado desde cero por el autor independiente calebt9990 (Caleb T.), publicado en Hugging Face bajo licencia Apache-2.0. Se trata de un checkpoint de investigacion de escala muy reducida: 34.422.496 parametros totales con 19,2 millones activos por token, gracias a una arquitectura de mezcla de expertos (MoE) combinada con una topologia de profundidad recurrente ("looped transformer"). El propio autor advierte de forma explicita que el modelo no es utilizable para generacion de texto real, chat o codigo, y que la decodificacion voraz cae rapidamente en bucles de repeticion.

El interes del modelo es, por tanto, metodologico: sirve como punto de referencia reproducible para estudios de escalado, ablaciones de arquitectura, analisis de enrutamiento de expertos y evaluacion mediante bits por byte (BPB). Ademas, actua como backbone preentrenado del modelo derivado sentinel-curator-34m-a19m-c1, que si esta pensado para uso practico en filtrado de documentos. El entrenamiento se realizo sobre 497,88 millones de tokens unicos del corpus curado "v4-C1", con un contexto maximo de 1024 tokens y sin ajuste por instrucciones ni alineamiento de seguridad.

Su relevancia actual radica en que ejemplifica una linea de investigacion de bajo coste: arquitecturas recurrentes en profundidad con MoE dispersa que buscan mejorar la eficiencia por parametro activo en regimenes de computo muy limitados, un area de interes creciente para quienes estudian leyes de escalado y alternativas a los transformers densos convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con profundidad recurrente y MoE (2 capas densas de preludio + 4 capas MoE de nucleo con K=3 repeticiones + 2 capas densas de coda) |
| Parametros totales | 34.422.496 |
| Parametros activos | 19,2 M por token |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (con codigo personalizado, `trust_remote_code=True`) |

## Arquitectura y entrenamiento

La arquitectura combina dos ideas: un transformer de profundidad recurrente, en el que un bloque de nucleo se aplica K=3 veces de forma iterativa, y una mezcla de expertos dispersa en ese nucleo. La topologia concreta es de 2 capas densas de preludio, 4 capas MoE de nucleo que, con K=3, dan 16 capas efectivas, y 2 capas densas de coda. La dimension oculta es d=256 con 4 cabezas de atencion. Cada capa de nucleo contiene 32 expertos enrutados mas 1 experto compartido, con d_ff=256 y enrutamiento top-3. El balanceo de carga entre los 32 x 4 expertos se mantiene entre 0,93x y 1,07x, sin expertos muertos. El modelo no implementa cache KV, lo que limita su uso en generacion autoregresiva eficiente.

El entrenamiento se realizo desde cero sobre 497,88 millones de tokens unicos del corpus curado "v4-C1", con un schedule Warmup-Stable-Decay (WSD) y un esquema de optimizacion por lotes que combina Muon NS-5 en 3D con AdamW. No se aplico RLHF, DPO ni ningun tipo de ajuste por instrucciones. La metrica principal reportada es BPB (bits por byte) sobre cuatro dominios: 1,29042 de media macro, con 1,12505 en v4_holdout, 1,80991 en pile_math, 0,89209 en pile_code y 1,33462 en pile_wiki. La ganancia por recurrencia (K=1 a K=3) se mide en -0,0564 BPB (de 1,1471 a 1,0907).

## Capacidades

- Generacion de texto causal basica, limitada a continuaciones cortas y con tendencia fuerte a la repeticion.
- Modelado de lenguaje y evaluacion de perplejidad/BPB sobre dominios de codigo, matematicas y wikipedia.
- Enrutamiento MoE analizable: los pesos de los 32 expertos por capa son inspeccionables para estudios de especializacion.
- Recurrencia en profundidad configurable mediante el parametro `num_loops` en `generate_text`.
- No dispone de soporte de tool calling ni function calling.
- No dispone de capacidades de agente ni razonamiento multi-paso.
- Multilingue: no, solo ingles.
- No dispone de modo thinking, vision ni audio.
- Sirve como backbone preentrenado para fine-tuning en tareas de clasificacion y regresion (por ejemplo, filtrado de documentos).

## Casos de uso

- Ablaciones de arquitectura: comparar el efecto de la profundidad recurrente (K=1 frente a K=3) y de la MoE dispersa sobre BPB en un regimen de 34 M de parametros, con un coste de computo minimo y resultados reproducibles.
- Analisis de enrutamiento de expertos: inspeccionar la distribucion de carga entre los 32 expertos por capa de nucleo para estudiar si emergen especializaciones por dominio (codigo, matematicas, wiki) sin necesidad de entrenar un modelo mayor.
- Punto de partida para modelos derivados: el checkpoint sirve como inicializacion para fine-tuning supervisado en tareas de clasificacion o regresion, como demuestra el modelo sentinel-curator-34m-a19m-c1 para filtrado de documentos.
- Validacion de pipelines de entrenamiento: verificar schedules WSD, combinaciones de optimizadores (Muon + AdamW) y estrategias de balanceo de carga antes de escalar a modelos mayores.
- Docencia e investigacion: ejemplo compacto y ejecutable en CPU o GPU de consumo para explicar transformers recurrentes y MoE en cursos o talleres.
- Evaluacion de infraestructura de inferencia: probar integraciones con `transformers` y codigo personalizado (`trust_remote_code`) en entornos controlados, dado su tamano de 0,1 GB.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| BPB macro (4 dominios) | 1,29042 |
| BPB v4_holdout | 1,12505 |
| BPB pile_math | 1,80991 |
| BPB pile_code | 0,89209 |
| BPB pile_wiki | 1,33462 |
| Loop gain K=1 a K=3 | 1,1471 a 1,0907 (-0,0564 BPB) |
| Balance de expertos | 0,93-1,07x en 32 x 4 expertos |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en bfloat16 (34,4 M de parametros), por lo que cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU moderna con al menos 2 GB de VRAM; tambien funciona en CPU para pruebas puntuales.
- Cabe en GPU de consumo: si, incluidas GTX 1650, RTX 3060, RTX 4090 y similares.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (unica via documentada); no se ha confirmado soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el modelo carece de cache KV, lo que penaliza la generacion autoregresiva a pesar del tamano reducido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| SentinelLooped-MoE-34M-A19M-C1 | 34,4 M totales / 19,2 M activos | 1024 | Apache-2.0 | Transformer recurrente + MoE, investigacion |
| sentinel-curator-34m-a19m-c1 | 34,4 M totales / 19,2 M activos | 1024 | Apache-2.0 | Derivado afinado para filtrado de documentos |
| Modelos de menos de 100 M tipo GPT-2 small o TinyLlama-like | 100-124 M | 1024-2048 | Variable | Transformers densos, generacion limitada |

La comparacion con alternativas comerciales o de mayor escala no resulta significativa dado el regimen de computo. No se dispone de datos de benchmarks comparables publicados para estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- No es utilizable para generacion de texto real: el autor advierte que la decodificacion voraz entra en bucles de repeticion y alucinaciones de forma inmediata.
- Sin ajuste por instrucciones ni alineamiento de seguridad: no responde a comandos ni sigue formatos conversacionales.
- Ventana de contexto muy corta (1024 tokens) y ausencia de cache KV, lo que limita su uso en tareas de contexto largo.
- Solo ingles; no hay soporte multilingue.
- Riesgo elevado de alucinacion y de repeticion de frases, incluso con temperatura y top-p ajustados.
- Sesgos: no documentados por el autor, pero al entrenarse sobre un corpus curado propio sin filtrado de sesgos declarado, se deben asumir sesgos del corpus.
- Licencia Apache-2.0 permite uso comercial, pero el modelo no es apto para produccion por su calidad de generacion.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor; conviene auditar el repositorio antes de desplegarlo en entornos sensibles.

## Enlaces

- Hugging Face: https://huggingface.co/calebt9990/sentinel-looped-moe-34m-a19m-c1
- Modelo derivado (curator): https://huggingface.co/calebt9990/sentinel-curator-34m-a19m-c1
- Codigo y registro de investigacion: https://github.com/calebtt/sentinel-looped-moe
