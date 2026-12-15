# alphaedge-ai/gemma-3-270m-it-srp-32768

## Resumen

`alphaedge-ai/gemma-3-270m-it-srp-32768` es una version recortada (trimmed) del modelo instructivo `google/gemma-3-270m-it`, optimizada especificamente para el idioma serbio mediante la reduccion del vocabulario del tokenizador de 262.144 a 32.768 tokens. El proceso de trimming elimina los tokens poco frecuentes en serbio, lo que reduce el numero total de parametros del modelo de 268.098.176 a 121.297.536, un 54,76% menos, y disminuye de forma proporcional la huella de memoria en inferencia.

El modelo conserva la arquitectura original de Gemma 3 (transformer decoder-only con atencion por ventanas deslizantes) y el ajuste instructivo del modelo base, pero con un tokenizador especializado que solo cubre el serbio. Es relevante para desarrolladores que necesitan desplegar generacion de texto en serbio en entornos con recursos muy limitados, como GPUs de consumo, dispositivos perifericos o servidores de baja capacidad, donde el modelo original de 268M parametros con vocabulario completo resulta innecesariamente pesado.

Al tratarse de un modelo derivado de Gemma 3, su uso esta sujeto a los terminos de licencia de Gemma, y no esta afiliado ni respaldado por Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 3, `gemma3_text`) |
| Parametros totales | 121.297.536 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el sufijo `32768` del nombre sugiere 32.768 tokens, pero no se confirma en la model card) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; se puede cuantizar a GGUF/4-bit con herramientas externas) |
| Idiomas soportados | Serbio (`sr`) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0,2 GB |
| Tamano de vocabulario | 32.768 tokens (original: 262.144) |
| Modelo base | `google/gemma-3-270m-it` |
| Relacion con el modelo base | Cuantizado / recortado (trimming de vocabulario) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-3-270m-it`, un transformer decoder-only de la familia Gemma 3 con 268.098.176 parametros y un vocabulario de 262.144 tokens. Sobre ese modelo base se aplica la tecnica de trimming descrita en el blog de Hugging Face "Introduction to Trimming": se minan 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens mas frecuentes en serbio, se recorta el vocabulario a 32.768 tokens y se reindexan las matrices de embeddings y de proyeccion de salida (lm_head) en consecuencia.

No se ha realizado un reentrenamiento completo del modelo: el ajuste instructivo (IT) proviene del modelo base de Google. La reduccion del 87,50% del vocabulario se traduce en una reduccion del 54,76% de parametros totales, ya que los embeddings de entrada y salida representan una fraccion muy significativa del total en un modelo de este tamano. La model card no detalla la composicion exacta del dataset de minado ni hiperparametros de entrenamiento adicionales.

## Capacidades

- Generacion de texto conversacional en serbio, heredada del ajuste instructivo de Gemma 3.
- Razonamiento basico y respuesta a instrucciones en serbio.
- Generacion de codigo y matematicas basicas (capacidad residual del modelo base, limitada por el recorte de vocabulario).
- Soporte de plantilla de chat (`apply_chat_template`) para conversaciones multi-turno.
- Capacidad multilingue muy reducida: solo serbio; los tokens de otros idiomas fueron eliminados del vocabulario.
- No se documenta soporte de tool calling, function calling, modo thinking ni capacidades de vision en la informacion disponible.
- No se documenta soporte de agentes ni razonamiento multi-paso.

## Casos de uso

- Generacion de texto en serbio en dispositivos con recursos limitados: el modelo ocupa ~0,2 GB en safetensors y puede ejecutarse en CPU o en GPUs de consumo muy basicas, lo que lo hace adecuado para aplicaciones de escritorio o embebidas que necesiten generar texto en serbio sin conexion.
- Prototipado rapido de chatbots en serbio: al conservar la plantilla de chat del modelo base, permite montar un asistente conversacional sencillo con `transformers` en pocas lineas de codigo y con requisitos de memoria minimos.
- Clasificacion y etiquetado de texto en serbio: el modelo puede usarse como base para tareas de generacion condicionada (resumen, reescritura, extraccion) en pipelines de procesamiento de texto serbio.
- Educacion e investigacion sobre trimming de vocabularios: sirve como ejemplo reproducible de como reducir el tamano de un modelo recortando el vocabulario para un idioma concreto, util para estudiar el impacto del vocabulario en el rendimiento.
- Despliegue en entornos con restricciones de memoria (edge computing, Raspberry Pi, contenedores ligeros): el modelo cabe en menos de 1 GB de RAM en cuantizacion de 8 bits, lo que facilita su integracion en servicios ligeros.
- Generacion de contenido de baja latencia en serbio: al tener menos parametros y un vocabulario mas pequeno, la decodificacion es mas rapida que la del modelo base, adecuada para aplicaciones interactivas con requisitos de latencia estrictos.
- Fine-tuning ligero en serbio: al ser un modelo pequeno, es viable ajustarlo con LoRA o QLoRA en una sola GPU de consumo para tareas especificas del idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~0,5 GB en FP16 (121M parametros x 2 bytes), ~0,25 GB en cuantizacion de 8 bits y ~0,15 GB en 4 bits, mas el overhead de activaciones y KV cache.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; funciona en RTX 3050, RTX 4060, GTX 1650 y similares. Tambien es viable en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna, incluidas integradas con memoria compartida.
- Opciones de despliegue: `transformers` (libreria nativa), `text-generation-inference` (el tag `text-generation-inference` y `endpoints_compatible` estan presentes en el repo), y potencialmente llama.cpp/Ollama si se convierte a GGUF (no se proporciona GGUF en el repo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/gemma-3-270m-it-srp-32768` | 121.297.536 | 32.768 | No disponible (sugerido 32.768 por el nombre) | Gemma Terms of Use | Hugging Face, 35 descargas |
| `google/gemma-3-270m-it` (base) | 268.098.176 | 262.144 | No disponible en la informacion | Gemma Terms of Use | Hugging Face |
| Otros modelos trimmed de la familia Gemma 3 | No disponible | No disponible | No disponible | Gemma Terms of Use | No disponible |

