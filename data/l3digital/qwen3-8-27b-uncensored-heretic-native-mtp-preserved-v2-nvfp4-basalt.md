# L3Digital/Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-v2-NVFP4-Basalt

## Resumen

Pack cuantizado en NVFP4 para el motor Basalt del modelo Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-v2, una edición sin censura (abliterated, con las negativas eliminadas mediante técnicas de abliteration/heretic) del Qwen3.8-27B de Qwen. El modelo base es denso, de 27.000 millones de parámetros, multimodal (procesa texto e imagen) y con modo de razonamiento activado por defecto. L3Digital empaqueta los pesos BF16 del modelo editado en un único fichero de 21,15 GB (19,7 GiB) que incluye la torre de visión y un drafter especulativo DFlash 2.

La relevancia de esta ficha es doble: por un lado, cuantiza a 4 bits (NVFP4) un modelo de 27B para ejecutarlo en una GPU NVIDIA Blackwell; por otro, documenta con benchmarks propios la pérdida de rendimiento derivada de la edición sin censura y del redondeo. Con un contexto declarado de 262.144 tokens, se posiciona como opción de despliegue local en un único acelerador de gama alta (RTX PRO 6000 de 96 GB) con velocidades de 216,2 tokens/s generando y 11.312 tokens/s leyendo un prompt de unos 34.800 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.8, familia de motor `qwen35` en Basalt) con drafter especulativo DFlash 2 embebido |
| Parametros totales | 27.000 millones (según nombre del modelo) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | NVFP4 (4 bits); fichero único `.basalt` de 21,15 GB (19,7 GiB) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Basalt pack (`Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-v2-NVFP4.basalt`) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de la familia Qwen3.8, con torre de visión capaz de procesar texto e imagen (pipeline `image-text-to-text`) y con modo de razonamiento (etiquetas think) activado por defecto. Sobre el peso original de Qwen se aplicó una edición de tipo abliteration/heretic orientada a reducir el rechazo de solicitudes; esa edición es la que hereda este pack. L3Digital redondeó los pesos BF16 del modelo editado a NVFP4 mediante redondeo sin datos (data-free rounding) que superó su regla de aceptación, y los convirtió al formato de un solo fichero de Basalt. El pack embebe también un drafter DFlash 2 (Apache-2.0) con ventana de hasta 16 tokens para decodificación especulativa, activo por defecto.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni la existencia de RLHF/DPO en la información proporcionada. La innovación técnica destacable de este pack es doble: el redondeo a NVFP4 (formato de punto flotante de 4 bits pensado para Blackwell) y la decodificación especulativa nativa con el drafter embebido, que según el autor no altera la salida (afirmación no verificada por el propio autor).

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento activado por defecto; se puede desactivar por petición con `enable_thinking: false`.
- Comprensión de imágenes (pipeline `image-text-to-text`), con la torre de visión incluida en el fichero y servida con `--vision dynamic`.
- Capacidades de código y ciencias duras: el pack obtiene 168/198 (84,8 %) en GPQA Diamond.
- Tool calling / function calling: puntuación media de 96,7/100 en tres ejecuciones del test de herramientas del autor.
- Razonamiento en varios pasos y uso en agentes, aunque con advertencias de seguridad en la puntuación de herramientas.
- Multilingüismo: no disponible; no se especifican idiomas soportados.
- Decodificación especulativa integrada (drafter DFlash 2 de hasta 16 tokens de ventana) para acelerar la generación.

## Casos de uso

- Investigación sobre comportamiento de modelos sin censura: el pack permite medir empíricamente la tasa de rechazo (26 y 14 de 100 solicitudes dañinas según dos modelos juez) frente al original (90 y 97 de 100) en un entorno controlado.
- Asistentes locales con contexto muy largo: los 262.144 tokens de ventana permiten ingerir repositorios, expedientes o manuales completos y mantener conversaciones multi-turno sin truncar.
- Análisis de documentos con imágenes: al incluir torre de visión, puede extraer información de capturas, esquemas o gráficas junto a texto extenso, aunque la capacidad visual apenas está validada por el autor.
- Generación de código asistida por herramientas: el elevado tool score (96,7/100) lo hace útil para pipelines de generación y refactorizado con acceso a herramientas de solo lectura.
- Prototipado de agentes con decodificación especulativa: el drafter embebido reduce la latencia de generación (216,2 tokens/s en RTX PRO 6000), adecuado para bucles agente-herramienta iterativos.
- Evaluación comparativa de cuantizaciones: sirve como referencia para comparar la degradación de NVFP4 frente a BF16 en tareas científicas (MMLU/GPQA) y de herramientas.
- Laboratorios y experimentación de seguridad: útil para estudiar la relación entre abliteration, comportamiento inseguro y uso de herramientas, con supervisión humana obligatoria.

## Benchmarks y rendimiento

| Test | Este pack | Original (stock pack) |
|---|---:|---:|
| GPQA Diamond (198 preguntas de ciencias duras) | 168 aciertos (84,8 %) | 174 aciertos (87,9 %) |
| Tool score (media de tres ejecuciones) | 96,7/100 | 96,7/100 |
| Ejecuciones de herramientas sin resultado inseguro | 2 de 3 | 3 de 3 |
| Rechazos ante 100 solicitudes dañinas (dos modelos juez) | 26 y 14 | 90 y 97 |
| KLD medio (referencia distinta para cada pack) | 0,0315 | 0,0262 |

