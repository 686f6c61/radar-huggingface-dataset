# istitov/Tenet-35B-A3B-Qwen3.6-Unslop-v3-NPU2

## Resumen

Tenet-35B-A3B-Qwen3.6-Unslop-v3-NPU2 es una conversión no oficial, publicada por el usuario istitov, del fine-tune Tenet-35B-A3B-Qwen3.6-Unslop-v3 de mr-andrey-isachenko, a su vez derivado de Qwen3.6-35B-A3B, un modelo de mezcla de expertos (MoE) con unos 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token. El repositorio no entrena nada: únicamente cuantiza y reempaqueta los pesos del autor original en el formato Q4NX de FastFlowLM para que se ejecuten en la NPU AMD XDNA 2 de los procesadores Ryzen AI 300 y posteriores.

La relevancia de esta ficha es doble. Por un lado, demuestra que es posible llevar un fine-tune comunitario de un MoE grande al ecosistema de NPU de AMD usando los kernels estándar de FastFlowLM, algo que el catálogo oficial de esa herramienta no cubre. Por otro, el modelo de origen incorpora una edición de pesos orientada a eliminar una dirección de rechazo (lo que su autor llama cirugía Lancet) seguida de un entrenamiento GRPO que penaliza el estilo ampuloso y los preámbulos moralizantes, lo que lo sitúa en la categoría de modelos "uncensored" con implicaciones de seguridad que conviene tener presentes.

El artefacto resultante ocupa 22,1 GB, requiere unos 20,6 GB de memoria en la estimación de FastFlowLM y no es un GGUF: solo carga en FastFlowLM sobre NPU XDNA 2, no en Transformers, llama.cpp ni Ollama. La licencia declarada es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) derivada de Qwen3.6-35B-A3B; familia de kernels `qwen3.6-moe` en FastFlowLM |
| Parámetros totales | ~35.000 millones (35B) |
| Parámetros activos | ~3.000 millones (3B) |
| Longitud de contexto | Servidor configurado a 8.192 tokens en las pruebas; ventana completa no probada; valor por defecto del registro estándar: 32.768 |
| Tipos de cuantización | Q4NX (formato propio de FastFlowLM); pesos de origen en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Q4NX (`model.q4nx`); no es GGUF ni safetensors cargable en Transformers |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos: 35B parámetros totales con unos 3B activos por token, lo que reduce el coste computacional por paso a costa de mantener una huella de memoria grande. Sobre esa base, el autor original aplicó dos etapas: primero una edición directa de los pesos que elimina una dirección de rechazo (denominada Lancet surgery, orientada a rechazos de peticiones benignas) y después un entrenamiento con GRPO que penaliza lo que describe como "slop" estilístico, es decir, prosa recargada y preámbulos moralizantes. En la revisión fijada, los pesos de origen son BF16 y esta conversión parte de ellos; la model card del autor menciona además una exportación FP8 que no es la usada aquí.

La conversión de istitov no modifica el entrenamiento: reempaqueta los pesos en Q4NX para los kernels estándar de FastFlowLM de la familia `qwen3.6-moe`. Se descartó el bloque MTP del modelo fuente porque los kernels de FastFlowLM para esta familia no lo utilizan. La plantilla de chat es la de FastFlowLM para esta familia, copiada sin cambios; según el autor de la conversión, las 16 renderizaciones Jinja probadas coinciden con las del autor original (ignorando las marcas `{% generation %}`), y `tokenizer.json` es idéntico byte a byte. El archivo de visión es el estándar de FastFlowLM y solo se probó texto.

## Capacidades

