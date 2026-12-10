# istitov/DeepSeek-V4-Pro-Qwen3.5-9B-NPU2

## Resumen

DeepSeek-V4-Pro-Qwen3.5-9B-NPU2 es una conversión no oficial, realizada por el usuario istitov, del fine-tune comunitario Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B al formato Q4NX de FastFlowLM, pensado para ejecutarse exclusivamente en las NPU AMD XDNA 2 (familia Ryzen AI 300 y posteriores). El modelo subyacente es un Qwen3.5-9B afinado por Jackrong sobre aproximadamente 250.000 respuestas de matemáticas y ciencias generadas por DeepSeek-V4-Pro, seguidas de aprendizaje por refuerzo; el nombre "DeepSeek-V4-Pro" identifica al profesor de destilación, no contiene pesos de DeepSeek ni tiene relación con esa compañía.

La relevancia de esta ficha es doble. Por un lado, demuestra que un fine-tune comunitario puede ejecutarse en la NPU de un portátil Ryzen AI cuando se convierte a Q4NX y se registra contra los kernels stock correspondientes. Por otro, documenta con precisión qué se conserva y qué cambia tras la cuantización: normas, capa de salida, tensores de convolución y de paso temporal, y `ssm_alpha`/`ssm_beta` quedan bit a bit idénticos; difieren las proyecciones, 21 de los 24 tensores `ssm_a` y los embeddings de tokens, almacenados en Q8_0 frente al BF16 del archivo original de FastFlowLM.

El repositorio pesa 8,2 GB y requiere FastFlowLM 1.0.15 o superior sobre Linux. No es un GGUF y no carga en Transformers, llama.cpp ni Ollama. Las pruebas reportadas por el autor alcanzan 9,1–9,4 tokens/s de decodificación en un Ryzen AI 9 HX 370, con prefill de unos 425 tokens/s sobre un prompt de 2.358 tokens.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con estado (SSM) de la familia Qwen3.5, según los tensores `ssm_*` presentes; detalles completos no disponibles |
| Parámetros totales | 9B (según nomenclatura del modelo base) |
| Parámetros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | 8.192 tokens probados; por defecto en el registro 32.768; contextos mayores no probados |
| Tipos de cuantización | Q4NX (formato propio de FastFlowLM); embeddings de tokens en Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Q4NX (no GGUF, no safetensors estándar); no compatible con Transformers, llama.cpp ni Ollama |
| Runtime | FastFlowLM 1.0.15 o superior, Linux, NPU AMD XDNA 2 |
| Tamaño del repositorio | 8,2 GB |
| Memoria estimada | Aproximadamente 7,6 GB (huella del registro de FastFlowLM para el modelo stock) |
| Modalidad | Texto e imagen (pipeline image-text-to-text) |
| Modelo base | Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B |
| Autor de la conversión | istitov (cuantizado por istitov) |

## Arquitectura y entrenamiento

El modelo original es un Qwen3.5-9B, una arquitectura de la familia Qwen3.5 que combina mecanismos de atención con componentes de estado (tensores `ssm_a`, `ssm_alpha`, `ssm_beta`, convolución y paso temporal), lo que sugiere un diseño híbrido transformer-SSM. Jackrong realizó el fine-tune sobre unas 250.000 respuestas de matemáticas y ciencias generadas por DeepSeek-V4-Pro, seguidas de una fase de aprendizaje por refuerzo. No se dispone de información sobre el número total de tokens de entrenamiento, la composición exacta del dataset ni los detalles del proceso de RL.

La conversión de istitov no entrena nada: re-cuantiza y reempaqueta los pesos de Jackrong en Q4NX y los registra contra los kernels stock Qwen3.5-9B-NPU2 de FastFlowLM. Se descartó el bloque MTP (multi-token prediction) del modelo fuente porque los kernels de FastFlowLM para esta familia no lo utilizan. La plantilla de chat empleada es la propia de FastFlowLM para la familia, copiada sin cambios; según el autor, para conversaciones ordinarias ambas plantillas renderizan de forma idéntica (comprobado con system prompt, historial multi-turno y razonamiento previo, con thinking activado y desactivado), aunque la de Jackrong añade manejo de mensajes "developer" y fusiona dos mensajes de sistema iniciales. El registro de FastFlowLM marca el modelo como "thinking model" con posibilidad de desactivar el razonamiento; las pruebas se hicieron con los ajustes por defecto, en los que las respuestas no incluyeron bloque de razonamiento, y el thinking en sí no se examinó.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento matemático y científico, reforzado por el fine-tune sobre respuestas de DeepSeek-V4-Pro.
- Entrada de imágenes junto con texto (pipeline image-text-to-text).
- Modo thinking activable y desactivable según el registro de FastFlowLM; no examinado en las pruebas del autor.
- Capacidades multilingües: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Ejecución en NPU AMD XDNA 2 mediante FastFlowLM, con servicio local vía `flm serve`.

## Casos de uso

