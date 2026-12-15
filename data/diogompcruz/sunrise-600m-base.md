# Diogompcruz/sunrise-600m-base

## Resumen

Sunrise 600M Base es un modelo de lenguaje de 604 millones de parámetros preentrenado desde cero por Diogo Cruz, un estudiante en Portugal, sobre texto en portugués europeo (pt-PT, preferente) e inglés, además de datos de código, matemáticas y ciencia. Se distribuye como checkpoint de preentrenamiento puro de predicción del siguiente token: continúa texto, pero no sigue instrucciones ni emplea formato de chat.

Su relevancia radica en dos factores. Primero, es un modelo pequeño entrenado íntegramente con cómputo gratuito (TPUs de Kaggle y Google Colab) y JAX, lo que demuestra que un desarrollador individual puede producir un modelo base funcional de ~600M de parámetros. Segundo, cubre explícitamente portugués europeo, una variante poco representada frente al portugués de Brasil en el ecosistema open source.

La arquitectura es un transformer decoder-only de estilo LLaMA (RMSNorm, SwiGLU, RoPE, grouped-query attention) con 22 capas, d_model 1536, FFN 4096, embeddings atados, contexto de 2048 tokens y tokenizador BPE byte-level de 32.768 entradas. El modelo usa código PyTorch propio (`sunrise_model.py`), por lo que no carga con `transformers.AutoModel` y requiere cargar la clase incluida en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo LLaMA: RMSNorm, SwiGLU, RoPE (theta 10.000), grouped-query attention (12 cabezas de consulta / 4 de clave-valor), embeddings atados, sin sesgos |
| Parametros totales | 604.048.896 (~600M) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | No disponible (solo se publican pesos fp16 en safetensors) |
| Idiomas soportados | Portugues (pt-PT preferente) e ingles |
| Licencia | CC BY-SA 3.0 |
| Formato de pesos | `model.safetensors` en fp16, con codigo PyTorch propio (`sunrise_model.py`) |
| Capas / anchura | 22 capas, d_model 1536, FFN 4096 |
| Tokenizador | Byte-level BPE, vocabulario 32.768; tokens especiales `<\|endoftext\|>` (0), `<\|pad\|>` (1), `<\|im_start\|>` (2), `<\|im_end\|>` (3) |
| Framework de entrenamiento | JAX sobre TPU (Kaggle y Google Colab) |
| Tamano del repositorio | 1,2 GB |

## Arquitectura y entrenamiento

El modelo sigue el diseno de un transformer decoder-only con las optimizaciones habituales de la familia LLaMA: normalizacion RMSNorm, activacion SwiGLU en la red feed-forward, embeddings rotatorios (RoPE) con theta 10.000, atencion de consulta agrupada con 12 cabezas de consulta y 4 de clave-valor, y embeddings de entrada y salida atados. No usa sesgos en las capas lineales. El contexto maximo es de 2048 tokens.

El preentrenamiento se realizo desde cero con JAX sobre TPUs gratuitas de Kaggle y Google Colab, alcanzando el paso 47.684 tras procesar 25.000.148.992 tokens (~25B), una razon de aproximadamente 41 tokens por parametro. La perdida final de entrenamiento fue de aproximadamente 1,61 y la ultima perdida de validacion registrada fue de 1,50 en el paso 47.500. El checkpoint de JAX se convirtio a PyTorch fp16 en safetensors con el mismo procedimiento usado para preparar el modelo base de cara al ajuste por instrucciones. No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto por continuacion de prompt (prediccion del siguiente token). No es un modelo de chat ni sigue instrucciones.
- Capacidad multilingue limitada a portugues (pt-PT preferente) e ingles.
- El preentrenamiento incluye datos de codigo, matematicas y ciencia, aunque el autor no detalla proporciones ni evalua estas capacidades de forma especifica.
- No dispone de tool calling, function calling, modo de razonamiento explicito, vision, audio ni soporte de agentes.
- El tokenizador incluye los tokens especiales `<\|im_start\|>` y `<\|im_end\|>`, compartidos con el modelo instruct, lo que facilita el ajuste posterior con formato de conversacion.
- Base adecuada para fine-tuning supervisado (SFT), ajuste por instrucciones y experimentacion en investigacion.

## Casos de uso