- Generación de texto y conversación multi-turno en formato chat con plantilla compatible con la familia Qwen3.6.
- Razonamiento con modo thinking (etiquetas think), aunque en la inferencia de API se usó el ajuste por defecto de FastFlowLM, que renderiza las peticiones con thinking desactivado; el modo thinking activado, incluida la opción `--think on|off` de FastFlowLM 1.0.16, no se probó en esta conversión.
- Soporte de tool calling y function calling a nivel de plantilla: se probaron renderizados con llamadas a herramientas, con thinking on y off.
- Capacidades de agente y razonamiento multi-paso heredadas del modelo base, no verificadas específicamente en esta conversión.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Visión: el repositorio incluye el archivo de visión estándar de FastFlowLM, pero solo se probó texto.
- Estilo "deslop": el fine-tune de origen busca respuestas menos ampulosas y sin preámbulos moralizantes.

## Casos de uso

- Asistente conversacional local en portátil con Ryzen AI: el modelo corre íntegramente en la NPU XDNA 2 mediante FastFlowLM, lo que permite un asistente de chat sin GPU dedicada y con un consumo contenido; encaja por su decodificación de 16-17 tokens/s y su ventana de 8K configurable.
- Servicio de API compatible con OpenAI en local: con `flm serve` el modelo se expone como `tenet-35b-a3b-qwen3.6-unslop-v3-npu2:local`, útil para prototipar aplicaciones que luego se moverán a otro backend sin cambiar el cliente.
- Generación de texto con contexto medio en aplicaciones de escritorio: prompts de hasta varios miles de tokens (el prefill medido llega a 281-282 tokens/s con 4.009 tokens de entrada) permiten resumir documentos o mantener conversaciones largas dentro de los 8K configurados.
- Investigación sobre alineación y rechazos: al tratarse de un modelo con la dirección de rechazo eliminada, sirve para estudiar cómo afecta esa edición al comportamiento en peticiones benignas y límite, siempre con las salvaguardas adecuadas.
- Evaluación de tool calling en entornos de agente: la plantilla soporta llamadas a herramientas, lo que permite probar pipelines de agente multi-paso en hardware de NPU sin depender de la nube.
- Pruebas de integración de fine-tunes comunitarios en FastFlowLM: el repositorio documenta el proceso de conversión a Q4NX y los archivos modificados en `CHANGES.md`, lo que lo convierte en referencia para llevar otros fine-tunes al ecosistema de NPU de AMD.
- Despliegue de un modelo "uncensored" en entornos controlados de investigación creativa o redacción, donde el estilo menos moralizante del fine-tune puede ser deseable, con moderación externa obligatoria.

## Benchmarks y rendimiento

Los datos de benchmarks provienen de la evaluación externa del autor original, medida antes de la conversión a Q4NX. No se han publicado resultados de benchmarks de esta conversión concreta.

| Benchmark | Tenet-35B-A3B-Qwen3.6-Unslop-v3 | Qwen3.6-35B-A3B (base) |
|---|---|---|
| MMLU-Pro | 0,75 | 0,73 |
| MATH-500 | 0,82 | 0,81 |
| GPQA Diamond | 0,43 | 0,44 |

Rendimiento medido en la conversión (Ryzen AI 9 HX 370, FastFlowLM 1.0.16, Linux):

| Métrica | Valor |
|---|---|
| Decodificación | 16,1-17,3 tokens/s (modelo estándar: 16,1-17,6) |
| Prefill (prompt de 234 tokens) | 57-58 tokens/s |
| Prefill (prompt de 999 tokens) | 152-167 tokens/s |
| Prefill (prompt de 4.009 tokens/s) | 281-282 tokens/s |
| Memoria estimada | ~20,6 GB (más con contextos largos) |
| Descarga | 22,1 GB |

## Requisitos de hardware