- Asistente matemático local en portátil Ryzen AI: el modelo resuelve problemas de matemáticas y ciencias aprovechando el fine-tune específico, con la ventaja de ejecutarse íntegramente en la NPU sin GPU dedicada ni conexión a la nube.
- Tutor de ciencias en el dispositivo: gracias a la modalidad image-text-to-text, puede recibir la foto de un enunciado o de un diagrama y responder sobre él, manteniendo los datos en local.
- Servicio de chat interno con `flm serve`: el modelo se expone como `deepseek-v4-pro-qwen3.5-9b-npu2:local` y puede integrarse en herramientas internas que consuman una API compatible, con un throughput de 9,1–9,4 tokens/s adecuado para uso interactivo individual.
- Procesamiento por lotes de preguntas de opción múltiple: con prefill de unos 425 tokens/s, es viable clasificar y responder baterías de preguntas tipo MMLU-Pro (matemáticas, física, química) en local.
- Prototipado de aplicaciones edge con NPU: sirve como banco de pruebas para desarrolladores que quieran validar pipelines de inferencia sobre XDNA 2 antes de invertir en infraestructura GPU.
- Evaluación de fine-tunes comunitarios: permite comparar en hardware de consumo el comportamiento de un modelo destilado de DeepSeek-V4-Pro frente al Qwen3.5-9B stock, con contextos de hasta 8.192 tokens probados.
- Docencia y demostraciones de cuantización: útil para ilustrar en clase o en un blog el efecto de la cuantización Q4NX comparando tensores bit a bit idénticos frente a los modificados.

## Benchmarks y rendimiento

Los únicos datos disponibles son los reportados por Jackrong antes de la conversión, medidos sobre 1.500 preguntas de MMLU-Pro (matemáticas, física, química). No se encontró evaluación independiente.

| Métrica | Resultado reportado |
|---|---|
| MMLU-Pro (matemáticas, física, química), 1.500 preguntas | +0,93 puntos de media sobre Qwen3.5-9B |
| Tokens por respuesta correcta | Aproximadamente 36% menos que Qwen3.5-9B |
| Decodificación (Q4NX, Ryzen AI 9 HX 370) | 9,1–9,4 tokens/s |
| Prefill (Q4NX, prompt de 2.358 tokens) | Aproximadamente 425 tokens/s |
| Tiempo hasta el primer token (prompts de unos 30 tokens) | Aproximadamente 1 s |

No se han publicado resultados de benchmarks del modelo convertido en la información disponible. Las cifras de MMLU-Pro corresponden al modelo original y fueron medidas antes de la conversión.

## Requisitos de hardware

- NPU AMD XDNA 2 obligatoria (Ryzen AI 300 series y posteriores); el modelo no funciona en GPU ni CPU convencionales con este formato.
- Memoria estimada: aproximadamente 7,6 GB, según la huella del registro de FastFlowLM para el modelo stock.
- Descarga: 8,2 GB.
- Hardware de referencia probado: Ryzen AI 9 HX 370.
- Sistema operativo: Linux (Windows no fue probado).
- Runtime: FastFlowLM 1.0.15 o superior; opcionalmente `flm-add` 0.2.0 para instalaciones registradas o versiones antiguas.
- No cabe ni se ejecuta en GPU de consumo (RTX 4090, etc.) ni en A100/H100 con este formato; para esas GPU habría que usar el modelo base en otro formato.
- Opciones de despliegue: `flm run` (ejecución puntual) y `flm serve` (servicio local). No compatible con vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento: 9,1–9,4 tokens/s de decodificación y unos 425 tokens/s de prefill en el hardware de referencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4-Pro-Qwen3.5-9B-NPU2 (este) | 9B | 8.192 probados (32.768 por defecto) | Q4NX / FastFlowLM, solo NPU XDNA 2 | Apache 2.0 | Hugging Face, 0 descargas |
| Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B (base) | 9B | No disponible en la información proporcionada | Pesos estándar (presumiblemente safetensors) | Apache 2.0 | Hugging Face |
| Qwen3.5-9B stock (referencia del fine-tune) | 9B | No disponible en la información proporcionada | Múltiples; también kernels stock en FastFlowLM | No disponible en la información proporcionada | Hugging Face / catálogo FastFlowLM |

La comparación de rendimiento entre este modelo y Qwen3.5-9B stock solo está disponible en la forma del delta reportado por Jackrong (+0,93 puntos en MMLU-Pro y 36% menos tokens por respuesta correcta). No se dispone de comparativas con otras alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Conversión no oficial y no afiliada a Jackrong, DeepSeek, Qwen, AMD ni al proyecto FastFlowLM.
- Solo funciona en NPU AMD XDNA 2; no carga en Transformers, llama.cpp, Ollama ni GPU convencionales.
- El rendimiento en el modelo convertido no ha sido evaluado de forma independiente; las cifras de MMLU-Pro provienen del autor del fine-tune y fueron medidas antes de la conversión.
- El thinking no fue examinado en las pruebas; con los ajustes por defecto las respuestas no incluyeron bloque de razonamiento.
- Contextos superiores a 8.192 tokens no fueron probados, aunque el registro indique 32.768 por defecto.
- La plantilla de chat es la de FastFlowLM, no la de Jackrong; difiere en el manejo de mensajes "developer" y en la fusión de mensajes de sistema iniciales.
- El bloque MTP del modelo fuente fue descartado, por lo que no se dispone de decodificación multi-token especulativa.
- Los embeddings de tokens se almacenan en Q8_0 en lugar de BF16, lo que introduce una diferencia de precisión respecto al archivo stock de FastFlowLM.
- FastFlowLM advierte que no puede comprobar que los archivos coincidan con los kernels seleccionados mediante `--xclbin-folder`.
- La ruta de instalación con `flm-add` no fue probada de extremo a extremo para este repositorio.
- Windows no fue probado.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; aplican los del modelo base y los del fine-tune, no evaluados de forma independiente.
- Licencia Apache 2.0, que permite uso comercial, pero sin garantías por parte de los autores de la conversión.

## Enlaces

- Repositorio Hugging Face de esta conversión: https://huggingface.co/istitov/DeepSeek-V4-Pro-Qwen3.5-9B-NPU2
- Modelo base (fine-tune de Jackrong): https://huggingface.co/Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B
- Proyecto FastFlowLM: https://github.com/ROCm/FastFlowLM
- Herramienta flm-add: https://pypi.org/project/flm-add/
