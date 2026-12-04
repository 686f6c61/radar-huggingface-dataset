# Clorua/SmolLM2-135M-Instruct

## Resumen

SmolLM2-135M-Instruct es la variante instruida del modelo de 135 millones de parametros de la familia SmolLM2, desarrollada por Hugging Face. El repositorio analizado, publicado por el usuario Clorua, es una redistribucion del checkpoint oficial `HuggingFaceTB/SmolLM2-135M-Instruct`, por lo que sus pesos y comportamiento corresponden al modelo original. Se trata de un transformer decoder compacto pensado para ejecutarse en dispositivo (on-device), navegador o CPU, con un equilibrio entre capacidades basicas de conversacion y un coste computacional minimo.

El modelo resuelve el problema de disponer de un asistente conversacional ligero que quepa en entornos con recursos muy limitados: moviles, navegadores mediante Transformers.js, sistemas embebidos o servicios con CPU. Su preentrenamiento se realizo sobre 2 billones de tokens (FineWeb-Edu, DCLM, The Stack y datasets filtrados propios), seguido de SFT y DPO para la version instruct.

Es relevante ahora porque representa el extremo inferior de la escala de modelos de instrucciones open source con licencia Apache 2.0, lo que permite uso comercial sin restricciones y despliegue en hardware de consumo. No obstante, sus capacidades son acotadas: el contexto nativo es de 8192 tokens, el rendimiento en razonamiento y matematicas es muy bajo y el soporte de function calling se limita a la variante de 1.7B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (familia SmolLM2) |
| Parametros totales | 134.515.008 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; el repo incluye pesos safetensors y ONNX |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

SmolLM2-135M-Instruct es un transformer decoder denso de 135M de parametros. El preentrenamiento se realizo sobre 2 billones de tokens con una mezcla de FineWeb-Edu, DCLM, The Stack y datasets filtrados propios, en precision bfloat16 y con un framework de entrenamiento basado en nanotron sobre 64 GPUs H100. La version instruct se obtuvo mediante SFT sobre una combinacion de datasets publicos (smol-smoltalk) y propios, seguida de DPO con UltraFeedback.

El modelo base emplea una ventana de contexto de 8192 tokens (la variante 8k reportada en las evaluaciones). No se documentan innovaciones tecnicas destacables como decodificacion especulativa, atencion lineal o arquitecturas hibridas; se trata de un transformer convencional optimizado por tamano. La variante de 135M no incorpora los datasets de function calling (Synth-APIGen) que si se aplican a la version de 1.7B.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Seguimiento de instrucciones basicas (IFEval promedio de 29.9 en la variante instruct).
- Reescritura de texto y resumen de contenido sencillo.
- Razonamiento ligero y respuesta a preguntas de conocimiento general, con precision limitada.
- Capacidad muy reducida de matematicas (GSM8K 5-shot de 1.4).
- Soporte de tool calling / function calling: no disponible en la variante de 135M (solo documentado para la de 1.7B).
- Soporte de agentes y razonamiento multi-paso: no disponible de forma fiable.
- Capacidades multilingues: solo ingles.
- Capacidad especial: ejecucion en navegador via Transformers.js y exportacion ONNX.

## Casos de uso

- Asistente conversacional en navegador: mediante Transformers.js y los pesos ONNX del repo, el modelo puede ejecutarse del lado del cliente para responder preguntas frecuentes o guiar formularios sin enviar datos a un servidor, gracias a sus 135M de parametros y su bajo coste de inferencia.
- Autocompletado y generacion de texto en aplicaciones moviles: su tamano permite integrarlo en apps Android o iOS con cuantizacion, ofreciendo sugerencias de texto o respuestas plantilla sin conexion.
- Clasificacion y etiquetado de texto ligero: el modelo puede reformularse como generador de etiquetas o resumenes cortos en pipelines de procesamiento por lotes en CPU, donde el throughput importa mas que la precision.
- Prototipado rapido de chatbots: util para validar flujos conversacionales y plantillas de chat (chat template) antes de migrar a modelos mayores, con coste practicamente nulo en entornos de desarrollo.
- Educacion y demos interactivas: sirve para ilustrar el funcionamiento de un LLM en talleres o cursos, ejecutandose en un portatil sin GPU y con tiempos de respuesta aceptables.
- Filtrado previo en pipelines RAG: puede actuar como primer nivel para descartar consultas triviales o generar reformulaciones simples antes de invocar un modelo mayor, reduciendo costes en produccion.
- Generacion de texto creativo corto: descripciones, eslóganes o respuestas plantilla donde no se requiere alta fidelidad factual y se prioriza la latencia minima.

## Benchmarks y rendimiento

Resultados de la model card oficial (zero-shot salvo indicacion), comparando la variante instruct de 135M con su predecesora SmolLM-135M-Instruct:

