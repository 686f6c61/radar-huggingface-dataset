# 41vi4p/karma-qwen3.5-2b-gguf

## Resumen

karma-qwen3.5-2b-gguf es una republicación de los pesos cuantizados en GGUF del modelo Qwen3.5-2B, desarrollado originalmente por el equipo Qwen (Alibaba). El autor del repositorio, 41vi4p, publica dos ficheros byte a byte idénticos a los de unsloth/Qwen3.5-2B-GGUF para que la aplicación Karma pueda descargarlos desde un único punto. No hay modificación alguna de los pesos ni del proceso de conversión.

El modelo base es un transformer denso de 1.881.825.088 parámetros (aproximadamente 1,9 mil millones), pensado para ejecución en dispositivo (on-device) mediante llama.cpp. La distribución incluye el modelo de lenguaje en cuantización Q4_0 y un proyector multimodal en F16 (mmproj) que habilita el procesamiento de imágenes a través de la integración `mtmd` de llama.cpp.

La relevancia de esta ficha radica en su orientación práctica: es un ejemplo de empaquetado para aplicaciones móviles con privacidad estricta, donde la inferencia se ejecuta en la CPU del teléfono bajo una gramática JSON y sin salida de datos del dispositivo. La licencia Apache-2.0 del modelo original facilita su uso comercial y su integración en productos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3.5-2B); no se detalla en la informacion disponible |
| Parametros totales | 1.881.825.088 (aprox. 1,9 mil millones) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 (modelo de lenguaje) y F16 (proyector multimodal mmproj) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); ficheros `Qwen3.5-2B-Q4_0.gguf` y `mmproj-F16.gguf` |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Qwen3.5-2B más allá de su naturaleza transformer densa y su recuento de parámetros. El repositorio es una copia de los ficheros GGUF generados por Unsloth a partir de Qwen/Qwen3.5-2B en el commit `f6d5376be1edb4d416d56da11e5397a961aca8ae`, sin cambios. La cuantización Q4_0 reduce el modelo de lenguaje a 4 bits por peso, mientras que el proyector multimodal se mantiene en F16.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas del modelo base en la información proporcionada. La única particularidad del empaquetado es la inclusión del proyector multimodal para llama.cpp `mtmd`, que permite el procesamiento de imágenes en el mismo paquete GGUF.

## Capacidades

- Generación de texto conversacional: el tag `conversational` del repositorio indica su orientación a diálogo.
- Procesamiento de imágenes: el fichero `mmproj-F16.gguf` habilita la respuesta a preguntas sobre imágenes o capturas de pantalla mediante la integración `mtmd` de llama.cpp; en la aplicación Karma se ofrece solo en teléfonos con 8 GB de memoria o más.
- Salida estructurada: la aplicación Karma ejecuta el modelo siempre bajo una gramática JSON, lo que sugiere capacidad para generar salidas con formato restringido.
- Ejecución on-device: inferencia en CPU del teléfono con llama.cpp, sin conexión a servicios externos.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Extracción de datos estructurados en el teléfono: el modelo se ejecuta bajo una gramática JSON y la aplicación verifica lo extraído antes de almacenarlo, lo que lo hace adecuado para convertir texto o capturas en campos estructurados sin salir del dispositivo.
- Respuesta a preguntas sobre imágenes o capturas de pantalla: con el proyector multimodal en teléfonos de 8 GB o más, puede describir o extraer información de una imagen capturada por el usuario.
- Asistentes conversacionales con privacidad estricta: al ejecutarse en la CPU local con llama.cpp, ninguna entrada del usuario abandona el teléfono, lo que encaja en aplicaciones de salud, finanzas personales o productividad sensible.
- Clasificación y etiquetado de texto en local: un modelo de 1,9 mil millones de parámetros en Q4_0 ocupa poco espacio (el repositorio completo son 1,9 GB), lo que permite clasificar correos, notas o mensajes sin coste de API.
- Prototipado de aplicaciones móviles con IA: sirve como modelo de referencia para desarrolladores que quieran integrar llama.cpp en Android o iOS y validar el flujo de descarga, gramática JSON y verificación de salidas.
- Procesamiento por lotes en dispositivos de bajos recursos: la cuantización Q4_0 y el tamaño reducido permiten ejecutar tareas de resumen o extracción en portátiles sin GPU dedicada mediante llama.cpp u Ollama.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo de lenguaje en Q4_0 ocupa aproximadamente 1,1-1,2 GB en memoria; el proyector multimodal F16 añade varios cientos de megabytes. El repositorio completo son 1,9 GB.
- GPU recomendadas: no se especifican; el destino principal es la CPU del teléfono. Para escritorio, cualquier GPU con 2-4 GB de VRAM libre puede alojar el modelo en llama.cpp.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna (por ejemplo, GTX 1650, RTX 3060, RTX 4090) con margen amplio; también en CPU sin GPU.
- Opciones de despliegue: llama.cpp (formato nativo GGUF, con soporte `mtmd` para el proyector multimodal), Ollama, y cualquier runtime compatible con GGUF. La model card menciona compatibilidad con endpoints (`endpoints_compatible`).
- Latencia y throughput: no disponible en la información proporcionada; dependerá del hardware y de la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| karma-qwen3.5-2b-gguf | 1,9 mil millones | no disponible | Apache-2.0 | GGUF (Q4_0 + mmproj F16) | Copia byte a byte de unsloth/Qwen3.5-2B-GGUF; orientado a on-device |
| Qwen/Qwen3.5-2B (original) | 1,9 mil millones | no disponible | Apache-2.0 | safetensors | Modelo base sin cuantizar; referencia de entrenamiento y límites |
| unsloth/Qwen3.5-2B-GGUF | 1,9 mil millones | no disponible | Apache-2.0 | GGUF | Origen de los ficheros; incluye más cuantizaciones además de Q4_0 |

No se dispone de datos de rendimiento comparado entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no aporta información propia sobre sesgos, alucinación o limitaciones del modelo; la model card remite a la model card de Qwen para datos de entrenamiento, uso previsto y límites.
- Al ser una copia sin modificaciones, cualquier limitación del modelo base Qwen3.5-2B se hereda íntegramente.
- La cuantización Q4_0 introduce pérdida de precisión respecto a los pesos originales en safetensors; puede afectar a tareas sensibles a la exactitud numérica o a la generación de código complejo.
- El tamaño de 1,9 mil millones de parámetros limita la profundidad de razonamiento frente a modelos mayores; no es adecuado para tareas que requieran conocimiento factual extenso sin verificación.
- La longitud de contexto no está documentada en la información disponible, por lo que no se puede garantizar el manejo de conversaciones largas.
- El uso del proyector multimodal está restringido en la aplicación Karma a dispositivos con 8 GB de memoria o más; en otros entornos depende de la configuración de llama.cpp `mtmd`.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda conservar los avisos de atribución a Qwen y Unsloth.
- En producción, la aplicación Karma verifica las salidas del modelo antes de almacenarlas; cualquier otro despliegue debería implementar validación equivalente, especialmente con salidas JSON.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/41vi4p/karma-qwen3.5-2b-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Origen de los GGUF: https://huggingface.co/unsloth/Qwen3.5-2B-GGUF
- Commit de origen: `f6d5376be1edb4d416d56da11e5397a961aca8ae`
