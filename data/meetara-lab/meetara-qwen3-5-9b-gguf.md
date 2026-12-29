# meetara-lab/meetara-qwen3.5-9b-gguf

## Resumen

meeTARA Qwen3.5-9B GGUF es una cuantizacion en formato GGUF del modelo base Qwen/Qwen3.5-9B, publicada por meetara-lab y pensada para inferencia local y offline con llama.cpp, Ollama y runtimes compatibles. El repositorio empaqueta el modelo en tres niveles de cuantizacion (Q2_K, Q4_K_M y Q5_K_M) junto con un proyector multimodal (`meetara-vl-qwen3.5-9b.gguf`) que habilita la entrada de imagen y texto en el modelo.

El modelo base Qwen3.5-9B cuenta con 8.953.803.264 parametros (~9B) y esta orientado a generacion de texto conversacional, razonamiento y soporte de contexto largo. La version de meetara-lab se presenta como el componente central de un asistente empatico llamado meeTARA, con una plantilla de chat que incorpora deteccion de dominio, emocion e intencion mediante lo que el autor denomina "20 capas de inteligencia".

La relevancia actual del repositorio radica en que ofrece un paquete listo para ejecutar en local con Ollama o llama.cpp, con pesos cuantizados de entre 3,39 GiB y 6,07 GiB, lo que permite desplegarlo en hardware de consumo. La licencia es Apache 2.0 y el repositorio acumula 562 descargas y 0 likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (transformer, base segun metadatos del autor) |
| Parametros totales | 8.953.803.264 (~9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el ejemplo de codigo usa n_ctx=4096) |
| Tipos de cuantizacion | Q2_K, Q4_K_M, Q5_K_M |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del repositorio | 32,5 GB |
| Libreria | llama.cpp |
| Pipeline | text-generation |
| Modelo base | Qwen/Qwen3.5-9B |
| Tamano de archivos publicados | Q2_K: 3,39 GiB; Q4_K_M: 5,24 GiB; Q5_K_M: 6,07 GiB; proyector VL: 0,86 GiB |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen/Qwen3.5-9B, un transformer de aproximadamente 9.000 millones de parametros. La model card del repositorio no documenta el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; remite a la model card del modelo base para esos detalles. El autor describe el modelo como "base-tuned" y con capacidad multimodal (imagen + texto).

La innovacion propia del repositorio es el empaquetado: pesos convertidos a GGUF en tres precisiones y una plantilla de chat embebida que implementa lo que el autor llama "20 capas de inteligencia" para deteccion de dominio, emociones, intencion y contexto sin codigo backend adicional. El proyector multimodal `meetara-vl-qwen3.5-9b.gguf` traduce caracteristicas de imagen a vectores de token que el LLM consume. No se documentan en el repositorio la revision exacta del modelo fuente, los comandos de conversion ni los checksums.

## Capacidades

- Generacion de texto conversacional y razonamiento general, con rendimiento competitivo frente a modelos mayores segun la model card del autor.
- Soporte de contexto largo, adecuado para documentos extensos y conversaciones multi-turno (la longitud exacta no esta documentada).
- Capacidad multimodal imagen + texto mediante el proyector `meetara-vl-qwen3.5-9b.gguf`, ejecutable con `llama-mtmd-cli` o `llama-server --mmproj`.
- Plantilla de chat embebida compatible con servidores con `--jinja` y con Ollama.
- Deteccion integrada de dominio, emocion, intencion y contexto mediante la plantilla de chat del autor (deteccion de patrones de rechazo, desambiguacion de frases, entre otras capas descritas parcialmente en la model card).
- Compatibilidad con endpoints OpenAI-compatibles a traves de `llama-server`.
- Soporte de tool calling, agentes y multi-step reasoning: no disponible (no documentado en la informacion proporcionada).
- Capacidades multilingues: no disponibles.

## Casos de uso

