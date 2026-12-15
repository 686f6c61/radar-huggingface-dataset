# alphaedge-ai/gemma-3-1b-it-bel-32768

## Resumen

`alphaedge-ai/gemma-3-1b-it-bel-32768` es un derivado "trimmed" (podado) de `google/gemma-3-1b-it`, publicado por el usuario alphaedge-ai, optimizado específicamente para bielorruso (código de idioma `be`). La tecnica de trimming consiste en reducir el vocabulario del tokenizador original (de 262.144 a 32.768 tokens) eliminando los tokens poco frecuentes en el idioma objetivo, lo que reduce el numero total de parametros del modelo en un 26,43% (de 999.885.952 a 735.644.800) y disminuye notablemente su huella de memoria.

El modelo mantiene la arquitectura y el comportamiento conversacional del Gemma 3 1B instruct original, pero con un tokenizador y una matriz de embeddings/head de salida recortados. Es relevante para despliegues en entornos con recursos limitados o para servir exclusivamente contenido en bielorruso, donde el ahorro de memoria y el mayor aprovechamiento de la ventana de contexto (32.768 tokens) compensan la perdida de cobertura multilingue.

La ficha se basa en la informacion disponible en el Hub y en la model card; no se han publicado benchmarks especificos para esta variante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 3, `gemma3_text`) |
| Parametros totales | 735.644.800 (frente a 999.885.952 del original) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (segun el nombre del modelo) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; al ser safetensors, admite cuantizacion estandar via transformers/bitsandbytes/GGUF si se convierte |
| Idiomas soportados | bielorruso (`be`) |
| Licencia | Gemma Terms of Use (`license: gemma`) |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-3-1b-it`, un transformer decoder-only de la familia Gemma 3 con 1.000 millones de parametros aproximados y ventana de contexto de 32.768 tokens. Sobre esa base se aplica la tecnica de trimming descrita en el blog de Hugging Face "Introduction to Trimming": se analiza el vocabulario del tokenizador original (262.144 tokens) frente a un corpus del idioma objetivo y se eliminan los tokens que no aparecen o son muy raros en bielorruso, reduciendo el vocabulario a 32.768 tokens (una reduccion del 87,50%).

El corpus de minado utilizado es `lbourdois/fineweb-2-trimming`, con 200.000 textos empleados para determinar que tokens conservar. Al recortar el vocabulario se eliminan filas de la matriz de embeddings de entrada y de la head de salida, lo que explica la reduccion del 26,43% en parametros. No se indica que se haya realizado un reentrenamiento adicional ni ajuste fino posterior al trimming; el modelo conserva los pesos del Gemma 3 1B instruct original en las dimensiones restantes. El proceso de trimming no modifica la arquitectura del transformer ni el mecanismo de atencion, solo el espacio de tokens.

## Capacidades

- Generacion de texto conversacional en bielorruso, con plantilla de chat (`apply_chat_template`) heredada del Gemma 3 instruct.
- Razonamiento y respuesta a instrucciones en bielorruso, heredados del modelo instruct base.
- Ventana de contexto de 32.768 tokens, adecuada para documentos largos en bielorruso.
- Capacidad multilingue muy limitada: al eliminar tokens de otros idiomas, el rendimiento fuera del bielorruso puede degradarse seriamente.
- Soporte de tool calling y function calling: no confirmado explicitamente en la model card; depende de las capacidades del Gemma 3 1B instruct base.
- Capacidades de agente y razonamiento multi-paso: no documentadas en la informacion disponible.
- Capacidades de vision o audio: no disponibles (el modelo es `gemma3_text`, solo texto).

## Casos de uso

- Generacion de texto en bielorruso en produccion: el modelo ofrece la misma calidad conversacional que Gemma 3 1B instruct en ese idioma con un 26% menos de parametros, ideal para servir contenido en bielorruso con menor uso de memoria.
- Despliegue en dispositivos con recursos limitados: al reducirse el tamano a 1,5 GB en safetensors (frente a ~2 GB del original), cabe comodamente en GPUs de consumo y en entornos edge, permitiendo inferencia local en bielorruso.
- Procesamiento de documentos largos en bielorruso: la ventana de 32.768 tokens permite resumir, extraer informacion o responder preguntas sobre articulos, contratos o informes extensos en ese idioma.
- Chatbots de atencion al cliente en bielorruso: con la plantilla de chat integrada, puede gestionar conversaciones multi-turno en ese idioma con latencia baja gracias al tamano reducido del modelo.
- Clasificacion y etiquetado de texto en bielorruso: el modelo puede utilizarse como base para tareas de extraccion de informacion o categorizacion en corpus bielorrusos, con menor coste de inferencia.
- Educacion y generacion asistida en bielorruso: util para redactar, traducir o explicar contenidos en ese idioma en entornos con hardware modesto.
- Prototipado rapido de aplicaciones NLP en bielorruso: al ser compatible con `transformers` y `text-generation-inference`, se integra facilmente en pipelines de experimentacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2 GB en precision fp16/bf16 (735 M de parametros); en cuantizacion a 8 bits, ~0,8 GB; a 4 bits, ~0,4-0,5 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; funciona en GPUs de consumo como RTX 3060, RTX 4060, RTX 4090, y en GPUs de datacenter como A100 o H100 sin aprovechar su capacidad.
- Cabe en consumer GPU: si, en practicamente cualquier GPU moderna con 4 GB o mas, e incluso en CPU con cuantizacion.
- Opciones de despliegue: `transformers` (soporte oficial), `text-generation-inference` (tag `text-generation-inference`), y potencialmente llama.cpp/Ollama si se convierte a GGUF (no publicado en el Hub).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/gemma-3-1b-it-bel-32768` | 735,6 M | 32.768 | bielorruso | Gemma Terms of Use | Hugging Face |
| `google/gemma-3-1b-it` | 999,9 M | 32.768 | multilingue | Gemma Terms of Use | Hugging Face |
| Otras variantes trimmed de Gemma 3 1B (por idioma) | ~735 M | 32.768 | idioma especifico | Gemma Terms of Use | Hugging Face (segun autor) |

La comparativa principal es frente al modelo original: el derivado trimmed reduce parametros un 26,43% y vocabulario un 87,50%, a costa de perder cobertura multilingue. No se dispone de datos de rendimiento comparativo en benchmarks.

## Limitaciones y advertencias

- Rendimiento degradado fuera del bielorruso: los tokens de otros idiomas fueron eliminados del vocabulario, por lo que el modelo puede fallar o producir resultados pobres en castellano, ingles u otros idiomas.
- Riesgo de alucinacion: como todo modelo de 1B parametros, puede generar contenido incorrecto o inventado, especialmente en tareas de conocimiento factual.
- Sesgos: hereda los sesgos del Gemma 3 1B instruct original; no se ha realizado una evaluacion especifica de sesgos en la variante trimmed.
- Licencia: uso sujeto a los Gemma Terms of Use; es necesario revisar las restricciones de uso comercial y las obligaciones de atribucion. El modelo no esta afiliado ni respaldado por Google.
- Caveat de produccion: el proceso de trimming puede afectar a la tokenizacion de caracteres especiales o simbolos poco frecuentes en bielorruso; conviene validar el tokenizador en el dominio de aplicacion antes de desplegar.
- No se han publicado benchmarks ni evaluaciones de calidad especificas para esta variante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-1b-it-bel-32768
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Blog "Introduction to Trimming": https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Paper Gemma 3 Technical Report: https://arxiv.org/abs/2503.19786
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
