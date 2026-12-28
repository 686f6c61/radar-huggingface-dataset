# ggufvault/Huihui-Qwen3.5-4B-Claude-4.6-Opus-abliterated-i1-GGUF

## Resumen

Esta ficha cubre la version cuantizada en formato GGUF, edicion i1 con calibracion iMatrix (perfil IQ4_XS), del modelo Huihui-Qwen3.5-4B-Claude-4.6-Opus-abliterated, publicada por el usuario ggufvault. Se trata de una derivacion "abliterated" (con la direccion de rechazo suprimida en los pesos) del modelo destilado de razonamiento Jackrong/Qwen3.5-4B-Claude-4.6-Opus-Reasoning-Distilled, que a su vez parte de una base Qwen3.5 de 4B. El problema que resuelve es doble: por un lado, ofrecer una variante sin filtros de rechazo para casos de uso que requieren respuestas sin censura; por otro, proporcionar pesos en GGUF listos para ejecutarse en local con llama.cpp, Ollama, LM Studio o Jan sin necesidad de GPU de datacenter.

El modelo declara unos 4,66 mil millones de parametros y la arquitectura Qwen3_5ForConditionalGeneration (etiquetada como densa, aunque la etiqueta image-text-to-text sugiere capacidades multimodales de entrada). La relevancia actual radica en que permite desplegar un modelo de 4B con modo de razonamiento en hardware de consumo (tarjetas de 8-16 GB de VRAM o incluso CPU), algo habitual para prototipado, investigacion de seguridad y desarrollo de aplicaciones de agentes locales. La licencia es Apache 2.0.

Conviene subrayar que el repositorio es una cuantizacion derivada y no un modelo original: todos los datos de entrenamiento, benchmarks y composicion del dataset provienen del modelo base o de su linaje upstream, y no de un reentrenamiento por parte de ggufvault.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer denso; etiqueta image-text-to-text) |
| Parametros totales | ~4,66B segun model card (4.326.350.848 segun metadatos del Hub) |
| Parametros activos | No aplica (arquitectura densa) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ4_XS (edicion i1 con iMatrix, proteccion Q8_0 en tensores de salida/embedding); otros K-quants disponibles en repositorio separado |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors del modelo base no incluido en este repo) |

## Arquitectura y entrenamiento

La arquitectura es un transformer denso identificado como Qwen3_5ForConditionalGeneration, con plantilla de chat ChatML "Qwen / Thinking-Ready" (compatible con etiquetas think y con el flag --jinja de llama.cpp). El modelo procede de una cadena de derivaciones: base Qwen3.5-4B, destilacion de razonamiento de Jackrong/Qwen3.5-4B-Claude-4.6-Opus-Reasoning-Distilled y posterior "abliteracion" de rechazo por huihui-ai. No se detallan en la informacion disponible ni el numero de tokens de entrenamiento, ni la composicion exacta del dataset, ni el metodo de alineacion (RLHF/DPO) empleado.

Lo especifico de esta cuantizacion es el uso de iMatrix (calibracion con importancias por tensor) sobre un corpus hibrido denominado bartowski_v6 (GGUFVault v6 Hybrid: chat + tool + code + CoT), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. Se aplica proteccion Q8_0 en tensores de embedding y salida con el perfil kaggle_27b_q8, y el pipeline de cuantizacion es llama.cpp. No se documentan innovaciones en decodificacion especulativa, atencion lineal ni tecnicas similares.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Modo de razonamiento tipo chain-of-thought (compatible con etiquetas think).
- Soporte de tool calling / function calling mediante bloques XML `<tool_call>` y `<tools>`.
- Soporte de razonamiento multi-paso con tool responses (la plantilla contempla el manejo de `<tool_response>`).
- Generacion de codigo: el corpus de calibracion incluye instrucciones de codigo Python, y las etiquetas de modelo base indican destilacion orientada a codigo y razonamiento.
- Capacidad multimodal de entrada (etiqueta image-text-to-text y arquitectura ForConditionalGeneration), aunque no se documenta el detalle de los adaptadores o proyecto de vision.
- Respuestas sin filtros de rechazo (abliterated), orientado a casos de uso que requieren minimizar negativas sobre contenido sensible.

## Casos de uso

- Investigacion de seguridad y red-teaming: util para evaluar el impacto de eliminar los mecanismos de rechazo mediante abliteracion, comparando respuestas frente al modelo original y documentando diferencias de comportamiento.
- Asistentes locales privados: despliegue en portatiles o estaciones de trabajo sin GPU usando llama.cpp u Ollama, aprovechando su tamano de ~4B y la cuantizacion IQ4_XS para correr en CPU o en GPU de 8 GB con baja huella de memoria.
- Prototipado de agentes con tool calling: integracion en flujos con function calling (JSON dentro de `<tool_call>`) en los que el modelo consulta herramientas locales y encadena varios pasos.
- Generacion de codigo asistida en el editor: el corpus incluye instrucciones de codigo, lo que permite usarlo como autocompletado conversacional y explicacion de codigo en entornos de desarrollo con LM Studio o Jan.
- Tutoria y resolucion de problemas matematicos: el modo de razonamiento y la calibracion con gsm8k lo hacen adecuado para explicar pasos intermedios en problemas aritmeticos o algebraicos.
- Evaluacion de cuantizaciones iMatrix: sirve como caso de estudio para medir la perdida de calidad de IQ4_XS frente a K-quants (Q4_K_M, Q8_0) del repositorio hermano en tareas de chat, codigo y CoT.
- Chat offline sin telemetria: escenarios con limitacion de red (aeronaves, entornos aislados) donde un GGUF en Ollama permite mantener conversaciones sin enviar datos a la nube.

