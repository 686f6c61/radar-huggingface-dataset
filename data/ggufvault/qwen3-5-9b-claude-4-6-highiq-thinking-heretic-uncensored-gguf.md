# ggufvault/Qwen3.5-9B-Claude-4.6-HighIQ-THINKING-HERETIC-UNCENSORED-GGUF

## Resumen

Qwen3.5-9B-Claude-4.6-HighIQ-THINKING-HERETIC-UNCENSORED-GGUF es una cuantizacion en formato GGUF, realizada por el usuario ggufvault, del modelo DavidAU/Qwen3.5-9B-Claude-4.6-HighIQ-THINKING-HERETIC-UNCENSORED. Se trata de un modelo multimodal de ~9.000 millones de parametros basado en la arquitectura Qwen3_5ForConditionalGeneration, pensado para generacion de texto e imagen-texto, con soporte de vision y modo de razonamiento (etiquetas think). El modelo original deriva a su vez de trohrbaugh/Qwen3.5-9B-heretic-v2, una linea de ajuste fino orientada a eliminar restricciones de contenido (uncensored/heretic) y potenciar escritura creativa y generacion de tramas.

La relevancia de esta ficha reside en que ofrece los pesos ya cuantizados en Q8_0, Q6_K, Q5_K_M y Q4_K_M, listos para ejecutarse en llama.cpp, Ollama, LM Studio, Jan y Open WebUI, lo que reduce de forma notable los requisitos de memoria frente al modelo en precision completa. El pipeline declarado es image-text-to-text y el repositorio incluye ficheros mmproj para el proyector multimodal.

El modelo esta publicado bajo licencia Apache 2.0, con soporte de idiomas ingles y chino, y una plantilla de chat ChatML compatible con razonamiento y con llamadas a herramientas (tool calling) mediante el formato `<tool_call>`. El repositorio ocupa 32,0 GB e incluye varias cuantizaciones estaticas K-Quants.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, texto + vision) |
| Parametros totales | 8.953.803.264 (~8,95B) segun metadatos del Hub; la model card indica 9,41B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quants); IQ4_NL, IQ4_XS, IQ3_M en repositorio i1-GGUF aparte |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con mmproj para vision |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3_5ForConditionalGeneration, un transformer multimodal de ~9.000 millones de parametros con capacidad de procesamiento de texto e imagen (pipeline image-text-to-text). Incluye un proyector multimodal (mmproj) que permite el procesamiento de imagenes y, segun la plantilla Jinja embebida, tambien de video mediante los tokens `<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>` y `<|vision_end|>`. La plantilla de chat es ChatML con soporte de razonamiento (etiquetas think) y de llamadas a herramientas mediante `<tool_call>`.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset original ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La model card del repositorio GGUF solo documenta el proceso de cuantizacion: calibracion con el corpus bartowski_v6 (GGUFVault v6 Hybrid, mezcla de chat, tool calling, codigo y chain-of-thought), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, con `--chunks 40` y `--chunk 512` (~20.480 tokens de calibracion). El ajuste fino original (linea heretic/uncensored) proviene de trohrbaugh/Qwen3.5-9B-heretic-v2 y DavidAU/Qwen3.5-9B-Claude-4.6-HighIQ-THINKING-HERETIC-UNCENSORED, pero no se detallan sus hiperparametros ni datasets.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento con modo thinking (etiquetas think) heredado del modelo base.
- Procesamiento de imagen y texto (image-text-to-text) mediante mmproj; la plantilla admite tambien video.
- Soporte de tool calling / function calling con el formato `<tool_call>` y bloque `<tools>`.
- Escritura creativa, ficcion, generacion de tramas y sub-tramas, continuacion de escenas (tags: creative writing, fiction writing, plot generation, story generation, scene continue).
- Capacidad multimodal con tokens de vision (`<|vision_start|>`, `<|image_pad|>`, `<|vision_end|>`).
- Orientado a agentes y razonamiento multi-paso gracias al modo thinking y al soporte de herramientas.
- Modelo "uncensored/heretic": el ajuste fino elimina parte de las restricciones de contenido del modelo original, lo que amplia el rango de respuestas pero reduce las salvaguardas.

## Casos de uso

