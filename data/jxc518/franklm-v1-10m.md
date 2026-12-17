# Jxc518/FrankLM-V1-10M

## Resumen

FrankLM-V1-10M es un modelo de lenguaje causal de tipo decoder-only desarrollado desde cero por Jingru (Frank) Chen (usuario Jxc518) en PyTorch, con aproximadamente 10,16 millones de parametros entrenables. Forma parte del proyecto FrankLM, cuyo objetivo declarado es demostrar el ciclo completo de desarrollo de un modelo fundacional: construccion de tokenizer BPE propio, implementacion del Transformer, preentrenamiento, evaluacion, generacion de texto y publicacion reproducible.

El modelo emplea una arquitectura Transformer decoder-only con RoPE, Pre-RMSNorm y SwiGLU, con un vocabulario muy reducido de 1.024 tokens y una longitud de contexto de solo 128 tokens. Fue preentrenado sobre 100.000 historias (con 1.000 de validacion) durante 5 epocas, alcanzando una perplejidad de validacion de 4,3093.

Su relevancia es fundamentalmente educativa y de investigacion: sirve como referencia reproducible para entender el entrenamiento de modelos de lenguaje a pequena escala, no como un modelo para aplicaciones en produccion. No dispone de licencia publicada ni de ajuste por instrucciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal |
| Parametros totales | 10.162.240 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (checkpoint nativo, no Transformers) |

Especificaciones adicionales de arquitectura:

| Componente | Valor |
|---|---|
| Tamano de vocabulario | 1.024 |
| Tokenizer | BPE (propio) |
| Dimension de embedding | 320 |
| Capas decoder | 6 |
| Cabezas de atencion | 5 |
| Dimension por cabeza | 64 |
| Dimension oculta FFN | 1.280 |
| Codificacion posicional | RoPE |
| Normalizacion | Pre-RMSNorm |
| Red feed-forward | SwiGLU |
| Atencion | Multi-Head Causal Self-Attention |
| Weight tying | Activado |
| Objetivo de entrenamiento | Next-Token Prediction |
| Framework | PyTorch |

## Arquitectura y entrenamiento

El modelo es un Transformer decoder-only clasico con atencion causal multi-cabeza, embeddings posicionales rotatorios (RoPE), normalizacion Pre-RMSNorm, capas feed-forward SwiGLU, conexiones residuales y weight tying entre la matriz de embedding y la proyeccion de salida. La dimension de embedding es 320, con 6 capas, 5 cabezas de atencion de 64 dimensiones cada una y una dimension oculta de FFN de 1.280. El tokenizer es un BPE entrenado especificamente para el proyecto con un vocabulario de solo 1.024 tokens.

El preentrenamiento se realizo desde cero, sin inicializar con pesos de ningun modelo existente. El corpus consistio en 100.000 historias de entrenamiento y 1.000 de validacion, empaquetadas en 231.173 secuencias, con 29.590.144 slots de tokens por epoca. Se entrenaron 5 epocas con el optimizador AdamW (36.125 actualizaciones) y programacion de learning rate. La mejor epoca fue la 5, con una entropia cruzada de validacion de 1,460785 y una perplejidad de 4,3093. La perplejidad de validacion bajo de aproximadamente 5,64 a 4,31 a lo largo del entrenamiento. El autor senala que la brecha de generalizacion aumento en las ultimas epocas, lo que indica un riesgo potencial de sobreajuste. No se aplico RLHF, DPO ni ajuste por instrucciones.

## Capacidades

- Generacion de texto autoregresiva en ingles, con decodificacion greedy, temperatura, top-k y top-p.
- Continuacion de historias cortas en ingles (el ejemplo de la model card corresponde a una narrativa infantil sencilla).
- Capacidad muy limitada de coherencia a corto plazo, restringida por el contexto de 128 tokens y el vocabulario de 1.024 tokens.
- No dispone de tool calling ni function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso.
- No dispone de modo de razonamiento (thinking mode), vision, audio ni otras modalidades.
- Soporte multilingue: solo ingles.

## Casos de uso

