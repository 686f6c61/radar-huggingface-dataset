# Abhi2129/niyam-qwen3-1.7b-onnx

## Resumen

Niyam es un ajuste fino de Qwen/Qwen3-1.7B orientado a responder preguntas sobre las Master Directions del Banco de la Reserva de la India (RBI) con citas explícitas a los párrafos recuperados. Lo publica el usuario Abhi2129 y se distribuye en formato ONNX cuantizado en q4f16, pensado para ejecutarse íntegramente en el navegador mediante transformers.js y WebGPU, con un tamaño de repositorio de 1,4 GB.

El problema que resuelve es acotado pero técnicamente interesante: obligar a un modelo de 1,7B a mantenerse fiel a un contexto documental numerado, citar la fuente con la notación [n] y rechazar de forma explícita las preguntas fuera de alcance con la frase exacta "Not found in the provided RBI directions.". El ajuste se hizo con LoRA de rango 16 sobre el 1,0 % de los parámetros, con 336 ejemplos sintéticos verificados construidos a partir de 70 Master Directions del RBI.

Es relevante ahora porque muestra un patrón reutilizable: adaptación ligera de un modelo pequeño, exportación a ONNX con bloques de pesos de 4 bits (MatMulNBits, bloque de 32) y activaciones en fp16, y despliegue en cliente sin servidor. El contexto base de Qwen3-1.7B es de 32 768 tokens, aunque la ficha del proyecto no documenta el contexto efectivo empleado en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de Qwen3 (modelo base Qwen/Qwen3-1.7B) con adaptador LoRA fusionado |
| Parametros totales | 1,7 mil millones (modelo base Qwen3-1.7B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 32 768 tokens en el modelo base; contexto efectivo del ajuste no disponible |
| Tipos de cuantizacion | ONNX q4f16: bloques de pesos de 4 bits (MatMulNBits, tamano de bloque 32) con activaciones en fp16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (exportado para transformers.js); repo de 1,4 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B, un transformer denso decoder-only, y aplica un ajuste fino con LoRA de rango 16 sobre todas las proyecciones de atención y MLP, lo que representa aproximadamente el 1,0 % de los parámetros del modelo base. El entrenamiento se realizó en un Apple M5 con MLX, y el checkpoint final se seleccionó por pérdida de validación.

Los datos de entrenamiento consisten en 336 ejemplos sintéticos y verificados de pregunta-respuesta, elaborados a partir de 70 Master Directions del RBI. Cada ejemplo empareja una pregunta con los cinco párrafos recuperados de mayor relevancia y el objetivo es una respuesta corta que cita el párrafo como [n], o bien la negativa exacta cuando los pasajes no responden a la pregunta. No se documenta el uso de RLHF ni DPO. La exportación se realizó sobre el grafo de onnx-community/Qwen3-1.7B-ONNX sustituyendo todos los pesos por la versión cuantizada en 4 bits con activaciones fp16.

## Capacidades

- Generación de texto y respuesta a preguntas ancorada en contexto documental (RAG) con citas numéricas por párrafo.
- Rechazo explícito y consistente de preguntas fuera de alcance mediante una frase de negativa fija.
- Copia fiel de cifras y valores presentes en los pasajes citados (métrica evaluada en el proyecto).
- Diseñado para el modo sin razonamiento explícito: el proyecto recomienda `enable_thinking=False`.
- Ejecución en cliente vía transformers.js con WebGPU, sin backend servidor.
- No se documentan capacidades de tool calling, uso de agentes multi-paso, visión, audio ni multilingüismo más allá del inglés.

## Casos de uso

- Asistente normativo en navegador para consultas del cuerpo regulatorio del RBI: el modelo consume un prompt con sistema más pasajes numerados y devuelve respuestas breves con la referencia [n], ejecutándose en el cliente con WebGPU y sin exponer datos a un servidor.
- Chatbot de soporte para oficinas financieras que necesiten verificar una dirección concreta antes de operar: permite responder "según el párrafo [n]" y reduce el riesgo de invención normativa frente al modelo base (94,5 % de fidelidad frente a 83,0 % según la evaluación del autor).
- Módulo de negativa segura en pipelines de cumplimiento: con un 100 % de rechazo en preguntas fuera de alcance (frente al 85 % del base) en la evaluación publicada, resulta apto como filtro previo a la escalada a un revisor humano.
- Prototipos de demostración publicados como página estática: el repositorio incluye una demo en GitHub Pages que sirve de plantilla para desplegar un copiloto regulatorio sin infraestructura de inferencia.
- Extracción verificable de cifras regulatorias: el modelo copia exactamente el 89,7 % de los números en la evaluación, útil para tareas de consulta sobre umbrales y plazos que luego se validan contra el texto original.
- Educación y formación interna: con el mismo formato de prompt, puede explicar fragmentos de direcciones a partir de los pasajes recuperados y señalar la fuente exacta, como apoyo a la lectura guiada de documentación.

## Benchmarks y rendimiento

Evaluación retenida del autor con 174 preguntas (154 de direcciones no vistas en entrenamiento y 20 fuera de alcance), mismos pasajes recuperados para todos los sistemas y juez Qwen3-8B:

| Metrica | Base Qwen3-1.7B + RAG | Niyam + RAG |
|---|---|---|
| Respuestas correctas | 79,9 % | 84,7 % |
| Fidelidad a los pasajes citados | 83,0 % | 94,5 % |
| Rechazo de preguntas fuera de alcance | 85 % | 100 % |
| Numeros copiados exactamente | 86,2 % | 89,7 % |
| Falsos rechazos en preguntas respondibles | 0,6 % | 5,8 % |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generalistas en la informacion disponible.

## Requisitos de hardware

- Inferencia en cliente con la build ONNX q4f16: el proyecto la ejecuta en navegador con WebGPU; el repositorio ocupa 1,4 GB en disco, por lo que el peso descargado ronda esa cifra.
- No cabe con la build cuantizada en memoria de una GPU de consumo muy ajustada sin evaluar la memoria de WebGPU disponible; no se publican requisitos mínimos de VRAM en la información disponible.
- GPU de escritorio y portátiles compatibles con WebGPU (por ejemplo, integradas de generación reciente y dedicadas de NVIDIA, AMD o Apple Silicon con soporte WebGPU) son el objetivo declarado del formato.
- Opciones de despliegue documentadas: transformers.js en navegador (pipeline de `text-generation` con `dtype: "q4f16"` y `device: "webgpu"`). Para servidor no se documentan configuraciones de vLLM, llama.cpp, Ollama ni TGI; el formato ONNX es compatible con runtime ONNX en general.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Niyam (Qwen3-1.7B + LoRA, ONNX q4f16) | 1,7B | 32 768 (base) | RAG regulatorio con citas y negativa fija | Apache 2.0 | Hugging Face y demo en navegador |
| Qwen/Qwen3-1.7B | 1,7B | 32 768 | Modelo generalista multilingüe | Apache 2.0 | Hugging Face |
| onnx-community/Qwen3-1.7B-ONNX | 1,7B | 32 768 | Exportación ONNX del base | Apache 2.0 | Hugging Face |
| Modelos de 1-3B para RAG en dominio regulatorio | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita a los modelos citados en la información proporcionada; no se documentan alternativas con ajuste específico para el RBI.

## Limitaciones y advertencias

- No es asesoramiento legal: el propio autor advierte que las respuestas deben contrastarse con el texto citado del RBI.
- Solo soporta inglés; no se ha entrenado ni evaluado en otros idiomas.
- El ajuste se hizo con 336 ejemplos sintéticos: el dominio está acotado a las Master Directions del RBI y el rendimiento fuera de ese corpus no está caracterizado.
- Los falsos rechazos en preguntas respondibles suben del 0,6 % al 5,8 %, es decir, el modelo puede negarse a responder aunque los pasajes sí contengan la respuesta.
- Riesgo de alucinación no eliminado: la fidelidad a los pasajes es del 94,5 %, por lo que aproximadamente 1 de cada 20 respuestas presenta desviaciones respecto a la fuente.
- El formato de prompt (prompt de sistema más pasajes numerados) forma parte del funcionamiento del modelo; usarlo con otro formato puede degradar la calidad de las citas y de la negativa.
- El modo de razonamiento debe desactivarse (`enable_thinking=False`) según las instrucciones del proyecto.
- Repositorio con 0 descargas y 0 likes y creado el mismo día de la consulta: no hay evidencia pública de uso en producción ni validación independiente de la evaluación del autor.
- La evaluación usa Qwen3-8B como juez, lo que introduce el sesgo conocido de la evaluación asistida por modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Abhi2129/niyam-qwen3-1.7b-onnx
- Demo en navegador: https://abhinav73888.github.io/niyam-rbi-regulatory-copilot/
- Código, datos, prompts y evaluación completa: https://github.com/Abhinav73888/niyam-rbi-regulatory-copilot
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Grafo ONNX de referencia: https://huggingface.co/onnx-community/Qwen3-1.7B-ONNX
