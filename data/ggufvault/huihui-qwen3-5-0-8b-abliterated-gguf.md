# ggufvault/Huihui-Qwen3.5-0.8B-abliterated-GGUF

## Resumen

Huihui-Qwen3.5-0.8B-abliterated-GGUF es una distribucion cuantizada en formato GGUF del modelo multimodal huihui-ai/Huihui-Qwen3.5-0.8B-abliterated, una variante "abliterated" (con las capas de rechazo suprimidas mediante edicion de pesos) del Qwen3.5-0.8B de Alibaba. La cuantizacion la publica el usuario ggufvault con llama.cpp y esta pensada para ejecucion local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo es de tipo image-text-to-text: procesa imagenes y texto y genera texto, con soporte de plantilla ChatML y etiquetas think para razonamiento. Con 772.845.888 parametros reales en el checkpoint (la model card redondea a 873M), es un modelo muy pequeno, apto para CPU y GPU de gama baja. Su relevancia practica reside en ofrecer vision y conversacion en un peso minimo, ademas de una variante sin rechazos para casos donde las politicas de contenido estandar resultan limitantes.

La arquitectura declarada es Qwen3_5ForConditionalGeneration, con pesos cuantizados en Q8_0, Q6_K, Q5_K_M y Q4_K_M, y ficheros mmproj para la torre de vision. La licencia es Apache-2.0. No hay datos publicados de benchmarks ni de longitud de contexto en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, vision-lenguaje) |
| Parametros totales | 772.845.888 segun metadatos del Hub; 873M segun la model card |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (variantes iQuant IQ4_NL, IQ4_XS, IQ3_M en repo separado) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base huihui-ai) |
| Repo de pesos | 2.9 GB |
| Torre de vision | si, ficheros mmproj |
| Plantilla de chat | ChatML (Qwen / thinking-ready), 7.755 caracteres, compatible con --jinja |
| Tokens de parada | `<|im_end|>`, `<|im_start|>` |
| Pipeline | image-text-to-text |
| Relacion con base | quantized de huihui-ai/Huihui-Qwen3.5-0.8B-abliterated |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3_5ForConditionalGeneration, un transformer multimodal que concatena una torre de vision con el modelo de lenguaje y acepta imagenes y video en la plantilla de chat (marcadores `<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>`, `<|vision_end|>`). La variante "abliterated" de huihui-ai modifica los pesos del modelo base Qwen3.5-0.8B para suavizar las direcciones de activacion asociadas al rechazo, de modo que el modelo tiende a responder en lugar de negarse. ggufvault no ha reentrenado el modelo, solo ha cuantizado los pesos a GGUF con llama.cpp y ha generado la proyeccion de vision (mmproj).

La cuantizacion usa cuantizadores estaticos K-Quants de llama.cpp calibrados con el corpus GGUFVault v6 Hybrid (chat + tool + code + CoT), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. No hay informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion de datos ni si se aplico RLHF o DPO. Existe tambien una edicion con cuantizacion ponderada iMatrix (i1-GGUF) publicada por el mismo autor en repositorio separado.

## Capacidades

- Generacion de texto conversacional multi-turno en formato ChatML.
- Comprension de imagenes: entrada image-text-to-text con torre de vision y ficheros mmproj.
- Soporte de video en la plantilla de chat (marcador `<|video_pad|>`).
- Razonamiento con etiquetas think (thinking mode) heredado de Qwen3.5.
- Llamada a funciones y herramientas: la plantilla incluye bloque `<tools>` y formato `<tool_call>` con `function=` y `parameter=`.
- Uso en modo agente con multiples pasos de tool calling, segun la plantilla de chat.
- Capacidades multilingues: no verificadas en la informacion disponible; el modelo base Qwen suele ser multilingue, pero no se documenta aqui.
- Variante sin rechazos (abliterated): responde a peticiones que el modelo original rechazaria.
- Compatibilidad con runtimes GGUF: llama.cpp, Ollama, LM Studio, Jan, Open WebUI.

## Casos de uso

