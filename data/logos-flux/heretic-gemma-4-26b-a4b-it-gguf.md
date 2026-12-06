# logos-flux/heretic-gemma-4-26B-A4B-it-GGUF

## Resumen

heretic-gemma-4-26B-A4B-it-GGUF es la cuantizacion en formato GGUF del modelo heretic-gemma-4-26B-A4B-it, publicado por el usuario logos-flux. Se trata de una version "abliterada" (tambien descrita como decensored o uncensored) de google/gemma-4-26B-A4B-it, obtenida mediante la herramienta Heretic, que reduce deliberadamente el comportamiento de rechazo del modelo original: pasa de 100/100 rechazos en el modelo base a 28/100 en esta variante, con una divergencia KL de 0,0924 respecto al original.

El modelo conserva la arquitectura y capacidades de Gemma 4, con 25.233.142.046 parametros totales y capacidad multimodal image-text-to-text (acepta imagenes ademas de texto). Esta publicacion concreta ofrece unicamente pesos cuantizados Q4_K_M (5,32 bits por peso) junto con un proyector de vision en F16, pensados para su uso con llama.cpp.

Es relevante para desarrolladores que necesitan ejecutar un modelo multimodal de ~25B en hardware de consumo o en entornos con VRAM limitada, y para quienes investigan el efecto de las tecnicas de abliteration sobre el comportamiento de rechazo de modelos alineados. La licencia es Apache 2.0, igual que el modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), arquitectura gemma4 en llama.cpp; detalles internos (MoE, atencion) no disponibles |
| Parametros totales | 25.233.142.046 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (5,32 bits por peso); proyector de vision en F16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (heretic-gemma-4-26B-A4B-it-Q4_K_M.gguf, 16,8 GB; mmproj-heretic-gemma-4-26B-A4B-it-F16.gguf, 1,2 GB) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base (tipo de atencion, presencia de mezcla de expertos, numero de capas o dimension del estado oculto). Lo que si se documenta es el proceso de derivacion: se parte de google/gemma-4-26B-A4B-it, se aplica la herramienta Heretic para reducir los rechazos y se obtiene el modelo heretic-gemma-4-26B-A4B-it, del que esta publicacion es una cuantizacion.

