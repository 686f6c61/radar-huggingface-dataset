# eunso/qwen3.5-2b-abl-chat-GGUF

## Resumen

eunso/qwen3.5-2b-abl-chat-GGUF es una conversión a formato GGUF de un modelo derivado de la familia Qwen 3.5 de 2.000 millones de parámetros, en su variante "abliterated" (es decir, con las capas de rechazo atenuadas o eliminadas mediante técnicas de edición de pesos) y ajustado para uso conversacional. Lo publica el usuario eunso en Hugging Face, y el proceso de fine-tuning y conversión se ha realizado con Unsloth, según indica la propia model card. El repositorio contiene pesos cuantizados listos para ejecutarse con llama.cpp.

El modelo resuelve el caso de uso de inferencia local de un LLM conversacional pequeño (alrededor de 1.940 millones de parámetros reales según los safetensors del autor) con soporte declarado de visión, ya que el repositorio incluye un fichero de proyección multimodal (F16-mmproj.gguf) y las etiquetas del repo indican vision-language-model. Es relevante por su tamaño reducido, que permite desplegarlo en hardware de consumo, y por su empaquetado GGUF listo para llama.cpp y llama-mtmd-cli.

No obstante, la información publicada es muy escasa: no hay licencia declarada, no se especifican idiomas, no se documentan datos de entrenamiento ni resultados de benchmarks, y el repositorio no registra descargas ni interacciones. La ficha que sigue refleja únicamente lo que consta en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen 3.5), con modulo de proyeccion multimodal; detalles no disponibles |
| Parametros totales | 1.942.653.248 (aprox. 1,94 mil millones) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M y F16 (proyeccion multimodal mmproj) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (llama.cpp); ficheros: Q4_K_M.gguf y F16-mmproj.gguf |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de que se trata de un modelo de la familia Qwen 3.5 de aproximadamente 2.000 millones de parámetros, adaptado mediante fine-tuning y convertido a GGUF con Unsloth. El nombre del fichero de pesos (Huihui-Qwen3.5-2B-abliterated) sugiere que parte de una variante abliterated de la comunidad Huihui, sobre la que se ha aplicado un ajuste conversacional adicional. No se documentan el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF, DPO u otras etapas de alineamiento.

El repositorio incluye un fichero de proyección multimodal en F16 (F16-mmproj.gguf), lo que confirma que el modelo incorpora un codificador visual y puede procesar imágenes además de texto. La model card indica que se ha entrenado "2x más rápido" con Unsloth, pero no aporta detalles sobre hiperparámetros, precisión de entrenamiento ni metodología de la abliteración. No hay información sobre innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional multi-turno, según la etiqueta "conversational" y el nombre "chat" del repositorio.
- Procesamiento de imágenes: el repositorio incluye proyección multimodal y la etiqueta vision-language-model, por lo que se espera soporte de entrada visual.
- Ejecución local mediante llama.cpp, con comandos documentados para texto (llama-cli) y multimodal (llama-mtmd-cli).
- Compatibilidad declarada con endpoints (etiqueta endpoints_compatible).
- No consta soporte explícito de tool calling, function calling, agentes o modo de razonamiento extendido.
- Capacidades multilingües: no disponibles (no se declaran idiomas).
- No se documentan capacidades de código, matemáticas o audio.

## Casos de uso

- Asistente conversacional local: el modelo puede mantener diálogos multi-turno en un equipo de consumo gracias a su tamaño de ~1,94 mil millones de parámetros y su cuantización Q4_K_M, sin depender de servicios en la nube.
- Procesamiento de imágenes con descripción textual: usando llama-mtmd-cli y el fichero F16-mmproj.gguf, puede recibir una imagen y generar una descripción o respuesta en lenguaje natural, útil para prototipos de accesibilidad o etiquetado.
- Experimentación con modelos abliterated: investigadores interesados en estudiar el efecto de la atenuación de rechazos pueden usar esta variante como referencia controlada frente al modelo base.
- Despliegue en entornos con recursos limitados: al caber en GPUs de consumo y en CPU con llama.cpp, sirve para demos, pruebas de integración y entornos de desarrollo sin infraestructura dedicada.
- Filtrado y resumen de documentos con componente visual: para pipelines que combinan texto e imágenes (por ejemplo, extracción de información de capturas o documentos escaneados) en un modelo pequeño.
- Base para fine-tuning posterior: al estar en GGUF y derivar de un modelo de 2B, puede servir como punto de partida para ajustes ligeros con LoRA en tareas concretas, aunque requeriría reconvertir a safetensors.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: en Q4_K_M, aproximadamente 1,2-1,5 GB para los pesos, más overhead de contexto y del proyector multimodal; en F16, alrededor de 4 GB solo para los pesos.
- GPU recomendadas: cualquier GPU con 6-8 GB de VRAM es suficiente para Q4_K_M; RTX 3060, RTX 4060, RTX 4090 o superiores ofrecen margen amplio. Para F16 se recomienda al menos 8 GB.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 6 GB o más en cuantización Q4_K_M.
- Opciones de despliegue: llama.cpp (llama-cli y llama-mtmd-cli según la model card), y por extensión Ollama u otros frontends compatibles con GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| eunso/qwen3.5-2b-abl-chat-GGUF | ~1,94 B | no disponible | no disponible | GGUF | Variante abliterated con vision, publicacion reciente sin traccion |
| Qwen2.5-1.5B-Instruct (referencia de la familia) | 1,5 B | 32.768 tokens (segun model card oficial) | Apache 2.0 (segun publicacion oficial) | safetensors, GGUF | Modelo base de referencia de tamano similar |
| Llama 3.2 1B Instruct | 1,2 B | 128.000 tokens (segun model card oficial) | Llama 3.2 Community License | safetensors, GGUF | Alternativa pequena con vision en la variante 11B, no en 1B |

La comparación es aproximada: los datos de los modelos alternativos provienen de sus fichas oficiales y pueden variar; para este modelo concreto no hay benchmarks ni especificaciones de contexto publicadas que permitan una comparación cuantitativa rigurosa.

## Limitaciones y advertencias

- La licencia no está declarada, lo que impide confirmar si se permite uso comercial; conviene contactar con el autor antes de usarlo en producción.
- Al ser una variante abliterated, se han atenuado los mecanismos de rechazo, lo que aumenta el riesgo de generar contenido inapropiado, ofensivo o inseguro sin filtros.
- No hay información sobre sesgos, datos de entrenamiento ni evaluación de seguridad.
- Riesgo de alucinación inherente a modelos de este tamaño; no se han publicado evaluaciones de fidelidad.
- No se declaran idiomas soportados; el rendimiento fuera del inglés o del chino (idiomas típicos de la familia Qwen) es incierto.
- Longitud de contexto desconocida; no se debe asumir una ventana amplia sin verificarla.
- Repositorio sin descargas ni interacciones: no hay evidencia de la comunidad sobre su calidad o estabilidad.
- El soporte multimodal depende de usar el fichero mmproj correcto con llama-mtmd-cli; un uso incorrecto puede degradar los resultados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/eunso/qwen3.5-2b-abl-chat-GGUF
- Unsloth (herramienta de fine-tuning y conversión): https://github.com/unslothai/unsloth
- llama.cpp (runtime de inferencia GGUF): https://github.com/ggml-org/llama.cpp
