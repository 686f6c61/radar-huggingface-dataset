# jubair239/gemma3-4b-pt-v1-30-gguf

## Resumen

`jubair239/gemma3-4b-pt-v1-30-gguf` es una conversion al formato GGUF del modelo Gemma 3 de 4 mil millones de parametros en su variante "pt" (pre-entrenada, sin ajuste instructivo), publicada por el usuario jubair239. La conversion se ha realizado con la herramienta de Unsloth y esta orientada a su uso con llama.cpp, tanto en modo solo texto (`llama-cli`) como multimodal (`llama-mtmd-cli`), ya que incluye el proyector multimodal `mmproj` para entrada de imagenes.

El repositorio contiene pesos cuantizados en dos variantes: BF16 del proyector multimodal y Q8_0 del modelo principal, con un tamano total de 5,0 GB. Los metadatos del Hub indican 3.880.263.168 parametros en los pesos completos, coherentes con la familia Gemma 3 4B. El modelo esta etiquetado como `vision-language-model` y `conversational`, aunque al tratarse de una variante pre-entrenada ("pt") no incorpora el ajuste de instrucciones de las versiones instruct.

Su relevancia practica es limitada: se trata de una publicacion con cero descargas y cero likes, sin model card detallada, sin licencia declarada y sin idiomas especificados. Resulta util unicamente como artefacto de conversion GGUF de Gemma 3 4B para pruebas locales con llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 3, vision-language model); detalles finos no disponibles |
| Parametros totales | 3.880.263.168 (aprox. 3,88 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (modelo principal) y BF16 (proyector multimodal mmproj) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors no incluido en el repo) |

## Arquitectura y entrenamiento

El modelo deriva de Gemma 3 en su variante de 4B parametros, una arquitectura transformer multimodal de Google que combina un modelo de lenguaje con un codificador de vision y un proyector multimodal. El repositorio incluye el fichero `gemma-3-4b-pt.BF16-mmproj.gguf`, que corresponde al proyector de vision necesario para el procesamiento de imagenes con `llama-mtmd-cli`.

La model card no aporta informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas de esta conversion. La unica informacion tecnica disponible es que la conversion a GGUF se realizo mediante Unsloth y que los pesos corresponden a la variante pre-entrenada ("pt"), no a la instruct.

## Capacidades

- Generacion de texto en modo conversacional (etiqueta `conversational` en el Hub).
- Procesamiento de imagenes y texto (vision-language model) mediante el proyector `mmproj` y `llama-mtmd-cli`.
- Compatibilidad con el formato GGUF y con llama.cpp, incluyendo el flag `--jinja` para plantillas de chat.
- Compatibilidad con endpoints compatibles (etiqueta `endpoints_compatible`).
- Al ser una variante pre-entrenada, no se garantiza el seguimiento de instrucciones ni el formato de chat instructivo.
- Soporte de tool calling, agentes, razonamiento multi-paso, modo thinking y capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Pruebas locales de inferencia de Gemma 3 4B en llama.cpp: el modelo permite ejecutar la variante de 4B en equipos con recursos moderados usando el fichero Q8_0 y el binario `llama-cli`, util para validar el pipeline de conversion GGUF.
- Evaluacion de capacidades de vision en local: con `llama-mtmd-cli` y el proyector `mmproj` se pueden pasar imagenes al modelo para tareas de descripcion o analisis visual basico, sin depender de APIs en la nube.
- Base para fine-tuning posterior: al ser una variante pre-entrenada, puede servir como punto de partida para ajuste con Unsloth u otras herramientas, aunque requeriria convertir de vuelta o usar los pesos originales.
- Integracion en prototipos de chat con endpoints compatibles: la etiqueta `endpoints_compatible` sugiere que puede desplegarse tras una API compatible con OpenAI para pruebas de integracion.
- Comparacion de cuantizaciones: el repositorio ofrece Q8_0 y BF16 del proyector, lo que permite medir el impacto de la cuantizacion en calidad y velocidad en un entorno controlado.
- Investigacion sobre degradacion de modelos pre-entrenados: util para estudiar como se comporta un modelo sin ajuste instructivo en tareas conversacionales y multimodales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4-5 GB para el fichero Q8_0 de 3,88 B parametros, mas el proyector mmproj en BF16 (unos cientos de MB adicionales).
- GPU recomendadas: cualquier GPU con 6 GB o mas de VRAM; RTX 3060, RTX 4060, RTX 4070, RTX 4090, A100 y H100 son compatibles, aunque las de gama alta estan sobredimensionadas para este tamano.
- Cabe en GPU de consumo: si, en tarjetas con 6-8 GB de VRAM o mas; tambien puede ejecutarse en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-mtmd-cli`), Ollama (si se importa el GGUF), y servidores compatibles con llama.cpp. vLLM y TGI no soportan GGUF de forma nativa.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| jubair239/gemma3-4b-pt-v1-30-gguf | 3,88 B | no disponible | no disponible | GGUF | Repo con 0 descargas |
| Gemma 3 4B (original de Google) | ~4 B | no disponible en esta ficha | Gemma Terms of Use | safetensors | Hugging Face oficial |
| Gemma 3 4B instruct GGUF (conversiones comunitarias) | ~4 B | no disponible en esta ficha | segun licencia original | GGUF | Multiples repos comunitarios |
| Qwen2.5-VL 3B | ~3 B | no disponible en esta ficha | Apache 2.0 (segun version) | safetensors / GGUF | Hugging Face oficial |

La comparativa se limita a parametros y formato porque no hay datos de rendimiento ni de contexto en la informacion proporcionada. Frente a las conversiones comunitarias de Gemma 3 4B instruct, esta ficha carece de ajuste instructivo y de documentacion de licencia.

## Limitaciones y advertencias

- Al ser una variante pre-entrenada ("pt"), no esta ajustada para seguir instrucciones; el comportamiento conversacional puede ser deficiente.
- No se declara licencia en el repositorio, lo que impide determinar si el uso comercial esta permitido; habria que remitirse a los terminos de Gemma 3 de Google.
- No se especifican idiomas soportados ni longitud de contexto.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; los modelos pre-entrenados sin ajuste suelen ser propensos a continuaciones incoherentes.
- Repositorio sin descargas ni likes y sin model card detallada: no hay evidencia de validacion por la comunidad.
- La cuantizacion Q8_0 introduce perdida de precision respecto a los pesos originales en BF16.
- Solo se ofrece Q8_0 y BF16 del proyector; no hay cuantizaciones mas agresivas (Q4_K_M, Q5_K_M) que faciliten ejecucion en GPUs de 4 GB.
- La fecha de creacion (2026-12-19) y actualizacion son los unicos metadatos temporales disponibles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jubair239/gemma3-4b-pt-v1-30-gguf
- Unsloth (herramienta de conversion): https://github.com/unslothai/unsloth
- llama.cpp (motor de inferencia): no se incluye enlace en la model card, pero es el runtime referenciado por las etiquetas `llama.cpp` y `llama-cpp`.