El modelo trimmed reduce a menos de la mitad los parametros del base y a un octavo el vocabulario, a cambio de perder capacidad multilingue fuera del serbio. No se dispone de datos de benchmarks comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- El recorte del vocabulario elimina los tokens no frecuentes en serbio, por lo que el rendimiento en otros idiomas (incluido el castellano) sera degradado o directamente deficiente.
- Riesgo de alucinacion inherente a un modelo de 121M parametros: la capacidad de razonamiento y de conocimiento factual es limitada.
- No se han publicado benchmarks que confirmen que el rendimiento en serbio sea equivalente al del modelo base; la model card indica que "deberia" comportarse de forma similar, pero no lo garantiza.
- La licencia Gemma Terms of Use impone restricciones de uso comercial y requiere aceptar los terminos; el modelo no esta afiliado ni respaldado por Google.
- El modelo base es de febrero de 2025 y el trimmed de 2026; no se documenta si ha habido actualizaciones de seguridad o correcciones.
- No se documenta soporte de tool calling, agentes ni modo thinking, lo que limita su uso en aplicaciones agenticas.
- La longitud de contexto no se confirma en la model card; el sufijo `32768` del nombre sugiere 32.768 tokens, pero debe verificarse en la configuracion del modelo antes de usarlo en produccion.
- El numero de descargas (35) y likes (0) es muy bajo, lo que indica poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-270m-it-srp-32768
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog "Introduction to Trimming": https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper Gemma 3 Technical Report: https://arxiv.org/abs/2503.19786
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Imagen de estadisticas del trimming: https://raw.githubusercontent.com/lbourdois/blog/refs/heads/master/assets/images/Trimming/gemma-3-270m-it-32768.png