- Fine-tuning por instrucciones en portugues europeo: el modelo sirve como punto de partida para SFT con datos propios de pt-PT, aprovechando que el tokenizador ya incluye los tokens de chat usados por la variante instruct.
- Investigacion academica sobre modelos pequenos: permite estudiar el efecto de la escala (~600M, ~25B tokens) en el rendimiento en pt-PT sin coste de entrenamiento, ya que el checkpoint esta disponible en fp16.
- Generacion de texto asistida en dominio especifico: tras un ajuste ligero, puede usarse para completar articulos, descripciones o documentacion tecnica en portugues.
- Experimentos de destilacion o comparacion de arquitecturas: al usar codigo PyTorch propio y sencillo (`sunrise_model.py`), es facil de modificar para probar variantes de atencion o normalizacion.
- Prototipado de pipelines de generacion en local: con 604M de parametros en fp16 (~1,2 GB), cabe en GPUs de consumo y permite iterar rapidamente en tareas de continuacion de texto.
- Evaluacion de sesgos y seguridad en modelos preentrenados: al carecer de filtros, es un objeto de estudio util para medir que tipo de continuaciones produce un modelo entrenado con datos web en portugues e ingles.
- Base para modelos especializados de bajo coste: por su tamano, puede desplegarse en entornos con recursos limitados tras cuantizacion y ajuste a una tarea concreta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta metricas de entrenamiento: perdida final de entrenamiento de aproximadamente 1,61, perdida de validacion de 1,50 en el paso 47.500, 25.000.148.992 tokens vistos y checkpoint final en el paso 47.684.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB en fp16 para los pesos; en la practica, el uso de memoria ronda los 1,5-2 GB incluyendo el contexto de hasta 2048 tokens y las activaciones.
- GPU recomendadas: cualquier GPU con al menos 2-3 GB de VRAM es suficiente; funcionan tarjetas de consumo como RTX 3060, RTX 4060, RTX 4090, asi como A100 o H100 para entrenamiento o fine-tuning.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas de VRAM; tambien puede ejecutarse en CPU, aunque con mayor latencia.
- Opciones de despliegue: al usar codigo PyTorch propio y no ser compatible con `transformers.AutoModel`, no se puede cargar directamente con vLLM, TGI ni Ollama sin conversion previa. El flujo documentado es cargar `sunrise_model.py`, `config.json`, `model.safetensors` y `tokenizer.json` con `torch`, `tokenizers` y `safetensors`. Para convertirlo a GGUF seria necesario portar la arquitectura a un formato soportado por llama.cpp.
- Latencia y throughput estimados: no disponibles. El codigo de ejemplo del autor implementa un bucle de decodificacion autoregresiva en Python con top-k y temperatura, sin metricas publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Compatibilidad |
|---|---|---|---|---|---|
| Sunrise 600M Base | 604M | 2048 | pt, en | CC BY-SA 3.0 | Codigo PyTorch propio, no carga con `transformers` |
| Qwen2.5-0.5B | ~500M | 32.768 | Multiples (incluye pt) | Apache 2.0 | `transformers`, vLLM, llama.cpp, Ollama |
| SmolLM2-360M | ~360M | 8192 | Ingles principalmente | Apache 2.0 | `transformers`, llama.cpp, Ollama |
| Gemma 2 2B | ~2.600M | 8192 | Multiples | Gemma Terms of Use | `transformers`, vLLM, llama.cpp |

La comparativa se limita a datos publicos de cada modelo; no se dispone de resultados de benchmarks de Sunrise 600M Base que permitan contrastar rendimiento. Frente a alternativas como Qwen2.5-0.5B o SmolLM2-360M, Sunrise destaca por su enfoque explicito en portugues europeo y por su licencia CC BY-SA 3.0, pero queda por detras en longitud de contexto (2048 frente a 8192-32.768), ecosistema de despliegue (no compatible con `transformers` ni con servidores de inferencia estandar) y datos de evaluacion publicados.

## Limitaciones y advertencias

- Modelo base sin ajuste de seguridad ni filtros: puede continuar cualquier texto en cualquier direccion, incluido contenido inseguro u ofensivo. No esta destinado a usuarios finales.
- No es un modelo de chat ni sigue instrucciones; para uso conversacional debe emplearse la variante `sunrise-600m-instruct`.
- Contexto limitado a 2048 tokens, insuficiente para tareas que requieran documentos largos o conversaciones extensas.
- Cobertura linguistica restringida a portugues e ingles; el rendimiento en otras lenguas no esta documentado y previsiblemente sera pobre.
- Riesgo de alucinacion propio de un modelo de 600M entrenado con 25B de tokens: la perdida de validacion de 1,50 indica una calidad de modelado limitada en comparacion con modelos de mayor escala.
- Licencia CC BY-SA 3.0: permite uso comercial, pero impone atribucion y compartir bajo la misma licencia las obras derivadas, lo que puede ser restrictivo para productos propietarios.
- Incompatibilidad con `transformers.AutoModel` y con herramientas estandar de inferencia (vLLM, TGI, Ollama, llama.cpp) sin trabajo adicional de conversion.
- Entrenado con recursos gratuitos (Kaggle y Colab) y con ayuda de herramientas de IA para preparar datos y ejecutar el entrenamiento; no se detalla la composicion exacta del dataset ni procesos de filtrado o deduplicacion.
- No se han publicado evaluaciones de sesgos, toxicidad ni benchmarks estandar, por lo que el comportamiento en produccion es dificil de predecir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Diogompcruz/sunrise-600m-base
- Modelo instruct derivado: https://huggingface.co/Diogompcruz/sunrise-600m-instruct
- Licencia CC BY-SA 3.0: https://creativecommons.org/licenses/by-sa/3.0/
- Repositorio del autor en Hugging Face: https://huggingface.co/Diogompcruz
