# JimmyJamJr/qwen3-1.7b-deeprd-curriculum-native17b-L16

## Resumen

El modelo `JimmyJamJr/qwen3-1.7b-deeprd-curriculum-native17b-L16` es un ajuste fino completo del modelo base `Qwen/Qwen3-1.7B` realizado por el usuario JimmyJamJr. Se trata de un experimento de investigación centrado en entrenamiento curricular sobre tareas de deducción sintética generadas con una versión modificada del generador DeepRD, donde el modelo debe predecir el siguiente paso de una prueba lógica a partir de reglas sobre atributos ficticios.

El ajuste emplea un currículo de "lookahead" con tamaño de paso 8, guardando el checkpoint al completar la etapa L = 16 (paso 1.600). Aproximadamente el 90 % de los ejemplos de entrenamiento son de solo respuesta (bloque think vacío), un 10 % incluyen trazas de razonamiento del propio modelo sin filtrar por corrección, y un 3 % provienen de `allenai/Dolci-Think-SFT`. El modelo tiene 1.720.574.976 parámetros y un tamaño de repositorio de 3,5 GB.

Es relevante como caso de estudio de currículos de lookahead aplicados a razonamiento deductivo de múltiples pasos sobre modelos pequeños, aunque su uso práctico en producción es limitado: no tiene licencia declarada, no especifica idiomas soportados y está orientado a una tarea muy concreta de predicción del siguiente paso en pruebas lógicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-1.7B) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3-1.7B |
| Libreria | transformers |
| Tamano del repositorio | 3,5 GB |
| Seed de entrenamiento | 1234 |
| Learning rate | 5e-5 (constante, AdamW, bf16) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura de `Qwen/Qwen3-1.7B`, un transformer decoder-only de 1,72 mil millones de parámetros. El autor realiza un ajuste fino completo (full fine-tuning) con AdamW, learning rate constante de 5e-5 y precisión bf16, sin indicación de uso de LoRA ni de cuantización durante el entrenamiento.

La innovación principal es el currículo sobre "lookahead": la etapa k entrena con problemas cuyo lookahead se muestrea uniformemente hasta L_k = 8k, y el modelo avanza a la siguiente etapa cuando su precisión reciente de exact-match en entrenamiento es suficientemente alta. El checkpoint publicado corresponde a la etapa L = 16 completada en el paso 1.600. La tarea es predicción del siguiente paso en pruebas deductivas sintéticas generadas con un generador DeepRD modificado: cada prompt lista reglas sobre atributos ficticios, un hecho inicial y un objetivo, seguido de un "proof opener", y el modelo debe emitir el siguiente atributo válido. La composición del dataset de entrenamiento es aproximadamente 90 % ejemplos de solo respuesta (bloque think vacío), 10 % con trazas de razonamiento del modelo sin entrenar y sin filtrar por corrección, y 3 % de `allenai/Dolci-Think-SFT`. Las entradas se envuelven en la plantilla de chat de Qwen3 con `enable_thinking=False` para la evaluación de respuesta directa.

## Capacidades

- Generación de texto en formato conversacional (pipeline `text-generation`, tag `conversational`).
- Predicción del siguiente paso en pruebas deductivas sintéticas sobre reglas y atributos ficticios (tarea principal de entrenamiento).
- Razonamiento deductivo de múltiples pasos limitado al dominio de la tarea DeepRD.
- Soporte de plantilla de chat de Qwen3 con modo sin razonamiento explícito (`enable_thinking=False`).
- Capacidad de emitir etiquetas think en algunos ejemplos de entrenamiento (bloques think), aunque la mayoría de ejemplos son de solo respuesta.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni capacidades multilingües específicas.

## Casos de uso

