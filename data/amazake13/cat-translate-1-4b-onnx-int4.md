# amazake13/CAT-Translate-1.4b-onnx-int4

## Resumen

CAT-Translate-1.4b-onnx-int4 es una exportación no oficial del modelo de traducción japonés-inglés cyberagent/CAT-Translate-1.4b, empaquetada en formato ONNX con cuantización INT4 para su ejecución en CPU mediante la librería onnxruntime-genai. El autor de la exportación es amazake13, mientras que el modelo original fue desarrollado por CyberAgent AI Lab sobre la base de sarashina2.2 de SB Intuitions.

El modelo resuelve el problema de la traducción bidireccional japonés-inglés en entornos sin GPU, algo relevante para despliegues en servidores modestos, portátiles o dispositivos de borde donde no hay acelerador dedicado. La cuantización mixta (4 bits en la mayoría de capas lineales, 8 bits en las capas sensibles y la LM head, embeddings en float32) reduce el peso total a 1,73 GB, lo que permite mantener el modelo en memoria en máquinas con poca RAM.

La relevancia actual radica en que ofrece una alternativa práctica para pipelines de traducción de bajo coste y baja latencia sin dependencia de PyTorch ni CUDA. No obstante, al tratarse de una exportación comunitaria, el rendimiento difiere del original: en pruebas del propio autor, solo 3 de 12 frases cortas coinciden exactamente con la salida del modelo en transformers, con una similitud media de caracteres de 0,88.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de sarashina2.2 de SB Intuitions) |
| Parámetros totales | 1,4 mil millones (modelo base CAT-Translate-1.4b) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | INT4 con cuantización mixta: pesos 4 bits (bloque 32) en la mayoría de capas, 8 bits en LM head y capas sensibles, embeddings en float32, activaciones float32 |
| Idiomas soportados | japonés (ja), inglés (en) |
| Licencia | MIT |
| Formato de pesos | ONNX (model.onnx + model.onnx.data) para onnxruntime-genai |

## Arquitectura y entrenamiento

El modelo base CAT-Translate-1.4b es un transformer decoder-only de 1,4 mil millones de parámetros construido por CyberAgent sobre sarashina2.2 de SB Intuitions, especializado en traducción japonés-inglés y inglés-japonés. Los detalles concretos de entrenamiento del modelo original (número de tokens, composición del dataset, si hubo RLHF o DPO) no están incluidos en la información disponible de esta exportación; la model card remite a la ficha del modelo original para esos datos.

La exportación en sí no reentrena el modelo: aplica una cuantización k-quant mixta mediante el builder de onnxruntime-genai 0.20.0 (con onnxruntime 1.32.0, transformers 5.26.0 y torch 2.15.0 sobre CPU). El algoritmo `k_quant_mixed` usa pesos de 4 bits con tamaño de bloque 32, mantiene la LM head y las capas más sensibles en 8 bits (siguiendo el criterio de Q4_K_M de llama.cpp) y deja los embeddings en float32. Las activaciones permanecen en float32 y las multiplicaciones matriciales de 4 bits usan activaciones int8 en CPU con nivel de precisión 4. El flujo de exportación está definido en el archivo `.github/workflows/export-cat.yml` del repositorio amazake13/perapera.

## Capacidades

- Traducción bidireccional japonés a inglés e inglés a japonés.
- Generación de texto con decodificación greedy (el autor usa `do_sample=False`).
- Conversación de un solo turno mediante plantilla de chat `<|user|>{prompt}</s><|assistant|>` sin token BOS.
- Ejecución en CPU pura sin PyTorch ni CUDA, gracias a onnxruntime-genai.
- Tokenización compatible con el `tokenizer.json` original mediante la librería `tokenizers` (no con `og.Tokenizer`, que fragmenta en exceso).
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Traducción de documentación técnica japonés-inglés en servidores sin GPU: el modelo cabe en 1,73 GB y se ejecuta con onnxruntime-genai en CPU, por lo que puede integrarse en un contenedor ligero que traduzca ficheros Markdown o README de forma por lotes.
- Localización de interfaces y cadenas de aplicación: para traducir textos cortos de UI entre japonés e inglés con latencia de aproximadamente 0,7 segundos por frase en una CPU Mac M1, adecuado para preprocesar lotes de cadenas antes de la revisión humana.
- Atención al cliente en japonés e inglés: traducción de mensajes entrantes para agentes que no dominan uno de los dos idiomas, con la salvedad de que el modelo está pensado para traducción y no para diálogo multi-turno extenso.
- Procesamiento de correos y comunicaciones internas: traducción de hilos de correo japonés-inglés en un servicio interno desplegado en una máquina de oficina sin GPU.
- Investigación y prototipado en PLN: evaluación de pipelines de traducción de bajo coste o comparación de la calidad de la cuantización INT4 frente al modelo original en transformers.
- Despliegue en dispositivos de borde o entornos aislados: al no requerir PyTorch ni CUDA, el modelo puede ejecutarse en equipos con recursos limitados o en redes sin acceso a aceleradores.
- Generación de subtítulos o transcripciones bilingües: traducción de segmentos cortos de audio transcritos, siempre que se acepte la latencia de CPU y la calidad limitada del inglés a japonés.