- Escritura creativa y generacion de ficcion: el modelo esta ajustado especificamente para generacion de tramas, sub-tramas y continuacion de escenas, por lo que resulta adecuado para asistir a autores en la produccion de borradores narrativos con coherencia de personajes y arcos argumentales.
- Generacion de codigo asistida con tool calling: al soportar el formato `<tool_call>`, puede integrarse en pipelines que invocan funciones externas (ejecucion de tests, consulta de APIs) dentro de flujos de CI/CD o asistentes de programacion.
- Analisis de imagenes en local: gracias al proyector multimodal (mmproj), permite describir, clasificar o extraer informacion de imagenes sin enviar datos a servicios en la nube, util en entornos con requisitos de privacidad.
- Chat conversacional multilingue (ingles y chino): adecuado para atencion al cliente o asistentes internos en organizaciones que operan en esos dos idiomas.
- Razonamiento matematico con modo thinking: el ajuste incluye datos de gsm8k y el modelo soporta chain-of-thought, por lo que puede emplearse en tutoria o resolucion de problemas paso a paso.
- Prototipado rapido en estaciones de trabajo: al estar cuantizado en GGUF (Q4_K_M a Q8_0), se puede desplegar en llama.cpp, Ollama o LM Studio en equipos con GPU de consumo para experimentacion y demos.
- Generacion de contenido sin filtros editoriales: el caracter "uncensored" lo hace util para proyectos de investigacion sobre sesgos, red teaming o generacion de contenido adulto o controvertido, siempre bajo responsabilidad del operador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun cuantizacion y ~9B parametros): Q8_0 ~10 GB, Q6_K ~7,5 GB, Q5_K_M ~6,5 GB, Q4_K_M ~5,5 GB; a esto hay que sumar la memoria del proyector multimodal (mmproj) y el espacio de contexto KV.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para Q8_0 con contexto amplio; RTX 3090/4080 (16-24 GB) para Q5_K_M y Q6_K.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB o superiores con Q4_K_M o Q5_K_M; en GPUs de 8 GB solo con cuantizaciones mas agresivas (no incluidas en este repositorio, disponibles en el repositorio i1-GGUF con IQ4_NL, IQ4_XS, IQ3_M).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; la model card indica compatibilidad con endpoints y runtime llama.cpp.
- Latencia y throughput estimados: no disponible (no se publican datos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-Claude-4.6-HighIQ-THINKING-HERETIC-UNCENSORED-GGUF (este) | ~8,95B (metadatos) / 9,41B (card) | no disponible | Si (vision + video en plantilla) | apache-2.0 | GGUF en HF |
| DavidAU/Qwen3.5-9B-Claude-4.6-HighIQ-THINKING-HERETIC-UNCENSORED | ~9B | no disponible | Si | apache-2.0 | Pesos originales en HF |
| trohrbaugh/Qwen3.5-9B-heretic-v2 | ~9B | no disponible | no disponible | no disponible | Pesos originales en HF |
| ggufvault/...-i1-GGUF (variante iMatrix) | ~9B | no disponible | Si | apache-2.0 | GGUF con cuantizaciones IQ en HF |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El ajuste "uncensored/heretic" elimina o reduce las salvaguardas del modelo original, por lo que puede generar contenido sensible, ofensivo o inapropiado; no es adecuado para despliegues orientados al publico sin filtros adicionales.
- Riesgo de alucinacion inherente a modelos de ~9B; no se han publicado evaluaciones de fidelidad.
- Soporte de idiomas limitado a ingles y chino; el rendimiento en castellano no esta documentado y previsiblemente sera inferior.
- Longitud de contexto no disponible: no se puede garantizar el comportamiento en conversaciones o documentos largos.
- La licencia Apache 2.0 permite uso comercial, pero el caracter "heretic" traslada al operador la responsabilidad legal y etica del contenido generado.
- El repositorio ocupa 32 GB e incluye varias cuantizaciones; conviene descargar solo el fichero necesario.
- La discrepancia entre el conteo de parametros del Hub (~8,95B) y la model card (9,41B) no esta explicada.
- No se documentan datos de entrenamiento del ajuste fino original, lo que dificulta evaluar sesgos heredados.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Qwen3.5-9B-Claude-4.6-HighIQ-THINKING-HERETIC-UNCENSORED-GGUF
- Modelo base: https://huggingface.co/DavidAU/Qwen3.5-9B-Claude-4.6-HighIQ-THINKING-HERETIC-UNCENSORED
- Linea upstream: https://huggingface.co/trohrbaugh/Qwen3.5-9B-heretic-v2
- Variante iMatrix (IQ): https://huggingface.co/ggufvault/Qwen3.5-9B-Claude-4.6-HighIQ-THINKING-HERETIC-UNCENSORED-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
