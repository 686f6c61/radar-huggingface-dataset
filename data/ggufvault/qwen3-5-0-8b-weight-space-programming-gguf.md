# ggufvault/Qwen3.5-0.8B-weight-space-programming-GGUF

## Resumen

Qwen3.5-0.8B-weight-space-programming (GGUF) es la version cuantizada en formato GGUF del modelo RikiyaT/Qwen3.5-0.8B-weight-space-programming, un modelo multimodal de 873 millones de parametros derivado de la linea Qwen3.5 de Alibaba. Lo publica el repositorio ggufvault, que se dedica a convertir pesos a formatos ejecutables en llama.cpp, Ollama, LM Studio, Jan y Open WebUI. El modelo resuelve el problema de ejecutar un modelo de vision-lenguaje en hardware de consumo: con cuantizaciones K-quant estaticas (Q8_0, Q6_K, Q5_K_M, Q4_K_M) el peso total ronda los pocos cientos de megabytes, lo que permite inferencia local sin GPU dedicada de gama alta.

Su relevancia ahora es doble. Por un lado, la especializacion "weight-space programming" apunta a una tecnica emergente de programacion en el espacio de pesos, distinta del ajuste fino clasico, y el modelo sirve como referencia pequena para experimentar con ella. Por otro lado, la arquitectura `Qwen3_5ForConditionalGeneration` incluye torre de vision y soporte de plantilla ChatML con etiquetas think, llamadas a herramientas y contenido multimodal (imagenes y video), algo poco habitual en un modelo por debajo de los 1.000 millones de parametros.

La ficha se apoya en los metadatos del Hub y en la model card del repositorio. Los datos que no aparecen en esas fuentes se marcan explicitamente como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (decoder-only con torre de vision; multimodal imagen-texto) |
| Parametros totales | 873M segun la model card; 772.845.888 parametros en los metadatos del Hub |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-quant estatico via llama.cpp); variantes IQ4_NL, IQ4_XS, IQ3_M en el repo hermano i1-GGUF |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 3,0 GB); incluye mmproj para la parte de vision |
| Plantilla de chat | ChatML (Qwen / thinking-ready), 7.755 caracteres, compatible con --jinja |
| Tokens de parada / EOS | `<|im_end|>`, `<|im_start|>` |
| Corpus de calibracion | bartowski_v6 Hybrid (chat + tool + code + CoT) |
| Compatibilidad de endpoints | si (endpoints_compatible) |
| Repositorio | ggufvault/Qwen3.5-0.8B-weight-space-programming-GGUF |

## Arquitectura y entrenamiento

La arquitectura declarada es `Qwen3_5ForConditionalGeneration`, una familia de decodificador autorregresivo con torre de vision acoplada, ya que el pipeline del repo es `image-text-to-text`. La plantilla Jinja2 embebida confirma el mecanismo multimodal: los mensajes de usuario pueden contener imagenes o videos que se serializan con los tokens `<|vision_start|><|image_pad|><|vision_end|>` y `<|vision_start|><|video_pad|><|vision_end|>`, y la plantilla admite conteo y etiquetado de vision (`add_vision_id`). La plantilla tambien implementa el formato de llamada a herramientas con bloque `<tools>` y respuesta `<tool_call>`, y fuerza que el contenido de sistema no incluya imagenes.

En cuanto al entrenamiento, la informacion disponible no detalla el numero de tokens, la composicion del corpus de preentrenamiento ni si se aplico RLHF o DPO. Lo unico documentado es el proceso de generacion de esta cuantizacion: conversion con llama.cpp mediante K-quant estatico y calibracion con el corpus `bartowski_v6`, una mezcla estratificada que combina `calibration_datav5.txt` de Bartowski, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, es decir, conversacion multi-turno, llamadas a funciones, razonamiento matematico y fragmentos de codigo. El sufijo "weight-space-programming" del modelo base sugiere una especializacion en esa tecnica, pero no se dispone de detalles sobre el metodo de ajuste ni del volumen de datos empleado. Tampoco constan innovaciones de decodificacion especulativa ni atencion lineal.

## Capacidades

- Generacion de texto conversacional en formato ChatML, con soporte de etiquetas think para modo de razonamiento.
- Entrada multimodal imagen-texto (pipeline `image-text-to-text`) y referencias a video en la plantilla de chat.
- Llamada a funciones y herramientas: la plantilla incluye bloque `<tools>` y respuestas en formato `<tool_call>` con nombre y argumentos JSON.
- Razonamiento multi-paso y encadenamiento de pensamiento (la plantilla se declara thinking-ready y el corpus de calibracion incluye CoT).
- Generacion y asistencia con codigo, favorecida por el uso de instrucciones de Python en la calibracion.
- Razonamiento matematico elemental, con GSM8K presente en la mezcla de calibracion.
- Ejecucion local y sin conexion en entornos de escritorio y servidor ligero a traves de llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Compatibilidad con endpoints, lo que facilita su exposicion como API compatible con OpenAI en infraestructuras de servido.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de escritorio sin conexion: el modelo cabe en cuantizaciones Q4_K_M o Q5_K_M y se ejecuta en LM Studio u Ollama, de modo que permite un asistente conversacional privado en un portatil sin GPU dedicada.
- Inspeccion de capturas y documentos escaneados: gracias a la torre de vision y a los tokens `<|image_pad|>`, puede describir imagenes enviadas por el usuario y responder preguntas sobre ellas desde un flujo de chat local.
- Extraccion estructurada con llamadas a funciones: usando el formato `<tool_call>` con argumentos JSON, resulta adecuado para convertir texto o imagenes en llamadas a APIs internas en un pipeline de automatizacion de bajo coste.
- Prototipado de agentes ligeros: el soporte de tool calling y razonamiento encadenado permite construir esqueletos de agentes multi-paso para pruebas antes de escalar a un modelo mayor.
- Filtrado y triaje de entradas de usuario: clasificar solicitudes, detectar intencion o resumir mensajes en un microservicio con presupuesto de memoria reducido, donde un modelo de 873M es la unica opcion viable en CPU.
- Educacion y asistencia matematica basica: con GSM8K en la calibracion y modo thinking, sirve para tutoriales interactivos de resolucion de problemas paso a paso en un entorno aislado.
- Evaluacion de tecnicas de programacion en el espacio de pesos: como modelo de referencia "weight-space-programming", permite reproducir experimentos de ajuste en el espacio de pesos en hardware modesto, algo clave para investigadores sin acceso a clusters.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta el corpus de calibracion y los comandos de conversion, sin tablas de MMLU, HumanEval, GSM8K ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia (el repo completo pesa 3,0 GB, pero cada archivo individual es mucho menor):
  - Q8_0: en el orden de 0,9-1,0 GB de memoria para pesos mas espacio para el mmproj y la cache KV.
  - Q6_K: aproximadamente 0,75-0,85 GB.
  - Q5_K_M: aproximadamente 0,65-0,75 GB.
  - Q4_K_M: aproximadamente 0,55-0,65 GB.
  - Las cifras son estimaciones basadas en los 873M de parametros; la model card no publica tamaños por archivo.