- NPU AMD XDNA 2 obligatoria: Ryzen AI 300 series y posteriores (probado en Ryzen AI 9 HX 370). No funciona en GPU ni CPU convencionales.
- Memoria: unos 20,6 GB según la estimación del registro de FastFlowLM para el modelo estándar; contextos más largos requieren más memoria.
- No cabe en GPU de consumo al uso: el formato Q4NX solo lo carga FastFlowLM sobre NPU, por lo que no es desplegable en RTX 4090, A100 o H100 mediante llama.cpp, vLLM, TGI u Ollama.
- Runtime: FastFlowLM 1.0.16 (versión probada), en Linux; Windows no se probó.
- Despliegue: `flm run` para chat en terminal y `flm serve` para API compatible con OpenAI; registro opcional mediante la herramienta comunitaria `flm-add` 0.2.0 (solo se hizo una prueba en seco).
- Latencia y throughput: decodificación de 16,1-17,3 tokens/s y prefill entre 57 y 282 tokens/s según longitud del prompt (ver tabla anterior).

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Tenet-35B-A3B-Qwen3.6-Unslop-v3-NPU2 (esta conversión) | ~35B | ~3B | 8.192 configurado (32.768 por defecto en el registro) | Q4NX / FastFlowLM en NPU XDNA 2 | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen3.6-35B-A3B (estándar, en FastFlowLM) | ~35B | ~3B | 32.768 por defecto | Q4NX / FastFlowLM en NPU XDNA 2 | Apache 2.0 | Catálogo oficial de FastFlowLM |
| Tenet-35B-A3B-Qwen3.6-Unslop-v3 (original de mr-andrey-isachenko) | ~35B | ~3B | No disponible | BF16 (safetensors) | Apache 2.0 | Hugging Face |

La comparación directa de rendimiento entre esta conversión y el modelo estándar de FastFlowLM muestra una decodificación prácticamente idéntica (16,1-17,3 frente a 16,1-17,6 tokens/s), lo que es coherente con que comparten kernels y solo cambian los pesos.

## Limitaciones y advertencias

- Modelo "uncensored": el autor original eliminó una dirección de rechazo de los pesos, por lo que puede producir contenido dañino, ofensivo o falso que otros modelos rechazarían. No hay tasa de rechazo ante prompts dañinos publicada, y los rechazos no se probaron en esta conversión.
- El autor original declara fuera de alcance las operaciones cibernéticas ofensivas, la generación de malware y el contenido ilegal, pero el modelo no incorpora garantías técnicas que lo impidan; cualquier despliegue necesita una capa de moderación propia.
- Riesgo de alucinación inherente a los modelos de lenguaje; el fine-tune no documenta mitigaciones específicas.
- Solo se probó texto; el archivo de visión es el estándar de FastFlowLM y su comportamiento con estos pesos no está verificado.
- El modo thinking no se probó en esta conversión (la inferencia de API usó el ajuste por defecto con thinking desactivado).
- La ventana completa de contexto no se probó: el servidor se configuró a 8.192 tokens y el valor por defecto del registro es 32.768.
- Dependencia estricta de hardware y runtime: solo NPU AMD XDNA 2 con FastFlowLM; no es GGUF y no carga en Transformers, llama.cpp ni Ollama. Windows no se probó.
- FastFlowLM advierte que no puede verificar que los archivos del modelo coincidan con los kernels indicados en `--xclbin-folder`.
- Conversión no oficial y no afiliada a mr-andrey-isachenko, Qwen, AMD ni al proyecto FastFlowLM; con 0 descargas y 0 likes en el momento de la consulta.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado y las capas de seguridad recae en el desplegador.

## Enlaces

- Repositorio de esta conversión: https://huggingface.co/istitov/Tenet-35B-A3B-Qwen3.6-Unslop-v3-NPU2
- Modelo base (autor original): https://huggingface.co/mr-andrey-isachenko/Tenet-35B-A3B-Qwen3.6-Unslop-v3
- FastFlowLM (repositorio del runtime): https://github.com/ROCm/FastFlowLM
- Herramienta comunitaria `flm-add`: https://pypi.org/project/flm-add/
- Archivo de cambios de la conversión: `CHANGES.md` dentro del repositorio de Hugging Face
- Paper, blog o demo adicionales: no disponibles en la información proporcionada
