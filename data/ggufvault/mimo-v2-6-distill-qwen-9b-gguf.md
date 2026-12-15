# ggufvault/MiMo-V2.6-Distill-Qwen-9B-GGUF

## Resumen

MiMo-V2.6-Distill-Qwen-9B-GGUF es la version cuantizada en formato GGUF del modelo multimodal MiMo-V2.6-Distill-Qwen-9B, desarrollado por XiaomiMiMo y destilado a partir de la linea Qwen3.5-9B. Esta publicacion concreta la realiza el usuario ggufvault y ofrece pesos listos para ejecutar en llama.cpp, Ollama, LM Studio, Jan y Open WebUI, con cuantizaciones estaticas K-Quants (Q8_0, Q6_K, Q5_K_M y Q4_K_M) y soporte de proyeccion multimodal (`mmproj`).

El modelo resuelve el problema de desplegar localmente un asistente multimodal de ~9.400 millones de parametros con capacidades agenticas, tool calling y vision, sin necesidad de GPU de datacenter. La arquitectura declarada es `Qwen3_5ForConditionalGeneration` y el pipeline es `image-text-to-text`, lo que indica entrada de imagen y texto con salida de texto. El repo ocupa 30,9 GB e incluye los distintos niveles de cuantizacion, lo que permite elegir entre calidad y huella de memoria segun el hardware disponible.

Su relevancia actual radica en que combina destilacion supervisada, plantilla ChatML con soporte de razonamiento (etiquetas think) y un formato de pesos universal para inferencia local, con licencia MIT, lo que facilita su adopcion tanto en prototipado como en produccion sobre hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal con proyeccion de vision y audio) |
| Parametros totales | 9,41B (8.953.803.264 segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quants); variantes iQuant IQ4_NL, IQ4_XS, IQ3_M en repo separado |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) con fichero `mmproj` para vision |
| Modelo base | XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B |
| Linaje upstream | Qwen/Qwen3.5-9B |
| Plantilla de chat | ChatML (Qwen / Thinking-Ready), 3.915 caracteres, compatible con `--jinja` |
| Tokens de parada | `<|im_end|>`, `<|im_start|>` |
| Defaults de generacion | temperature=0.6, top_p=0.95, top_k=20 |
| Tamano del repo | 30,9 GB |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `Qwen3_5ForConditionalGeneration`, un transformer multimodal derivado de la familia Qwen3.5 que incorpora proyecciones para tokens de vision (`<|vision_start|><|image_pad|><|vision_end|>`), video (`<|vision_start|><|video_pad|><|vision_end|>`) y audio (`<|mimo_audio_start|><|audio_pad|><|mimo_audio_end|>`), segun se observa en la plantilla Jinja2 embebida en el GGUF. El modelo original fue destilado por XiaomiMiMo mediante supervisacion (supervised-fine-tuning) a partir de Qwen3.5-9B, con enfasis en capacidades agenticas, uso de herramientas y generacion de codigo.

