# ggufvault/gemma-3-1b-it-heretic-extreme-uncensored-abliterated-GGUF

## Resumen

`gemma-3-1b-it-heretic-extreme-uncensored-abliterated-GGUF` es una cuantizacion en formato GGUF de un modelo derivado de Google Gemma 3 1B Instruct. El repositorio lo publica el usuario `ggufvault`, que toma como base el modelo `DavidAU/gemma-3-1b-it-heretic-extreme-uncensored-abliterated`, a su vez derivado de `google/gemma-3-1b-it`. Se trata, por tanto, de un modelo de 1.000 millones de parametros orientado a generacion de texto conversacional, con la particularidad de haber sido sometido a tecnicas de "abliteracion" y "decensoring" (etiquetadas como heretic/uncensored) para reducir los rechazos del modelo original.

El modelo conserva la arquitectura `Gemma3ForCausalLM` (variante `gemma3_text`), con una ventana de contexto de 32.768 tokens y una plantilla de chat Gemma. Su relevancia ahora es doble: por un lado, ofrece una opcion ligera (menos de 1.000 millones de parametros) ejecutable en CPU y GPU de consumo; por otro, permite experimentar con modelos sin las restricciones de rechazo del modelo instruct original, lo que interesa a desarrolladores que investigan alineacion, seguridad y evaluacion de modelos.

La cuantizacion se ha realizado con `llama.cpp` en K-Quants estaticos (Q8_0, Q6_K, Q5_K_M y Q4_K_M), lo que facilita su despliegue con Ollama, llama.cpp, LM Studio, Jan y Open WebUI. El repo ocupa 3,7 GB e incluye una calibracion híbrida (chat, tool calling, codigo y cadena de pensamiento) llamada `bartowski_v6`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (`Gemma3ForCausalLM`, variante `gemma3_text`) |
| Parametros totales | 999.885.952 (aproximadamente 1.000 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); variantes iQuants IQ4_NL, IQ4_XS, IQ3_M en repo separado |
| Idiomas soportados | no disponible |
| Licencia | other (no se especifica el texto completo de la licencia en la informacion disponible) |
| Formato de pesos | GGUF (safetensors no disponible en este repo) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Gemma 3 1B Instruct de Google, del tipo transformer causal con atencion y dimensiones propias de la familia 1B. No hay informacion detallada sobre el numero de capas, cabezas o dimension del modelo en la model card. La ventana de contexto maxima declarada es de 32.768 tokens y la plantilla de chat emplea las etiquetas `<bos>`, `<start_of_turn>`, `<end_of_turn>` y `<start_of_image>`, lo que indica compatibilidad heredada con entradas que incluyan imagenes a nivel de plantilla, aunque no se confirma que este modelo concreto tenga la torre de vision activa (la arquitectura indica `gemma3_text`).

El proceso de entrenamiento original no se detalla en la informacion disponible: no se indican tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO. Lo que si se explicita es la etapa de postprocesado: el modelo base `DavidAU/gemma-3-1b-it-heretic-extreme-uncensored-abliterated` aplica tecnicas de abliteracion y "decensoring" (heretic) para eliminar direcciones de rechazo del modelo instruct original. La cuantizacion por parte de `ggufvault` se realizo con `llama.cpp` y una calibracion hibrida llamada `bartowski_v6` compuesta por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, orientada a cubrir conversacion multiturno, tool calling, razonamiento matematico en cadena y codigo. Los valores por defecto de generacion son `top_p=0.95` y `top_k=64`.

## Capacidades

- Generacion de texto conversacional multiturno con plantilla Gemma y soporte de roll de sistema.
- Razonamiento y matematicas basicas, con calibracion que incluye GSM8K.
- Generacion de codigo, con calibracion que incluye instrucciones de Python.
- Soporte de tool calling y function calling a nivel de plantilla de chat y calibracion (mencionado en la composicion del corpus de calibracion).
- Respuestas con menos rechazos que el modelo instruct original gracias a la abliteracion (etiqueta "uncensored"/"abliterated").
- Capacidad conversacional de un solo turno y multiturno con contexto de hasta 32.768 tokens.
- Herramientas compatibles: llama.cpp, Ollama, LM Studio, Jan, Open WebUI.
- Capacidades multimodales: la plantilla incluye la etiqueta `<start_of_image>`, pero no se confirma que este modelo tenga torre de vision activa (arquitectura `gemma3_text`).
- Adaptacion a agentes y razonamiento multi-paso: no disponible de forma explicita en la informacion.

## Casos de uso

