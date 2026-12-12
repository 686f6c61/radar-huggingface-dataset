# istitov/Qwen3.6-35B-A3B-llmfan46-Heretic-NPU2

## Resumen

Qwen3.6-35B-A3B-llmfan46-Heretic-NPU2 es una conversión comunitaria no oficial del modelo Qwen3.6-35B-A3B, un transformer de mezcla de expertos (MoE) de 35 mil millones de parámetros totales con aproximadamente 3 mil millones activos por token. Sobre el modelo base de Qwen, el autor llmfan46 aplicó una modificación de pesos de tipo "abliteration" (denominada Heretic) para reducir la tasa de rechazos, y el usuario istitov re-cuantiza y reempaqueta el resultado en el formato Q4NX propietario de FastFlowLM.

La relevancia de esta ficha es doble. Por un lado, demuestra el interés creciente por ejecutar modelos de gran tamaño en hardware de consumo sin GPU dedicada: este artefacto corre exclusivamente sobre las NPU AMD XDNA 2 (serie Ryzen AI 300 y posteriores) mediante el runtime FastFlowLM. Por otro, ilustra el ecosistema de variantes "uncensored" derivadas de modelos abiertos, con las implicaciones de seguridad que ello conlleva.

El repositorio ocupa 22,1 GB, admite entrada de texto e imagen (pipeline image-text-to-text) y declara licencia Apache 2.0. No es un GGUF y no carga en Transformers, llama.cpp ni Ollama. La información disponible sobre arquitectura interna, datos de entrenamiento y benchmarks es limitada: buena parte de los detalles remiten a las model cards del modelo base de Qwen y de la variante Heretic de llmfan46.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE); familia qwen3_5_moe según FastFlowLM |
| Parámetros totales | 35 mil millones (35B) |
| Parámetros activos | Aproximadamente 3 mil millones (3B) por token |
| Longitud de contexto | 32.768 tokens probados (valor por defecto del registro de FastFlowLM) |
| Tipos de cuantización | Q4NX (formato propio de FastFlowLM, cuantización de 4 bits); no disponible el detalle exacto de esquema |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Q4NX (FastFlowLM); no es GGUF ni safetensors estándar |
| Entrada multimodal | Texto e imagen (pipeline image-text-to-text) |
| Runtime | FastFlowLM 1.0.7 probado; 1.0.15 o superior recomendado |
| Hardware objetivo | NPU AMD XDNA 2 (Ryzen AI 300 y posteriores) |
| Tamaño del repositorio | 22,1 GB |
| Cabecera MTP | Eliminada (FastFlowLM no la utiliza) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.6-35B-A3B, un transformer de mezcla de expertos con 35B de parámetros totales y unos 3B activos por token, lo que permite un coste de cómputo por token comparable a un modelo denso de 3B pese a la capacidad de representación de un modelo mucho mayor. Incluye procesamiento de imágenes, por lo que el pipeline es image-text-to-text. La variante de llmfan46 conserva la arquitectura y añade una modificación de pesos orientada a suprimir rechazos (Heretic), sin reentrenamiento: se trata de una edición de pesos, no de un ajuste fino supervisado ni de RLHF. Según llmfan46, la divergencia KL respecto al modelo original es de 0,0015.

Esta conversión concreta no entrena nada: solo re-cuantiza a Q4NX y reempaqueta para FastFlowLM. Se elimina la cabecera MTP (multi-token prediction) del modelo fuente porque el motor Qwen3.6 de FastFlowLM no la emplea. El chat utiliza la plantilla Qwen3.6 propia de FastFlowLM, copiada sin cambios, y el registro la marca como modelo de razonamiento (thinking) con la posibilidad de desactivar el modo de pensamiento. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni proceso de alineación del modelo base en la información proporcionada.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 32.768 tokens.
- Razonamiento con modo de pensamiento activable y desactivable (etiquetas think gestionadas por la plantilla de FastFlowLM).
- Comprensión de imágenes junto con texto (entrada multimodal image-text-to-text).
- Capacidades de código y matemáticas heredadas del modelo base Qwen3.6-35B-A3B (nivel concreto no disponible en esta ficha).
- Tasa de rechazos reducida: 10/100 frente a 83/100 del Qwen3.6 original, según cifras de llmfan46 medidas antes de la conversión.
- Soporte multilingüe: no disponible el detalle de idiomas.
- Tool calling y function calling: no disponible en la información proporcionada; debe consultarse la model card del modelo base de Qwen.
- Ejecución local en NPU sin GPU ni servicios en la nube.

## Casos de uso