- Investigación sobre currículos de entrenamiento: el modelo sirve como checkpoint intermedio (etapa L = 16) para estudiar cómo escala la precisión de exact-match en función del lookahead máximo entrenado, comparando con checkpoints de etapas anteriores o posteriores del mismo currículo.
- Evaluación de razonamiento deductivo sintético: permite medir la capacidad de un modelo de 1,7B para resolver problemas de deducción con lookahead controlado (hasta 16 pasos) sobre reglas ficticias, usando decodificación greedy y comparación exact-match del primer token del continuation.
- Estudio de "answer-only" frente a trazas de razonamiento: al mezclar un 90 % de ejemplos sin bloque think y un 10 % con trazas del modelo sin entrenar, el checkpoint permite analizar el efecto de trazas no filtradas por corrección en el rendimiento final.
- Base para ajustes posteriores en dominios lógicos: al estar ajustado sobre la plantilla de chat de Qwen3, puede servir como punto de partida para fine-tuning adicional en tareas de demostración formal o sistemas expertos basados en reglas.
- Banco de pruebas de decodificación: útil para probar esquemas de evaluación greedy frente a muestreo en tareas de continuación determinista donde la respuesta es un único atributo.
- Reproducción de experimentos: con seed 1234, learning rate 5e-5 y currículo documentado, el checkpoint permite reproducir y comparar resultados de currículos de lookahead en modelos pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente describe la metodología de evaluación (decodificación greedy, comparación del primer token delimitado por espacio o puntuación con el atributo gold, insensible a mayúsculas) sin reportar cifras concretas de exact-match ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 3,5-4 GB para los pesos (1,72B parámetros × 2 bytes) más overhead de KV cache y activaciones; en la práctica, unos 4-5 GB.
- VRAM estimada en cuantización de 8 bits: alrededor de 2 GB de pesos; en 4 bits (si se generan cuantizaciones GGUF/AWQ), aproximadamente 1-1,5 GB.
- GPU recomendadas: cualquier GPU consumer con 6 GB o más de VRAM (RTX 3060, RTX 4060, RTX 4070, RTX 4090) es suficiente en bf16; en GPUs de datacenter (A100, H100) sobra capacidad y se puede aumentar el batch.
- Cabe en GPU consumer: sí, en RTX 3060 6 GB o superiores en bf16; en GPUs con 4 GB solo con cuantización de 4 bits.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles (tag `endpoints_compatible`); llama.cpp/Ollama requerirían conversión a GGUF no publicada por el autor.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| JimmyJamJr/qwen3-1.7b-deeprd-curriculum-native17b-L16 | 1,72B | no disponible | no disponible | Hugging Face (30 descargas, 0 likes) | Ajuste curricular sobre tarea DeepRD sintética |
| Qwen/Qwen3-1.7B | 1,72B | no disponible en esta ficha | no disponible en esta ficha | Hugging Face (modelo base oficial) | Modelo base generalista; el ajuste parte de él |
| Modelos de 1-2B de propósito general (p. ej. familia Qwen3 o Llama 3.2 1B) | ~1-2B | variable | variable | Hugging Face | No disponibles datos comparativos en la información proporcionada |

No se dispone de datos de benchmarks del modelo ajustado que permitan una comparación cuantitativa con alternativas; la comparativa se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Licencia no disponible: no se especifica licencia, lo que impide determinar si el uso comercial está permitido; conviene consultar con el autor antes de cualquier uso en producción.
- Idiomas no disponibles: no se declaran idiomas soportados; el entrenamiento se centra en prompts en inglés sobre atributos ficticios.
- Tarea muy específica: el ajuste está orientado a predicción del siguiente paso en pruebas DeepRD sintéticas; su rendimiento fuera de ese dominio no está documentado y probablemente sea inferior al del modelo base Qwen3-1.7B.
- Trazas de razonamiento sin filtrar: el 10 % de ejemplos con bloque think provienen del modelo sin entrenar y no están filtrados por corrección, lo que puede introducir ruido en el comportamiento de razonamiento.
- Riesgo de alucinación: como cualquier modelo de 1,7B, puede generar atributos o pasos de prueba inválidos; la evaluación se limita a exact-match del primer token.
- Contexto no documentado: no se indica la longitud de contexto efectiva del ajuste ni si se modificó respecto al modelo base.
- Popularidad mínima: 30 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación por la comunidad.
- Sin benchmarks publicados: no hay cifras de exact-match ni comparaciones que permitan evaluar su calidad objetivamente.
- Checkpoint intermedio: corresponde a la etapa L = 16 de un currículo; no es necesariamente el mejor punto del entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/JimmyJamJr/qwen3-1.7b-deeprd-curriculum-native17b-L16
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset mencionado en la model card: `allenai/Dolci-Think-SFT` (no se proporciona URL directa en la información disponible)
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.
