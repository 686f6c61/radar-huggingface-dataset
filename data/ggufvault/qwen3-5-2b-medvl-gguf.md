# ggufvault/Qwen3.5-2B-MedVL-GGUF

## Resumen

Qwen3.5-2B-MedVL-GGUF es la versión cuantizada en formato GGUF del modelo OpenMed/Qwen3.5-2B-MedVL, un modelo multimodal de tipo imagen-texto especializado en pregunta-respuesta visual (VQA) en el ámbito médico. Lo publica el usuario ggufvault, que no es el autor del modelo original sino el responsable de la cuantización con llama.cpp; el modelo base procede de la familia Qwen3.5 de Alibaba y ha sido ajustado por OpenMed sobre el checkpoint Qwen/Qwen3.5-2B.

El problema que resuelve es la falta de modelos de visión-lenguaje pequeños, ligeros (en torno a 2.000 millones de parámetros, con pesos completos de 1.881.825.088 parámetros según metadatos del Hub y 2,21B reportados por la model card) y desplegables en local para tareas clínicas y de análisis de imagen médica. La relevancia inmediata radica en que permite ejecutar un modelo multimodal de VQA médica en hardware de consumo mediante llama.cpp, Ollama, LM Studio, Jan o Open WebUI, sin depender de servicios en la nube y con licencia Apache 2.0.

