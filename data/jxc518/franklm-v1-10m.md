# Jxc518/FrankLM-V1-10M

## Resumen

FrankLM-V1-10M es un modelo de lenguaje de tipo decoder-only Transformer con aproximadamente 10,16 millones de parametros entrenables, desarrollado desde cero por Jingru (Frank) Chen (usuario Jxc518) en PyTorch. Forma parte del proyecto FrankLM Foundation Model Development, cuyo objetivo es demostrar de forma reproducible el ciclo de vida completo de un modelo fundacional: desarrollo de tokenizador, implementacion del Transformer, preentrenamiento, evaluacion, generacion de texto, recuperacion de checkpoints y publicacion del modelo.

Se trata de un modelo deliberadamente pequeno, orientado a investigacion, educacion e ingenieria practica de modelos fundacionales, no a produccion. Usa una arquitectura clasica moderna (RoPE, pre-RMSNorm, SwiGLU, weight tying) con un vocabulario muy reducido de 1.024 tokens BPE y una longitud de contexto de solo 128 tokens. El modelo fue preentrenado con el objetivo de prediccion del siguiente token sobre 100.000 historias (cuentos), alcanzando una perplejidad de validacion de 4,3093 tras cinco epocas.

Su relevancia actual es fundamentalmente didactica: sirve como referencia minima y transparente de como se construye un LLM desde cero, con todos los artefactos de entrenamiento y evaluacion documentados, y como base para la hoja de ruta del proyecto (escalado a 25M, encoder-decoder, destilacion para finanzas y salud).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only Transformer (causal self-attention multi-cabeza) |
| Parametros totales | 10.162.240 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens |
| Tipos de cuantizacion | no disponible (solo pesos PyTorch; no se documentan GGUF ni otras) |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | no disponible (implementacion PyTorch propia; no usa AutoModel de Transformers) |

Especificaciones adicionales de arquitectura:

| Componente | Valor |
|---|---|
| Vocabulario | 1.024 tokens (BPE) |
| Dimension de embedding | 320 |
| Capas del decoder | 6 |
| Cabezas de atencion | 5 |
| Dimension por cabeza | 64 |
| Dimension oculta FFN | 1.280 |
| Codificacion posicional | RoPE |
| Normalizacion | pre-RMSNorm |
| FFN | SwiGLU |
| Weight tying | activado |
| Objetivo de entrenamiento | prediccion del siguiente token |

## Arquitectura y entrenamiento

FrankLM-V1-10M es un Transformer decoder-only con atencion causal multi-cabeza, embeddings posicionales rotatorios (RoPE), pre-RMSNorm, FFN con activacion SwiGLU y weight tying entre la matriz de embedding y la cabeza de salida. La implementacion es propia en PyTorch, no basada en la interfaz estandar AutoModel de Hugging Face Transformers, lo que implica que la carga del modelo requiere el codigo del repositorio.

El preentrenamiento se realizo desde cero, sin inicializar con pesos preentrenados. El corpus consta de 100.000 historias de entrenamiento y 1.000 de validacion, empaquetadas en 231.173 secuencias, con 29.590.144 posiciones de token por epoca, durante 5 epocas con el optimizador AdamW y planificacion de tasa de aprendizaje (36.125 actualizaciones). La mejor epoca fue la quinta, con entropia cruzada de validacion de 1,460785 y perplejidad de 4,3093 (partiendo de aproximadamente 5,64). El autor senala que la brecha de generalizacion aumento en las ultimas epocas, indicando riesgo de sobreajuste. No se documenta RLHF, DPO ni ajuste por instrucciones.

## Capacidades

- Generacion de texto autoregresiva en ingles, limitada a continuaciones de estilo cuento.
- Estrategias de decodificacion: greedy, temperatura, top-k y top-p.
- Capacidad de modelado del lenguaje basica (prediccion del siguiente token) sobre dominios narrativos simples.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de capacidades de agente ni razonamiento multi-paso.
- Multilingue: no; solo ingles.
- No dispone de modo thinking, vision ni audio.
- No ha recibido ajuste por instrucciones ni alineamiento de seguridad.

## Casos de uso

