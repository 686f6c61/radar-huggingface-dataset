# ggufvault/OmniCoder-9B-i1-GGUF

## Resumen

OmniCoder-9B-i1-GGUF es la version cuantizada en formato GGUF del modelo multimodal Tesslate/OmniCoder-9B, un modelo de 9,41 mil millones de parametros orientado a generacion de codigo, uso de herramientas y razonamiento agente. La cuantizacion la publica el usuario ggufvault bajo la edicion i1-GGUF, que emplea matrices de importancia (iMatrix) para preservar la calidad en cuantizaciones agresivas de 4 y 3 bits. El modelo base deriva de la familia Qwen3.5 y utiliza la arquitectura Qwen3_5ForConditionalGeneration con soporte de vision.

El modelo resuelve la necesidad de desplegar localmente un asistente de programacion con capacidades multimodales (procesamiento de imagenes y texto) en hardware de consumo, algo dificil con pesos en precision completa. Los archivos GGUF incluyen el proyector multimodal (mmproj), lo que permite ejecutar inferencia image-text-to-text en llama.cpp, Ollama, LM Studio y otros runtimes locales. Su relevancia actual radica en la combinacion de tamano contenido, licencia Apache 2.0 permisiva y soporte de tool calling y modo de razonamiento, caracteristicas muy demandadas en flujos de trabajo de agentes de codigo.

Los pesos completos del modelo base suman 8.953.803.264 parametros segun los metadatos del Hub, aunque la model card declara 9,41B. El repositorio ocupa 18,4 GB y ofrece cuantizaciones IQ4_NL, IQ4_XS e IQ3_M calibradas con un corpus hibrido de chat, herramientas, codigo y cadena de pensamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal con proyector de vision) |
| Parametros totales | 9,41B (model card); 8.953.803.264 segun metadatos del Hub |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (iMatrix); estaticos K-quants Q8_0, Q6_K, Q5_K_M, Q4_K_M en repo separado |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con mmproj para vision) |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura Qwen3_5ForConditionalGeneration, un transformer multimodal que combina un backbone de lenguaje con un proyector de vision y tokens especiales de vision (`<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>`, `<|vision_end|>`). El modelo base Tesslate/OmniCoder-9B fue afinado mediante SFT sobre Qwen/Qwen3.5-9B, segun los tags de la model card, con enfasis en codigo, uso de agentes y razonamiento.

La cuantizacion i1-GGUF de ggufvault se genero con llama.cpp usando matrices de importancia (imatrix) calibradas sobre el corpus bartowski_v6, una mezcla estratificada de multi-turno de chat, function/tool calling, cadena de pensamiento matematica y fragmentos de codigo. La composicion del dataset de calibracion incluye Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, procesado con `--chunks 40` y `--chunk 512` (aproximadamente 20.480 tokens de calibracion). La cuantizacion aplica una proteccion de tensores (`sota_protect`) para preservar capas criticas en bits bajos.

## Capacidades

- Generacion de texto y razonamiento en ingles.
- Generacion y comprension de codigo, con enfasis en tareas de programacion.
- Razonamiento matematico (la model card reporta resultados en AIME 2025).
- Capacidades multimodales de vision: procesamiento de imagenes y video (image-text-to-text) mediante el proyector mmproj.
- Soporte de tool calling / function calling con formato `<tool_call>` y bloque `<tools>` en el prompt.
- Soporte de agentes y razonamiento multi-paso, con plantilla de chat ChatML compatible con modo thinking.
- Capacidades multilingues limitadas al ingles segun los metadatos.
- Compatibilidad con `--jinja` y plantillas de chat embebidas en el GGUF.

## Casos de uso

