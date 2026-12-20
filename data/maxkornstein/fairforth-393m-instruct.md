# maxkornstein/Fairforth-393M-Instruct

## Resumen

Fairforth-393M-Instruct es un modelo de lenguaje pequeno (SLM) en ingles, desarrollado por maxkornstein y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un transformer decoder-only de 393,274,843 parametros (426,829,248 segun los metadatos del Hub) entrenado desde cero en una unica maquina alquilada con 8 GPU RTX 5090 durante aproximadamente 44 horas. El checkpoint Instruct es el resultado de un ajuste fino sobre el checkpoint Base, que es el punto final del preentrenamiento.

El modelo destaca por ser un ejercicio de entrenamiento completamente desde cero, sin inicializacion desde otro modelo ni fusion de pesos, con una receta que combina datos web, matematicos y sinteticos. Su contexto es de 2,048 tokens, lo que lo situa en la gama baja de ventana de contexto, pero con un tokenizador BPE propio de 32,768 entradas que divide los numeros en digitos individuales, una decision orientada a mejorar el razonamiento aritmetico.

Es relevante ahora como referencia reproducible de entrenamiento de SLMs en hardware consumer de gama alta, y por sus resultados en tareas de aritmetica y comprension basica (HellaSwag, ARC, PIQA) que muestran el impacto de un ajuste fino corto sobre un modelo base de este tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only |
| Parametros totales | 393,274,843 (426,829,248 segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2,048 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con 28 capas, anchura 1024, 16 cabezas de atencion, feed-forward SwiGLU con dimension oculta 2816, posiciones rotatorias (RoPE), normalizacion RMS en queries y keys, residual de valores desde la primera capa y embeddings de entrada/salida compartidos (tied). El tokenizador es un BPE propio de 32,768 entradas entrenado sobre el texto de preentrenamiento, que divide los numeros en digitos individuales. Todo el codigo del modelo y del tokenizador vive en el repositorio, con `trust_remote_code=True` necesario para cargarlo.

El preentrenamiento consumio 120.4 mil millones de tokens para 48.17 mil millones de posiciones de entrenamiento, mediante una tecnica denominada Token-Superposition Training en la que cada posicion cubre seis tokens. La composicion de datos fue: ClimbMix (95.4B tokens, del 85% al 52% de las posiciones), FineMath (9.8B, 8-9%), UltraData-Math (9.9B, del 7% al 14%), Cosmopedia v2 (4.1B, del 0% al 20% en la segunda mitad) y problemas de palabras de OpenMathInstruct-2 y Orca-Math (1.26B, del 0% al 4-5% a partir del paso 46,935). El ajuste fino Instruct se realizo sobre el dataset OpenThink; no se detalla el numero de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto en ingles con contexto de 2,048 tokens.
- Razonamiento aritmetico basico: el modelo Base responde casi perfectamente a expresiones desnudas (`a + b =`), y el ajuste fino Instruct mejora sustancialmente los problemas de palabras con sumas y restas (ArithMark-3: 48.10 en Base frente a 71.60 en Instruct).
- Comprension de sentido comun y conocimiento general a nivel basico (HellaSwag, ARC-Easy, ARC-Challenge, PIQA).
- Tokenizacion digit a digit que facilita el calculo aritmetico.
- No se menciona soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Evaluacion comparativa de SLMs: el modelo sirve como referencia reproducible para estudiar el efecto de un ajuste fino corto sobre un checkpoint base en tareas de aritmetica y comprension, gracias a los resultados publicados con lm-eval 0.4.13 y ArithMark.
- Educacion y tutoria basica de matematicas: el checkpoint Instruct resuelve problemas de palabras de nivel escolar con sumas y restas (69.8% en un conjunto propio de 500 problemas), adecuado para prototipos de asistencia educativa en ingles.
- Investigacion sobre tokenizacion numerica: su tokenizador BPE que separa digitos permite estudiar el impacto de la tokenizacion en el rendimiento aritmetico de modelos pequenos.
- Despliegue en entornos con recursos muy limitados: con 393M parametros y contexto de 2,048 tokens, cabe en GPU consumer y en CPU, util para pruebas de inferencia local y pipelines de generacion de texto sencillos.
- Generacion de texto general en ingles: completado de texto, resumenes cortos y respuestas a preguntas simples dentro de la ventana de 2,048 tokens.
- Reproduccion de recetas de entrenamiento: el repositorio documenta la composicion de datos, la tecnica de Token-Superposition Training y el hardware usado (8x RTX 5090), lo que facilita replicar el proceso en proyectos de investigacion.
- Analisis de datos sinteticos: al estar entrenado parcialmente con Cosmopedia v2 y datos matematicos generados por LLM, puede usarse para estudiar el efecto de datos sinteticos en modelos pequenos.

## Benchmarks y rendimiento

Resultados publicados por el autor con lm-eval 0.4.13, zero-shot, float32, metrica `acc_norm` (ArithMark-2 ejecutado con bfloat16 en GPU):

| Tarea | Base | Instruct |
|---|---|---|
| HellaSwag | 54.28 | 56.94 |
| ARC-Easy | 63.76 | 71.38 |
| ARC-Challenge | 34.64 | 44.03 |
| PIQA | 73.56 | 73.94 |
| ArithMark-3 | 48.10 | 71.60 |
| ArithMark-2 | 67.92 | 73.28 |

En un conjunto propio de 500 problemas de palabras (solo evaluacion, nunca entrenado), Base obtuvo 46.8% e Instruct 69.8%. No se han publicado resultados de ArithMark-4 ni de otros benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 393M parametros en float32 los pesos ocupan aproximadamente 1.6 GB, y en bfloat16 aproximadamente 0.8 GB, mas la memoria del contexto de 2,048 tokens.
- GPU recomendadas: no se especifican; el entrenamiento se realizo en 8x RTX 5090. Para inferencia, cualquier GPU consumer con al menos 4 GB de VRAM deberia ser suficiente en precision reducida.
- Cabe en GPU consumer: si, previsiblemente en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: transformers con `trust_remote_code=True`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y no hay pesos GGUF publicados.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la informacion disponible. Como referencia de categoria, el modelo compite con SLMs de ~300-400M parametros como SmolLM2-360M o Qwen2.5-0.5B, pero no hay datos comparativos proporcionados por el autor.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Fairforth-393M-Instruct | 393M | 2,048 | Apache 2.0 | Hugging Face |
| SmolLM2-360M | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha |
| Qwen2.5-0.5B | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha |

## Limitaciones y advertencias

- Contexto muy limitado (2,048 tokens), insuficiente para tareas que requieran documentos largos o conversaciones extensas.
- Solo soporta ingles; no hay capacidades multilingues documentadas.
- Riesgo de alucinacion elevado por el tamano reducido del modelo y la ausencia de datos de RLHF/DPO documentados.
- El ajuste fino Instruct se realizo sobre OpenThink, pero no se detalla su composicion ni el numero de pasos, lo que limita la reproducibilidad del ajuste.
- El modelo Base esta practicamente al azar en problemas de palabras aritmeticos (ArithMark-3: 48.10), por lo que para uso practico en matematicas debe usarse el checkpoint Instruct.
- Se anadio datos de problemas de palabras a mitad del entrenamiento tras observar los scores en el paso 40,000, lo que introduce un sesgo de seleccion de datos documentado por el autor.
- Los datos sinteticos (Cosmopedia v2, parte de UltraData-Math, OpenMathInstruct-2 y Orca-Math) pueden introducir sesgos y errores heredados de los modelos generadores.
- Algunas fuentes de datos se releyeron parcialmente (hasta 1.4-1.5 pasadas en FineMath y UltraData-Math, y hasta 3 pasadas en problemas de palabras), lo que puede afectar la generalizacion.
- Requiere `trust_remote_code=True` para cargar el modelo, lo que implica ejecutar codigo del repositorio.
- No hay informacion sobre cuantizaciones disponibles ni sobre rendimiento en produccion.

## Enlaces

- Hugging Face (Instruct): https://huggingface.co/maxkornstein/Fairforth-393M-Instruct
- Hugging Face (Base): https://huggingface.co/maxkornstein/Fairforth-393M-Base
- Dataset karpathy/climbmix-400b-shuffle: https://huggingface.co/datasets/karpathy/climbmix-400b-shuffle
- Dataset HuggingFaceTB/finemath: https://huggingface.co/datasets/HuggingFaceTB/finemath
- Dataset openbmb/UltraData-Math: https://huggingface.co/datasets/openbmb/UltraData-Math
- Dataset HuggingFaceTB/smollm-corpus: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Dataset nvidia/OpenMathInstruct-2: https://huggingface.co/datasets/nvidia/OpenMathInstruct-2
- Dataset microsoft/orca-math-word-problems-200k: https://huggingface.co/datasets/microsoft/orca-math-word-problems-200k
