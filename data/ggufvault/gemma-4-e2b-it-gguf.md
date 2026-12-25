# ggufvault/gemma-4-E2B-it-GGUF

## Resumen

`ggufvault/gemma-4-E2B-it-GGUF` es la edición cuantizada en formato GGUF del modelo multimodal `google/gemma-4-E2B-it`, publicado por el usuario ggufvault el 14 de diciembre de 2026. El modelo base pertenece a la familia Gemma 4 de Google y emplea la arquitectura `Gemma4ForConditionalGeneration`, con alrededor de 5,12 mil millones de parámetros según la model card y 4.647.450.147 parámetros según los metadatos del Hub. Su pipeline es `image-text-to-text` y tambien figura etiquetado como `any-to-any`, por lo que admite entradas de texto e imagen.

La relevancia de esta versión radica en que traduce un modelo multimodal de ~5 B de parámetros a cuantizaciones estáticas de llama.cpp (`Q8_0`, `Q6_K`, `Q5_K_M` y `Q4_K_M`), acompañadas de un proyector multimodal `mmproj`, lo que permite ejecutarlo en local con Ollama, llama.cpp, LM Studio, Jan o Open WebUI. La licencia declarada es Apache 2.0 y el repositorio ocupa 17,9 GB, con 1.936 descargas acumuladas en el momento de la consulta.

Se trata de un modelo orientado a conversación instruida, con plantilla de chat Gemma 4 Turn Format (preparada para `--jinja`) y con soporte de llamadas a herramientas según la plantilla incluida. La información pública disponible no detalla la longitud de contexto, los idiomas ni los resultados de evaluación del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `Gemma4ForConditionalGeneration` (modelo multimodal texto-imagen) |
| Parámetros totales | 5,12 B según la model card; 4.647.450.147 según metadatos del Hub |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF estáticos: `Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M` (los iQuants `IQ4_NL`, `IQ4_XS`, `IQ3_M`, etc. se publican en otro repositorio) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) + `mmproj` para la parte de visión |

## Arquitectura y entrenamiento

El modelo base es `google/gemma-4-E2B-it`, derivado de `google/gemma-4-E2B`. La arquitectura declarada es `Gemma4ForConditionalGeneration`, un modelo condicional multimodal que combina un componente de lenguaje con un proyector de imagen (`mmproj` en la conversión a GGUF). La model card no especifica el número de capas, dimensiones ocultas, tipo de atención ni longitud de contexto. No hay datos públicos en la información disponible sobre el número de tokens de entrenamiento, la composición del corpus original, ni sobre si el modelo base se ajustó con RLHF o DPO.

En cuanto al proceso de cuantización, ggufvault emplea un corpus de calibración denominado `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. El objetivo declarado es una mezcla estratificada de dominios: chat multiturno, llamadas a funciones/herramientas, razonamiento matemático con cadena de pensamiento y fragmentos de código. Los parámetros de calibración son `--chunks 40` y `--chunk 512`, aproximadamente 20.480 tokens de calibración. La plantilla de chat embebida en el GGUF es la plantilla canónica de Gemma 4 (18.566 caracteres), con tokens de parada `<turn|>` y `<eos>`, y valores por defecto de muestreo `temperature=1.0`, `top_p=0.95`, `top_k=64`.

## Capacidades

- Generación de texto conversacional en modo instruido (`-it`), con plantilla de chat de turnos de Gemma 4.
- Comprensión de imágenes en combinación con texto (pipeline `image-text-to-text`, etiqueta `any-to-any`), mediante el proyector `mmproj`.
- Soporte de llamadas a herramientas/funciones: la plantilla Jinja2 incluida define macros `format_parameters` con `description`, `type`, `enum`, `items` y `required`, orientadas a bucles de tool calling.
- Modo de razonamiento con contenido de "thinking", mencionado en la cabecera de la plantilla de chat (ordenación de contenido de pensamiento y cierres de turno).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` indica que puede servirse a través de la infraestructura de endpoints de Hugging Face.

## Casos de uso