- Asistente de programacion local: el modelo puede integrarse en editores (VS Code via extensiones con backend llama.cpp) para autocompletado, explicacion y refactorizacion de codigo, aprovechando su entrenamiento SFT en codigo y su soporte de tool calling para invocar herramientas del IDE.
- Agentes de codigo en CI/CD: con soporte de function calling y razonamiento multi-paso, puede actuar como agente que lee errores de build, propone parches y ejecuta llamadas a herramientas definidas en el prompt.
- Analisis de capturas y diagramas tecnicos: gracias al proyector de vision, puede extraer texto de capturas de pantalla, interpretar diagramas de arquitectura o revisar interfaces de usuario junto con codigo asociado.
- Atencion al cliente tecnica en ingles: gestiona conversaciones multi-turno con formato ChatML y puede invocar funciones para consultar estado de tickets o bases de conocimiento.
- Tutor de matematicas y razonamiento: los resultados reportados en AIME 2025 indican capacidad para problemas matematicos complejos, util en plataformas educativas que requieren modelos ejecutables en local.
- Despliegue en entornos sin conexion: al ofrecerse en GGUF con cuantizaciones IQ4_XS e IQ3_M, es adecuado para estaciones de trabajo o portatiles sin GPU dedicada que necesitan capacidades de codigo y vision sin enviar datos a la nube.
- Prototipado de asistentes multimodales en Ollama o LM Studio: la disponibilidad de mmproj y plantillas Jinja embebidas simplifica la puesta en marcha de demos de image-text-to-text.

## Benchmarks y rendimiento

La model card recoge los siguientes resultados del modelo base Tesslate/OmniCoder-9B:

| Benchmark | Score |
|---|---|
| AIME 2025 (pass@5) | 90 |
| AIME 2025 (pass@1) | 83,8 |
| AIME 2025 (pass@3) | 86,4 |
| AIME 2025 (pass rate) | 28,1 |

No se han publicado resultados de benchmarks propios de las cuantizaciones GGUF en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 5-6 GB para IQ4_XS/IQ4_NL y 4-5 GB para IQ3_M, mas el proyector mmproj (no se especifica tamano exacto en la informacion disponible).
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090 para cuantizaciones de 4 bits; A100/H100 solo si se requiere alto throughput en servidor.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas para IQ4_XS y 5 GB o mas para IQ3_M, siempre que se deje margen para el contexto.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (mencionados en la model card).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| OmniCoder-9B-i1-GGUF | 9,41B | no disponible | apache-2.0 | GGUF (iMatrix) + mmproj | Multimodal, tool calling, modo thinking |
| Tesslate/OmniCoder-9B | 9,41B | no disponible | apache-2.0 | safetensors | Modelo base sin cuantizar |
| Qwen/Qwen3.5-9B | no disponible | no disponible | no disponible | no disponible | Linea upstream del modelo |
| ggufvault/OmniCoder-9B-GGUF | 9,41B | no disponible | apache-2.0 | GGUF (K-quants estaticos) | Variante con Q8_0, Q6_K, Q5_K_M, Q4_K_M |

## Limitaciones y advertencias

- Idioma: los metadatos declaran solo ingles; el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede generar codigo o respuestas incorrectas; conviene validar en produccion.
- Sesgos conocidos: no disponible.
- Longitud de contexto: no disponible en la informacion proporcionada; debe consultarse la model card del modelo base antes de desplegar.
- Licencia Apache 2.0: permite uso comercial, pero el modelo deriva de Qwen3.5 y conviene revisar los terminos de la linea upstream.
- Cuantizaciones de 3 bits (IQ3_M): pueden degradar la calidad en tareas de codigo y matematicas; se recomienda IQ4_XS o superior para uso en produccion.
- El proyector multimodal (mmproj) debe descargarse y configurarse por separado en el runtime; sin el, las capacidades de vision no funcionan.
- La discrepancia entre 8,95B (metadatos del Hub) y 9,41B (model card) debe tenerse en cuenta al planificar requisitos de memoria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/OmniCoder-9B-i1-GGUF
- Modelo base: https://huggingface.co/Tesslate/OmniCoder-9B
- Linea upstream: https://huggingface.co/Qwen/Qwen3.5-9B
- Variante con K-quants estaticos: https://huggingface.co/ggufvault/OmniCoder-9B-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