## Benchmarks y rendimiento

Los únicos datos publicados por el autor de la exportación son los siguientes, medidos sobre FLEURS dev con 60 frases en cada dirección (pares emparejados por `sent_id`) y chrF de sacrebleu:

| Métrica | ja → en | en → ja |
|---|---|---|
| chrF | 53,71 | 38,29 |
| Segundos por frase (mediana, CPU Mac M1) | 0,75 | 0,67 |

Además, en una comparación cualitativa contra el modelo original en transformers sobre 12 frases conversacionales cortas (6 en cada dirección, decodificación greedy), los tokens de prompt coinciden en las 12, pero la salida INT4 coincide exactamente solo en 3 de las 12; el resto difiere en formulación, con una similitud media de caracteres de 0,88. El autor advierte que estos números no son comparables con los BLEU de la model card original, que proceden de otros conjuntos de test. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: no aplica, el modelo está diseñado para CPU. El tamaño en disco y en memoria es de 1,73 GB para los pesos ONNX.
- RAM estimada: al menos 2 GB libres para cargar el modelo y el tokenizador, más margen para el contexto de generación.
- GPU recomendadas: no aplica; la exportación es específica para CPU (`-e cpu`). El modelo original en transformers podría ejecutarse en GPU, pero esta exportación no está pensada para ello.
- Cabe en cualquier ordenador de consumo: el autor lo ha probado en una CPU Apple M1 con latencias de 0,67-0,75 segundos por frase.
- Opciones de despliegue: onnxruntime-genai (versión 0.20.0 o superior) con la librería `tokenizers` para la tokenización. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 0,67-0,75 segundos por frase en CPU M1 con decodificación greedy; el throughput en lote no está documentado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| CAT-Translate-1.4b-onnx-int4 (esta ficha) | 1,4 B | no disponible | ja, en | MIT | ONNX INT4, CPU con onnxruntime-genai |
| cyberagent/CAT-Translate-1.4b (original) | 1,4 B | no disponible | ja, en | MIT | safetensors, transformers (CPU/GPU) |
| Modelos de traducción ja-en de gran tamaño (p. ej. NLLB-200) | 600 M - 54 B según variante | hasta 512 tokens en muchas variantes | multilingüe | CC-BY-NC en varias variantes | PyTorch, CTranslate2, etc. |

La comparación con alternativas concretas no está disponible en la información proporcionada. El modelo original en transformers es la referencia directa más fiable, ya que comparte pesos y licencia; la diferencia principal es el formato y la pérdida de calidad introducida por la cuantización INT4.

## Limitaciones y advertencias

- Es una exportación no oficial y no está afiliada ni respaldada por CyberAgent.
- La cuantización INT4 degrada la calidad: solo 3 de 12 frases de prueba coinciden exactamente con el modelo original, con una similitud media de 0,88.
- El rendimiento en inglés a japonés es notablemente inferior al de japonés a inglés (chrF 38,29 frente a 53,71 en FLEURS dev).
- La tokenización debe hacerse con `tokenizers` y el `tokenizer.json` original; usar `og.Tokenizer` de onnxruntime-genai 0.20 o el `AutoTokenizer` de transformers 5.26 degrada gravemente la traducción.
- Solo soporta japonés e inglés; no se documenta soporte para otros idiomas.
- No se documentan sesgos específicos, pero al ser un modelo de traducción puede reproducir sesgos presentes en sus datos de entrenamiento.
- Riesgo de alucinación y de traducciones libres en frases largas o ambiguas; el autor recomienda decodificación greedy para mantener la fidelidad.
- La licencia MIT permite uso comercial, pero el usuario debe verificar la licencia del modelo base y de sarashina2.2 (también MIT según la model card).
- No se documenta la longitud de contexto soportada, lo que limita el diseño de pipelines con entradas largas.
- El modelo no está pensado para diálogo multi-turno ni para tareas de razonamiento general; su uso debe limitarse a traducción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/amazake13/CAT-Translate-1.4b-onnx-int4
- Modelo base original: https://huggingface.co/cyberagent/CAT-Translate-1.4b
- Repositorio del flujo de exportación: https://github.com/amazake13/perapera
- Documentación de onnxruntime-genai: https://onnxruntime.ai/docs/genai/
- Modelo sarashina2.2 de SB Intuitions (base del modelo original): no disponible en la información proporcionada