- Docencia y aprendizaje de arquitecturas Transformer: el codigo de entrenamiento e inferencia permite a estudiantes y desarrolladores reproducir paso a paso la implementacion de RoPE, RMSNorm, SwiGLU y atencion causal en PyTorch sin depender de librerias de alto nivel.
- Investigacion sobre escalado de vocabulario: con un vocabulario de 1.024 tokens, el modelo es util para estudiar el efecto del tamano del tokenizer en perplejidad y calidad de generacion a escala de 10 millones de parametros.
- Experimentos de sobreajuste y regularizacion: las curvas de entrenamiento y la brecha de generalizacion documentadas permiten analizar el comportamiento de modelos pequenos con corpus limitados y 5 epocas de entrenamiento.
- Validacion de pipelines de entrenamiento desde cero: el proyecto incluye verificacion de integridad SHA256 de checkpoints, recuperacion de checkpoints y recuperacion independiente en Windows CPU, lo que sirve como plantilla de ingenieria reproducible.
- Generacion de texto de demostracion en entornos con recursos minimos: al tratarse de un modelo de 10 millones de parametros, puede ejecutarse en CPU para pruebas de inferencia y verificacion de tuberias de generacion (greedy, top-k, top-p).
- Base para proyectos de ajuste fino educativo: al ser un checkpoint PyTorch propio y pequeno, es adecuado como punto de partida para practicar SFT o LoRA en entornos academicos, aunque el autor no lo recomienda para produccion.
- Evaluacion humana de historias generadas: el proyecto incluye evaluacion humana de las historias producidas, util como ejercicio de metodologia de evaluacion cualitativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento son las metricas de validacion del preentrenamiento:

| Metrica | Valor |
|---|---|
| Entropia cruzada de validacion (mejor epoca) | 1,460785 |
| Perplejidad de validacion (mejor epoca) | 4,3093 |
| Perplejidad de validacion inicial | ~5,64 |
| Epoca seleccionada | 5 |
| Actualizaciones del optimizador | 36.125 |

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 10,16 millones de parametros, los pesos en precision completa (FP32) ocupan aproximadamente 40 MB; en FP16 aproximadamente 20 MB. No se han publicado datos de cuantizacion.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no se requiere A100, H100 ni similar. El autor documento recuperacion y generacion independiente en Windows CPU.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) con un uso de memoria despreciable; tambien funciona en CPU.
- Opciones de despliegue: el modelo usa una implementacion PyTorch personalizada, no la interfaz AutoModel de Hugging Face Transformers. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI. El despliegue se realiza ejecutando los scripts del repositorio (`07_inference/FrankLM_10M_V1_11A02_model_recovery.py` para verificacion y `07_inference/FrankLM_10M_V1_11B01_greedy_generation.py` para generacion).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la informacion proporcionada. Como referencia estructural, el modelo se situa en la categoria de modelos de lenguaje de ~10 millones de parametros entrenados desde cero con fines educativos; no se han encontrado en la informacion disponible modelos comparables con metricas publicadas para contrastar.

| Modelo | Parametros | Contexto | Perplejidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FrankLM-V1-10M | 10,16 M | 128 tokens | 4,3093 (validacion) | no disponible | Hugging Face (Jxc518/FrankLM-V1-10M) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: el modelo se entreno sobre 100.000 historias de origen no detallado; pueden existir sesgos derivados del corpus, aunque no se documentan evaluaciones de sesgo.
- Riesgo de alucinacion: alto en terminos relativos, dado el tamano del modelo, el vocabulario de 1.024 tokens y el contexto de 128 tokens. El autor advierte explicitamente de repeticiones, inconsistencias, frases incompletas e informacion inexacta.
- Limitaciones de contexto e idioma: contexto maximo de 128 tokens (muy corto para casi cualquier tarea practica) y soporte exclusivo de ingles.
- Restricciones de licencia: no se ha publicado licencia, por lo que el uso comercial queda sin autorizacion explicita y debe considerarse no permitido hasta que el autor la defina.
- Caveats para produccion: el modelo no ha recibido ajuste por instrucciones, alineamiento de seguridad ni evaluacion de seguridad de grado produccion. El autor indica explicitamente que no esta destinado a la toma de decisiones de alto riesgo ni a uso en produccion.
- Compatibilidad: no usa la interfaz estandar de Hugging Face Transformers, lo que limita la integracion con herramientas del ecosistema (vLLM, TGI, Ollama, etc.).
- Sobreajuste: el propio autor senala un aumento de la brecha de generalizacion en las ultimas epocas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jxc518/FrankLM-V1-10M
- Contacto del autor: chen.jingru@gmail.com
- No se han encontrado en la informacion disponible otros enlaces (paper, blog, repositorio de codigo o demos) distintos de la pagina del modelo en Hugging Face.
