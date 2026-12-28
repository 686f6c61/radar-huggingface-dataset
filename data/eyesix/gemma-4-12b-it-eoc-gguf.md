# Eyesix/gemma-4-12B-it-eoc-GGUF

## Resumen

`Eyesix/gemma-4-12B-it-eoc-GGUF` es una cuantización en formato GGUF del modelo instructivo `google/gemma-4-12b-it`, publicada por el usuario Eyesix el 28 de diciembre de 2026. Forma parte de la serie "EoC" del autor, cuyo objetivo declarado es reducir el peso en memoria de modelos abiertos de 12B parámetros para que resulten utilizables en hardware de consumo, como un equipo con 16 GB de memoria unificada.

El repositorio contiene un único archivo `gemma-4-12B-it-eoc.gguf` de 4,88 GB (4.877,6 MB), derivado de un modelo base con 11.907.350.576 parámetros. Está pensado para ejecutarse con llama.cpp y Ollama, con soporte directo vía `ollama run hf.co/Eyesix/gemma-4-12B-it-eoc-GGUF`. No es un modelo nuevo: es un artefacto de distribución y compresión del modelo original de Google.

Su relevancia es práctica: proporciona una vía de despliegue local de un modelo instructivo de ~12B en un solo archivo GGUF de menos de 5 GB, con licencia declarada Apache-2.0 en los metadatos del Hub y sin telemetría ni dependencia de servicios en la nube. Ahora bien, el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la model card no documenta el método exacto de compresión aplicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No especificada en el repositorio; heredada de `google/gemma-4-12b-it` (transformador denso, según el tamaño de pesos) |
| Parametros totales | 11.907.350.576 (metadatos del Hub) |
| Parametros activos | No aplica (modelo denso; no se indica MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF cuantizado (archivo único "eoc"); el tipo exacto de cuantización no está documentado |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 en metadatos; la model card remite a la Gemma 4 License del modelo original |
| Formato de pesos | GGUF (`gemma-4-12B-it-eoc.gguf`, 4,88 GB) |
| Libreria | gguf (compatible con llama.cpp y Ollama) |
| Pipeline | text-generation |
| Tamano del repositorio | 4.9 GB |
| Modelo base | google/gemma-4-12b-it |

## Arquitectura y entrenamiento

No hay información en el repositorio sobre la arquitectura interna, los datos de entrenamiento, el número de tokens, la composición del dataset ni el uso de técnicas de alineación como RLHF, DPO o refuerzo verificable. Todo ello corresponde al modelo base de Google (`google/gemma-4-12b-it`), cuyos detalles no se reproducen en esta model card.

Lo único documentado es el proceso de empaquetado: una compresión en GGUF destinada a minimizar el consumo de memoria y permitir la ejecución en un sistema de 16 GB de memoria unificada. El autor menciona un repositorio hermano, `gemma-4-12B-it-eoc-min-GGUF`, con un límite de huella aún menor. No se indica si la compresión incluye cuantización de pesos, poda, destilación o una combinación, ni se reportan métricas de degradación frente al base.

## Capacidades

- Generación de texto conversacional en inglés y en otros idiomas del modelo base (los idiomas concretos no están documentados en el repositorio).
- Instrucciones en modo "it" (instruction-tuned), heredadas de `google/gemma-4-12b-it`.
- Ejecución local vía llama.cpp (`llama-cli`) y Ollama (`ollama run hf.co/Eyesix/gemma-4-12B-it-eoc-GGUF`).
- Compatibilidad con endpoints estilo OpenAI, según la etiqueta `endpoints_compatible` del repositorio.
- Soporte de decodificación acelerada mediante Flash Attention en llama.cpp (`-fa on`) y descarga completa a GPU (`-ngl 99`).
- No se documentan capacidades de visión, audio, tool calling, agentes ni modo de razonamiento explícito; deben considerarse no verificadas en este artefacto.

## Casos de uso

- Asistente local en un portátil con memoria unificada: el archivo de 4,88 GB permite cargar el modelo completo en un sistema de 16 GB compartidos entre CPU y GPU, algo imposible con el modelo base sin cuantizar en ese perfil de hardware.
- Prototipado offline de aplicaciones de chat: sirve para iterar sobre prompts e integraciones sin coste de API ni conexión a Internet, usando Ollama como runtime.
- Generación de borradores y reescritura de texto en herramientas internas: modelos instructivos de ~12B cubren redacción y resumen en flujos donde no se requiere un modelo de frontera.
- Evaluación de cuantizaciones: útil como referencia para comparar calidad frente al `gemma-4-12b-it` original en tareas de instrucciones y seguir, antes de adoptar un checkpoint comprimido en producción.
- Procesamiento por lotes en un servidor modesto: llama.cpp permite ejecutar el modelo sin driver CUDA en modo CPU, adecuado para tareas no críticas de generación por lotes.
- Educación y experimentación: el tamaño reducido facilita reproducir experimentos de inferencia local en laboratorios o aulas con GPU de gama media.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no aporta puntuaciones de MMLU, HumanEval, GSM8K ni de ninguna otra tarea, ni comparativas frente al modelo base o frente a otras cuantizaciones.

## Requisitos de hardware

- VRAM/ memoria estimada para inferencia: no documentada; el archivo pesa 4,88 GB, por lo que el requisito mínimo en memoria ronda el tamaño del archivo más el espacio de trabajo de la ventana de contexto (no cuantificado en la model card).
- Perfil objetivo declarado por el autor: sistema con 16 GB de memoria unificada (por ejemplo, SoC con memoria compartida entre CPU y GPU).
- GPU recomendadas: no disponibles. El autor sugiere uso con `-ngl 99` y `-fa on`, lo que indica que espera poder descargar todas las capas a la GPU en equipos con memoria suficiente.
- Cabida en GPU de consumo: plausible en tarjetas con 8 GB o más de VRAM, dado el tamaño del archivo, pero no está verificado ni documentado por el autor.
- Opciones de despliegue: llama.cpp (`llama-cli`) y Ollama. No se mencionan vLLM, TGI ni motores compatibles con safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado en el repositorio |
|---|---|---|---|---|---|
| `Eyesix/gemma-4-12B-it-eoc-GGUF` | 11,9 B | No disponible | GGUF (4,88 GB) | Apache-2.0 (metadatos) / Gemma 4 License | 0 descargas, 0 likes |
| `Eyesix/gemma-4-12B-it-eoc-min-GGUF` | No disponible | No disponible | GGUF | No disponible | Repositorio hermano citado por el autor |
| `google/gemma-4-12b-it` (base) | ~12 B (según nombre) | No disponible | Peso original de Google | Gemma 4 License | Modelo base de referencia |

No se dispone de datos de terceros comparables en la información proporcionada.

## Limitaciones y advertencias

- Es un artefacto derivado de un solo usuario y de reciente publicación (28/12/2026), con 0 descargas y 0 likes; no hay validación comunitaria de su comportamiento.
- El método de compresión "eoc" no está documentado, por lo que la degradación de calidad respecto al modelo base es desconocida.
- La licencia del Hub declara Apache-2.0, pero la model card remite a la Gemma 4 License del modelo original; conviene revisar los términos de esa licencia antes de uso comercial, ya que la anotación de metadatos puede no reflejar las condiciones reales.
- No se especifican idiomas, longitud de contexto ni tipo de cuantización, lo que impide dimensionar el despliegue en producción.
- No hay datos de sesgos, tasas de alucinación ni evaluaciones de seguridad.
- No se verifica soporte de tool calling, agentes ni modo de razonamiento; no debe asumirse su disponibilidad.
- El uso en producción requiere pruebas propias de calidad frente al modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Eyesix/gemma-4-12B-it-eoc-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12b-it
- Repositorio hermano (huella mínima): https://huggingface.co/Eyesix/gemma-4-12B-it-eoc-min-GGUF
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
