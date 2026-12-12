# breadmaster-labs/Einstein-249M

## Resumen

Einstein 249M es un modelo de lenguaje causal de tipo base, desarrollado por Breadmaster Labs y entrenado desde cero con recursos de cómputo gratuitos (GPU T4 de Kaggle y Google Colab). Con 248,66 millones de parámetros totales, de los cuales 85,08 millones son no de embedding, el modelo se posiciona en la categoría de small language models orientados a investigación y experimentación con hardware limitado. Su contexto es de 1.024 tokens y su vocabulario de 32.768 tokens mediante BPE a nivel de byte.

El modelo incorpora tres modificaciones sobre un transformer estándar: una cabeza de copia (copy head) que permite replicar tokens aparecidos antes en el texto, una tabla de bigramas que actúa como memoria barata de transiciones entre tokens y un softmax muestreado que acelera el entrenamiento puntuando solo parte del vocabulario. Estas innovaciones, junto con decisiones de diseño cercanas a modded-nanogpt (embeddings rotatorios, QK-norm, ReLU al cuadrado, value residual y optimizador Muon), buscan maximizar la calidad con un presupuesto de cómputo mínimo.

Es relevante ahora como referencia reproducible para quienes entrenan modelos pequeños con hardware modesto y como punto de partida para ajuste fino. El entrenamiento completo consumió unas 68 GPU-horas (38,8 horas de reloj) sobre 4.000 millones de tokens, y el informe técnico documenta tanto los experimentos exitosos como los que no funcionaron. La licencia Apache 2.0 facilita su reutilización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con copy head, tabla de bigramas y sampled softmax |
| Parametros totales | 248.660.772 (248,66M) |
| Parametros activos | No aplica (no es MoE) |
| Parametros no de embedding | 85,08M |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en fp32; el autor no documenta cuantizaciones) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32, 0,99 GB) |
| Capas | 12 |
| Dimension oculta | 768 |
| Cabezas de atencion | 12 (dimension por cabeza 64) |
| Dimension feed-forward | 3.072 (ReLU al cuadrado) |
| Vocabulario | 32.768 tokens (BPE a nivel de byte) |
| Libreria | pytorch (arquitectura propia, no carga con transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer causal de 12 capas con dimension oculta 768, 12 cabezas de atencion de dimension 64 y feed-forward de 3.072 con activacion ReLU al cuadrado. Sobre esta base incorpora tres anadidos: una copy head que permite copiar un token de posiciones anteriores (util para repetir nombres y frases), una tabla de bigramas de 113M de parametros que aporta memoria de transiciones entre tokens con casi nulo coste computacional por token, y un sampled softmax que durante la mayor parte del entrenamiento puntua solo una parte del vocabulario. De los 249M de parametros, 113M corresponden a la tabla de bigramas y 50M a los embeddings de token y la capa de salida. El resto del diseno sigue de cerca modded-nanogpt: embeddings rotatorios, QK-norm, value residual y optimizador Muon para las matrices de pesos (AdamW para el resto).

El preentrenamiento uso 4.000 millones de tokens con la siguiente composicion: FineWeb-Edu 50%, Cosmopedia v2 20%, SYNTH 15%, Wikipedia en ingles simple 5%, SODA 5% y TinyStories 5%. Se entreno en precision mixta fp16 con loss scaling (las T4 no soportan bf16). El computo total fue de aproximadamente 68 GPU-horas: 9,5 horas en una T4 de Colab y 29,3 horas en dos T4 de Kaggle. En un modelo de prueba con presupuesto fijo de 20 minutos, las tres adiciones redujeron la perdida de validacion de 1,304 a aproximadamente 1,265 bits por byte. El tokenizador, la arquitectura y el codigo de entrenamiento fueron construidos integramente por el autor.

## Capacidades

- Generacion de texto autoregresiva en ingles como modelo base (no instruido).
- Razonamiento de sentido comun y completado de frases a escala pequena, con resultados modestos pero superiores a GPT-2 small y Pythia-160M en varias pruebas.
- Repeticion fiable de nombres y frases gracias a la copy head.
- Modelado de transiciones frecuentes entre tokens mediante la tabla de bigramas.
- Capacidad multilingue: no disponible; solo ingles.
- Tool calling / function calling: no soportado de forma nativa (modelo base sin ajuste por instrucciones).
- Soporte de agentes y razonamiento multi-paso: no disponible en el modelo base; requiere ajuste fino.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Punto de partida para ajuste fino supervisado y experimentacion arquitectonica.

## Casos de uso

- Referencia para entrenamiento de modelos pequenos: sirve como caso documentado y reproducible para quienes entrenan desde cero con GPU gratuitas o limitadas, gracias al informe tecnico con ablaciones y al codigo incluido en el repositorio.
- Ajuste fino para tareas de dominio concreto: al ser un modelo base de 249M con licencia Apache 2.0, puede ajustarse para clasificacion de texto, extraccion de entidades o generacion acotada en ingles con coste computacional bajo.
- Experimentacion con arquitecturas alternativas: la copy head, la tabla de bigramas y el sampled softmax pueden aislarse y evaluarse en otros modelos pequenos para medir su impacto.
- Generacion de texto en dispositivos con recursos limitados: sus 0,99 GB en fp32 permiten inferencia en CPU o en GPU de gama baja, util para prototipos y demos.
- Educacion e investigacion academica: modelo adecuado para cursos y trabajos que estudien el efecto de la composicion de datos y de las decisiones arquitectonicas en modelos de escala reducida.
- Base para comparaciones controladas: con 85M de parametros no de embedding, permite comparar directamente con GPT-2 small y Pythia-160M bajo el mismo script de evaluacion.
- Generacion de texto creativo breve y completado de prompts: adecuado para tareas de continuacion de texto en ingles donde no se requiera alta calidad ni contexto largo.

## Benchmarks y rendimiento

Resultados zero-shot con el mismo script y los prompts de lm-evaluation-harness de EleutherAI. Las puntuaciones son precision en porcentaje (normalizadas por longitud en HellaSwag); FineWeb-Edu se mide en bits por byte sobre paginas reservadas (menor es mejor).

| Metrica | Einstein 249M | GPT-2 small | Pythia-160M | SmolLM2-135M |
|---|---|---|---|---|
| Parametros totales | 249M | 124M | 162M | 135M |
| Parametros no de embedding | 85M | 85M | 85M | 106M |
| Tokens de entrenamiento | 4B | no publicado (estimado 10B-100B) | 300B | 2T |
| FineWeb-Edu (bits por byte) | 0,949 | 1,013 | 1,009 | **0,873** |
| BLiMP | 79,3 | **82,5** | 78,5 | 80,4 |
| HellaSwag | 35,4 | 31,3 | 30,6 | **43,6** |
| ARC-Easy | 54,9 | 43,9 | 44,7 | **64,4** |
| PIQA | 64,9 | 63,1 | 61,8 | **68,0** |
| LAMBADA | 36,3 | 33,7 | 35,7 | **43,6** |

Einstein supera a GPT-2 small y Pythia-160M en todas las pruebas excepto BLiMP, donde GPT-2 small va por delante, pese a que Pythia se entreno con 75 veces mas texto. SmolLM2-135M, entrenado con 500 veces mas tokens, supera a Einstein en todas las pruebas. El autor advierte que estas comparaciones mezclan arquitectura y datos, y que la composicion del dataset (FineWeb-Edu y libros de texto sinteticos) influye mas que el diseno arquitectonico en pruebas como ARC-Easy y HellaSwag.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en fp32 (0,99 GB de pesos); en fp16 rondaria 0,5 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el modelo se entreno en T4, por lo que estas son suficientes.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (GTX 1050 Ti en adelante) e incluso en CPU.
- Opciones de despliegue: al usar arquitectura propia con codigo en `bm/`, no es compatible con `transformers`, vLLM, TGI ni llama.cpp de forma directa; requiere el codigo incluido en el repositorio (PyTorch, Python 3.10+).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Entrenamiento | Disponibilidad |
|---|---|---|---|---|---|
| Einstein 249M | 249M | 1.024 tokens | Apache 2.0 | 4B tokens, GPU gratuitas | Hugging Face (pesos safetensors + codigo) |
| GPT-2 small | 124M | 1.024 tokens | MIT | no publicado | Hugging Face, transformers |
| Pythia-160M | 162M | 2.048 tokens | Apache 2.0 | 300B tokens | Hugging Face, transformers |
| SmolLM2-135M | 135M | 8.192 tokens | Apache 2.0 | 2T tokens | Hugging Face, transformers |

Frente a estos modelos, Einstein destaca por su licencia permisiva, su documentacion tecnica detallada y su enfoque en reproducibilidad con hardware minimo, pero queda por detras de SmolLM2-135M en todas las pruebas y no es compatible con el ecosistema estandar de transformers.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues.
- Contexto muy corto (1.024 tokens), insuficiente para documentos largos o conversaciones multi-turno extensas.
- Es un modelo base sin ajuste por instrucciones ni RLHF/DPO; no sigue instrucciones de forma fiable y puede generar contenido incoherente o repetitivo.
- Riesgo de alucinacion elevado por su escala y por el limitado volumen de entrenamiento (4B tokens).
- Sesgos heredados de los datasets de preentrenamiento (FineWeb-Edu, Cosmopedia, SYNTH, Wikipedia, SODA, TinyStories), no evaluados ni mitigados por el autor.
- No es compatible con `transformers`, vLLM, TGI ni llama.cpp; requiere el codigo propio del repositorio, lo que complica su integracion en produccion.
- Licencia Apache 2.0 permite uso comercial, pero la calidad del modelo base limita su aplicacion directa en produccion sin ajuste fino previo.
- El rendimiento en benchmarks esta influido por la composicion del dataset; parte de la ventaja en FineWeb-Edu puede deberse a solapamiento con paginas de entrenamiento.
- Sin datos publicados sobre latencia, throughput ni cuantizaciones disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/breadmaster-labs/Einstein-249M
- Version instruct: https://huggingface.co/breadmaster-labs/Einstein-Instruct-249M
- Informe tecnico: https://github.com/Breadmaster-Labs/einstein/blob/main/reports/einstein-249m.md
- Repositorio del proyecto: https://github.com/Breadmaster-Labs/einstein
- Paper de referencia sobre copy head (Copy-Paste Language Models): https://arxiv.org/abs/2610.19247
- modded-nanogpt: https://github.com/KellerJordan/modded-nanogpt
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset smollm-corpus: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Dataset SYNTH: https://huggingface.co/datasets/PleIAs/SYNTH
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset SODA: https://huggingface.co/datasets/allenai/soda
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
