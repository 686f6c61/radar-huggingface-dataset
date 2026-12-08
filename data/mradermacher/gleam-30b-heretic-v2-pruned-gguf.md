# mradermacher/Gleam-30B-Heretic-v2-pruned-GGUF

## Resumen

Gleam-30B-Heretic-v2-pruned es un modelo de lenguaje de aproximadamente 27.850 millones de parámetros (27,85 B) derivado del modelo base meepen/Gleam-30B-Heretic-v2-pruned. La versión aquí documentada es una cuantización GGUF realizada por mradermacher, un conocido publicador de cuantizaciones para la comunidad de inferencia local. El modelo pertenece a la familia "Gleam" (muse-glimmer) y ha sido sometido a un proceso de "abliteration" o "heretic", una técnica que elimina o atenúa los mecanismos de rechazo y censura del modelo original, orientándolo a usos sin restricciones de contenido (decensored/uncensored).

La relevancia de esta ficha radica en que ofrece los pesos en formato GGUF con múltiples niveles de cuantización (desde Q2_K hasta Q8_0, además de IQ4_XS), lo que permite ejecutar un modelo de casi 28 B en hardware de consumo mediante llama.cpp u Ollama. El modelo soporta seis idiomas (inglés, francés, italiano, japonés, coreano y ruso) y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial y su integración en pipelines de inferencia.

La información disponible sobre arquitectura interna, datos de entrenamiento y benchmarks es escasa: la model card del cuantizador se limita a describir el proceso de cuantización y los ficheros generados, sin detallar la composición del dataset ni resultados de evaluación. Por tanto, esta ficha distingue explícitamente entre los datos verificables (tamaño, licencia, idiomas, cuantizaciones) y los no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformer, sin detalle en la model card) |
| Parámetros totales | 27.854.794.240 (27,85 B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | mmproj-Q8_0, mmproj-f16, x-f16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS |
| Idiomas soportados | en, fr, it, ja, ko, ru |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas); el modelo base en safetensors |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base en la documentación proporcionada. El recuento de parámetros (27,85 B) y la presencia de un fichero mmproj (multi-modal supplement) en el repositorio sugieren que el modelo base incorpora capacidades multimodales, probablemente visión, aunque la model card del cuantizador no lo confirma explícitamente. El nombre "Gleam" y la etiqueta "muse-glimmer" apuntan a una familia de modelos propia del autor original (meepen), sin que se detallen capas, atención ni tipo de transformer.

El aspecto técnico más destacable es el proceso de "abliteration" o "heretic" aplicado al modelo base, que modifica los pesos para reducir la tendencia del modelo a rechazar peticiones (refusals) y producir contenido sin las restricciones de seguridad habituales. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. El cuantizador indica que las cuantizaciones son "estáticas" y que no ha generado cuantizaciones ponderadas/imatrix en el momento de la publicación, aunque deja abierta la posibilidad de solicitarlas.

## Capacidades

- Generación de texto conversacional multi-turno (etiqueta "conversational" en Hugging Face).
- Capacidades multimodales probables: el repositorio incluye ficheros mmproj (Q8_0 y f16), lo que indica soporte de entrada de imágenes en el modelo base, aunque no se detalla en la model card.
- Generación de contenido sin restricciones de censura (abliterated/decensored), orientada a usos donde el modelo original rechazaría peticiones.
- Soporte multilingüe en inglés, francés, italiano, japonés, coreano y ruso.
- Compatibilidad con vLLM (etiqueta "vllm") y con el ecosistema transformers.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en hardware de consumo: gracias a las cuantizaciones Q4_K_M y Q5_K_M (que reducen un modelo de 27,85 B a un rango manejable en VRAM), se puede ejecutar en una GPU de 24 GB o en configuraciones con offloading a CPU mediante llama.cpp u Ollama, para prototipado y experimentación sin depender de la nube.
- Generación creativa sin restricciones: el proceso heretic/abliteration hace que el modelo sea adecuado para escritura de ficción, guiones o narrativa adulta donde el modelo base aplicaría rechazos, siempre que el despliegue cumpla la legalidad aplicable.
- Investigación sobre alineación y seguridad: permite estudiar el comportamiento de un modelo "abliterated" frente al original, comparando tasas de rechazo y calidad de respuesta en tareas sensibles.
- Asistente conversacional multilingüe: con soporte para seis idiomas, puede desplegarse como chatbot en inglés, francés, italiano, japonés, coreano o ruso en entornos donde no se requieran filtros de contenido estrictos.
- Procesamiento de documentos con imágenes: si se confirma la capacidad multimodal mediante los ficheros mmproj, podría emplearse para describir o extraer información de imágenes en pipelines locales con llama.cpp.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece desde Q2_K hasta Q8_0, lo que permite medir el impacto de la cuantización en perplejidad y calidad para un modelo de ~28 B, útil para decidir el nivel óptimo en producción.
- Fine-tuning posterior sobre GGUF: aunque el formato GGUF no es el ideal para entrenamiento, el modelo base en safetensors permite ajustes finos y luego recuantizar, usando esta ficha como referencia de niveles de cuantización disponibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización, aproximada para 27,85 B):
  - Q2_K: en torno a 10-11 GB.
  - Q3_K_M: en torno a 13-14 GB.
  - Q4_K_M: en torno a 17-18 GB.
  - Q5_K_M: en torno a 20-21 GB.
  - Q6_K: en torno a 23-24 GB.
  - Q8_0: en torno a 30-31 GB.
  - F16: en torno a 56 GB.