- Docencia sobre arquitectura Transformer: el modelo y su codigo permiten recorrer paso a paso atencion causal, RoPE, RMSNorm y SwiGLU en un caso de 10M de parametros que se ejecuta en CPU.
- Reproduccion de experimentos de preentrenamiento: util para validar pipelines de tokenizacion BPE, empaquetado de secuencias y evaluacion de perplejidad en un entorno controlado.
- Generacion de cuentos cortos de demostracion: con prompts como "Once upon a time," produce continuaciones narrativas simples, adecuadas para demos educativas, no para contenido publicable.
- Pruebas de infraestructura de inferencia: sirve como modelo minimo para validar scripts de recuperacion de checkpoints, verificacion de integridad SHA256 y generacion en Windows/CPU antes de escalar a modelos mayores.
- Base para experimentos de escalado: punto de partida para comparar curvas de aprendizaje y perplejidad al pasar a la version de 25M prevista en la hoja de ruta.
- Estudio de sobreajuste en modelos pequenos: la brecha creciente entre perdida de entrenamiento y validacion permite experimentar con regularizacion, early stopping y aumento de datos.
- Referencia para implementaciones "from scratch": comparar una implementacion propia frente a soluciones estandar de la industria en terminos de codigo y resultados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento reportados son metricas de entrenamiento y validacion:

| Metrica | Valor |
|---|---|
| Perplejidad de validacion (epoca 5) | 4,3093 |
| Entropia cruzada de validacion (epoca 5) | 1,460785 |
| Perplejidad de validacion inicial | ~5,64 |
| Epocas de entrenamiento | 5 |
| Actualizaciones del optimizador | 36.125 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (unos 40 MB para 10,16M de parametros en fp32); cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se requiere GPU; el autor documenta recuperacion y generacion en CPU bajo Windows. Cualquier GPU consumer (por ejemplo, GTX 1060 o superior) es mas que suficiente.
- Cabe en GPU consumer: si, en practicamente todas.
- Opciones de despliegue: scripts PyTorch propios del repositorio (`07_inference/...`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; dado el tamano y el contexto de 128 tokens, se espera una latencia muy baja incluso en CPU.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones publicadas con otros modelos en la informacion proporcionada. A modo orientativo estructural, se puede contrastar con otros modelos minimos de la misma categoria:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| FrankLM-V1-10M | 10,16M | 128 | no disponible | Hugging Face (repo propio, 0 descargas) |
| GPT-2 small | 124M | 1.024 | MIT | Hugging Face (Transformers) |
| TinyStories-1M | ~1M | 512 | no disponible en esta ficha | Hugging Face |
| SmolLM-135M | 135M | 2.048 | Apache 2.0 | Hugging Face |

Los datos de los modelos alternativos son orientativos y no proceden de la informacion proporcionada; no se han verificado en esta ficha. No se dispone de comparaciones de rendimiento.

## Limitaciones y advertencias

- Capacidades muy limitadas por el numero de parametros (10M), el corpus (cuentos), el vocabulario (1.024 tokens) y el contexto (128 tokens).
- El texto generado puede contener repeticiones, incoherencias, frases incompletas o informacion inexacta.
- No ha pasado ajuste por instrucciones ni alineamiento de seguridad, ni evaluacion de seguridad de grado produccion; no es apto para decisiones de alto riesgo ni uso en produccion.
- Solo soporta ingles.
- Riesgo de sobreajuste documentado por el propio autor (brecha de generalizacion creciente en las ultimas epocas).
- Licencia no disponible: no se puede confirmar el uso comercial; conviene contactar con el autor antes de cualquier uso fuera de investigacion.
- Requiere el codigo propio del repositorio para cargar el modelo; no es compatible con la interfaz AutoModel de Transformers.
- Sesgos conocidos: no documentados, pero al entrenarse solo con historias en ingles puede reflejar sesgos del corpus narrativo.
- Repositorio con 0 descargas y 0 likes: ecosistema minimo, sin validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jxc518/FrankLM-V1-10M
- Repositorio del proyecto (scripts de entrenamiento e inferencia): incluido en el propio repositorio de Hugging Face del modelo
- Hoja de ruta FrankLM (descrita en la model card): FrankLM-V1-25M, FrankLM-V2, FrankLM-V3, FrankLM-V4, FrankLM-V5, FrankLM-V6
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
