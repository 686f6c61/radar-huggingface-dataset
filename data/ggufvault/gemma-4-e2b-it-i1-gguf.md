# ggufvault/gemma-4-E2B-it-i1-GGUF

## Resumen

`ggufvault/gemma-4-E2B-it-i1-GGUF` es una cuantización en formato GGUF del modelo multimodal `google/gemma-4-E2B-it`, publicada por el usuario ggufvault. Se trata de una reedición "i1-GGUF" con cuantizaciones ponderadas mediante iMatrix (perfiles IQ4_NL, IQ4_XS e IQ3_M) generadas con llama.cpp, orientadas a despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI. El modelo base pertenece a la familia Gemma 4 de Google y adopta la arquitectura `Gemma4ForConditionalGeneration`, con pipeline `image-text-to-text` (entrada de imagen y texto, salida de texto).

El modelo base es de tipo instruction-tuned ("it") y está pensado para conversación multimodal, tool calling y razonamiento en varios pasos. La cuantización reduce el peso de los 4.647.450.147 parámetros de los metadatos del Hub (la model card cita 5,12B) a ficheros manejables para equipos de consumo, manteniendo una plantilla de chat Jinja2 completa (Gemma 4 Turn Format) y un proyector multimodal (`mmproj`) para el procesamiento de visión.

Su relevancia radica en que ofrece una vía práctica de ejecutar un modelo multimodal moderno de aproximadamente 5B parámetros en hardware modesto, con cuantizaciones de 3 y 4 bits optimizadas por iMatrix y con soporte de tool calling en el formato de turnos de Gemma 4. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Gemma4ForConditionalGeneration` (transformer multimodal con proyector de visión) |
| Parametros totales | 4.647.450.147 segun metadatos del Hub; la model card indica 5,12B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (iMatrix / i1-GGUF); las K-quants estáticas Q8_0, Q6_K, Q5_K_M y Q4_K_M están en un repo separado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con fichero `mmproj` para visión) |

Datos adicionales del repositorio: tamaño del repo 11,8 GB, 3.564 descargas, 0 likes, creado el 2026-12-14 y actualizado el 2026-12-21. Modelo base: `google/gemma-4-E2B-it` (linaje `google/gemma-4-E2B`).

## Arquitectura y entrenamiento

La arquitectura declarada es `Gemma4ForConditionalGeneration`, una variante multimodal de la familia Gemma 4 que combina un modelo de lenguaje con un codificador de visión y un proyector, lo que permite el pipeline `image-text-to-text` y la etiqueta `any-to-any`. La model card no detalla el número de capas, la dimensión oculta, el mecanismo de atención ni la longitud de contexto del modelo base, por lo que esos datos quedan como no disponibles.

En cuanto al proceso de cuantización, el autor indica que se ha realizado con llama.cpp usando cuantizaciones ponderadas iMatrix y un perfil de protección de tensores `sota_protect` con el corpus de referencia `bartowski_v6`. El corpus de calibración es "GGUFVault v6 Hybrid (Chat + Tool + Code + CoT)" y se compone de `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con `--chunks 40` y `--chunk 512` (aproximadamente 20.480 tokens de calibración). La model card también menciona los valores por defecto de muestreo del `generation_config.json` del modelo base: `temperature=1.0`, `top_p=0.95`, `top_k=64`. No se proporcionan detalles sobre el entrenamiento original del modelo base (número de tokens, composición del dataset, RLHF/DPO).

## Capacidades

- Generación de texto y conversación multi-turno con plantilla de chat Gemma 4 Turn Format (stop tokens `<turn|>` y `<eos>`).
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), con fichero `mmproj` para el proyector de visión.
- Tool calling / function calling: la plantilla Jinja2 incluye macros para formatear parámetros de herramientas (`format_parameters`), lo que indica soporte estructurado de llamadas a funciones.
- Razonamiento en varios pasos: la model card menciona "thinking content-ordering" en la plantilla, lo que sugiere soporte de modo de razonamiento (etiquetas think).
- Capacidades multilingües: no disponible (el campo de idiomas del Hub está vacío).
- Etiqueta `any-to-any`, lo que sugiere versatilidad de modalidades de entrada/salida, aunque la model card solo detalla imagen-texto.

## Casos de uso