| Metrica | SmolLM2-135M-Instruct | SmolLM-135M-Instruct |
|---|---|---|
| IFEval (prompt/inst promedio) | 29.9 | 17.2 |
| MT-Bench | 19.8 | 16.8 |
| HellaSwag | 40.9 | 38.9 |
| ARC (promedio) | 37.3 | 33.9 |
| PIQA | 66.3 | 64.0 |
| MMLU (cloze) | 29.3 | 28.3 |
| BBH (3-shot) | 28.2 | 25.2 |
| GSM8K (5-shot) | 1.4 | 1.4 |

Resultados del modelo base preentrenado (referencia):

| Metrica | SmolLM2-135M-8k | SmolLM-135M |
|---|---|---|
| HellaSwag | 42.1 | 41.2 |
| ARC (promedio) | 43.9 | 42.4 |
| PIQA | 68.4 | 68.4 |
| MMLU (cloze) | 31.5 | 30.2 |
| CommonsenseQA | 33.9 | 32.7 |
| TriviaQA | 4.1 | 4.3 |
| Winogrande | 51.3 | 51.3 |
| OpenBookQA | 34.6 | 34.0 |
| GSM8K (5-shot) | 1.4 | 1.0 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0.3 GB en bfloat16/fp16 (270 MB de pesos) y alrededor de 0.15 GB en cuantizacion de 8 bits; en cuantizacion de 4 bits, en torno a 0.1 GB mas overhead.
- GPU recomendadas: cualquier GPU moderna es suficiente; el modelo no requiere A100 ni H100. Funciona en RTX 4090, RTX 3060, GPUs integradas e incluso CPU.
- Cabe en cualquier GPU de consumo e incluso en dispositivos moviles; el cuello de botella es la memoria del sistema, no la VRAM.
- Opciones de despliegue: Transformers (PyTorch), Transformers.js (navegador/Node), ONNX Runtime, llama.cpp (si se dispone de conversion GGUF), TRL CLI para chat en terminal, y text-generation-inference por compatibilidad de endpoints.
- Latencia y throughput: no se publican cifras oficiales; por tamano, la generacion en CPU es viable en tiempo interactivo para respuestas cortas, y en GPU el throughput es muy alto (cientos de tokens por segundo en hardware moderno, estimacion no verificada).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Notas |
|---|---|---|---|---|---|
| SmolLM2-135M-Instruct (este) | 135M | 8192 | Apache 2.0 | en | IFEval 29.9, MT-Bench 19.8 |
| SmolLM2-360M-Instruct | 360M | 8192 | Apache 2.0 | en | Mayor capacidad, mismo ecosistema |
| SmolLM2-1.7B-Instruct | 1.7B | 8192 | Apache 2.0 | en | Soporta function calling, mucho mayor rendimiento |
| Qwen2.5-0.5B-Instruct | 500M | 32768 | Apache 2.0 | multilingue | Contexto mayor y capacidades multilingues |

La comparativa con modelos de otros autores no dispone de datos de benchmarks en la informacion proporcionada para establecer una comparacion numerica directa; los datos de SmolLM2-360M y 1.7B pertenecen a la misma familia y su rendimiento se documenta en el paper arXiv:2502.02737.

## Limitaciones y advertencias

- Solo comprende y genera contenido en ingles; el uso en castellano producira resultados deficientes.
- Riesgo elevado de alucinacion: el contenido generado puede no ser factualmente preciso ni logicamente consistente, segun advierte la propia model card.
- Sesgos presentes en los datos de entrenamiento (FineWeb-Edu, DCLM, The Stack) que pueden reflejarse en las respuestas.
- Razonamiento y matematicas muy limitados: GSM8K de 1.4 y BBH de 28.2 hacen inviable su uso en tareas analiticas.
- Sin soporte fiable de function calling ni de agentes multi-paso en la variante de 135M.
- Contexto de 8192 tokens, suficiente para conversaciones cortas pero insuficiente para documentos largos.
- Licencia Apache 2.0: permite uso comercial sin restricciones, pero el autor de esta redistribucion (Clorua) no anade garantias; conviene verificar la procedencia de los pesos frente al checkpoint oficial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no cuenta con validacion de la comunidad; se recomienda usar el checkpoint oficial de Hugging Face para produccion.

## Enlaces

- Repositorio analizado: https://huggingface.co/Clorua/SmolLM2-135M-Instruct
- Checkpoint oficial: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Paper SmolLM2: https://arxiv.org/abs/2502.02737
- Dataset SFT: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
- Dataset de function calling: https://huggingface.co/datasets/argilla/Synth-APIGen-v0.1
- Dataset DPO: https://huggingface.co/datasets/HuggingFaceH4/ultrafeedback_binarized
- Codigo de fine-tuning: https://github.com/huggingface/alignment-handbook/tree/main/recipes/smollm2
- Framework de entrenamiento: https://github.com/huggingface/nanotron/tree/main
- Herramienta de evaluacion: https://github.com/huggingface/lighteval
