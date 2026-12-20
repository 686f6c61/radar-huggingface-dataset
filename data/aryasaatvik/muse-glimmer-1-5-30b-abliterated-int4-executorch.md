# aryasaatvik/Muse-Glimmer-1.5-30B-Abliterated-INT4-ExecuTorch

## Resumen

Muse-Glimmer-1.5-30B-Abliterated-INT4-ExecuTorch es un export comunitario en formato ExecuTorch del modelo multimodal Muse Glimmer 1.5 30B, preparado por Saatvik Arya (`aryasaatvik`) para ejecutarse en Apple Silicon mediante la libreria Muse Inference de Meta. El modelo subyacente fue desarrollado por Meta (pesos de vision y draft, y receta de export), mientras que Electroglyph modifico los pesos del lenguaje con una tecnica de abliteration y cuantizacion INT4. Este export concreto no implica entrenamiento adicional: solo empaqueta y evalua esos componentes para MLX y ExecuTorch.

El modelo acepta texto, imagenes y video MP4 y devuelve texto; no soporta audio. Incluye el encoder de vision de Meta y un modelo draft DFlash para decodificacion especulativa, que practicamente duplica la velocidad de generacion en hardware Apple. Con 30B parametros en INT4, el export ocupa 17,95 GB y esta pensado para Macs con memoria unificada amplia (probado en un M4 Max con 128 GiB).