- Asistente multimodal local: ejecutar el modelo con Ollama o llama.cpp para responder preguntas sobre imágenes (capturas de pantalla, documentos escaneados, fotos) en un portátil con GPU de consumo, gracias a las cuantizaciones IQ4 e IQ3.
- Automatización de atención al cliente con visión: el modelo puede recibir una imagen del usuario (por ejemplo, un recibo o un error en pantalla) y responder en texto, integrándose en un flujo conversacional con la plantilla de turnos de Gemma 4.
- Agentes con tool calling: la plantilla incluye soporte de function calling, por lo que puede usarse como núcleo de un agente que invoque APIs externas en pipelines de automatización.
- Generación de código asistida: el corpus de calibración incluye instrucciones de código Python (`python_code_instructions_18k_alpaca`), lo que sugiere que la cuantización preserva capacidades de generación de código para autocompletado o revisión en editores locales.
- Razonamiento matemático en local: el corpus de calibración incluye `gsm8k`, lo que indica que el modelo está orientado a problemas aritméticos de varios pasos; útil para tutores o asistentes de estudio sin conexión.
- Prototipado de investigación en multimodalidad: al ser un GGUF cuantizado con proyector `mmproj`, permite experimentar con modelos visión-lenguaje en entornos sin acceso a GPUs de datacenter, usando LM Studio o Jan.
- Despliegue en entornos con restricciones de conectividad: al ejecutarse localmente con llama.cpp, es adecuado para escenarios de privacidad donde los datos de imagen no deben salir del dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona la etiqueta `eval-results`, pero no incluye tablas con métricas (MMLU, HumanEval, GSM8K u otras) en el contenido proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo ocupa 11,8 GB e incluye varias cuantizaciones. Para un modelo de ~4,6-5,1B parámetros, las cuantizaciones IQ4_NL e IQ4_XS suelen situarse en torno a 3-4 GB de pesos y las IQ3_M en torno a 2,5-3 GB, más el proyector `mmproj` y la caché KV; estos valores son estimaciones orientativas, no datos publicados en la ficha.
- GPU recomendadas: no disponible en la información proporcionada.
- ¿Cabe en GPU de consumo? Por el tamaño de las cuantizaciones IQ4 e IQ3, es plausible que quepa en GPUs de consumo con 8-12 GB de VRAM, pero no hay confirmación en la model card.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI (mencionados explícitamente en la model card).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han proporcionado datos de benchmarks ni de modelos comparables en la información disponible. Como referencia estructural, el propio autor publica una versión con K-quants estáticas (`ggufvault/gemma-4-E2B-it-GGUF`) del mismo modelo base, que difiere en el método de cuantización (Q8_0, Q6_K, Q5_K_M, Q4_K_M frente a IQ4_NL, IQ4_XS, IQ3_M con iMatrix).

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/gemma-4-E2B-it-i1-GGUF | ~4,6-5,1B | no disponible | IQ4_NL, IQ4_XS, IQ3_M (iMatrix) | Apache 2.0 | Hugging Face |
| ggufvault/gemma-4-E2B-it-GGUF | ~4,6-5,1B | no disponible | Q8_0, Q6_K, Q5_K_M, Q4_K_M | Apache 2.0 | Hugging Face |
| google/gemma-4-E2B-it (base) | ~4,6-5,1B | no disponible | pesos originales | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no se documenta en la model card; como todo modelo de lenguaje, existe riesgo inherente, especialmente en tareas de visión.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están disponibles, lo que impide evaluar su idoneidad para documentos largos o lenguas distintas del inglés.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `google/gemma-4-E2B-it` por si hubiera términos adicionales no reflejados en esta ficha.
- Caveats para producción: las cuantizaciones de 3 y 4 bits (IQ3_M, IQ4_XS) degradan la precisión respecto a los pesos originales; para tareas sensibles conviene usar cuantizaciones mayores (Q6_K, Q8_0) del repo alternativo. El autor no publica métricas de degradación por cuantización.
- El repositorio tiene 0 likes y fue creado recientemente (2026-12-14), por lo que la validación comunitaria es limitada.
- La model card cita 5,12B parámetros mientras que los metadatos del Hub indican 4.647.450.147; esta discrepancia debe tenerse en cuenta al planificar recursos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/gemma-4-E2B-it-i1-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Linaje upstream: https://huggingface.co/google/gemma-4-E2B
- Repo con K-quants estáticas: https://huggingface.co/ggufvault/gemma-4-E2B-it-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