- Asistente conversacional local y offline: el modelo puede ejecutarse con Ollama (`ollama run hf.co/meetara-lab/meetara-qwen3.5-9b-gguf:Q4_K_M`) en equipos sin conexion a internet, manteniendo conversaciones multi-turno con la plantilla de chat embebida.
- Atencion al cliente automatizada: la deteccion integrada de emociones e intencion en la plantilla de chat permite clasificar y responder consultas de forma empatica, y el servidor OpenAI-compatible de llama.cpp facilita integrarlo en backends existentes.
- Analisis de imagenes en local: usando el proyector VL junto con `llama-mtmd-cli` o `llama-server --mmproj`, se pueden describir o interpretar imagenes sin enviar datos a servicios externos, util en entornos con requisitos de privacidad.
- Prototipado de asistentes de salud emocional o bienestar: el enfoque en inteligencia emocional y respuestas estructuradas del autor encaja con aplicaciones de apoyo y autoconocimiento, siempre con las advertencias de no sustituir consejo profesional.
- Generacion en pipelines de desarrollo: mediante `llama-cpp-python` o la API OpenAI-compatible de `llama-server`, puede integrarse en aplicaciones Python para generacion de texto y resumenes sobre documentos largos.
- Despliegue en entornos con recursos limitados: la cuantizacion Q2_K (3,39 GiB) permite ejecutar el modelo en ordenadores con poca VRAM o RAM, mientras que Q5_K_M (6,07 GiB) es la opcion de mayor calidad de esta familia.
- Documentacion y resumen de textos extensos: el soporte de contexto largo del modelo base permite procesar documentos y conversaciones prolongadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada segun tamano de archivo: Q2_K 3,39 GiB, Q4_K_M 5,24 GiB, Q5_K_M 6,07 GiB; a ello se suma memoria para el contexto, el proyector VL (0,86 GiB) y los buffers del runtime. El autor indica que los tamanos de archivo no son requisitos de memoria y que deben medirse en el hardware propio.
- Cabe en GPU de consumo: las tres cuantizaciones caben en GPUs de 8 GB o mas (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4090) con offload total en el caso de Q4_K_M y Q5_K_M; Q2_K puede ejecutarse en GPUs de 4-6 GB o incluso en CPU.
- GPUs recomendadas para produccion: A100, H100 o L40S para mayor throughput, aunque el modelo es de tamano medio y esta orientado a despliegues locales.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`), `llama-mtmd-cli` para vision, Ollama, llama-cpp-python y cualquier runtime con soporte GGUF.
- Latencia y throughput estimados: no disponibles (dependen del hardware y la cuantizacion; no se publican mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| meeTARA Qwen3.5-9B GGUF | ~9B | No disponible | Apache 2.0 | Hugging Face (GGUF) | Cuantizado en Q2_K/Q4_K_M/Q5_K_M, plantilla de chat embebida y proyector VL |
| Qwen/Qwen3.5-9B (base) | ~9B | No disponible | No disponible | Hugging Face | Modelo upstream oficial; capacidad multimodal |
| Otros modelos GGUF de ~9B de la familia Qwen | ~9B | No disponible | No disponible | Hugging Face | No se dispone de datos verificados en la informacion proporcionada |

No disponible: la informacion proporcionada no permite comparar benchmarks ni otros modelos comparables de forma rigurosa.

## Limitaciones y advertencias

- La cuantizacion puede alterar la calidad de las salidas; el autor recomienda validar calidad, seguridad y compatibilidad del runtime antes de desplegar.
- El modelo puede generar respuestas inexactas y no debe sustituir consejo profesional cualificado.
- La model card no documenta la revision exacta del modelo fuente, los comandos de conversion ni los checksums; conviene verificarlos antes de reproducir el build.
- Idiomas soportados no documentados.
- La longitud de contexto no esta documentada en esta ficha; el ejemplo de uso emplea 4096 tokens.
- Las "20 capas de inteligencia" dependen de la plantilla de chat y de runtimes recientes capaces de procesar plantillas Jinja; versiones antiguas de Ollama o llama.cpp pueden no soportarlas.
- El soporte de vision requiere una compilacion reciente de llama.cpp (mediados de 2025 o posterior) con `llama-mtmd-cli`.
- Restricciones de licencia Apache 2.0: permite uso comercial con atribucion y cumplimiento de los terminos de la licencia; no obstante, deben revisarse los terminos del modelo base Qwen/Qwen3.5-9B.
- Sesgos conocidos y riesgo de alucinacion: no documentados de forma especifica; se recomienda evaluacion propia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/meetara-lab/meetara-qwen3.5-9b-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