- Asistentes locales en portátiles Ryzen AI: desplegar un chatbot de 35B (3B activos) directamente en la NPU del equipo permite conversaciones privadas sin conexión ni GPU dedicada, con 14-18 tokens/s de decodificación en un Ryzen AI 9 HX 370.
- Procesamiento de documentos con imagen: al aceptar entrada image-text-to-text, sirve para extraer y resumir información de capturas, formularios escaneados o diagramas en flujos de trabajo de oficina ejecutados en local.
- Redacción creativa sin filtros excesivos: la reducción de rechazos resulta útil en ficción, guiones o narrativa donde el modelo original declina peticiones legítimas por su apariencia sensible; requiere revisión humana del resultado.
- Investigación en seguridad y análisis de contenido: para estudiar comportamiento de modelos ablacionados, medir tasas de rechazo o analizar sesgos en entornos controlados, comparando contra el modelo original.
- Análisis de textos legales o médicos: casos donde el modelo de serie rechaza consultas legítimas por similitud superficial con peticiones dañinas; la variante Heretic reduce esos falsos rechazos, siempre con supervisión experta.
- Prototipado de agentes con contexto largo: los 32.768 tokens de ventana permiten mantener historiales extensos en tareas multi-paso ejecutadas íntegramente en el dispositivo.
- Evaluación de runtimes NPU: como banco de pruebas para medir latencia, throughput y estabilidad de FastFlowLM con modelos MoE de gran tamaño en XDNA 2.

## Benchmarks y rendimiento

| Métrica | Este modelo (Heretic) | Qwen3.6-35B-A3B original |
|---|---|---|
| MMLU | 83,4 % | 83,7 % |
| Tasa de rechazos | 10/100 | 83/100 |
| Divergencia KL | 0,0015 | referencia |
| Decodificación (Ryzen AI 9 HX 370) | 14-18 tokens/s | no disponible |

Las cifras de MMLU, rechazos y divergencia KL son mediciones de llmfan46 sobre el modelo fuente, antes de la conversión a Q4NX; la cuantización puede alterarlas en cualquier dirección. No se han publicado en la información disponible resultados de HumanEval, GSM8K ni otros benchmarks para esta conversión concreta.

## Requisitos de hardware

- NPU AMD XDNA 2 obligatoria: Ryzen AI 300 y posteriores. No funciona en GPU ni CPU convencionales.
- Descarga de 22,1 GB; se recomienda espacio libre equivalente en disco.
- Memoria: no disponible la cifra exacta de memoria compartida requerida; el modelo se ejecuta en la NPU con acceso a memoria del sistema.
- GPU dedicadas (A100, H100, RTX 4090): no aplicable; el artefacto no carga en CUDA ni en llama.cpp.
- Despliegue: FastFlowLM 1.0.15 o superior con `flm run` o `flm serve`; para versiones antiguas o instalaciones registradas, la herramienta `flm-add` 0.2.0.
- Sistema operativo: Linux probado; Windows no probado.
- Throughput medido: 14-18 tokens/s de decodificación en Ryzen AI 9 HX 370.
- OpenFlowLM: funciona con `OFLM_QWEN36_ENGINE=closed`.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|---|
| Este modelo (Heretic NPU2) | 35B | ~3B | 32.768 | Q4NX | Apache 2.0 | Solo NPU AMD XDNA 2; rechazos reducidos |
| llmfan46/Qwen3.6-35B-A3B-uncensored-heretic-Native-MTP-Preserved | 35B | ~3B | no disponible | safetensors (presumible) | Apache 2.0 | Modelo fuente; conserva cabecera MTP; requiere GPU/CPU convencional |
| Qwen/Qwen3.6-35B-A3B | 35B | ~3B | no disponible | safetensors | Apache 2.0 | Original sin modificar; rechazos 83/100; MMLU 83,7 % |
| Logics-SWE-Qwen3.6-35B-A3B | 35B | ~3B | no disponible | Q4NX | no disponible | Otra conversión para la misma familia y kernels de FastFlowLM |

## Limitaciones y advertencias

- Modelo ablacionado: puede producir contenido dañino, ofensivo o falso que otros modelos rechazan. La responsabilidad de moderación recae en el despliegue.
- Los rechazos se reducen, no se eliminan; las cifras de rechazo proceden del autor del modelo fuente y fueron medidas antes de la cuantización, que puede alterarlas.
- Efectos de la ablación sobre capacidades generales: desconocidos más allá del dato de MMLU.
- Compatibilidad muy restringida: solo NPU AMD XDNA 2 con FastFlowLM; no carga en Transformers, llama.cpp, Ollama ni vLLM.
- FastFlowLM advierte que no puede verificar que los archivos coincidan con los kernels (`--xclbin-folder`) indicados.
- La ruta de instalación con `--model-dir` se probó con otra conversión (Logics-SWE), no con los archivos de este repositorio.
- Windows no probado; solo Linux.
- Idiomas soportados no documentados; el comportamiento multilingüe puede degradarse respecto al modelo base.
- Conversión no oficial, sin afiliación con Qwen, llmfan46, AMD ni FastFlowLM; sin garantías de mantenimiento.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado y su moderación son responsabilidad del usuario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/istitov/Qwen3.6-35B-A3B-llmfan46-Heretic-NPU2
- Modelo fuente (Heretic de llmfan46): https://huggingface.co/llmfan46/Qwen3.6-35B-A3B-uncensored-heretic-Native-MTP-Preserved
- Modelo base original: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- FastFlowLM (runtime): https://github.com/ROCm/FastFlowLM
- Herramienta flm-add: https://pypi.org/project/flm-add/
- Colección de conversiones NPU2 Heretic: https://huggingface.co/collections/istitov/fastflowlm-npu2-heretic-conversions-6af22b7bf264c137a0b92875