La ficha describe las cuatro cuantizaciones estáticas K-Quants incluidas (Q8_0, Q6_K, Q5_K_M, Q4_K_M), el proyector multimodal (`mmproj`) necesario para la entrada de imagen y las cifras de referencia de benchmarks médicos copiadas de la model card del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformers, multimodal imagen-texto) |
| Parametros totales | 1.881.825.088 según metadatos del Hub; la model card indica 2,21B |
| Parametros activos | No aplica (no es un modelo MoE según la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF estático K-Quants: Q8_0, Q6_K, Q5_K_M, Q4_K_M; variantes iQuant (IQ4_NL, IQ4_XS, IQ3_M, etc.) en repositorio separado (ggufvault/Qwen3.5-2B-MedVL-i1-GGUF) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con fichero mmproj para el proyector multimodal; plantilla de chat ChatML embebida en `tokenizer.chat_template` (7.755 caracteres) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3_5ForConditionalGeneration, un modelo multimodal de tipo imagen-texto que combina un codificador visual y un decodificador de lenguaje, con un proyector multimodal (`mmproj`) que alinea las representaciones de imagen con el espacio de tokens del modelo de lenguaje. El prompt utiliza marcadores especiales `<|vision_start|>`, `<|image_pad|>`, `<|vision_end|>` para insertar la información visual en la secuencia. No se dispone de detalles sobre el número de tokens empleados en el preentrenamiento ni sobre la composición exacta del corpus en la información proporcionada.

El modelo base OpenMed/Qwen3.5-2B-MedVL es un ajuste fino del checkpoint Qwen/Qwen3.5-2B orientado a VQA médica. La model card muestra mejoras sustanciales tras el ajuste fino en conjuntos médicos (PathVQA y SLAKE, con deltas de +24,2% y +22,5% de exact match respectivamente), lo que sugiere un entrenamiento supervisado sobre datasets clínicos etiquetados. No se detalla si se emplearon técnicas de RLHF, DPO u otras en el ajuste. La cuantización GGUF realizada por ggufvault es estática (K-Quants), generada con llama.cpp, e incluye la plantilla de chat ChatML (Qwen, compatible con modo de razonamiento mediante etiquetas think) embebida en el fichero.

## Capacidades

- Generacion de texto conversacional en ingles con formato ChatML.
- Pregunta-respuesta visual (VQA) sobre imagenes, especialmente en dominio medico (radiologia, patologia y kits clinicos segun los benchmarks).
- Comprension de entrada multimodal imagen-texto: acepta imagenes y videos en la plantilla de chat (marcadores `<|vision_start|>` y `<|vision_end|>`).
- Soporte de tool calling / function calling mediante la plantilla ChatML con bloque `<tools>` y `<tool_call>`, tal como documenta la model card.
- Compatible con plantilla de razonamiento (formato ChatML "Thinking-Ready") con etiquetas think.
- Ejecucion local mediante llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Capacidades multilingues limitadas al ingles segun el campo `language: en` de la model card.

## Casos de uso

- Analisis de imagen radiologica en equipos de bajo coste: el modelo cuantizado puede ejecutarse localmente con llama.cpp para clasificar o describir hallazgos en radiografias y generar respuestas a preguntas clinicas, evitando el envio de datos sensibles a la nube.
- Asistente de triaje en vQA medica: integrado en Ollama o LM Studio, el modelo responde preguntas del historial clinico acompanadas de imagenes de estudios, con licencia Apache 2.0 que permite uso comercial y modificaciones.
- Clasificacion de patologia digital: en pipelines con GPU de consumo (Q4_K_M) puede procesar laminas e informes para priorizar casos antes de la revision humana.
- Herramienta de comunicacion clinica con tool calling: la plantilla ChatML permite invocar funciones externas (busqueda en bases de datos de pacientes, formularios electronicos) con el formato `<tool_call>`, adecuado para integrarse en flujos de historia clinica electronica.
- Soporte educativo en ciencias de la salud: demo local en Open WebUI para que estudiantes hagan preguntas sobre imagenes medicas anonimizadas, con coste reducido y sin infraestructura cloud.
- Evaluacion y benchmarking: el fichero Q8_0 permite reproducir las cifras de referencia de VQA-RAD, PathVQA y SLAKE en entornos sin GPU dedicada o con cuantizacion casi sin perdida.
- Procesado de flujos de imagen-texto en entornos offline: entornos con restricciones de red pueden desplegar el modelo con `mmproj` y un runtime llama.cpp para tareas de accessibility o etiquetado de imagenes.

## Benchmarks y rendimiento

Los datos proceden de la model card del modelo base (precuantizacion) y no se han vuelto a medir tras el proceso GGUF.

| Split | VQA-RAD | PathVQA | SLAKE | Avg EM |
|-------|---------|---------|-------|--------|
| Base (Qwen3.5-2B) | 0.5477 | 0.3822 | 0.5617 | 0.4972 |
| Fine-tuned (MedVL) | 0.5521 | 0.4748 | 0.6880 | 0.5716 |
| Delta | +0.8% | +24.2% | +22.5% | +15.0% |

## Requisitos de hardware

- VRAM estimada para inferencia (OCR delógico, segun tamano y cuantizacion): el repositorio pesa 7,0 GB e incluye Q8_0, Q6_K, Q5_K_M, Q4_K_M y el proyector `mmproj`. Con Q4_K_M se estima el rango de 1,5-2 GB de pesos; con Q8_0, alrededor de 2-2,5 GB, mas el overhead de contexto y el `mmproj`.
- GPU recomendadas: RTX 4090 (24 GB) permite cargar Q8_0 con contexto amplio; GPU de 8 GB como RTX 3060 o 4060 pueden ejecutar Q4_K_M con margen.
- En CPU: el modelo puede correr en llama.cpp con RAM system de 4-8 GB segun cuantizacion, aunque con latencia apreciablemente mayor.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI. Compatible con `endpoints_compatible` (etiqueta del Hub).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ggufvault/Qwen3.5-2B-MedVL-GGUF | 1.88B-2.21B | No disponible | Apache 2.0 | GGUF (llama.cpp, Ollama, LM Studio) | Cuantizaciones Q8_0/Q6_K/Q5_K_M/Q4_K_M; medica en ingles |
| OpenMed/Qwen3.5-2B-MedVL | 1.88B-2.21B | No disponible | Apache 2.0 | Transformers (safetensors) | Modelo base sin cuantizar del que depende este GGUF |
| Qwen/Qwen3.5-2B | 1.88B-2.21B | No disponible | Apache 2.0 | Transformers / GGUF (familia Qwen) | Modelo generalista del que desciende MedVL |
| ggufvault/Qwen3.5-2B-MedVL-i1-GGUF | 1.88B-2.21B | No disponible | Apache 2.0 | GGUF con iQuants (IQ4_NL, IQ4_XS, IQ3_M) | Variante cuantizada con iMatrix, repositorio separado |

## Limitaciones y advertencias

- Sesgos conocidos: al provenir de un ajuste fino sobre un modelo Qwen, puede heredar sesgos de los datos de entrenamiento del modelo base; no se documentan análisis de sesgo en la model card.
- Riesgo de alucinación: es relevante en el dominio clínico; las respuestas generadas no deben considerarse diagnóstico medico ni usarse sin revisión profesional.
- Limitaciones de idioma: el modelo solo declara soporte para inglés (`language: en`); el castellano no está cubierto oficialmente.
- Limitaciones de contexto: no se especifica la longitud máxima de contexto en la información disponible, lo que dificulta estimar hilos conversacionales largos o múltiples imágenes.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificación; aun así debe conservarse el aviso de copyright y la atribución correspondiente.
- El modelo está cuantizado tras el ajuste fino, por lo que las cifras de benchmarks corresponden a la versión sin cuantizar (no se han publicado evaluaciones de las cuantizaciones GGUF).
- La etiqueta `medical` y los benchmarks sugieren finalidad de investigación y apoyo; no se indica certificación regulatoria de producto sanitario.
- La model card menciona el formato `ChatML (Qwen / Thinking-Ready)`; se recomienda usar la plantilla embebida en el GGUF para no romper el formato de etiquetas think.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Qwen3.5-2B-MedVL-GGUF
- Modelo base: https://huggingface.co/OpenMed/Qwen3.5-2B-MedVL
- Lineage Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Variante iQuant: https://huggingface.co/ggufvault/Qwen3.5-2B-MedVL-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Asset de marca: https://huggingface.co/datasets/ggufvault/brand-assets/resolve/main/ggufvault_logo.png
- llama.cpp: https://github.com/ggml-org/llama.cpp