La cuantizacion la realiza ggufvault con llama.cpp usando un corpus de calibracion hibrido denominado `bartowski_v6` (GGUFVault v6 Hybrid: chat, tool, code y chain-of-thought). La composicion del dataset de calibracion incluye `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con parametros de calibracion `--chunks 40` y `--chunk 512` (aproximadamente 20.480 tokens). No se dispone de informacion sobre el numero total de tokens de entrenamiento del modelo original, la composicion completa del dataset de destilacion ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento, con soporte de modo thinking mediante etiquetas think en la plantilla ChatML.
- Comprension de imagenes (pipeline image-text-to-text) mediante el fichero `mmproj` y tokens de vision.
- Procesamiento de video y audio segun los tokens especiales definidos en la plantilla Jinja2.
- Tool calling y function calling con formato estructurado `<tool_call>` y parametros `<parameter=...>`.
- Capacidades agenticas y razonamiento multi-paso, reforzadas por el entrenamiento de destilacion orientado a agentes.
- Generacion de codigo, con calibracion especifica sobre instrucciones de Python.
- Razonamiento matematico, con calibracion sobre GSM8K.
- Conversacion multi-turno con plantilla ChatML y tokens de parada bien definidos.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente multimodal local en escritorio: el modelo puede recibir imagenes junto a texto (gracias al pipeline image-text-to-text y al fichero `mmproj`) y responder en local con llama.cpp u Ollama, sin enviar datos a la nube, lo que resulta adecuado para entornos con requisitos de privacidad.
- Agente de automatizacion con herramientas: el soporte nativo de `<tool_call>` y `<function=...>` permite integrar el modelo en flujos donde debe invocar APIs externas (busqueda, calculo, acceso a ficheros) y encadenar varios pasos de razonamiento.
- Generacion y revision de codigo en pipelines de desarrollo: con calibracion sobre instrucciones de Python y soporte de ChatML, puede emplearse como asistente de codigo en IDE o como paso de revision en CI/CD, ejecutandose en local con Q4_K_M o Q5_K_M.
- Analisis de documentos con imagenes: extraccion de informacion de capturas, facturas o diagramas combinando entrada visual y texto, usando la cuantizacion Q8_0 cuando la precision importa mas que el rendimiento.
- Atencion al cliente automatizada en local: conversaciones multi-turno con plantilla ChatML y tokens de parada estables, desplegable en Ollama o LM Studio para entornos donde no se permite salida a servicios externos.
- Razonamiento matematico asistido: la calibracion sobre GSM8K y el modo thinking permiten usarlo como tutor o verificador de problemas paso a paso en aplicaciones educativas.
- Prototipado de agentes en hardware de consumo: al estar disponible en Q4_K_M y Q5_K_M, se puede ejecutar en GPU consumer para iterar sobre disenos de agentes antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (9,41B parametros, aproximada segun cuantizacion): Q8_0 en torno a 10-11 GB, Q6_K en torno a 8-9 GB, Q5_K_M en torno a 7-8 GB, Q4_K_M en torno a 6-7 GB, mas overhead de contexto y del proyector multimodal (`mmproj`).
- GPU recomendadas: A100 40GB o H100 para Q8_0 con contexto largo; RTX 4090 (24 GB) para cualquier cuantizacion con margen amplio; RTX 3090 (24 GB) equivalente.
- Cabe en GPU consumer: si, en tarjetas de 8 GB o mas con Q4_K_M o Q5_K_M (con contexto moderado); en 6 GB solo con cuantizaciones mas agresivas no incluidas en este repo (las iQuant IQ3_M estan en el repo separado).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repo indica compatibilidad con endpoints y plantilla `--jinja`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MiMo-V2.6-Distill-Qwen-9B-GGUF (este) | 9,41B | no disponible | MIT | GGUF + mmproj | Multimodal (imagen, video, audio), tool calling, thinking |
| Qwen/Qwen3.5-9B | ~9B | no disponible | no disponible | safetensors | Modelo upstream del que deriva la destilacion |
| XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B | 9,41B | no disponible | MIT | safetensors | Modelo base sin cuantizar |
| ggufvault/MiMo-V2.6-Distill-Qwen-9B-i1-GGUF | 9,41B | no disponible | MIT | GGUF iQuant | Variante con cuantizacion ponderada iMatrix (IQ4_NL, IQ4_XS, IQ3_M) |

No se dispone de datos de rendimiento comparado en la informacion proporcionada, por lo que la comparativa se limita a parametros, formato y licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser un modelo destilado de Qwen3.5-9B, hereda los sesgos del modelo upstream, no documentados aqui.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como todo modelo generativo de ~9B, puede producir contenido plausible pero incorrecto, especialmente en tareas de codigo y matematicas con cuantizaciones agresivas.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada en la ficha; los idiomas soportados no estan disponibles, aunque la plantilla ChatML y el linaje Qwen sugieren soporte multilingue no verificado.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, pero se recomienda revisar la licencia del modelo base y del upstream Qwen3.5-9B por si imponen condiciones adicionales.
- Caveats para produccion: las cuantizaciones Q4_K_M y Q5_K_M degradan la precision respecto a Q8_0; el soporte multimodal requiere cargar el fichero `mmproj` ademas de los pesos; el repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria extensa; la fecha de creacion (2026-12-15) y el reducido historial sugieren un artefacto reciente sin auditoria publica.
- La calibracion se realizo con un corpus hibrido de ~20.480 tokens, lo que puede no representar todos los dominios de uso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/MiMo-V2.6-Distill-Qwen-9B-GGUF
- Modelo base: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Modelo upstream: https://huggingface.co/Qwen/Qwen3.5-9B
- Variante iQuant: https://huggingface.co/ggufvault/MiMo-V2.6-Distill-Qwen-9B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