- Asistente local de vision en puesto de trabajo: con ficheros mmproj, el modelo describe imagenes y responde preguntas sobre capturas o diagramas sin salir del equipo; su tamano de 772M permite ejecutarlo en GPU integrada o CPU.
- Prototipado de agentes con tool calling: la plantilla ChatML con bloque `<tools>` y `<tool_call>` permite probar flujos de funcion-calling y multi-step reasoning en local antes de pasar a un modelo mayor, con coste cero de inferencia.
- Clasificacion y extraccion de informacion a partir de documentos escaneados: el modelo recibe la imagen y devuelve texto estructurado en pocos segundos en hardware modico, util para preprocesado de bajo volumen.
- Filtrado de contenido sensible sin sesgo de rechazo: la variante abliterated es adecuada para tareas de moderacion o analisis de textos delicados donde el modelo original se niega a responder.
- Chat de atencion al cliente de bajo coste en un dispositivo: con plantilla ChatML y tokens de parada `<|im_end|>`, se integra en Ollama o llama.cpp para servidores ligeros con miles de peticiones diarias.
- Entorno educacional y de investigacion sobre abliteration: permite reproducir el efecto de la edicion de pesos frente al Qwen3.5-0.8B original con cuantizaciones de distinta precision (Q8_0 a Q4_K_M) en una sola tarjeta.
- Generacion asistida de codigo simple en editores locales: el calibrado incluye python_code_instructions_18k_alpaca y gsm8k, lo que orienta la cuantizacion hacia casos de codigo y matematicas basicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La unica informacion de calibracion es el corpus GGUFVault v6 Hybrid (Bartowski calibration_datav5.txt, OpenHermes-2.5, gsm8k y python_code_instructions_18k_alpaca), que describe la mezcla usada para calibrar los cuantizadores, no el rendimiento del modelo.

## Requisitos de hardware

- VRAM estimada: alrededor de 1 GB para Q8_0 y 0,55-0,7 GB para Q4_K_M, mas la torre de vision (mmproj) que anade unos cientos de MB segun la cuantizacion de la proyeccion.
- Cabe en cualquier GPU consumer: GTX 1050 Ti, GTX 1650, RTX 3050, RTX 4060 y superiores; tambien en GPU integradas con memoria unificada.
- Ejecucion en CPU: viable con llama.cpp y Ollama en 4 hilos o mas; latencia de decenas de tokens por segundo en CPU modernas, sin cifras publicadas.
- GPU recomendadas para mayor rendimiento: RTX 4090, A100 o H100 quedan muy sobredimensionadas; basta una GPU con 2-4 GB libres.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI, y transformers para los pesos safetensors del modelo base.
- Latencia y throughput estimados: no disponibles; la model card no publica cifras.
- El repo ocupa 2,9 GB en el Hub porque incluye todas las cuantizaciones y los mmproj.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/Huihui-Qwen3.5-0.8B-abliterated-GGUF | 772.845.888 (873M) | no disponible | si (mmproj) | apache-2.0 | GGUF local |
| huihui-ai/Huihui-Qwen3.5-0.8B-abliterated | 873M | no disponible | si | apache-2.0 | safetensors |
| Qwen/Qwen3.5-0.8B | 873M | no disponible | segun variante | apache-2.0 | safetensors |
| ggufvault/Huihui-Qwen3.5-0.8B-abliterated-i1-GGUF | 873M | no disponible | si (mmproj) | apache-2.0 | GGUF iQuant local |

No hay datos de rendimiento comparado en la informacion disponible; la diferencia entre estas variantes es la cuantizacion (K-Quants estaticos frente a iMatrix iQuant) y la supresion o no de las capas de rechazo.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; el modelo base Qwen hereda sesgos de su corpus de entrenamiento no publicados.
- Riesgo de alucinacion: elevado en modelos de 0,8B, especialmente en contextos largos o con imagenes ambiguas; no hay evaluaciones publicadas.
- Efecto abliterated: la supresion de rechazos puede degradar la calidad general y la coherencia, y aumenta el riesgo de generar contenido inapropiado en produccion.
- Contexto e idiomas: no se especifican longitud maxima ni idiomas soportados; no se debe asumir cobertura multilingue de calidad.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion, con obligacion de mantener aviso de copyright y licencia.
- Caveats para produccion: la cuantizacion Q4_K_M acentua la perdida de precision en un modelo tan pequeno; para tareas de vision se recomienda Q8_0 o Q6_K y verificar el mmproj antes de desplegar.
- La model card del repo no publica versionado, changelog ni pruebas de compatibilidad; las plantillas y tokens de parada deben validarse en cada runtime.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Huihui-Qwen3.5-0.8B-abliterated-GGUF
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen3.5-0.8B-abliterated
- Linaje upstream: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Variante iMatrix iQuant: https://huggingface.co/ggufvault/Huihui-Qwen3.5-0.8B-abliterated-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