- Prototipado local en portatiles y equipos sin GPU: al tener menos de 1.000 millones de parametros y cuantizaciones Q4_K_M de 0,81 GB, permite ejecutar un chatbot instructivo con llama.cpp u Ollama en CPU con memoria modesta, util para pruebas de concepto de bajo coste.
- Investigacion sobre alineacion y seguridad: sirve para comparar el comportamiento del modelo abliterado con el Gemma 3 1B Instruct original, midiendo tasas de rechazo, utilidad y calidad de respuesta en conjuntos de evaluacion propios.
- Evaluacion academica de tecnicas de abliteracion: util para reproducir experimentos sobre direcciones de rechazo en modelos pequenos y estudiar hasta que punto la eliminacion de esa direccion degrada otras capacidades.
- Generacion de codigo asistida de bajo coste: gracias a la calibracion con instrucciones Python, se puede integrar como asistente de autocompletado o generacion de fragmentos en editores o scripts, con la ventaja de no requerir hardware dedicado.
- Razonamiento matematico basico en entornos offline: la calibracion con GSM8K permite usar el modelo para explicar pasos de problemas sencillos sin conexion a la nube, apropiado para aplicaciones en equipos aislados.
- Chatbot conversacional para entornos sin censura predefinida: proyectos que necesiten un asistente conversacional que no aplique los filtros estandar del modelo instruct original, por ejemplo prototipos de personajes o simulaciones, siempre con supervision humana.
- Despliegue en entornos con memoria limitada mediante LM Studio, Jan u Open WebUI: la disponibilidad de cuatro cuantizaciones permite ajustar el equilibrio entre calidad y consumo de memoria, desde Q8_0 hasta Q4_K_M.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas con MMLU, HumanEval, GSM8K ni comparativas numericas; solo menciona que la calibracion usa conjuntos como OpenHermes-2.5 y GSM8K, sin reportar metricas.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 1,3 GB para Q8_0, 1,0 GB para Q6_K, 0,90 GB para Q5_K_M y 0,81 GB para Q4_K_M (tamanos de archivo; sumar ~0,5 GB de overhead de contexto y runtime).
- GPU recomendadas: no hay recomendaciones especificas en la informacion, pero por tamano cualquier GPU con 2 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.) es suficiente; tambien funciona en Apple Silicon, CPU y GPUs integradas.
- Cabe en GPU de consumo: si, incluso en las mas modestas con 4 GB de VRAM o menos; puede ejecutarse en CPU con 2-4 GB de RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; no se menciona vLLM ni TGI en la informacion.
- Latencia y throughput estimados: no disponibles en la informacion.
- El repositorio ocupa 3,7 GB en total, repartido entre las cuatro cuantizaciones y metadatos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `gemma-3-1b-it-heretic-extreme-uncensored-abliterated-GGUF` (este repo) | ~1.000 M | 32.768 | other | GGUF, llama.cpp/Ollama/LM Studio | Abliterado/uncensored, calibracion hibrida |
| `DavidAU/gemma-3-1b-it-heretic-extreme-uncensored-abliterated` | ~1.000 M | 32.768 | other | Safetensors, transformers | Modelo base del que deriva este GGUF |
| `google/gemma-3-1b-it` | ~1.000 M | 32.768 | Gemma license (no disponible en detalle) | Transformers, GGUF en terceros | Modelo instruct original con filtros de rechazo |
| `ggufvault/gemma-3-1b-it-heretic-extreme-uncensored-abliterated-i1-GGUF` | ~1.000 M | 32.768 | other | GGUF con iQuants (IQ4_NL, IQ4_XS, IQ3_M) | Variante con cuantizaciones ponderadas iMatrix |

No se dispone de datos de rendimiento comparativo en la informacion, por lo que las diferencias de calidad entre estos modelos no pueden cuantificarse.

## Limitaciones y advertencias

- **Riesgo de alucinacion elevado**: con solo ~1.000 M de parametros, el modelo es propenso a inventar datos, especialmente en tareas largas o de dominio especializado.
- **Abliteracion y calidad**: las tecnicas de uncensoring/abliteracion pueden degradar la calidad en tareas estandar y aumentar respuestas erroneas o menos matizadas; no hay benchmarks que cuantifiquen esta cesion.
- **Sesgos**: los sesgos del modelo original se heredan y pueden acentuarse al reducir los filtros; el modelo puede generar contenido sensible sin advertir al usuario.
- **Idiomas**: no se ha declarado el conjunto de idiomas soportados; el rendimiento en castellano, catalan, euskera, gallego u otros idiomas no esta garantizado.
- **Licencia**: la licencia es "other" y no se proporciona el texto completo en la informacion; es imprescindible revisar el repositorio base y la licencia de Gemma 3 antes de cualquier uso comercial.
- **Contexto y multimodalidad**: aunque la plantilla incluye `<start_of_image>`, no hay verificación de que el modelo tenga capacidades de vision; no asumir soporte multimodal.
- **Uso en produccion**: al tratarse de un modelo abliterado publicado por terceros, carece de soporte oficial de Google; en produccion conviene una evaluacion exhaustiva de calidad y seguridad antes de exponerlo a usuarios finales.
- **No es MoE**: no hay parametros activos separados; el coste de inferencia es proporcional al tamano completo.

## Enlaces

- Repo Hugging Face: https://huggingface.co/ggufvault/gemma-3-1b-it-heretic-extreme-uncensored-abliterated-GGUF
- Modelo base (DavidAU): https://huggingface.co/DavidAU/gemma-3-1b-it-heretic-extreme-uncensored-abliterated
- Modelo upstream (Google): https://huggingface.co/google/gemma-3-1b-it
- Repo de iQuants: https://huggingface.co/ggufvault/gemma-3-1b-it-heretic-extreme-uncensored-abliterated-i1-GGUF
- Organizacion ggufvault: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Archivo Q4_K_M recomendado: https://huggingface.co/ggufvault/gemma-3-1b-it-heretic-extreme-uncensored-abliterated-GGUF/resolve/main/gemma-3-1b-it-heretic-extreme-uncensored-abliterated-Q4_K_M.gguf