- GPU recomendadas: no se especifican en la documentacion; por tamano, cualquier GPU con 2 GB o mas de VRAM es suficiente, incluidas GTX 1650, RTX 3050 o superiores. En gama profesional, A100 y H100 estan sobredimensionadas para este modelo.
- Cabe en GPU de consumo y tambien en CPU: al operar por debajo de 1 GB en Q4_K_M, es viable con RAM de sistema de 2-4 GB y sin aceleracion grafica.
- Opciones de despliegue: llama.cpp (referencia de conversion), Ollama, LM Studio, Jan y Open WebUI. La model card menciona integracion con --jinja para la plantilla embebida y compatibilidad con endpoints.
- Latencia y throughput estimados: no disponible. No se publican mediciones de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-weight-space-programming (GGUF, este repo) | 873M (772.845.888 segun el Hub) | no disponible | Si (imagen y video en plantilla) | Apache 2.0 | Hugging Face, GGUF para llama.cpp/Ollama |
| Qwen/Qwen3.5-0.8B | 0,8B (modelo upstream) | no disponible | no disponible | no disponible | Hugging Face |
| RikiyaT/Qwen3.5-0.8B-weight-space-programming | 873M (base no cuantizado) | no disponible | no disponible | no disponible | Hugging Face |
| ggufvault/Qwen3.5-0.8B-weight-space-programming-i1-GGUF | 873M (mismas variantes con iQuants) | no disponible | Si (mismo modelo) | Apache 2.0 | Hugging Face |

La comparativa se limita a los artefactos de la misma familia, porque no hay datos de rendimiento que permitan contrastar con modelos de otros autores. La diferencia clave con el upstream es el formato: el repo original sirve pesos safetensors para transformers, mientras que este aporta GGUF para inferencia local con llama.cpp y derivados. El repo i1-GGUF cubre cuantizaciones dinamicas con iMatrix (IQ4_NL, IQ4_XS, IQ3_M), lo que amplia el rango de compromisos tamaño-fidelidad frente a las K-quant estaticas de este repositorio.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan, pero al derivar de la linea Qwen3.5 y compartir corpus de calibracion generico, es previsible que herede sesgos de idioma y dominio; no hay analisis publicado.
- Riesgo de alucinacion: no hay mediciones de fiabilidad; en un modelo de 873M, la generacion de codigo y respuestas factuales con llamadas a herramientas requiere validacion en produccion.
- Limitacion de contexto e idioma: la longitud maxima de contexto no esta declarada y los idiomas soportados figuran como no disponibles; conviene probar el castellano antes de desplegar.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, el repo no aclara la licencia del modelo base original de RikiyaT, por lo que el cumplimiento debe verificar la cadena completa.
- Cuantizacion: al usar K-quant estatico con corpus de calibracion mixto, puede haber degradaciones en tareas no representadas (por ejemplo, vision o tool calling en idiomas distintos del ingles). El repo i1-GGUF con iMatrix suele reducir ese efecto.
- Produccion: la model card no ofrece metricas de latencia, throughput ni pruebas de compatibilidad de la torre de vision con cada runtime; hay que validar el mmproj por separado en llama.cpp y en Ollama.
- Version de la plantilla: la plantilla Jinja2 embebida tiene 7.755 caracteres y usa sintaxis de vision; versiones antiguas de llama.cpp o de Ollama pueden no interpretarla, por lo que se recomienda --jinja y comprobar la version del runtime.
- Al tratarse de una cuantizacion de terceros (ggufvault) y no del autor original, la trazabilidad de los pesos conviene verificarla frente al modelo base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Qwen3.5-0.8B-weight-space-programming-GGUF
- Modelo base (no cuantizado): https://huggingface.co/RikiyaT/Qwen3.5-0.8B-weight-space-programming
- Linea upstream Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Variante con cuantizaciones iMatrix: https://huggingface.co/ggufvault/Qwen3.5-0.8B-weight-space-programming-i1-GGUF
- Perfil del cuantizador ggufvault: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Corpus de calibracion OpenHermes-2.5: https://huggingface.co/datasets/teknium/OpenHermes-2.5
- Corpus GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Corpus python_code_instructions_18k_alpaca: https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