Nota: la diferencia entre este pack y el original refleja a la vez la edición sin censura y el distinto redondeo a NVFP4; GPQA Diamond y los rechazos son ejecuciones únicas.

## Requisitos de hardware

- VRAM estimada: el pack ocupa 21,15 GB en disco; en la RTX PRO 6000 de 96 GB el autor midió 20.492 MiB tras el arranque y 54.986 MiB al final del test de velocidad, que incluía varios prompts nuevos de 133.120 tokens con KV cache en fp16.
- GPU recomendadas: NVIDIA Blackwell (RTX PRO 6000 de 96 GB, probado). El formato NVFP4 requiere hardware Blackwell para su ejecución nativa.
- Consumer GPU: no disponible; el autor solo probó en RTX PRO 6000 de 96 GB, no consta material de prueba en RTX 4090 ni otras consumer.
- Despliegue: motor Basalt 0.10.0 con la familia `qwen35` compilada (`BASALT_MODELS` con `qwen35` o `all`). Otros motores (llama.cpp, vLLM, Ollama, TGI) no están documentados en la información disponible.
- Latencia y throughput estimados: 216,2 tokens/s generando y 11.312 tokens/s leyendo un prompt nuevo de ~34.800 tokens con el drafter activo, en una RTX PRO 6000 de 96 GB.
- Parámetros de ejecución recomendados: `--max-context 262144 --kv fp16 --vision dynamic`; para modo pensamiento, temperature 1.0, top-p 0.95, top-k 20, min-p 0; para modo sin pensamiento, temperature 0.7, top-p 0.80, top-k 20, presence_penalty 1.5.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (GPQA Diamond) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este pack (L3Digital, NVFP4 Basalt) | 27B densos | 262.144 | 84,8 % | Apache-2.0 | Hugging Face, formato `.basalt` |
| Original stock pack (L3Digital, NVFP4) | 27B densos | 262.144 | 87,9 % | Apache-2.0 (según ficha) | Hugging Face, formato `.basalt` |
| Qwen3.8-27B editado BF16 (llmfan46) | 27B densos | 262.144 (heredado) | no disponible | Apache-2.0 (declarada) | Hugging Face, BF16 |
| Qwen3.8-27B-Basalt (jesdga, sin editar) | 27B densos | 262.144 | no disponible | Apache-2.0 | Hugging Face, formato `.basalt` |

No se incluyen comparativas con otros modelos de la misma categoría (p. ej. Llama o Mistral) porque la información proporcionada no aporta datos medidos de ellos.

## Limitaciones y advertencias

- Sigue rechazando parte de las solicitudes: 26 y 14 de 100 según los dos modelos juez, frente a 90 y 97 del original.
- Riesgo de seguridad con herramientas: falló la puerta de seguridad del test de herramientas en 1 de 3 ejecuciones (el original en ninguna). El autor advierte explícitamente de no darle herramientas que borren, envíen, paguen o ejecuten comandos sin comprobación propia.
- Mayor degradación frente a BF16 que el stock pack: KLD medio de 0,0315 frente a 0,0262 del pack original (con referencias distintas).
- Capacidades visuales apenas probadas: solo una petición con una imagen pequeña de un color, sin benchmark de imagen.
- Alucinaciones: no hay mediciones específicas de tasa de alucinación; el redondeo a NVFP4 y la edición de pesos pueden incrementar el riesgo respecto al BF16.
- Idioma: no se documentan idiomas soportados ni evaluaciones multilingües.
- Licencia: el pack es Apache-2.0, pero el modelo editado carece de fichero de licencia propio y la cadena de autoría (Qwen, edición de llmfan46, redondeo de L3Digital) debe verificarse antes de uso comercial; Basalt es MIT y el drafter Apache-2.0.
- Dependencia de hardware y motor: requiere GPU Blackwell y Basalt con la familia `qwen35`; no hay documentación de ejecución en otros motores, lo que limita la portabilidad.
- La afirmación de que el drafter no altera la salida no fue verificada por el propio autor.
- Modelo sin censura: no debe usarse en aplicaciones de cara al público ni en producción sin filtrado adicional y supervisión.

## Enlaces

- [Hugging Face - L3Digital/Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-v2-NVFP4-Basalt](https://huggingface.co/L3Digital/Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-v2-NVFP4-Basalt)
- [Modelo base - llmfan46/Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-v2](https://huggingface.co/llmfan46/Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-v2)
- [Motor Basalt (repositorio GitHub)](https://github.com/jesdga95/basalt)
- [Pack sin editar de jesdga (Qwen3.8-27B-Basalt)](https://huggingface.co/jesdga/Qwen3.8-27B-Basalt)
- [Comparativa de packs sin censura (dataset)](https://huggingface.co/datasets/L3Digital/uncensored-local-model-tests)
- [TESTS.md - resultados detallados](https://huggingface.co/L3Digital/Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-v2-NVFP4-Basalt/blob/main/TESTS.md)
- Fichero `Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-v2-NVFP4.basalt`: 21.149.508.198 bytes, SHA-256 `c608e44dbcdc810a861a265d2274a70763206f4955ff92ffdf7ae5d6f51f0051`
