# Fixodrill/Ender-100M

## Resumen

Ender-100M es un modelo de lenguaje de 100,8 millones de parametros entrenado desde cero por el autor Fixodrill (mencionado en la model card como Tantax). Se trata de un transformer de tipo Llama decoder con normalizacion RMSNorm, activacion SwiGLU, RoPE con theta 500k y atencion de grupo de consultas (GQA), con tokenizer BPE propio de 32.896 tokens y una ventana de contexto de 4.096 tokens. El modelo esta disenado como el primer eslabon de una serie orientada a un asistente cientifico abierto centrado en matematicas, biologia, quimica y diseno 3D.

Su relevancia radica en que demuestra que es posible entrenar un modelo conversacional funcional con un presupuesto minimo: el preentrenamiento de 5.000 millones de tokens se realizo por unos 30 dolares de tiempo de GPU en la nube (una H100 en Modal) y el ajuste fino para chat se llevo a cabo en una GPU de consumo RTX 5060. El modelo se distribuye con licencia Apache 2.0, lo que facilita su uso, modificacion y redistribucion sin restricciones comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama-style decoder (RMSNorm, SwiGLU, RoPE theta=500k, GQA) |
| Parametros totales | 100.780.800 (embeddings de entrada/salida atados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | no disponible (pesos en bfloat16; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

Capas / tamano oculto / cabezas: 12 capas, 768 de dimension oculta, 12 cabezas de consulta y 4 cabezas clave-valor. Tokenizer BPE propio de 32.896 tokens. Precision de entrenamiento e inferencia: bfloat16.

## Arquitectura y entrenamiento

Ender-100M es un transformer decoder-only de estilo Llama con 12 capas, dimension oculta de 768, 12 cabezas de consulta y 4 cabezas clave-valor (GQA), RMSNorm, SwiGLU y RoPE con theta 500k. Los embeddings de entrada y salida estan atados, lo que reduce el numero de parametros efectivos a 100,8 millones. El tokenizer es un BPE propio de 32.896 tokens, entrenado de forma independiente al modelo.

El preentrenamiento consumio 5.000 millones de tokens en 19.073 pasos con un tamano de batch de 262.000 tokens, alcanzando una perdida final de aproximadamente 2,4. La composicion del dataset fue: 70 % FineWeb-Edu (texto web educativo), 20 % OpenCoder annealing corpus (codigo) y 10 % FineMath (matematicas). Posteriormente se realizo un ajuste fino supervisado (SFT) de chat con aproximadamente 0,5 mil millones de tokens de SmolTalk2, cubriendo conversacion cotidiana, razonamiento paso a paso en bloques think, programacion y llamada a herramientas, con una perdida final de aproximadamente 1,43. No se documenta el uso de RLHF ni DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Razonamiento basico paso a paso mediante modo think activable con la directiva `/think` en el mensaje de sistema (y desactivable con `/no_think`).
- Respuesta a preguntas factuales simples y de ciencias basicas.
- Capacidad limitada de generacion de codigo (el modelo fue expuesto a codigo en preentrenamiento y SFT, pero el autor advierte que no es fiable escribiendo codigo funcional).
- Soporte de llamada a herramientas (tool calling) segun la model card, aunque sin garantias de fiabilidad.
- Capacidad multilingue: solo ingles.
- No dispone de vision, audio ni otras modalidades.

## Casos de uso

- Prototipado educativo de bajo coste: sirve para experimentar con el ciclo completo de entrenamiento e inferencia de un LLM (tokenizer propio, preentrenamiento y SFT) en un presupuesto minimo, como demuestra el coste de 30 dolares de GPU.
- Asistente de chat simple en ingles: puede mantener conversaciones multi-turno basicas con la plantilla de chat documentada (`<|system|>`, `<|user|>`, `<|assistant|>`, `<|end|>`), util para demos o pruebas de integracion de pipelines de transformers.
- Evaluacion de infraestructura de inferencia: su tamano de 0,2 GB en el repositorio lo hace adecuado para validar despliegues con transformers, text-generation-inference o endpoints compatibles antes de escalar a modelos mayores.
- Investigacion sobre destilacion y ajuste fino: al ser un modelo pequeno con licencia Apache 2.0, es un candidato comodo para experimentos de SFT, LoRA o cuantizacion en GPUs de consumo.
- Generacion de texto en entornos con recursos muy limitados: cabe en cualquier GPU de consumo e incluso en CPU, por lo que puede usarse en pruebas offline o en dispositivos con poca memoria.
- Base para modelos especializados de ciencias: el sesgo del dataset hacia matematicas y texto educativo (FineMath, FineWeb-Edu) lo hace un punto de partida razonable para ajustes finos orientados a dominios cientificos, aunque con las limitaciones de precision del autor.

## Benchmarks y rendimiento

Evaluacion zero-shot con lm-evaluation-harness 0.4.13:

| Benchmark | Ender-100M | Azar |
|---|---|---|
| SciQ (acc) | 73,5 % | 25 % |
| PIQA (acc) | 60,9 % | 50 % |
| ARC-Easy (acc) | 47,1 % | 25 % |
| HellaSwag (acc_norm) | 31,4 % | 25 % |
| LAMBADA (acc) | 27,1 % | no disponible |
| ARC-Challenge (acc_norm) | 25,2 % | 25 % |
| WinoGrande (acc) | 52,1 % | 50 % |

El autor indica que estos resultados estan en el mismo rango que GPT-2 small (124M) y Pythia-160M, modelos entrenados con muchos mas tokens.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,2 GB en bfloat16 (100,8M parametros); con cuantizacion a 8 bits o 4 bits quedaria por debajo de 0,15 GB.
- GPU recomendadas: cualquier GPU moderna sirve; el modelo se entreno en una H100 (Modal) y se ajusto en una RTX 5060, pero para inferencia no requiere hardware de datacenter.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4090, RTX 5060, etc.) e incluso en CPU.
- Opciones de despliegue: transformers (documentado en la model card), text-generation-inference y endpoints compatibles segun los tags del Hub. No se documentan recetas para llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia |
|---|---|---|---|---|
| Ender-100M | 100,8M | 4.096 | 5B tokens + SFT | Apache 2.0 |
| GPT-2 small | 124M | 1.024 | ~40B tokens (estimado) | MIT (pesos originales) |
| Pythia-160M | 160M | 2.048 | 300B tokens | Apache 2.0 |

El autor situa a Ender-100M en el mismo rango de rendimiento que GPT-2 small y Pythia-160M pese a haber sido entrenado con muchos menos tokens (5B frente a decenas o cientos de miles de millones). La ventaja diferencial es el coste de entrenamiento (unos 30 dolares) y el ajuste fino de chat incluido; la desventaja es una ventana de contexto menor que Pythia-160M y la ausencia de benchmarks comparativos directos publicados en la informacion disponible. No se dispone de datos de otros modelos pequenos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo muy pequeno: el autor advierte explicitamente que a menudo afirma hechos erroneos con confianza, no escribe codigo funcional de forma fiable y tiene dificultades con el razonamiento de varios pasos.
- No debe usarse en aplicaciones donde la precision sea critica.
- Solo soporta ingles; no hay capacidades multilingues.
- Ventana de contexto de 4.096 tokens, limitada para documentos largos.
- Riesgo de alucinacion alto por su tamano y por la naturaleza del dataset de chat.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial sin restricciones relevantes, pero el modelo no ofrece garantias de calidad para produccion.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que la validacion comunitaria es practicamente inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/Fixodrill/Ender-100M
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset OpenCoder annealing corpus: https://huggingface.co/datasets/OpenCoder-LLM/opc-annealing-corpus
- Dataset FineMath: https://huggingface.co/datasets/HuggingFaceTB/finemath
- Dataset SmolTalk2: https://huggingface.co/datasets/HuggingFaceTB/smoltalk2
- lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
