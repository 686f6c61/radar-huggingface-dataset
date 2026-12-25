# ggufvault/Ministral-3-3B-Instruct-2512-GGUF

## Resumen

Ministral-3-3B-Instruct-2512-GGUF es la version cuantizada en formato GGUF del modelo multimodal Ministral-3-3B-Instruct-2512, publicado por el usuario ggufvault a partir del modelo original de Mistral AI. Se trata de un modelo de 3.850 millones de parametros (3.429.006.336 pesos completos segun metadatos del Hub) con arquitectura `Mistral3ForConditionalGeneration`, capaz de procesar entradas de imagen y texto (`image-text-to-text`) y generar respuestas conversacionales.

El repositorio ofrece conversiones estaticas K-Quant generadas con llama.cpp en cuatro precisiones (`Q8_0`, `Q6_K`, `Q5_K_M` y `Q4_K_M`), pensadas para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI, ademas de compatibilidad con vLLM y `mistral-common`. La licencia Apache 2.0 y el soporte de ocho idiomas (ingles, frances, espanol, aleman, italiano, portugues, neerlandes y chino) lo convierten en una opcion atractiva para inferencia en hardware de consumo.

Su relevancia actual radica en que combina vision, tool calling y un tamano de 3B en un unico paquete cuantizado listo para ejecutar en GPU de gama media o incluso en CPU, algo poco comun en modelos multimodales de esta escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mistral3ForConditionalGeneration (transformer multimodal, vision + texto) |
| Parametros totales | 3.850 millones (3.429.006.336 pesos completos segun metadatos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quant); variantes iMatrix IQ4_NL, IQ4_XS, IQ3_M en repo separado |
| Idiomas soportados | en, fr, es, de, it, pt, nl, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con archivo `mmproj` para el codificador visual) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `Mistral3ForConditionalGeneration`, un transformer multimodal que combina un codificador visual con un decoder de lenguaje Mistral. El repositorio GGUF incluye archivos `mmproj` (multimodal projection) necesarios para procesar imagenes junto al texto. El modelo base es `mistralai/Ministral-3-3B-Instruct-2512`, derivado a su vez de `mistralai/Ministral-3-3B-Base-2512`.

La cuantizacion se realizo con llama.cpp mediante conversion estatica K-Quant. El corpus de calibracion empleado fue `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, una mezcla estratificada de chat multi-turno, tool calling, razonamiento matematico y codigo. La plantilla de chat es la plantilla Mistral (14.528 caracteres, compatible con `--jinja`), con tokens de parada `[/INST]` y `</s>`. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset original ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla Mistral.
- Comprension de imagenes y texto (`image-text-to-text`) mediante el proyector multimodal `mmproj`.
- Soporte de tool calling / function calling mediante etiquetas `[AVAILABLE_TOOLS]` y `[TOOL_CALLS]`.
- Razonamiento multi-paso y chain-of-thought (el corpus de calibracion incluye CoT).
- Capacidades multilingues en ocho idiomas: ingles, frances, espanol, aleman, italiano, portugues, neerlandes y chino.
- Generacion de codigo y resolucion de problemas matematicos (segun la composicion del corpus de calibracion).
- Compatibilidad con `mistral-common`, vLLM, llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Endpoints compatibles con la API de Hugging Face (`endpoints_compatible`).

## Casos de uso

- Atencion al cliente multimodal: el modelo puede recibir capturas de pantalla o fotos del usuario junto a texto y responder en varios idiomas, aprovechando su soporte de vision y su licencia Apache 2.0 para despliegues comerciales.
- Asistentes locales en escritorio: gracias a las cuantizaciones Q4_K_M y Q5_K_M, puede ejecutarse en LM Studio u Ollama en un portatil con GPU de 8 GB, ofreciendo un asistente privado sin dependencia de la nube.
- Automatizacion de agentes con tool calling: su plantilla Mistral con `[AVAILABLE_TOOLS]` permite integrarlo en pipelines de agentes que invocan APIs externas (calendario, busqueda, bases de datos) en entornos con requisitos de soberania de datos.
- Procesamiento de documentos con imagenes: extraccion de informacion de facturas, tickets o formularios escaneados combinando el codificador visual con generacion de texto estructurado.
- Generacion de codigo asistida: el modelo puede integrarse en editores o pipelines de CI/CD para autocompletado y revision de fragmentos de codigo, con soporte de Python segun el corpus de calibracion.
- Traduccion y resumen multilingue: con ocho idiomas soportados, es adecuado para tareas de traduccion entre lenguas europeas y chino en entornos con recursos limitados.
- Educacion y tutoria: explicaciones paso a paso de problemas matematicos (GSM8K presente en la calibracion) con capacidad de razonamiento encadenado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,5 GB en Q8_0, 3,5 GB en Q6_K, 3,0 GB en Q5_K_M y 2,5 GB en Q4_K_M (estimacion a partir del tamano de pesos; no confirmada por el autor). A ello hay que sumar la memoria del proyector `mmproj` cuando se procesan imagenes.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090, A100, H100; tambien cabe en GPUs de 6-8 GB con cuantizaciones Q4_K_M o Q5_K_M.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas de VRAM usando Q4_K_M o Q5_K_M; en Q8_0 se recomienda 8 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI, vLLM (con soporte `mistral3`) y `mistral-common`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ministral-3-3B-Instruct-2512 (GGUF, este repo) | 3,85B | no disponible | Si | Apache 2.0 | Hugging Face (GGUF) |
| Ministral-3-3B-Instruct-2512 (original) | 3,85B | no disponible | Si | Apache 2.0 | Hugging Face (safetensors) |
| Ministral-3-3B-Instruct-2512 i1-GGUF (ggufvault) | 3,85B | no disponible | Si | Apache 2.0 | Hugging Face (GGUF iMatrix) |
| Mistral-7B-Instruct | 7,2B | 32K (segun documentacion publica) | No | Apache 2.0 | Hugging Face |

La comparativa con modelos de terceros no esta respaldada por datos proporcionados en la informacion disponible; las filas anteriores se limitan a variantes del mismo modelo base.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar de un modelo Mistral, es previsible que herede sesgos del corpus original, pero no hay datos publicados en esta ficha.
- Riesgo de alucinacion: el propio system prompt por defecto indica al modelo que use herramientas cuando no este seguro y que evite inventar informacion; sin herramientas, el riesgo de alucinacion persiste.
- Limitaciones de contexto o idioma: la longitud de contexto no esta especificada en la informacion disponible; el soporte multilingue se limita a los ocho idiomas listados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se identifican restricciones adicionales en la informacion disponible.
- Caveats para produccion: al ser una cuantizacion K-Quant estatica, puede haber perdida de calidad respecto al modelo original en tareas sensibles; el rendimiento multimodal depende de cargar correctamente el archivo `mmproj`; la fecha de conocimiento del modelo base es 2023-10-01 segun el system prompt por defecto, por lo que puede estar desactualizado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Ministral-3-3B-Instruct-2512-GGUF
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512
- Modelo base upstream: https://huggingface.co/mistralai/Ministral-3-3B-Base-2512
- Variante iMatrix iQuant: https://huggingface.co/ggufvault/Ministral-3-3B-Instruct-2512-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
