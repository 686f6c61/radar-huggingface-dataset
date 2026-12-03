# inclusionAI/ZwZ2-27B-Qwen3.8-GGUF

## Resumen

ZwZ2-Qwen3.8-27B es un modelo vision-language (image-text-to-text) desarrollado por inclusionAI dentro del proyecto "Zooming without Zooming v2", cuyo objetivo es mejorar la percepción multimodal generalizable: pasar de ver detalles a conectar evidencias entre regiones de una imagen. El modelo parte de la base Qwen3.8-27B y se entrena con los mismos datos y método que la variante ZwZ2 basada en Qwen3.6-27B. Esta ficha corresponde a la distribucion en formato GGUF, pensada para inferencia local con llama.cpp.

El modelo combina un decodificador de lenguaje de aproximadamente 26.900 millones de parametros con un codificador de vision y un proyector multimodal (`mmproj`) que se distribuyen como componentes separados. La licencia es Apache 2.0, lo que facilita su uso comercial, y el pipeline declarado es image-text-to-text con soporte declarado unicamente para ingles.

La relevancia actual radica en que ofrece capacidades de razonamiento visual de nivel 27B en cuantizaciones que caben en hardware de consumo (Q4_K_M), con una API compatible con OpenAI a traves de `llama-server`. El repositorio ocupa 101 GB porque incluye multiples precisiones (FP16, Q8_0, Q4_K_M) tanto del LLM como del componente de vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (decodificador de lenguaje + codificador de vision y proyector `mmproj`); familia Qwen3.8 |
| Parametros totales | 26.895.998.464 (~26,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16, Q8_0, Q4_K_M (LLM y `mmproj` por separado; se pueden combinar precisiones) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors como referencia de conteo de parametros) |

## Arquitectura y entrenamiento

La arquitectura es un modelo multimodal compuesto por dos piezas: un modelo de lenguaje de ~26,9B parametros derivado de Qwen3.8-27B y un codificador de vision con proyector (`mmproj`) que inyecta representaciones visuales en el decodificador. El entrenamiento sigue el método y los datos del proyecto ZwZ2, aplicados sobre la base Qwen3.8-27B de la misma forma que se hizo con Qwen3.6-27B en la variante anterior. El articulo asociado (arXiv:2610.37037) se titula "Zooming without Zooming v2: From Seeing Details to Connecting Evidence for Generalizable Multimodal Perception", lo que sugiere un enfasis en percepción multimodal que conecta evidencias dispersas en la imagen en lugar de limitarse a hacer zoom sobre detalles.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo fases de RLHF o DPO. Tampoco se especifica la innovacion arquitectonica concreta (atencion, decodificacion especulativa, etc.) mas alla del enfoque de percepción multimodal del paper. La distribucion GGUF requiere una build reciente de llama.cpp con soporte multimodal Qwen3.5.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Comprension de imagenes y respuesta texto-a-partir-de-imagen (image-text-to-text).
- Razonamiento multimodal orientado a conectar evidencias entre regiones de una imagen (enfoque del proyecto ZwZ2).
- Soporte de inferencia via CLI (`llama-mtmd-cli`) y servidor con API compatible con OpenAI (`llama-server`).
- Capacidades multilingues limitadas al ingles segun la model card.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.
- Soporte de audio: no disponible.

## Casos de uso

