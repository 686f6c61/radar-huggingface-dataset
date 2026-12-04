# indiejoseph/gaakzi-rewriter

## Resumen

gaakzi-rewriter es un adaptador LoRA de 4.022 millones de parámetros (aproximadamente 4B) especializado en la reescritura de texto en chino escrito (書面語) a cantonés escrito natural de Hong Kong. Lo desarrolla el usuario indiejoseph y se construye sobre el modelo base hon9kon9ize/Qwen3-4B-CV-KD, un Qwen3 de 4B ajustado para cantonés. No es un modelo generalista: es una herramienta de un solo propósito dentro de un pipeline de generación de páginas de una base de conocimiento (knowledge graph) en cantonés.

El problema que resuelve es concreto: el pipeline previo (parseo Clause-AST, inferencia sobre knowledge graph en Lean 4 y planificación de páginas) selecciona y ordena oraciones provenientes de Wikipedia, pero estas llegan en chino escrito. Este modelo se encarga únicamente del último paso, cambiar la forma de escribir (係, 嘅, 佢, 喺, 咗, 冇, 唔, 而家, 同埋) sin alterar hechos, números, fechas, nombres, marcas de fuente `[S3]`, enlaces `[[...]]`, fechas en negrita ni el texto dentro de 《》 y 「」.

Es relevante por su enfoque de destilación: los datos de entrenamiento provienen de las reescrituras de un modelo cantonés de 30B (canto-30b), filtradas por criterios de preservación de hechos, de modo que un modelo de 4B aprende a mantener la fidelidad factual y no solo el estilo. La licencia es Apache 2.0 y se distribuye tanto como adaptador PEFT como en GGUF cuantizado Q8_0, lo que facilita su despliegue en llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA (r=32, alpha 64) sobre proyecciones q, k, v, o, gate, up y down |
| Parametros totales | 4.022.468.096 (modelo base); adaptador LoRA de 264 MB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (configuración de servicio reportada en llama.cpp con 8 slots) |
| Tipos de cuantizacion | GGUF Q8_0 (4,3 GB); adaptador en safetensors (bfloat16 para el base) |
| Idiomas soportados | yue (cantonés), zh (chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT), GGUF (modelo fusionado Q8_0) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre hon9kon9ize/Qwen3-4B-CV-KD, un transformer decoder-only de la familia Qwen3 con 4B parámetros. El adaptador usa rango 32, alpha 64, dropout 0, y se aplica sobre las proyecciones q, k, v, o, gate, up y down. El entrenamiento consistió en 2 épocas, 930 pasos de optimizador con 32 filas por paso, tasa de aprendizaje máxima de 1,5e-4 con warm-up corto y decaimiento a cero, micro-lotes de 18.432 tokens con gradient checkpointing y compilación de bloques de atención y MLP. Se ejecutó en una porción MIG de una H800 (40 GB), con pico de 38,6 GB, unos 5.500 tokens/s y 92 minutos de duración.

Los datos de entrenamiento son 16.564 filas (14.879 de entrenamiento, 868 de desarrollo, 817 de test), divididas en dos tareas: reescritura de página completa (12.258 filas) y segunda pasada de frases individuales numeradas (4.306 filas). Las reescrituras provienen de canto-30b (el modelo cantonés de 30B del mismo autor), filtradas descartando aquellas en las que cambiaba el marcado, un número o un hecho, o en las que quedaba demasiado chino escrito. La partición se hizo por título de página para evitar fugas entre conjuntos. La entropía cruzada en desarrollo fue de 0,044 en filas de página y 0,124 en filas de segunda pasada.

## Capacidades

- Reescritura de estilo de chino escrito a cantonés escrito de Hong Kong, preservando hechos, cifras, fechas y nombres.
- Preservación de marcado estructurado: marcas de fuente `[S3]`, enlaces `[[...]]` (incluidos enlaces con alias `[[destino|texto]]`), fechas en negrita `**2019-06-01**`, encabezados `##` y viñetas `- `.
- Preservación del texto dentro de comillas de título 《》 y comillas 「」.
- Segunda pasada de cantonización frase a frase con formato numerado de entrada y salida (`N. frase`), manteniendo el número de líneas.
- Generación de texto conversacional (pipeline text-generation) con soporte de mensajes de usuario.
- No soporta tool calling, function calling, visión, audio ni modo de razonamiento extendido según la información disponible.
- Capacidad multilingüe limitada a yue y zh; no se documenta soporte de otros idiomas.

## Casos de uso

