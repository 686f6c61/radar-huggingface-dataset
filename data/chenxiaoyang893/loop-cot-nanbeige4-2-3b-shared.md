# chenxiaoyang893/Loop-CoT-Nanbeige4.2-3B-Shared

## Resumen

Loop-CoT-Nanbeige4.2-3B-Shared es un checkpoint de investigacion publicado por Xiaoyang Chen y colaboradores junto con el articulo "Does Looping Really Reduce Chain-of-Thought Length in Reasoning LLMs?" (arXiv:2612.45939). Se trata de uno de los 16 modelos de SFT controlado con cadenas de razonamiento largas (long-CoT) liberados con dicho trabajo, y se construye sobre el checkpoint base Nanbeige4.2-3B-Base.

El modelo adapta un transformer con pesos compartidos (weight-tied) en el que un nucleo de 22 capas se ejecuta dos veces de forma recurrente, dando lugar a 44 capas efectivas con 4,17 mil millones de parametros totales. Resuelve el problema de investigacion de si el bucle recurrente reduce la longitud de las cadenas de razonamiento en modelos de razonamiento, y sirve como punto de comparacion experimental dentro de un protocolo controlado de fine-tuning.

Es relevante ahora porque los modelos de razonamiento tienden a generar cadenas de decenas de miles de tokens con coste de inferencia alto; este checkpoint permite medir simultaneamente precision y longitud media de generacion en seis benchmarks de matematicas y conocimiento (macro de 61,54 % de exactitud con 18.730 tokens de media) bajo una receta reproducible y con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer recurrente con pesos compartidos (looped / weight-tied): nucleo de 22 capas x 2 pasadas = 44 capas efectivas |
| Parametros totales | 4.169.800.704 (4,17B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el entrenamiento usa secuencias con L <= 32.768 tokens) |
| Tipos de cuantizacion | No disponible (checkpoint publicado en bfloat16; cuantizaciones GGUF/AWQ no documentadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16), con codigo personalizado (custom_code, requiere trust_remote_code) |

## Arquitectura y entrenamiento

El checkpoint sigue el protocolo "Method 1 (Pretrained Looped LLM - Weight-Tied Shared SFT)": parte de Nanbeige4.2-3B-Base, un transformer con pesos ligados entre capas que aplica dos pasadas recurrentes sobre un nucleo de 22 capas, alcanzando 44 capas efectivas y 4.17B parametros en precision bfloat16. El codigo de modelado es personalizado (tag custom_code), por lo que la carga exige `trust_remote_code=True` en `transformers`.

El entrenamiento es un SFT de chain-of-thought largo sobre el subconjunto de matematicas del dataset SII-GAIR-NLP/801, con secuencias de hasta 32.768 tokens y una particion disjunta por problema (13.324 de entrenamiento, 656 de validacion y 1.304 de test). La receta emplea 5 epocas, batch global de 128, AdamW con schedule coseno de 4e-5 a 4e-6, warmup de 10 pasos y semilla 42. No se documenta RLHF ni DPO en la informacion proporcionada. Los resultados se evaluan con temperature=1.0, top_p=0.7 y max_tokens=32.768, con grading mediante math-verify 0.8.0.

## Capacidades

- Generacion de cadenas de razonamiento largas (long-CoT) orientadas a problemas de matematicas de competicion: AIME, HMMT e IMO.
- Razonamiento cientifico de opcion multiple (GPQA-Diamond) dentro del mismo protocolo de evaluacion.
- Resolucion de problemas matematicos con verificacion automatica de respuestas finales.
- Generacion de texto autoregresiva estandar mediante `AutoModelForCausalLM` y `AutoTokenizer`.
- Soporte de tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso fuera de la CoT: no documentado.
- Capacidades multilingues: solo ingles (etiqueta de idioma "en").
- Capacidades especiales (vision, audio, modo thinking etiquetado): no documentado; el trabajo se centra en el efecto del bucle sobre la longitud de la CoT.

## Casos de uso

- Investigacion comparativa sobre cadenas de razonamiento: permite replicar el protocolo controlado del articulo (mismo dataset, mismo seed, mismo grading) para medir si el bucle reduce la longitud media de la CoT manteniendo la exactitud, comparando contra los otros 15 checkpoints del mismo release.
- Reproduccion de resultados academicos: con la receta de SFT documentada (5 epocas, batch 128, LR 4e-5 a 4e-6, particion 13.324/656/1.304) se puede verificar la macro de 61,54 % y los 18.730 tokens medios de generacion.
- Evaluacion de coste de inferencia en produccion: los datos de longitud media por benchmark (12.105 tokens en GPQA-D hasta 26.483 en IMO-Ans) permiten estimar el presupuesto de tokens y la latencia antes de integrar un modelo de razonamiento en un pipeline.
- Analisis de eficiencia de plataformas de inferencia: al ser un modelo de 4,17B en BF16 con pasadas recurrentes, sirve para estudiar como se comportan motores de serving con arquitecturas de pesos compartidos y codigo personalizado.
- Detreccion y caracterizacion de alucinacion en matematicas: al incluir verificacion con math-verify, la particion de test de 1.304 problemas permite medir tasas de respuesta incorrecta frente a respuestas no verificables.
- Linea base para destilado de CoT corta: las trazas de 18.730 tokens de media (y hasta 32.768 como maximo) pueden usarse como material de partida para construir datasets destilados de razonamiento mas corto con menor coste de inferencia.