- GPU recomendadas: para Q4_K_M y Q5_K_M, una RTX 4090 (24 GB) o RTX 3090 (24 GB); para Q8_0 y F16, A100 40/80 GB, H100 o configuraciones multi-GPU.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 con cuantizaciones Q4_K_M o inferiores; en GPUs de 16 GB (RTX 4080, 4070 Ti Super) solo con Q2_K/Q3_K y posible offloading.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y vLLM (etiqueta presente en el modelo; para GGUF conviene verificar el soporte concreto de la versión). El modelo base en safetensors puede servirse con TGI o vLLM en FP16/BF16.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Gleam-30B-Heretic-v2-pruned (esta ficha) | 27,85 B | no disponible | Apache 2.0 | GGUF, safetensors | Abliterated, 6 idiomas, multimodelo probable |
| Modelos abliterated de ~30 B de la comunidad (p. ej. variantes Llama-3-30B o Qwen-30B abliterated) | ~30 B | variable | variable según base | GGUF | Categoría equivalente; sin datos concretos en esta búsqueda |
| Modelos densos de ~27-32 B en GGUF (p. ej. Gemma-2-27B, Qwen2.5-32B) | 27-32 B | 8K-128K según modelo | variable | GGUF, safetensors | Alternativas no abliterated, con benchmarks públicos |

No se dispone de datos de benchmarks del modelo para una comparación cuantitativa fiable con alternativas concretas; la comparativa anterior es categórica y no debe interpretarse como una evaluación de rendimiento.

## Limitaciones y advertencias

- El proceso de abliteration/heretic elimina o reduce los rechazos de seguridad: el modelo puede generar contenido dañino, ofensivo o ilegal si se le solicita, y no debe desplegarse en aplicaciones orientadas al público sin filtros externos.
- Riesgo elevado de alucinación: no se han publicado evaluaciones de fidelidad ni benchmarks; en modelos abliterated la calidad en tareas de razonamiento y hechos verificables puede degradarse respecto al original.
- Sesgos conocidos: no documentados en la información disponible; al no conocerse el dataset de entrenamiento, no se puede evaluar la composición ni los sesgos demográficos o culturales.
- Limitaciones de contexto e idioma: la longitud de contexto no está disponible; el soporte multilingüe se limita a seis idiomas y no se garantiza calidad fuera de ellos.
- La licencia Apache 2.0 permite uso comercial, pero el despliegue de contenido generado sin moderación puede contravenir normativas locales (por ejemplo, en la UE) y las políticas de las plataformas de distribución.
- Las cuantizaciones de baja precisión (Q2_K, Q3_K) degradan notablemente la calidad; para producción se recomienda Q4_K_M o superior.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del funcionamiento de las cuantizaciones.
- El fichero mmproj indica multimodalidad, pero no se confirma el tipo exacto de entrada (visión u otra) ni su calidad; conviene validarlo antes de usarlo en producción.

## Enlaces

- Repositorio Hugging Face (esta cuantización): https://huggingface.co/mradermacher/Gleam-30B-Heretic-v2-pruned-GGUF
- Modelo base: https://huggingface.co/meepen/Gleam-30B-Heretic-v2-pruned
- Página de resumen del cuantizador: https://hf.tst.eu/model#Gleam-30B-Heretic-v2-pruned-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
