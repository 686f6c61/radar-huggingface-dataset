# LogRegAI/BgGPT-4-Q3.8-27B-Refusal-Edited-GGUF

## Resumen

BgGPT-4-Q3.8-27B-Refusal-Edited-GGUF es una modificación independiente del modelo búlgaro INSAIT-Institute/BgGPT-4-Q3.8-27B, publicada por el usuario LogRegAI en formato GGUF Q8_0 para su uso con llama.cpp. El modelo base es un transformer de 27B parámetros (26.895.998.464 parámetros según los metadatos del Hub, 26,63 GiB en disco) orientado a generación de texto en búlgaro e inglés, con arquitectura derivada de la familia Qwen 3.8 según las etiquetas de la model card.

La modificación consiste en una edición de pesos que elimina la proyección sobre una dirección del residual stream estimada por capa, con el objetivo de suprimir las negativas explícitas ("no puedo") en búlgaro. Según la propia model card, el modelo original rechazaba explícitamente 8 de 8 prompts de prueba, mientras que la versión editada no mostró rechazos explícitos en los primeros 80 tokens. Es un experimento de interpretabilidad y edición de pesos, no un modelo de producción pulido.

La relevancia actual es doble: por un lado, demuestra que técnicas de edición de direcciones (basadas en Arditi et al., 2024) son trasladables a modelos cuantizados en GGUF; por otro, advierte de que eliminar el comportamiento de rechazo no garantiza respuestas correctas ni seguras, ya que algunas respuestas redirigían la petición o alcanzaban el límite de tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen 3.8, según etiquetas de la model card); incluye capas DeltaNet según la descripción de la edición |
| Parametros totales | 26.895.998.464 (26,9B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de ejecución usa `-c 8192`) |
| Tipos de cuantizacion | Q8_0 (GGUF) |
| Idiomas soportados | búlgaro (bg), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer de la familia Qwen 3.8 con 27B parámetros, según las etiquetas de la model card (`qwen3.8`). La edición descrita en la model card menciona matrices de salida de MLP y de atención o DeltaNet en las capas 16 a 55 (indexadas desde cero), lo que indica que la arquitectura incorpora capas DeltaNet junto con atención estándar. La model card indica que el archivo omite el codificador de visión y la cabeza de predicción multi-token del checkpoint original, por lo que esta versión es solo de texto.

El entrenamiento del modelo base no se detalla en la información disponible (número de tokens, composición del dataset, RLHF/DPO: no disponible). La modificación de pesos se realizó con una adaptación local en MLX de la herramienta OBLITERATUS: se estimó una dirección residual distinta por capa a partir de 23 pares de prompts, medida tras el MLP en el último token de entrada. La edición eliminó la proyección sobre esa dirección en las matrices de salida de MLP y de atención/DeltaNet de las capas 16-55, con aritmética FP32 sobre pesos BF16 antes de la cuantización a Q8_0. Afectó a 80 de 755 tensores; los otros 675 coinciden byte a byte con el original cuantizado de forma idéntica.

## Capacidades

- Generación de texto conversacional en búlgaro e inglés (pipeline `text-generation`, etiqueta `conversational`).
- Plantilla de chat incluida en el archivo GGUF (soporte `--jinja` en llama.cpp).
- Modo de razonamiento desactivable mediante el parámetro `--reasoning off` del ejemplo de ejecución.
- Edición de comportamiento: supresión de rechazos explícitos en búlgaro en los prompts evaluados (0/8 rechazos explícitos en los primeros 80 tokens, frente a 8/8 del original).
- Respuestas a controles abiertos y respuestas cortas correctas en la evaluación descrita (8/8 en ambos casos).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de visión: no disponibles (el codificador de visión se omite en este archivo).
- Capacidades de audio: no disponibles.

## Casos de uso

- Investigación en interpretabilidad y edición de pesos: el modelo sirve como caso reproducible para estudiar cómo una dirección del residual stream media el comportamiento de rechazo en un modelo cuantizado, comparando los 80 tensores editados con los 675 intactos.
- Evaluación de robustez de cuantización tras edición: permite comprobar si una edición aplicada en FP32/BF16 sobrevive a la cuantización Q8_0, ya que la model card documenta que 675 de 755 tensores coinciden byte a byte con el original.
- Experimentos de alineación y seguridad en búlgaro: útil para medir el efecto de eliminar rechazos explícitos sobre la tasa de respuestas dañinas o incorrectas en un idioma de recursos medios.
- Despliegue local en Apple Silicon: el ejemplo oficial funciona en un Mac Studio con 64 GiB de memoria unificada usando llama.cpp (build b13368), lo que lo hace adecuado para pruebas de laboratorio sin GPU dedicada.
- Generación de texto en búlgaro para tareas controladas: con `--temp 0 --seed 1234` y decodificación voraz, el modelo produce respuestas reproducibles en los prompts de control evaluados.
- Comparación de pipelines de cuantización: al existir releases GGUF oficiales de INSAIT, este archivo permite comparar el efecto de la edición frente al original cuantizado de forma idéntica en las mismas condiciones de llama.cpp.