## Benchmarks y rendimiento

Los unicos datos disponibles pertenecen al linaje de destilacion y estan tomados antes de la abliteracion y la cuantizacion. No se han publicado resultados de benchmarks del modelo abliterated ni del GGUF cuantizado en la informacion disponible.

| Benchmark | Baseline (4B) | Distilled (4B) |
|---|---|---|
| GPQA Diamond (0-shot) | 33,82 | 38,88 |
| AI2 ARC-Challenge (25-shot) | 64,59 | 66,38 |

## Requisitos de hardware

- VRAM estimada para IQ4_XS de un modelo de ~4,66B: en torno a 2,8-3,2 GB para los pesos y algo mas para la cache KV; con contexto largo se recomienda reservar 4-6 GB.
- GPU recomendadas: consumer como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090; profesionales como A100 40/80 GB o H100 son innecesarias para este tamano y resultan sobredimensionadas.
- Cabe en GPU consumer: si, en tarjetas con 6-8 GB o superiores; tambien ejecutable en CPU con llama.cpp u Ollama con decenas de tokens/s en CPU modernas (estimacion no confirmada en la informacion disponible).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (todas compatibles con GGUF y etiquetas del repo); TGI y vLLM no estan indicados explicitamente, aunque podrian usarse con los pesos safetensors del modelo base.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No hay datos detallados de modelos comparables directos en la informacion disponible. A continuacion se comparan variantes del propio linaje y un modelo de la misma familia sin destilar, con los datos disponibles; los campos no presentes se marcan como no disponibles.

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| ggufvault/Huihui-Qwen3.5-4B-Claude-4.6-Opus-abliterated-i1-GGUF | ~4,66B | No disponible | GGUF IQ4_XS | Apache 2.0 | Ficha actual |
| ggufvault/Huihui-Qwen3.5-4B-Claude-4.6-Opus-abliterated-GGUF (K-quants) | ~4,66B | No disponible | GGUF Q8_0/Q6_K/Q5_K_M/Q4_K_M | Apache 2.0 | Misma familia, cuantizacion estandar |
| huihui-ai/Huihui-Qwen3.5-4B-Claude-4.6-Opus-abliterated | ~4,66B | No disponible | safetensors | Apache 2.0 | Modelo base abliterated |
| Jackrong/Qwen3.5-4B-Claude-4.6-Opus-Reasoning-Distilled | 4B | No disponible | No disponible | No disponible | Upstream destilado de razonamiento |

## Limitaciones y advertencias

- La abliteracion elimina la direccion de rechazo de los pesos, pero no garantiza la ausencia total de contenido inapropiado; el comportamiento depende del prompt y puede ser inconsistente.
- Riesgo de alucinacion notable en un modelo de 4B, especialmente en tareas factuales; conviene anadir verificacion externa o RAG en produccion.
- Los datos de longitud de contexto e idiomas no estan publicados; no se puede asumir el contexto de 32K/128K tipico de Qwen sin evidencia explicita.
- La cuantizacion IQ4_XS introduce perdida adicional frente a Q8_0 o safetensors, perceptible en tareas de razonamiento o codigo de multiples pasos; para evaluaciones sensibles considerar los K-quants del repo hermano.
- Aunque la licencia declarada es Apache 2.0, conviene verificar que el modelo original y la derivacion destilada mantienen una licencia compatible antes de uso comercial; el nivel de base_model en el Hub es huihui-ai y este a su vez depende de Jackrong, cuyo campo license no consta en la informacion disponible.
- El modelo es una cuantizacion de terceros (ggufvault) sin benchmarks propios publicados: el rendimiento real sobre tareas de usuario puede diferir del linaje original.
- Capacidades multimodales declaradas por las etiquetas (image-text-to-text) no vienen acompanadas de detalles tecnicos del proyecto de vision; no asumir soporte de imagen en el runtime GGUF sin verificar en llama.cpp.

## Enlaces

- Repositorio Hugging Face de esta cuantizacion: https://huggingface.co/ggufvault/Huihui-Qwen3.5-4B-Claude-4.6-Opus-abliterated-i1-GGUF
- Repositorio hermano con K-quants: https://huggingface.co/ggufvault/Huihui-Qwen3.5-4B-Claude-4.6-Opus-abliterated-GGUF
- Modelo base abliterated: https://huggingface.co/huihui-ai/Huihui-Qwen3.5-4B-Claude-4.6-Opus-abliterated
- Upstream destilado de razonamiento: https://huggingface.co/Jackrong/Qwen3.5-4B-Claude-4.6-Opus-Reasoning-Distilled
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Perfil del autor ggufvault: https://huggingface.co/ggufvault