- Descripcion y analisis de imagenes en local: usar `llama-mtmd-cli` con el LLM en Q4_K_M y el `mmproj` en Q8_0 para generar descripciones detalladas de fotografias o capturas sin depender de la nube, aprovechando que el modelo cabe en GPUs de consumo.
- Asistencia en documentacion tecnica con capturas: procesar diagramas de arquitectura o pantallazos de interfaces y generar explicaciones en ingles, combinando el codificador de vision con el decodificador de 27B.
- Servicio interno de vision por API: desplegar `llama-server` con pesos Q8_0 para exponer un endpoint compatible con OpenAI que reciba imagenes y devuelva texto, integrandolo en aplicaciones existentes sin cambiar el cliente.
- Analisis de imagenes medicas o de inspeccion (con supervision humana): el enfasis del proyecto en conectar evidencias entre regiones resulta adecuado para tareas donde hay que relacionar hallazgos dispersos en una sola imagen; requiere validacion experta por el riesgo de alucinacion.
- Preprocesamiento de datasets visuales: generar descripciones y etiquetas en ingles para corpus de imagenes antes de entrenar otros modelos, usando la cuantizacion Q4_K_M para maximizar throughput.
- Prototipado de agentes multimodales: emplear el modelo como componente de percepcion dentro de un pipeline mayor, ya que el formato GGUF permite ejecutarlo junto a otras herramientas en la misma maquina.
- Evaluacion comparativa de cuantizaciones: al ofrecer FP16, Q8_0 y Q4_K_M del mismo modelo, sirve para medir la degradacion de calidad en tareas de vision antes de fijar una precision en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card advierte explicitamente que las comprobaciones de inferencia con imagenes no establecen equivalencia de puntuaciones de benchmark entre cuantizaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: el LLM de ~26,9B en Q4_K_M ocupa aproximadamente 15-17 GB, en Q8_0 alrededor de 27-29 GB y en FP16 unos 54 GB; a ello se suma el `mmproj` (varios GB segun precision, no disponible el tamano exacto).
- GPU recomendadas: para FP16, A100 80 GB o H100; para Q8_0, A100 40 GB o dos GPUs de 24 GB; para Q4_K_M, una RTX 4090 (24 GB) o RTX 3090 (24 GB) con margen ajustado para el contexto.
- Cabe en GPU de consumo: si, en Q4_K_M con 24 GB de VRAM; en Q8_0 requeriria 32 GB o reparto entre GPU y CPU.
- Opciones de despliegue: llama.cpp (`llama-mtmd-cli` y `llama-server` con API compatible con OpenAI); requiere build reciente con soporte multimodal Qwen3.5. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Formato |
|---|---|---|---|---|---|
| ZwZ2-Qwen3.8-27B (este) | ~26,9B | no disponible | Imagen + texto | Apache 2.0 | GGUF |
| ZwZ2 basado en Qwen3.6-27B | ~27B (no confirmado) | no disponible | Imagen + texto | no disponible | no disponible |
| Qwen3.8-27B (base) | ~27B | no disponible | Texto | no disponible | no disponible |

La informacion disponible solo permite comparar con la variante ZwZ2 basada en Qwen3.6-27B (mismo metodo y datos, base distinta) y con el modelo base Qwen3.8-27B. No se dispone de datos de rendimiento para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse solo en ingles, el comportamiento en otros idiomas no esta garantizado.
- Riesgo de alucinacion: presente como en cualquier modelo generativo; en tareas visuales puede describir elementos inexistentes, especialmente con cuantizaciones agresivas.
- Limitacion de idioma: la model card declara unicamente ingles; el uso en castellano no esta soportado oficialmente.
- La cuantizacion afecta a la precision: la model card advierte que las comprobaciones de inferencia con imagenes no demuestran equivalencia de benchmark entre precisiones.
- Requiere emparejar LLM y `mmproj`: para entrada de imagen es obligatorio proporcionar el componente de vision correspondiente; mezclar versiones o builds incompatibles de llama.cpp puede romper la inferencia.
- Licencia Apache 2.0: permite uso comercial, pero conviene conservar los avisos de atribucion.
- El repositorio de 101 GB incluye todas las precisiones; descargar solo los ficheros necesarios para evitar consumo de disco excesivo.

## Enlaces

- Hugging Face: https://huggingface.co/inclusionAI/ZwZ2-27B-Qwen3.8-GGUF
- Proyecto en GitHub: https://github.com/inclusionAI/Zooming-without-Zooming-v2
- Coleccion en Hugging Face: https://huggingface.co/collections/inclusionAI/zooming-without-zooming-v2
- Paper: https://arxiv.org/abs/2610.37037
- llama.cpp: https://github.com/ggml-org/llama.cpp