El proceso de cuantizacion se realizo con llama.cpp en el commit 04a0341 (2026-12-06): conversion de los pesos a BF16 con convert_hf_to_gguf.py y posterior cuantizacion a Q4_K_M con llama-quantize. No se utilizo matriz de importancia (importance matrix). De los 658 tensores, 60 usaron el tipo de cuantizacion de reserva que llama.cpp aplica cuando un tensor no encaja en el tipo solicitado. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens ni las etapas de RLHF o DPO del modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline conversational).
- Entrada de imagenes combinada con texto (image-text-to-text), mediante el proyector de vision F16 incluido.
- Comportamiento de rechazo reducido de forma intencionada: responde a solicitudes que el modelo original rechaza (28/100 rechazos frente a 100/100 del original).
- Compatibilidad con endpoints (tag endpoints_compatible) y con el servidor llama-server.
- Soporte de plantillas de chat mediante la opcion --jinja.
- Capacidades de razonamiento, codigo o matematicas: no documentadas de forma especifica en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Investigacion sobre abliteration: comparar el comportamiento del modelo heretic con el Gemma 4 original para medir el efecto de la reduccion de rechazos (28/100 frente a 100/100) y la divergencia KL (0,0924) en tareas controladas de evaluacion de seguridad.
- Despliegue local multimodal en hardware de consumo: el archivo Q4_K_M de 16,8 GB permite ejecutar un modelo de ~25B con entrada de imagenes en equipos con VRAM o memoria unificada suficiente, usando llama.cpp.
- Prototipado rapido de asistentes conversacionales: el servidor llama-server con --jinja permite levantar una API compatible con endpoints y probar conversaciones multi-turno sin infraestructura de GPU dedicada.
- Procesamiento de documentos con imagenes: con llama-mtmd-cli y el proyector de vision se pueden describir o extraer informacion de fotografias y capturas en flujos por lotes en CPU o GPU.
- Generacion de contenido sin restricciones de rechazo: para casos donde el filtrado del modelo original interfiere con tareas legitimas (por ejemplo, analisis de textos sensibles o creativos), el modelo responde sin rechazos en la mayoria de solicitudes.
- Evaluacion comparativa de cuantizaciones: sirve como referencia para estudiar la perdida de calidad de Q4_K_M sin matriz de importancia frente al modelo en BF16 (aunque el autor no ha publicado dicha comparacion).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que el archivo no se ha comparado contra el modelo en bf16 y que solo se verifico con un prompt de texto e imagen en llama-mtmd-cli sobre CPU.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M ocupa 16,8 GB y el proyector de vision 1,2 GB, por lo que se necesita aproximadamente 18-20 GB de memoria (VRAM o memoria unificada) para cargar pesos y proyector con margen para el contexto.
- GPU recomendadas: no especificadas en la informacion disponible. Por tamano, encaja en GPUs con 24 GB o mas (por ejemplo, RTX 3090 o RTX 4090) y en aceleradores de datacenter (A100, H100).
- Cabe en GPU de consumo: si, en modelos con 24 GB de VRAM o en equipos con memoria unificada amplia (Apple Silicon de gama alta), usando llama.cpp.
- Opciones de despliegue: llama.cpp (llama-server, llama-mtmd-cli) con una build que soporte la arquitectura gemma4. El autor indica que no se ha probado en Ollama ni en LM Studio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato disponible |
|---|---|---|---|---|---|
| heretic-gemma-4-26B-A4B-it-GGUF | 25,2B | no disponible | Si (image-text-to-text) | Apache 2.0 | GGUF Q4_K_M |
| google/gemma-4-26B-A4B-it (original) | 25,2B | no disponible | Si | Apache 2.0 (segun la model card de esta ficha) | BF16 safetensors (referenciado) |
| heretic-gemma-4-26B-A4B-it (bf16) | 25,2B | no disponible | Si | Apache 2.0 | safetensors |
| heretic-gemma-4-26B-A4B-it-NVFP4 | 25,2B | no disponible | Si | Apache 2.0 | NVFP4 (vLLM) |

La diferencia principal frente al original es el comportamiento de rechazo (28/100 frente a 100/100) y el formato de pesos; no hay datos de rendimiento comparativo publicados.

## Limitaciones y advertencias

- El comportamiento de seguridad del modelo original se ha reducido de forma deliberada: respondera a muchas solicitudes que el original rechaza y sus respuestas no se verifican en cuanto a precision o seguridad.
- Riesgo de alucinacion: no se documenta de forma especifica, pero al ser una cuantizacion Q4_K_M sin matriz de importancia y sin comparacion contra BF16, puede existir degradacion de calidad no medida.
- La cuantizacion uso el tipo de reserva en 60 de los 658 tensores, lo que puede afectar a la fidelidad numerica de esas capas.
- Solo se verifico con un unico prompt de texto e imagen en CPU; no hay pruebas en Ollama ni LM Studio.
- Requiere una build de llama.cpp reciente que soporte la arquitectura gemma4; versiones antiguas no cargaran el modelo.
- Idiomas soportados y longitud de contexto no documentados en esta publicacion.
- Licencia Apache 2.0 permite uso comercial, pero el responsable del uso y de las salidas es el usuario; conviene revisar los terminos del modelo base de Google.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/logos-flux/heretic-gemma-4-26B-A4B-it-GGUF
- Modelo base (bf16): https://huggingface.co/logos-flux/heretic-gemma-4-26B-A4B-it
- Version NVFP4 para vLLM: https://huggingface.co/logos-flux/heretic-gemma-4-26B-A4B-it-NVFP4
- Modelo original de Google: https://huggingface.co/google/gemma-4-26B-A4B-it
- Herramienta Heretic: https://github.com/p-e-w/heretic