- Asistente conversacional local con imágenes: el modelo puede responder preguntas sobre capturas de pantalla, fotografías o documentos escaneados usando el archivo `mmproj` junto con la cuantización `Q4_K_M` o `Q5_K_M`, lo que permite ejecutarlo en un equipo de sobremesa sin GPU dedicada.
- Automatización de atención al cliente con entrada visual: en un chat de soporte, el usuario adjunta una imagen del error y el modelo extrae los detalles relevantes para continuar la conversación multiturno con la plantilla de turnos incluida.
- Agentes con llamadas a herramientas: la plantilla incorpora macros para describir parámetros de funciones con enums y arrays; se puede usar el modelo en un bucle de agente que consulte APIs o bases de datos locales a través de Ollama o llama.cpp.
- Generación asistida de código en local: la calibración incluye `python_code_instructions_18k_alpaca`, y el modelo instruido puede integrarse en un flujo de autocompletado o revisión de código dentro de editores como LM Studio o Jan.
- Razonamiento matemático paso a paso: la calibración incorpora `gsm8k` y la plantilla contempla contenido de pensamiento, lo que permite usarlo en cuadernos de análisis para resolver problemas aritméticos y explicar el procedimiento.
- Despliegue en entornos sin conexión: al ser GGUF con licencia Apache 2.0, encaja en estaciones de trabajo con restricciones de red o de confidencialidad, ejecutando `llama.cpp` directamente desde disco.
- Prototipado de aplicaciones multimodal en Open WebUI: la compatibilidad declarada con Open WebUI, Jan, LM Studio y Ollama permite levantar una interfaz web con visión sin escribir código de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona la etiqueta `eval-results`, pero no incluye cifras de MMLU, HumanEval, GSM8K ni de evaluaciones multimodales.

## Requisitos de hardware

- VRAM estimada para inferencia: no hay mediciones publicadas en la información disponible. Como referencia, el repositorio completo ocupa 17,9 GB y alberga las cuatro cuantizaciones más el `mmproj`; cada archivo individual pesará una fracción de ese total según el nivel de cuantización.
- GPU recomendadas: no disponible. La model card no indica modelos concretos como A100, H100 o RTX 4090.
- Encaje en GPU de consumo: no confirmado por el autor. El tamaño de ~5 B de parámetros es compatible en principio con tarjetas de consumo de 8 a 16 GB usando cuantizaciones K, pero no hay cifras verificadas en la información proporcionada.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, según la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/gemma-4-E2B-it-GGUF | ~5,12 B (GGUF) | no disponible | Sí (`mmproj`, image-text-to-text) | Apache 2.0 | Hub de Hugging Face (1.936 descargas) |
| ggufvault/gemma-4-E2B-it-i1-GGUF | ~5,12 B | no disponible | Sí | Apache 2.0 | Hub de Hugging Face (cuantizaciones iQuant) |
| google/gemma-4-E2B-it | ~5,12 B | no disponible | Sí | Apache 2.0 | Hub de Hugging Face (modelo base en pesos completos) |
| google/gemma-4-E2B | ~5,12 B | no disponible | Sí | Apache 2.0 | Hub de Hugging Face (base sin instruir) |

No se dispone de datos de rendimiento comparado en la información proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos demográficos, culturales ni de otro tipo; no hay evaluación de sesgo disponible.
- Riesgo de alucinación: no se han publicado tasas de alucinación ni evaluaciones de fidelidad; en tareas de agentes con herramientas conviene validar las llamadas generadas.
- Longitud de contexto e idiomas no están documentados en la información disponible, por lo que no se puede garantir un comportamiento fiable más allá de los turnos de prueba que el desarrollador realice.
- Las cuantizaciones K implican pérdida de precisión frente a los pesos completos originales; la model card no cuantifica esa degradación.
- La licencia Apache 2.0 facilita el uso comercial, pero conviene revisar la licencia del modelo base `google/gemma-4-E2B-it` antes de redistribuir.
- El archivo `mmproj` es necesario para el uso con imágenes; desplegarlo sin él reduce el modelo a conversación de solo texto.
- Repositorio con escasa adopción (0 likes) y creado recientemente (diciembre de 2026): conviene verificar la integridad de los archivos GGUF antes de usarlo en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ggufvault/gemma-4-E2B-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Linaje upstream: https://huggingface.co/google/gemma-4-E2B
- Repositorio de cuantizaciones iQuant: https://huggingface.co/ggufvault/gemma-4-E2B-it-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