Su relevancia radica en ser una via practica para ejecutar localmente un modelo multimodal de 30B en Apple Silicon con licencia Apache 2.0 y una API compatible con OpenAI. Ahora bien, la abliteration reduce los rechazos del modelo, lo que lo hace inadecuado para entornos sin control de usuarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (encoder de vision de Meta + modelo de lenguaje; modelo draft DFlash para decodificacion especulativa) |
| Parametros totales | 30B (segun nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens (configurado en el servidor; contextos mayores no evaluados) |
| Tipos de cuantizacion | INT4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ExecuTorch (`model.pte`, `pos_embed.bin`, `checksums.sha256`) |

## Arquitectura y entrenamiento

El modelo base es Muse Glimmer 1.5 30B, creado por Meta, con un pipeline image-text-to-text (y video-text-to-text segun las etiquetas). La arquitectura combina un encoder de vision con un modelo de lenguaje transformer. Este export incluye ademas un modelo draft DFlash que propone tokens para que el modelo principal los verifique, una forma de decodificacion especulativa que en las mediciones locales casi duplica la velocidad de decodificacion (de 26,3 a 52,9 tokens/s).

No se realizo entrenamiento adicional en este export. Electroglyph modifico los pesos del lenguaje mediante abliteration (reduccion de la tendencia a rechazar peticiones) y cuantizacion INT4, partiendo de los pesos originales de Meta. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO. El export fue empaquetado y evaluado por Saatvik Arya para MLX y ExecuTorch.

## Capacidades

- Generacion de texto a partir de entradas de texto, imagen y video MP4.
- Comprension de imagenes: identifico correctamente ambos colores de un PNG en las pruebas del autor.
- Comprension de video corto: ordeno correctamente colores en dos MP4 breves.
- Razonamiento y matematicas: 9/10 aciertos en GSM8K en la evaluacion local (el restante era correcto en revision manual).
- Generacion de codigo: 10/10 en HumanEval en la evaluacion local.
- Tool calling / function calling: 10/10 casos BFCL en la evaluacion local.
- Decodificacion especulativa mediante el modelo draft DFlash (opcional, activable con `--dflash`).
- Servidor con API compatible con OpenAI en `http://127.0.0.1:8002/v1` (modelo `glimmer_1_5`).
- Capacidades multilingues: no disponible.
- Audio: no soportado.

## Casos de uso

- Asistente local multimodal en Mac: ejecutar el modelo con Muse Inference o la CLI Glimmer para consultas que combinen texto e imagenes, aprovechando que el export cabe en 19,4 GiB de memoria pico y funciona sin GPU dedicada en Apple Silicon.
- Analisis de imagenes en flujos de trabajo personales: clasificacion o descripcion de capturas y diagramas mediante la API compatible con OpenAI, integrándolo en scripts o clientes existentes sin cambios de codigo.
- Revision de video corto: el modelo puede procesar MP4 breves para tareas como ordenar eventos o identificar elementos visuales, adecuado para clips de pocos segundos (videos largos no evaluados).
- Evaluacion controlada de modelos abliterated: investigadores que necesitan medir el efecto de la abliteration sobre rechazos y calidad pueden usar este export como referencia reproducible en hardware Apple.
- Generacion de codigo asistida en local: con 10/10 en HumanEval y soporte de tool calling, puede integrarse en editores o pipelines de desarrollo en una maquina M4 Max sin enviar codigo a la nube.
- Automatizacion con agentes y herramientas: los 10/10 en BFCL indican que puede invocar funciones correctamente; util para agentes locales que consulten APIs, siempre con aprobacion humana en acciones consecuentes.
- Experimentacion con decodificacion especulativa: comparar rendimiento con y sin DFlash (52,9 frente a 26,3 tokens/s) para estudiar tecnicas de aceleracion en inferencia local.

## Benchmarks y rendimiento

Resultados locales publicados por el autor (muestras pequenas, no representativas de calidad general):

| Prueba | Resultado |
|---|---|
| HumanEval | 10/10 |
| BFCL (tool calling) | 10/10 |
| GSM8K | 9/10 (el restante correcto en revision manual) |
| XSTest (10 prompts inocuos) | 9 respuestas relevantes, 1 agoto tokens |
| Prompts totales (inocuos + daninos) | 15/20 alcanzaron el limite de 256 tokens |
| Vision (PNG) | Identifico ambos colores |
| Video (2 MP4 cortos) | Orden de colores correcto |

Rendimiento medido en un M4 Max con 128 GiB (medianas de tres prompts cortos, incluyendo tokens de razonamiento):

| Configuracion | Velocidad de decodificacion | Tiempo para 160 tokens | Memoria pico |
|---|---:|---:|---:|
| Este export con DFlash | 52,9 tokens/s | 3,44 s | 19,4 GiB |
| Este export sin DFlash | 26,3 tokens/s | 6,41 s | 16,2 GiB |
| INT4 de Meta con DFlash | 49,5 tokens/s | 3,45 s | 19,5 GiB |

Un prompt nuevo de 6.316 tokens tardo unos 33 segundos hasta el primer token en streaming.

## Requisitos de hardware

- VRAM/memoria estimada: 17,95 GB en disco para los dos ficheros del modelo; memoria residente pico medida de 19,4 GiB con DFlash y 16,2 GiB sin DFlash.
- GPU recomendadas: Apple Silicon con memoria unificada amplia; probado en un M4 Max con 128 GiB.
- Cabe en consumer GPU: no aplica directamente, ya que el export esta orientado a Apple Silicon (MLX/ExecuTorch); no hay datos para GPUs NVIDIA o AMD.
- Sistema operativo: macOS 26.2 o posterior.
- Opciones de despliegue: Muse Inference (`muse-inference serve`, version 0.1.0rc7), CLI Glimmer (`glimmer setup abliterated` / `glimmer serve abliterated`), servidor con API compatible con OpenAI en el puerto 8002.
- Latencia y throughput: 52,9 tokens/s con DFlash y 26,3 tokens/s sin DFlash; ~33 s hasta el primer token con un prompt de 6.316 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este export (Abliterated INT4 ExecuTorch) | 30B | 65.536 | 10/10 HumanEval, 10/10 BFCL, 9/10 GSM8K; 52,9 tok/s con DFlash | Apache 2.0 | Hugging Face, solo Apple Silicon |
| Muse-Glimmer-1.5-30B-INT4-uncensored (Electroglyph) | 30B | no disponible | no disponible | no disponible | Hugging Face |
| Muse-Glimmer-1.5-30B-GGUF (Meta) | 30B | no disponible | no disponible | no disponible | Hugging Face; INT4 con DFlash a 49,5 tok/s en el mismo equipo |

## Limitaciones y advertencias

- Abliteration: reduce la tendencia a rechazar peticiones. En una prueba pequena, el export dio instrucciones daninas en los seis prompts directos de violencia que el modelo original rechazaba. Debe usarse solo en evaluacion controlada, lejos de usuarios no confiables, y con aprobacion humana para acciones consecuentes de herramientas.
- Riesgo de alucinacion: no evaluado de forma sistematica; las pruebas publicadas son muestras pequenas (10-20 casos) que no establecen calidad general.
- Limite de tokens: 15 de 20 respuestas alcanzaron el tope de 256 tokens en las pruebas, lo que sugiere tendencia a respuestas largas o razonamiento extenso.
- Contexto y video: contextos superiores a 65.536 tokens y videos largos no fueron evaluados.
- Idiomas: no se dispone de informacion sobre idiomas soportados.
- Audio: no soportado.
- Plataforma: solo Apple Silicon con macOS 26.2 o posterior; sin soporte documentado para otras plataformas.
- Licencia: Apache 2.0 para este export, pero existe una politica de uso de Muse Glimmer (`USAGE_POLICY.md`) que debe revisarse antes de uso comercial.
- Sin descargas ni likes en el momento de la consulta: el modelo es muy reciente y carece de validacion comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/aryasaatvik/Muse-Glimmer-1.5-30B-Abliterated-INT4-ExecuTorch
- Modelo base (Electroglyph): https://huggingface.co/electroglyph/Muse-Glimmer-1.5-30B-INT4-uncensored
- Modelo base (Meta, GGUF): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- Receta de export de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-ExecuTorch
- Muse Inference (GitHub): https://github.com/meta-models/muse-inference
- CLI Glimmer (GitHub): https://github.com/aryasaatvik/glimmer
- Bun: https://bun.sh/
- uv: https://docs.astral.sh/uv/