- Generación de páginas de una base de conocimiento en cantonés: el modelo se usa como último paso de un pipeline que compone páginas desde oraciones de Wikipedia; recibe el cuerpo de la página y devuelve solo el cuerpo reescrito, integrándose en un proceso por lotes (el autor lo ejecutó sobre 22.643 páginas).
- Localización de contenido enciclopédico: convertir artículos en chino escrito a registro cantonés para audiencias de Hong Kong sin tocar datos factuales, gracias a las reglas explícitas de preservación de números y fechas.
- Segunda pasada de control de calidad: cuando la primera reescritura deja frases en chino escrito, se envían esas frases numeradas al modelo con el segundo prompt para cantonizarlas una a una, manteniendo el número de líneas.
- Servicio multiusuario de bajo coste: con llama.cpp y 8 slots a 32k de contexto y ~6,9 GB de memoria, puede atender varias peticiones concurrentes de reescritura en una sola máquina.
- Edición asistida de wikis y glosarios: reescribir entradas manteniendo intactos enlaces internos `[[...]]` y marcas de referencia, lo que permite publicar directamente el resultado sin reparar el marcado.
- Prototipado e investigación sobre destilación: el adaptador y el `training_log.jsonl` (pérdida, tasa de aprendizaje, velocidad y memoria cada 10 pasos) sirven como caso de estudio de destilación de un modelo de 30B a uno de 4B para una tarea estilística acotada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de entrenamiento: entropía cruzada en desarrollo de 0,044 (filas de página) y 0,124 (filas de segunda pasada), y una comparación en 200 páginas retenidas que queda truncada en el texto proporcionado. No se inventan cifras adicionales.

## Requisitos de hardware

- VRAM estimada para inferencia: el GGUF Q8_0 ocupa 4,3 GB en disco; el autor reporta unos 6,9 GB de memoria en servicio con llama.cpp (8 slots, contexto de 32k).
- GPU recomendadas: el entrenamiento se hizo en una porción MIG de H800 de 40 GB; para inferencia basta una GPU con al menos 8 GB de VRAM para el GGUF Q8_0.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más (por ejemplo, RTX 3060 Ti, RTX 4060 Ti, RTX 4070) usando el GGUF Q8_0; con cuantizaciones menores cabría en GPUs de 6 GB, aunque no se publican esos ficheros.
- Opciones de despliegue: llama.cpp (`llama-server -m canto-4b-rw1-Q8_0.gguf -c 32768 -np 8 -ngl 99`) y Transformers con PEFT (`PeftModel.from_pretrained` sobre el base en bfloat16 con `device_map="auto"`).
- Latencia y throughput: el autor reporta ~5.500 tokens/s durante el entrenamiento en la H800, pero no se publican cifras de latencia o throughput de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gaakzi-rewriter | 4B (LoRA) | 32k | Reescritura zh→yue con preservación de marcado | Apache 2.0 | HF (adaptador + GGUF) |
| hon9kon9ize/Qwen3-4B-CV-KD (base) | 4B | no disponible | Modelo cantonés general | no disponible | HF |
| canto-30b (profesor) | 30B | no disponible | Modelo cantonés general | no disponible | no disponible |

No se dispone de datos de benchmarks que permitan comparar rendimiento entre estos modelos; la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Modelo de un solo propósito: no es un asistente general; fuera de la tarea de reescritura zh→yue su comportamiento no está caracterizado.
- Riesgo de alucinación: aunque el entrenamiento filtra reescrituras que alteran hechos, no hay garantía formal de preservación factual; el autor recomienda revisar el resultado en producción.
- Sesgos: los datos provienen de páginas de Wikipedia en chino sobre Hong Kong (personas, organizaciones, lugares, eventos), por lo que el estilo y el vocabulario reflejan ese dominio y pueden no generalizar a otros registros.
- Limitaciones de idioma: solo yue y zh; no se documenta comportamiento en otros idiomas.
- Restricciones de licencia: el modelo es Apache 2.0, pero los datos de origen (oraciones de Wikipedia) están bajo CC BY-SA 4.0; si se reutilizan los datos o las salidas debe tenerse en cuenta esa licencia. Las filas de entrenamiento no se publican.
- Dependencia del prompt: el modelo espera un formato muy concreto (instrucción, línea en blanco, `正文：` y cuerpo); desviarse de él puede degradar la salida.
- El contexto de 32k es una configuración de servicio reportada, no una especificación verificada del modelo base en esta ficha.
- La comparación en 200 páginas retenidas de la model card aparece truncada en la información disponible, por lo que no puede citarse completa.

## Enlaces

- Hugging Face: https://huggingface.co/indiejoseph/gaakzi-rewriter
- Modelo base: https://huggingface.co/hon9kon9ize/Qwen3-4B-CV-KD
