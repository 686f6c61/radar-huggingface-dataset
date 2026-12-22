# darshu16/qwen3-0.6b-int4-litertlm-mirror

## Resumen

`darshu16/qwen3-0.6b-int4-litertlm-mirror` es un espejo sin modificaciones del fichero `qwen3_0.6b_nothink_q4_block32_ekv1280.litertlm`, una conversión a formato LiteRT-LM cuantizada en INT4 del modelo Qwen/Qwen3-0.6B, realizada por la comunidad LiteRT. El autor del repositorio (darshu16) lo aloja únicamente para que la aplicación Ultimate Finance pueda descargarlo desde una dirección estable; no introduce cambios respecto al original.

El modelo subyacente, Qwen3-0.6B, es un transformer decoder-only de 0,6 mil millones de parámetros desarrollado por el equipo Qwen (Alibaba), pensado para ejecución en dispositivos con recursos muy limitados. La conversión a LiteRT-LM con cuantización INT4 (bloques de 32, ventana KV de 1280) reduce el peso del repositorio a unos 0,3 GB, lo que lo hace apto para inferencia en móviles, navegadores o hardware edge mediante Google AI Edge.

Su relevancia radica en que demuestra el flujo de despliegue de un LLM pequeño en entornos on-device con licencia Apache 2.0, aunque al tratarse de un espejo de terceros sin documentación propia, los detalles finos de arquitectura y entrenamiento deben consultarse en la model card del modelo base Qwen3-0.6B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) |
| Parametros totales | 0,6 mil millones (modelo base Qwen3-0.6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el nombre del fichero sugiere ventana KV de 1280) |
| Tipos de cuantizacion | INT4 con bloques de 32 (formato LiteRT-LM) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT-LM (`.litertlm`), cuantizado INT4 |
| Tamano del repositorio | 0,3 GB |
| Modelo base | Qwen/Qwen3-0.6B |
| Variante | `nothink` (sin modo de razonamiento extendido) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-0.6B, un transformer decoder-only de la familia Qwen3 con 0,6 mil millones de parámetros. La model card del espejo no aporta detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO; esa información debe consultarse en la documentación oficial de Qwen3-0.6B.

La variante distribuida aquí es una conversión a LiteRT-LM realizada por la comunidad LiteRT (Google AI Edge) con cuantización INT4 en bloques de 32 y una ventana KV de 1280. El sufijo `nothink` indica que la variante está configurada sin modo de razonamiento extendido (etiquetas think desactivadas), lo que reduce la latencia y el consumo de tokens en inferencia on-device. No se han aplicado cambios respecto al fichero original de `litert-community/Qwen3-0.6B-int4`.

## Capacidades

- Generación de texto en un modelo de 0,6B parámetros, orientado a tareas ligeras y ejecución on-device.
- Razonamiento básico y respuesta a instrucciones heredados de Qwen3-0.6B.
- Generación de código y matemáticas sencillas, limitada por el tamaño del modelo.
- Capacidades multilingües del modelo base (la model card del espejo no detalla idiomas).
- Ejecución en dispositivos edge mediante el runtime LiteRT-LM de Google AI Edge.
- Variante `nothink`: no activa cadenas de razonamiento extendidas, priorizando velocidad.
- Soporte de tool calling y agentes: no disponible en la información proporcionada para esta conversión concreta.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Inferencia on-device en aplicaciones móviles: el formato LiteRT-LM con cuantización INT4 y 0,3 GB de peso permite integrar el modelo en apps Android/iOS mediante Google AI Edge, con inferencia local sin conexión.
- Asistente ligero en aplicaciones financieras: el propio autor indica que el espejo existe para que la app Ultimate Finance descargue el modelo desde una URL estable, por lo que encaja en tareas de resumen, clasificación o respuestas cortas dentro de ese contexto.
- Autocompletado y sugerencias de texto en editores o formularios: el tamaño reducido y la variante `nothink` favorecen respuestas rápidas en entornos con poca memoria.
- Clasificación y extracción de información en pipelines locales: útil para etiquetar texto, extraer campos o resumir documentos cortos en dispositivos sin GPU.
- Prototipado de agentes conversacionales en edge: permite validar flujos multi-turno con ventana KV de 1280 tokens antes de escalar a modelos mayores.
- Pruebas de despliegue con LiteRT-LM: sirve como referencia para evaluar el rendimiento de Qwen3-0.6B en el runtime de Google AI Edge antes de integrar variantes más grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el fichero pesa 0,3 GB en INT4; la inferencia requiere aproximadamente 0,3-0,6 GB de memoria según el runtime y la ventana KV (1280 tokens en esta variante).
- GPU recomendadas: no aplica para el runtime LiteRT-LM, orientado a CPU/NPU/GPU integradas en dispositivos móviles y edge; en escritorio puede ejecutarse en CPU.
- Cabe en cualquier dispositivo con ~1 GB de RAM libre, incluidos móviles de gama media.
- Opciones de despliegue: LiteRT-LM (Google AI Edge) es el runtime nativo del formato `.litertlm`; para el modelo base Qwen3-0.6B en otros formatos existen vLLM, llama.cpp, Ollama o TGI, pero no son directamente compatibles con este fichero.
- Latencia y throughput: no disponibles en la información proporcionada; dependen del dispositivo y del runtime LiteRT-LM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-0.6B (base) | 0,6B | no disponible aquí | safetensors | Apache 2.0 | Hugging Face oficial |
| Qwen3-0.6B-int4 (litert-community) | 0,6B | ventana KV 1280 (sugerido por nombre) | LiteRT-LM INT4 | Apache 2.0 | Hugging Face (litert-community) |
| Este espejo (darshu16) | 0,6B | igual al original | LiteRT-LM INT4 | Apache 2.0 | Hugging Face (espejo) |
| Gemma 3 1B (referencia on-device) | 1B | no disponible aquí | safetensors / LiteRT | Gemma Terms | Hugging Face / Google |

La diferencia principal entre este espejo y el original de `litert-community` es únicamente la ubicación del repositorio; el contenido es idéntico. Frente al modelo base en safetensors, la conversión INT4 reduce el tamaño a ~0,3 GB y lo hace ejecutable en LiteRT-LM, a costa de precisión y de la ventana KV limitada.

## Limitaciones y advertencias

- Es un espejo no oficial: el autor no mantiene el modelo, solo lo replica; para actualizaciones debe consultarse `litert-community/Qwen3-0.6B-int4`.
- Modelo de 0,6B parámetros: capacidad de razonamiento, conocimiento factual y código limitados; alta probabilidad de alucinaciones en preguntas abiertas.
- Variante `nothink`: no emplea cadenas de razonamiento extendidas, lo que reduce precisión en tareas complejas.
- Ventana KV de 1280 tokens según el nombre del fichero: contexto efectivo corto, inadecuado para documentos largos.
- Idiomas soportados no documentados en esta ficha; verificar en la model card de Qwen3-0.6B.
- Licencia Apache 2.0: permite uso comercial, pero conviene conservar los avisos de atribución a Qwen y Google AI Edge.
- Sin benchmarks publicados para esta conversión concreta; el rendimiento real depende del runtime LiteRT-LM y del dispositivo.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria.

## Enlaces

- Repositorio del espejo: https://huggingface.co/darshu16/qwen3-0.6b-int4-litertlm-mirror
- Repositorio original de la conversión: https://huggingface.co/litert-community/Qwen3-0.6B-int4
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Google AI Edge (LiteRT-LM): no disponible en la informacion proporcionada