## Benchmarks y rendimiento

Resultados publicados en las tablas 1 y 2 del articulo, con temperature=1.0, top_p=0.7, max_tokens=32.768 y grading con math-verify 0.8.0:

| Metrica | AIME26 (avg@32) | HMMT 25F (avg@32) | HMMT 25N (avg@32) | HMMT 26F (avg@32) | IMO-Ans (avg@8) | GPQA-D (avg@8) | Macro 6 benchmarks |
|---|---:|---:|---:|---:|---:|---:|---:|
| Exactitud (%) | 73,85 | 66,77 | 64,69 | 53,60 | 38,75 | 71,59 | 61,54 |
| Longitud media (tokens) | 15.765 | 18.266 | 18.112 | 21.651 | 26.483 | 12.105 | 18.730 |

La evaluacion cubre 8.720 trayectorias en total. No se proporcionan en la informacion disponible resultados de los otros 15 checkpoints del mismo release, por lo que no se incluye comparativa numerica frente a ellos.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 8,3 GB solo de pesos (el repositorio ocupa 8,3 GB), a los que hay que sumar la cache KV para contextos de decenas de miles de tokens; en la practica el pico de memoria crece de forma proporcional a la longitud generada, que en estos benchmarks alcanza hasta 32.768 tokens.
- GPU recomendadas: no hay datos especificos en la informacion proporcionada; por el tamano del checkpoint (4,17B) cabria en GPU de 24 GB como la RTX 4090 en BF16 con margen para contextos moderados, y en A100/H100 para servir contextos largos y lotes mayores.
- Compatibilidad con GPU de consumo: si cabe en el rango de 24 GB en BF16; las cuantizaciones GGUF/AWQ no estan documentadas, por lo que no hay valores verificados para VRAM reducida.
- Opciones de despliegue: transformers (via `AutoModelForCausalLM` con `trust_remote_code=True`) es la unica via documentada. vLLM, llama.cpp, Ollama y TGI no aparecen en la informacion disponible; el codigo personalizado y la arquitectura recurrente con pesos compartidos requieren soporte especifico del motor.
- Latencia y throughput estimados: no disponibles. El modelo exige dos pasadas recurrentes del nucleo de 22 capas por token y genera cadenas muy largas (18.730 tokens de media en la macro), lo que implica un coste de decodificacion elevado.

## Comparativa con modelos similares

No se han publicado en la informacion proporcionada datos numericos de modelos comparables del mismo release (los otros 15 checkpoints long-CoT del articulo) ni de modelos de parecido tamano, por lo que no se ofrece una comparativa cuantitativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Loop-CoT-Nanbeige4.2-3B-Shared | 4,17B | no disponible (entrenamiento hasta 32.768 tokens) | Macro 61,54 % en 6 benchmarks; 18.730 tokens de media | Apache 2.0 | Hugging Face |
| Otros checkpoints de la serie long-CoT (15 modelos del mismo artículo) | no disponible | no disponible | no disponible | no disponible | no disponible |
| Alternativas de 3-4B de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Alcance experimental: es un checkpoint de investigacion, no un modelo afinado para uso general en produccion; su evaluacion se limita a seis benchmarks de matematicas y conocimiento.
- Idiomas: solo ingles; no hay soporte documentado para castellano ni otros idiomas.
- Longitud de generacion muy alta: 18.730 tokens de media en la macro (hasta 26.483 en IMO-Ans) con un maximo de 32.768, lo que multiplica coste y latencia en despliegues reales.
- Riesgo de alucinacion: no se informa de tasas de alucinacion ni de mecanismos de mitigacion; las respuestas se validan unicamente con math-verify sobre problemas de respuesta verificable.
- Codigo personalizado obligatorio: requiere `trust_remote_code=True`, lo que implica revisar el codigo remoto antes de ejecutarlo y limita la exportacion a motores de serving estandar.
- Sesgos: no se documentan evaluaciones de sesgo, toxicidad o seguridad.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo se distribuye como artefacto experimental; no se especifican condiciones adicionales sobre el dataset SII-GAIR-NLP/801, cuyo regimen de uso no se detalla en la informacion disponible.
- Adopcion practicamente nula: 0 descargas y 0 "likes" en el Hub en el momento de la consulta, por lo que no existe validacion externa de la receta o del checkpoint.
- Reproducibilidad: la documentacion no indica el tokenizador, la configuracion exacta de atencion ni los datos que permitan reconstruir el entorno de evaluacion completo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chenxiaoyang893/Loop-CoT-Nanbeige4.2-3B-Shared
- Articulo (arXiv:2612.45939): https://arxiv.org/abs/2612.45939
- Repositorio de codigo: https://github.com/Lankshdj/Loop
- Dataset de entrenamiento: SII-GAIR-NLP/801 (referenciado en la model card; sin enlace directo en la informacion proporcionada)
- Checkpoint base: Nanbeige4.2-3B-Base (referenciado en la model card; sin enlace directo en la informacion proporcionada)