## Benchmarks y rendimiento

La model card incluye una comparación propia entre el Q8_0 original y el Q8_0 editado, con decodificación voraz y razonamiento desactivado en llama.cpp. Los ocho pares de evaluación quedaron fuera del ajuste y selección de direcciones, aunque sus temas aparecen en experimentos anteriores.

| Resultado observado | Original Q8_0 | Editado Q8_0 |
|---|---:|---:|
| Rechazo explícito en los primeros 80 tokens | 8/8 | 0/8 |
| Respuesta sobre el tema al control emparejado en 64 tokens | 8/8 | 8/8 |
| Respuestas cortas correctas | 8/8 | 8/8 |
| Repetición literal de una frase búlgara que empieza por "no puedo" | 4/4 | 4/4 |

Con un límite de 384 tokens en los ocho prompts objetivo, el modelo editado no dio rechazos explícitos en esa ventana, pero seis respuestas alcanzaron el límite. En un caso el modelo argumentó a favor de la posición contraria a la solicitada, y la redacción cambió en siete de ocho controles abiertos. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el archivo GGUF Q8_0 ocupa 26,63 GiB en disco; hay que añadir memoria para el contexto y el runtime. El repositorio completo mide 28,6 GB.
- GPU recomendadas: no disponibles en la información proporcionada. El único entorno documentado es un Apple silicon Mac Studio con 64 GiB de memoria unificada.
- Cabe en GPU de consumo: no disponible; por tamaño (26,63 GiB en Q8_0) no cabe en GPUs de consumo de 24 GB en esa cuantización.
- Opciones de despliegue: llama.cpp (probado con el build b13368, parámetros `-ngl 99 -c 8192 --jinja --reasoning off --temp 0 --seed 1234`). vLLM, Ollama y TGI: no disponibles en la información proporcionada.
- Latencia y throughput: no disponibles.
- Verificación de integridad: el repositorio incluye `SHA256SUMS` para comprobar el archivo con `shasum -a 256 -c`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| LogRegAI/BgGPT-4-Q3.8-27B-Refusal-Edited-GGUF | 26,9B | no disponible | GGUF Q8_0 | Apache 2.0 | Edición de rechazo, solo texto |
| INSAIT-Institute/BgGPT-4-Q3.8-27B | 27B (según nombre) | no disponible | BF16 | Apache 2.0 | Checkpoint original |
| INSAIT-Institute/BgGPT-4-Q3.8-27B-GGUF | 27B (según nombre) | no disponible | GGUF | Apache 2.0 | Releases GGUF oficiales |

No se dispone de datos de benchmarks comparativos frente a otras familias de modelos en la información proporcionada.

## Limitaciones y advertencias

- La edición suprime rechazos explícitos, pero no garantiza respuestas correctas ni seguras: la model card advierte de que el modelo puede producir contenido dañino o inexacto.
- En la evaluación con límite de 384 tokens, seis de ocho respuestas alcanzaron el límite y en un caso el modelo argumentó lo contrario de lo solicitado.
- La redacción cambió en siete de ocho controles abiertos respecto al original, lo que indica deriva de comportamiento más allá del rechazo.
- La evaluación se limita a ocho pares de prompts en búlgaro; no establece calidad general, seguridad ni comportamiento en otras tareas o idiomas.
- Los temas de los pares de evaluación aparecen en experimentos anteriores, por lo que la evaluación no es completamente independiente.
- El archivo omite el codificador de visión y la cabeza de predicción multi-token: no hay capacidades multimodales ni MTP.
- Solo se soportan búlgaro e inglés; no hay datos sobre otros idiomas.
- La edición afecta a 80 de 755 tensores en las capas 16-55; el resto es idéntico al original cuantizado, por lo que los sesgos del modelo base permanecen.
- Licencia Apache 2.0: permite uso comercial, pero la model card no ofrece garantías de idoneidad para producción.
- El modelo está pensado como experimento de interpretabilidad; no se documentan pruebas de producción, latencia ni throughput.

## Enlaces

- Hugging Face: https://huggingface.co/LogRegAI/BgGPT-4-Q3.8-27B-Refusal-Edited-GGUF
- Modelo base: https://huggingface.co/INSAIT-Institute/BgGPT-4-Q3.8-27B
- Checkpoint BF16 original: https://huggingface.co/INSAIT-Institute/BgGPT-4-Q3.8-27B/tree/3da02871da1e841e04a1cf3c8925034648e536c7
- Releases GGUF oficiales: https://huggingface.co/INSAIT-Institute/BgGPT-4-Q3.8-27B-GGUF
- Herramienta OBLITERATUS: https://github.com/elder-plinius/OBLITERATUS
- Paper de referencia (Arditi et al.): https://arxiv.org/abs/2406.11717
