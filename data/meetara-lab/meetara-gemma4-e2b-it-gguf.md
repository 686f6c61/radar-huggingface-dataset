# meetara-lab/meetara-gemma4-e2b-it-gguf

## Resumen

meeTARA Gemma 4 E2B IT GGUF es una exportación cuantizada en formato GGUF del checkpoint instruction-tuned `google/gemma-4-E2B-it`, empaquetada por el proyecto meeTARA (Mental & Emotional Empathetic Technology for Adaptive Response & Assistance). El modelo base es un Gemma 4 de Google DeepMind con 4.647.450.147 parámetros según los metadatos del Hub y una ventana de contexto que el ejemplo oficial de uso fija en 4096 tokens (no se documenta el máximo soportado). Resuelve el despliegue local y offline-first de un asistente conversacional instruction-tuned mediante llama.cpp y Ollama, con cuantización Q4_K_M y un proyector multimodal opcional (visión/audio).

El paquete conserva el formato nativo de turnos de Gemma e inyecta un mensaje de sistema por defecto de meeTARA solo cuando la aplicación no proporciona uno explícito, de modo que el soporte de tool calling, modos de razonamiento con etiquetas think y formateo multimodal permanecen compatibles con Transformers y con los conversores actuales de llama.cpp. Es relevante ahora porque permite ejecutar un modelo de la familia Gemma 4 en hardware consumer sin conexión, con licencia Apache 2.0 y publicación en el Hub el 18 de abril de 2026 (actualizado el 29 de diciembre de 2026). El repositorio ocupa 11,3 GB e incluye los ficheros GGUF y el proyector, además de un fichero de sistema por defecto en inglés.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4, instruction-tuned; detalles internos no disponibles en la información proporcionada) |
| Parametros totales | 4.647.450.147 (según metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | No documentada como máximo; el ejemplo oficial usa n_ctx=4096 |
| Tipos de cuantizacion | Q4_K_M (único fichero de pesos publicado) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (meetara-gemma4-e2b-it-Q4_K_M.gguf, 3,19 GiB) y proyector multimodal GGUF (meetara-vl-gemma4-e2b-it.gguf, 0,92 GiB) |

## Arquitectura y entrenamiento

El modelo es una conversión a GGUF del checkpoint `google/gemma-4-E2B-it`, que ya viene ajustado por instrucciones (instruction-tuned). La model card no documenta la arquitectura interna más allá de señalar que se trata de un modelo Gemma 4 con soporte de formateo multimodal, tool calling y modos de razonamiento, ni detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La cuantización Q4_K_M se generó con `convert_hf_to_gguf.py` del repositorio llama.cpp, con una variante `--mmproj` para el proyector de visión y audio.

Los elementos técnicos propios de este empaquetado son la preservación del formato nativo de turnos de Gemma, la inclusión de una plantilla de chat Jinja embebida en el GGUF y la inyección de un bloque de sistema por defecto de meeTARA (fichero `meetara_default_system_en.txt`) cuando el llamador no envía un mensaje `system`. La model card advierte explícitamente de que no se debe forzar una plantilla tipo ChatML de Qwen. No se documentan la revisión exacta del modelo fuente, los comandos concretos de conversión ni checksums, por lo que la reproducibilidad del build debe verificarse antes de usarlo en producción.

## Capacidades

- Generación de texto conversacional en inglés con ajuste por instrucciones y pipeline `text-generation`.
- Soporte de tool calling y function calling, según indica la model card al conservar la compatibilidad con Transformers y llama.cpp.
- Modos de razonamiento (thinking) con etiquetas think, presentes en el modelo base y mantenidos en el empaquetado.
- Capacidades multimodales mediante el proyector `meetara-vl-gemma4-e2b-it.gguf` (0,92 GiB) para visión y audio, según el comando `--mmproj` de la documentación.
- Plantilla de chat Jinja embebida, utilizable con `llama-server --jinja` y con `llama-cpp-python`.
- Comportamiento por defecto de asistente empático con estructura de respuesta y bienvenida predefinidas (meeTARA), configurable mediante mensaje de sistema.
- Compatibilidad con Ollama (`ollama run hf.co/...:Q4_K_M`) y con endpoints compatibles con la API de Hugging Face.
- Multilingüismo: no disponible; el Hub y la model card solo declaran inglés.

## Casos de uso

- Asistente conversacional local offline: el modelo se ejecuta con llama.cpp u Ollama sin conexión a internet, con 3,19 GiB de pesos Q4_K_M, lo que lo hace adecuado para entornos con privacidad estricta o sin red.
- Atención al cliente en inglés: el bloque de sistema por defecto de meeTARA aporta una estructura de bienvenida y respuesta consistente, y la plantilla nativa de Gemma mantiene conversaciones multi-turno con 4096 tokens de contexto en el ejemplo oficial.
- Automatización de tareas con tool calling: al conservar el formato de llamadas a herramientas del modelo base, puede integrarse en pipelines que consulten APIs o ejecuten funciones desde un servidor `llama-server --jinja`.
- Asistente empático o de acompañamiento emocional: el propósito declarado de meeTARA (tecnología empática adaptativa) encaja con aplicaciones de bienestar o soporte emocional, con la advertencia de que las respuestas no sustituyen consejo profesional cualificado.
- Prototipado multimodal en local: con el proyector `meetara-vl-gemma4-e2b-it.gguf` añadido mediante `--mmproj`, el modelo puede procesar entradas de visión y audio en estaciones de trabajo con GPU consumer.
- Evaluación y benchmarking de cuantizaciones: el repositorio permite comparar la calidad de la versión Q4_K_M frente al checkpoint original `google/gemma-4-E2B-it` antes de fijar una cuantización para producción.
- Integración en aplicaciones Python embebidas: `llama-cpp-python` con `n_ctx=4096` permite incrustar el modelo en servicios o aplicaciones de escritorio sin dependencia de servidores remotos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM mínima estimada: el fichero de pesos Q4_K_M ocupa 3,19 GiB; la model card indica que el tamaño del fichero no equivale al requisito de memoria y que los requisitos reales no se han medido. Como referencia práctica, hay que sumar el contexto (4096 tokens en el ejemplo), el runtime y, si se usa, el proyector de 0,92 GiB.
- GPU recomendadas: no disponibles en la documentación; no se mencionan modelos concretos (A100, H100, RTX 4090, etc.).
- GPU consumer: no se confirma compatibilidad específica, aunque con 3,19 GiB de pesos Q4_K_M un modelo de este tamaño es candidato razonable para GPU consumer con suficiente memoria; debe medirse en el hardware objetivo.
- Opciones de despliegue: Ollama (`ollama run hf.co/meetara-lab/meetara-gemma4-e2b-it-gguf:Q4_K_M`), `llama-server --jinja --port 8080`, `llama-cpp-python` con `Llama(model_path=..., n_ctx=4096)`.
- Latencia y throughput: no disponibles; la model card no publica cifras y recomienda medir en el propio hardware.
- El repositorio completo ocupa 11,3 GB, aunque para inferencia solo se requiere el fichero GGUF descargado con `hf download ... --include "meetara-gemma4-e2b-it-Q4_K_M.gguf"`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| meetara-gemma4-e2b-it-gguf (Q4_K_M) | 4.647.450.147 (metadatos Hub) | No documentado; ejemplo con n_ctx=4096 | Sin benchmarks publicados | Apache 2.0 | Hugging Face (633 descargas) |
| google/gemma-4-E2B-it (upstream) | No disponible en la información proporcionada | No disponible | No disponible | Apache 2.0 (según la model card del paquete) | Hugging Face |
| meeTARA MedGemma 2 (meetara-medgemma-2-e4b-it-gguf) | No disponible (la etiqueta indica familia e4b) | No disponible | No disponible | No disponible en esta ficha | Hugging Face, mismo autor |
| meeTARA EmbeddingGemma 2 (meetara-embeddinggemma-2-gguf) | No disponible | No disponible | No disponible | No disponible en esta ficha | Hugging Face, mismo autor |

No se dispone de datos comparativos de rendimiento entre estas variantes ni de modelos de terceros de tamaño equivalente en la información proporcionada.

## Limitaciones y advertencias

- La cuantización Q4_K_M puede alterar la calidad de las salidas respecto al checkpoint original; la model card recomienda validar calidad, seguridad y compatibilidad antes de desplegar.
- El modelo solo declara inglés; no hay soporte multilingüe documentado, por lo que no debe asumirse su uso en castellano u otros idiomas.
- Riesgo de alucinación: la model card advierte de que las respuestas pueden ser inexactas y no deben sustituir consejo profesional cualificado.
- No se documentan la revisión exacta del modelo fuente, los comandos de conversión ni checksums; conviene verificar la procedencia del build antes de reproducirlo.
- El contexto máximo no está documentado; el ejemplo oficial usa 4096 tokens, y forzar valores mayores sin comprobar el runtime puede degradar resultados.
- No se debe forzar una plantilla ChatML tipo Qwen: el modelo usa el formato nativo de turnos de Gemma y requiere runtimes compatibles con la plantilla Jinja embebida.
- Los requisitos de memoria no se han medido y dependen del runtime, la longitud de contexto, el proyector y el offload a GPU.
- La licencia Apache 2.0 figura en el Hub y en la model card del paquete como la misma del upstream; debe consultarse la tarjeta de `google/gemma-4-E2B-it` para sus términos y limitaciones exactos.
- El repositorio pesa 11,3 GB; descargar el repo completo innecesariamente consume espacio frente a los 3,19 GiB del fichero Q4_K_M.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/meetara-lab/meetara-gemma4-e2b-it-gguf
- Modelo base upstream: https://huggingface.co/google/gemma-4-E2B-it
- Búsqueda de modelos Gemma: https://huggingface.co/models?search=gemma
- meeTARA MedGemma 2: https://huggingface.co/meetara-lab/meetara-medgemma-2-e4b-it-gguf
- meeTARA EmbeddingGemma 2: https://huggingface.co/meetara-lab/meetara-embeddinggemma-2-gguf
- meeTARA EmbeddingGemma for Biomedicine: https://huggingface.co/meetara-lab/meetara-embeddinggemma-biomed-gguf
- Aplicación meeTARA (GitHub): https://github.com/rbasina/meetara
- Space de meeTARA: https://huggingface.co/spaces/meetara-lab/meetara
