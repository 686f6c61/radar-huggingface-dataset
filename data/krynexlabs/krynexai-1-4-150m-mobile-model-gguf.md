# KrynexLabs/KrynexAI-1.4-150M-Mobile-Model-GGUF

## Resumen

KrynexAI 1.4 150M es un modelo de lenguaje causal de tipo decoder-only, derivado de HuggingFaceTB/SmolLM2-135M, publicado por KrynexLabs y distribuido principalmente en formato GGUF para despliegue en dispositivos de borde. Su proposito declarado es la generacion de texto de alta eficiencia con una huella de memoria minima (en torno a 270 MB en bfloat16), lo que lo situa en la categoria de small language models orientados a inferencia local, navegador y hardware de consumo.

El modelo conserva la arquitectura Llama transformer del checkpoint base y anuncia una ventana de contexto de 8192 tokens. El autor declara un entrenamiento sobre una mezcla de datos web, codigo y material educativo, aunque no detalla el numero exacto de tokens ni la composicion del dataset. Los pesos reales en safetensors suman 134.515.008 parametros, por debajo de la cifra comercial de 150M que da nombre al modelo.

Su relevancia es limitada pero concreta: cubre el nicho de modelos ultraligeros ejecutables en CPU, moviles y entornos edge, con licencia Apache-2.0 que permite uso comercial sin restricciones de atribucion mas alla del aviso de copyright. No obstante, los benchmarks publicados son modestos y el propio autor advierte de que el repositorio puede contener archivos desactualizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama-based Transformer Decoder (causal LM) |
| Parametros totales | 134.515.008 (denominado comercialmente 150M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | GGUF (repo orientado a cuantizacion); precisiones nativas bfloat16 y fp16; se menciona ONNX |
| Idiomas soportados | en, fr, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF, ONNX (mencionado en tags), PyTorch |
| Modelo base | HuggingFaceTB/SmolLM2-135M |
| Tamano del repositorio | 1.4 GB |
| Fecha de creacion | 2026-11-28 |
| Fecha de actualizacion | 2026-12-06 |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder causal de estilo Llama, heredada directamente de SmolLM2-135M. No se trata de un modelo MoE ni de una arquitectura hibrida SSM: es un transformer denso convencional. El autor no especifica el numero de capas, dimensiones ocultas ni cabezas de atencion en la informacion disponible, por lo que esos hiperparametros deben consultarse en la model card del checkpoint base.

En cuanto al entrenamiento, la model card menciona una mezcla de "multi-trillion token" de contenido web, codigo y datos educativos, pero esta afirmacion es inconsistente con el tamano del modelo y con el hecho de que deriva de un checkpoint de 135M ya entrenado; no se aporta numero de tokens efectivos, composicion porcentual del dataset, ni si se aplicaron fases de SFT, RLHF o DPO. Los datasets referenciados (KrynexAI-Dataset-Flash-Instruction, KrynexAI-Santa-Ana-Tusi-Pasco-Quechua y KrynexAI-Dataset-Mini-Top1) sugieren un ajuste fino sobre instrucciones, aunque no se detalla el volumen ni el proceso. No se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto causal autoregresiva en ingles, frances y chino.
- Razonamiento basico y respuesta a instrucciones, con calidad limitada por el tamano del modelo.
- Procesamiento de texto general y tareas de sentido comun de baja complejidad.
- Capacidad de chat conversacional (etiqueta "chat" y "conversational" en el repositorio).
- Soporte de cuantizacion GGUF para inferencia en CPU y entornos embebidos.
- Compatibilidad con transformers.js, lo que permite ejecucion en navegador.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Autocompletado y generacion de texto en navegador: gracias a su formato GGUF y compatibilidad con transformers.js, puede ejecutarse del lado del cliente para sugerencias de escritura sin enviar datos a un servidor, lo que reduce latencia y preserva la privacidad.
- Clasificacion y etiquetado ligero de texto en el borde: con 135M parametros y contexto de 8192 tokens, es viable para tareas de categorizacion de tickets o resumenes cortos en dispositivos con recursos limitados.
- Asistente conversacional embebido en aplicaciones moviles: su huella de memoria (~270 MB en bfloat16) permite integrarlo en apps Android o iOS para respuestas offline de dominio acotado.
- Prototipado rapido de pipelines de generacion: sirve como modelo de referencia para validar infraestructura de inferencia (llama.cpp, Ollama, vLLM) antes de escalar a modelos mayores.
- Generacion de texto multilingue basica en ingles, frances y chino: util para borradores, plantillas o respuestas cortas en aplicaciones de soporte con esos idiomas.
- Educacion y demos interactivas: su bajo coste de inferencia lo hace adecuado para entornos docentes donde se quiere mostrar el funcionamiento de un LLM sin infraestructura GPU.
- Filtrado y preprocesamiento en pipelines de datos: puede usarse para tareas de normalizacion o generacion de metadatos en grandes volumenes donde el coste por token es critico.

## Benchmarks y rendimiento

| Metrica | KrynexAI 1.4 |
|---|---|
| HellaSwag | 42.1 |
| ARC (media) | 43.9 |
| PIQA | 68.4 |
| MMLU (cloze) | 31.5 |
| CommonsenseQA | 33.9 |
| OpenBookQA | 34.6 |

Los valores son los publicados por el autor en la model card. No se aportan resultados de HumanEval, GSM8K ni comparaciones directas con el checkpoint base SmolLM2-135M en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 270 MB en bfloat16/fp16 para los pesos; en cuantizacion GGUF Q4 el peso ronda los 80-100 MB, y en Q8 en torno a 140-150 MB (estimaciones a partir del numero de parametros, no publicadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; funciona en GTX 1050, RTX 3050, RTX 4090, A100 y H100 sin problema, aunque el modelo no aprovecha la capacidad de estas ultimas.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer e incluso en CPU y moviles.
- Opciones de despliegue: llama.cpp, Ollama, transformers (PyTorch), transformers.js, ONNX Runtime y potencialmente vLLM o TGI (aunque para este tamano no aportan ventaja).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| KrynexAI 1.4 150M | 134.5M | 8192 | Apache-2.0 | safetensors, GGUF, ONNX | Derivado de SmolLM2-135M |
| SmolLM2-135M (HuggingFaceTB) | 135M | 8192 | Apache-2.0 | safetensors, GGUF | Modelo base original |
| Qwen2.5-0.5B | 494M | 32768 | Apache-2.0 | safetensors, GGUF | Mayor capacidad, mas recursos |
| TinyLlama-1.1B | 1.1B | 2048 | Apache-2.0 | safetensors, GGUF | Mayor rendimiento, mas pesado |

No se dispone de comparaciones de rendimiento publicadas entre KrynexAI 1.4 y estos modelos en la informacion proporcionada; la tabla recoge unicamente datos objetivos de parametros, contexto y licencia.

## Limitaciones y advertencias

- Tamano muy reducido: con 134.5M parametros, la calidad de razonamiento, coherencia y conocimiento factual es limitada; no es adecuado para tareas complejas.
- Riesgo elevado de alucinacion: el propio autor reconoce en la model card que el modelo presenta alucinaciones, documentadas en una revision en video.
- Cobertura idiomatica restringida a ingles, frances y chino; no se declara soporte de castellano.
- El autor advierte que aproximadamente la mitad de los archivos del repositorio pueden estar desactualizados o no reflejar el estado actual del proyecto.
- La afirmacion de entrenamiento sobre "multi-trillion tokens" no es verificable y resulta inconsistente con el tamano del modelo y su origen como derivado de SmolLM2-135M.
- No se documentan sesgos especificos, pero al derivar de datos web es probable que herede sesgos del corpus base.
- Licencia Apache-2.0: permite uso comercial y modificacion con atribucion; no impone restricciones adicionales.
- Sin soporte documentado de tool calling, agentes ni modos de razonamiento extendido, lo que limita su uso en pipelines agenticos.
- Ausencia de benchmarks estandar (HumanEval, GSM8K) que permitan evaluar capacidades de codigo y matematicas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/KrynexLabs/KrynexAI-1.4-150M-Mobile-Model-GGUF
- Modelo base SmolLM2-135M: https://huggingface.co/HuggingFaceTB/SmolLM2-135M
- Dataset KrynexAI-Dataset-Flash-Instruction: https://huggingface.co/datasets/KrynexLabs/KrynexAI-Dataset-Flash-Instruction
- Dataset KrynexAI-Santa-Ana-Tusi-Pasco-Quechua: https://huggingface.co/datasets/KrynexLabs/KrynexAI-Santa-Ana-Tusi-Pasco-Quechua
- Dataset KrynexAI-Dataset-Mini-Top1: https://huggingface.co/datasets/KrynexLabs/KrynexAI-Dataset-Mini-Top1
- Revision en video: https://www.youtube.com/watch?v=qpV0DnLezzc
