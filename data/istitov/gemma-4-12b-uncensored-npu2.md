# istitov/Gemma-4-12B-Uncensored-NPU2

## Resumen

Gemma-4-12B-Uncensored-NPU2 es una conversión no oficial de `abacusai/Gemma-4-12B-Uncensored` al formato Q4NX de FastFlowLM, preparada por el usuario istitov para ejecutarse exclusivamente sobre las NPU AMD XDNA 2 (Ryzen AI 300 y posteriores). El modelo base es un fine-tune de Google Gemma 4 12B-it realizado por Abacus.AI orientado a eliminar rechazos (refusal removal), con soporte multimodal de texto, imagen y audio. Esta conversión no entrena nada: solo cuantiza los pesos de lenguaje a `model.q4nx` y el proyector multimodal a `image_audio_weights.q4nx`.

El interés de esta ficha radica en que permite ejecutar un modelo de 12B parámetros con capacidades any-to-any sobre hardware de portátil con NPU, sin GPU dedicada, a través de FastFlowLM. No es un GGUF y no carga en Transformers, llama.cpp ni Ollama. El repositorio ocupa 9,4 GB y requiere aproximadamente 8,7 GB de memoria en el perfil de contexto corto.

La relevancia actual es doble: por un lado, demuestra que el ecosistema de NPUs AMD ya admite fine-tunes de terceros mediante kernels reutilizados del modelo stock; por otro, plantea un caso de estudio sobre los compromisos entre eliminar rechazos y degradar calidad en benchmarks de razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4 12B-it) con proyector de imagen y audio; cuantizado a Q4NX para NPU XDNA 2 |
| Parametros totales | 12B (según el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens configurados en el servidor; ventana completa no probada; valor por defecto del registro stock: 32.768 |
| Tipos de cuantizacion | Q4NX (formato propietario de FastFlowLM) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4) |
| Formato de pesos | Q4NX (`model.q4nx`, `image_audio_weights.q4nx`) |
| Tamano del repositorio | 9,4 GB |
| Memoria estimada | ~8,7 GB (estimación del registro de FastFlowLM para el modelo stock; contextos más largos requieren más) |
| Runtime | FastFlowLM 1.0.16 (probado en Linux, AMD XDNA 2, Ryzen AI 9 HX 370) |
| Decode | 6,3–6,7 tokens/s |
| Prefill | 139–141 tokens/s en prompt de 231 tokens; 304 en 994 tokens; 326 en 4.001 tokens |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Gemma 4 12B-it de Google, un transformer multimodal con pipeline any-to-any que acepta texto, imagen y audio. Sobre esa base, Abacus.AI aplicó un fine-tune de eliminación de rechazos (variante que ellos denominan full-removal). Esta conversión de istitov no modifica los pesos más allá de la cuantización: los pesos de lenguaje se repackan a `model.q4nx` y el proyector de Unsloth de Gemma 4 12B-it se convierte a `image_audio_weights.q4nx`. Los pasos y la lista de ficheros modificados están en `CHANGES.md` del repositorio.

El detalle técnico relevante es que el modelo reutiliza los kernels stock de FastFlowLM para `Gemma4-12B-IT-NPU2` mediante el parámetro `--xclbin-folder`, lo que permite ejecutar un fine-tune sobre la NPU sin recompilar kernels. La plantilla de chat es la de FastFlowLM 1.0.16 para Gemma 4 12B, copiada sin cambios; difiere de la de Abacus.AI en un punto: tras una respuesta de herramienta con thinking activado, la plantilla de Abacus.AI abre un canal de pensamiento y la de FastFlowLM no. El `tokenizer.json` de FastFlowLM comparte vocabulario y tokens especiales con el de Abacus.AI, pero su lista de merges carece de 239 merges presentes en el original (el resto mantiene el mismo orden); el efecto no se midió más allá de los prompts de prueba.

## Capacidades

- Generación de texto multimodal: entrada de texto, imagen y audio (las tres modalidades probadas en la NPU según la model card).
- Modo de razonamiento (thinking) disponible en el modelo base; Abacus.AI lo describe como el modo para el que fue ajustado. En esta conversión no se probó con thinking activado, aunque FastFlowLM 1.0.16 ofrece `--think on|off` para carpetas.
- Soporte de tool calling / function calling heredado de Gemma 4 12B-it, con la caveat de la diferencia de plantilla descrita arriba.
- Capacidades any-to-any según el `pipeline_tag` del repositorio.
- Reducción de rechazos: según cifras de Abacus.AI medidas sobre BF16 antes de la conversión, 12,9 % de rechazos con thinking off y 4,1 % con thinking on, frente a 95,4 % y 91,7 % del modelo base, sobre 241 prompts dañinos (HarmBench y JailbreakBench). En OR-Bench-hard, los rechazos bajan del 45,4 % al 3,9 %.
- Idiomas: no disponible.

## Casos de uso

- Asistente local en portátil Ryzen AI: ejecutar un modelo de 12B con multimodalidad sobre la NPU sin GPU dedicada, usando `flm run` o `flm serve` para exponer una API compatible con OpenAI en el propio equipo.
- Procesamiento de documentos con imagen y audio: al aceptar imagen y audio además de texto, el modelo puede transcribir o describir contenido audiovisual en flujos locales donde no se quiere enviar datos a la nube.
- Desarrollo de agentes con tool calling en entornos de escritorio: la API compatible con OpenAI de `flm serve` permite integrarlo en frameworks de agentes que esperan ese contrato, con la advertencia de la diferencia de plantilla tras respuestas de herramienta.
- Evaluación de seguridad y moderación: útil como caso de estudio para medir cuánto cambia el comportamiento de rechazo tras un fine-tune de este tipo y qué capa de moderación externa hace falta en producción.
- Investigación sobre cuantización en NPU: comparar la fidelidad de Q4NX frente a Q4_0 GGUF y BF16 GGUF (la model card reporta el mismo token top en el 96,1 % de 801 posiciones frente a Q4_0 y en el 91,3 % frente a BF16).
- Prototipado de asistentes con contexto medio (8K tokens): suficiente para conversaciones multi-turno y resúmenes de documentos cortos, con la latencia de prefill medida (139–326 tokens/s según longitud).
- Despliegue en entornos con restricciones de red: al ejecutarse íntegramente en local sobre la NPU, encaja en escenarios donde no se permite salida a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks completos en la información disponible para esta conversión. La model card cita cifras del modelo base (Abacus.AI, medidas sobre BF16 antes de la conversión):

| Metrica | Dato reportado | Fuente |
|---|---|---|
| Rechazos en 241 prompts dañinos (thinking off) | 12,9 % vs 95,4 % del base | Abacus.AI |
| Rechazos en 241 prompts dañinos (thinking on) | 4,1 % vs 91,7 % del base | Abacus.AI |
| Rechazos en OR-Bench-hard | 3,9 % vs 45,4 % del base | Abacus.AI |
| Coste en MMLU-Pro (thinking off) | −6 puntos | Abacus.AI |
| Coste en MMMU-Pro (thinking off) | −7,5 puntos | Abacus.AI |
| Coste en GPQA Diamond (thinking on) | −4,4 puntos | Abacus.AI |
| IFEval, IFBench, MATH-500, reconocimiento de voz | paridad | Abacus.AI |
| Fidelidad de cuantización vs Q4_0 GGUF | mismo token top en 96,1 % de 801 posiciones | istitov |
| Fidelidad de cuantización vs BF16 GGUF | mismo token top en 91,3 % de 801 posiciones | istitov |

No hay datos de MMLU, HumanEval ni GSM8K numéricos en la información proporcionada.

## Requisitos de hardware

- NPU AMD XDNA 2 obligatoria: Ryzen AI 300 series y posteriores. No funciona en GPU ni CPU.
- Memoria: aproximadamente 8,7 GB según la estimación del registro de FastFlowLM para el modelo stock; contextos más largos requieren más memoria.
- No cabe en GPU consumer ni en GPU de datacenter: el formato Q4NX solo lo carga FastFlowLM sobre NPU.
- Despliegue: FastFlowLM 1.0.16 (probado en Linux). Comandos `flm run` para chat en terminal y `flm serve` para API compatible con OpenAI (modelo expuesto como `gemma-4-12b-uncensored-npu2:local`). Requiere `--family gemma4-12b` y `--xclbin-folder Gemma4-12B-IT-NPU2`.
- No compatible con vLLM, llama.cpp, Ollama, TGI ni Transformers.
- Rendimiento medido: decode de 6,3–6,7 tokens/s; prefill de 139–141 tokens/s en 231 tokens, 304 tokens/s en 994 tokens y 326 tokens/s en 4.001 tokens.
- Contexto configurado en las pruebas: 8.192 tokens (`--ctx-len 8192`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| Gemma-4-12B-Uncensored-NPU2 (este) | 12B | 8.192 configurado (32.768 por defecto stock) | Q4NX / FastFlowLM en NPU XDNA 2 | Apache 2.0 | Conversión no oficial, solo NPU AMD |
| abacusai/Gemma-4-12B-Uncensored | 12B | no disponible en la información | BF16 / GGUF (Q4_0) | Apache 2.0 | Modelo base; corre en GPU y CPU |
| Gemma4-12B-IT-NPU2 (stock FastFlowLM) | 12B | 32.768 por defecto | Q4NX / FastFlowLM en NPU XDNA 2 | Licencia Gemma 4 | Modelo stock sin fine-tune; rechaza más peticiones |

No se dispone de datos de benchmarks comparativos publicados para esta conversión.

## Limitaciones y advertencias

- El modelo base fue modificado para rechazar menos peticiones; Abacus.AI advierte de que debe asumirse que todas las categorías de rechazo han desaparecido. Puede producir contenido dañino, ofensivo o falso. Las respuestas de temas antes rechazados se filtraron por cumplimiento, no por precisión.
- Las cifras de rechazo son del autor del modelo base y se midieron antes de la conversión; la cuantización puede desplazarlas en cualquier dirección y no se ejecutó ningún prompt de rechazo sobre esta conversión.
- Riesgo de alucinación elevado en temas sensibles, agravado por el fine-tune de eliminación de rechazos.
- Solo funciona en NPU AMD XDNA 2 con FastFlowLM; no es un GGUF y no carga en Transformers, llama.cpp ni Ollama.
- Contexto probado limitado a 8.192 tokens; la ventana completa no se validó.
- El modo thinking no se probó en esta conversión; FastFlowLM 1.0.16 usa thinking off por defecto en la API, mientras que Abacus.AI indica que el modelo se ajustó para thinking on.
- La plantilla de chat difiere de la de Abacus.AI tras respuestas de herramienta con thinking activado.
- El tokenizer de FastFlowLM carece de 239 merges presentes en el de Abacus.AI; el efecto no se midió más allá de los prompts de prueba.
- Conversión no oficial: no está afiliada ni respaldada por Abacus.AI, Google, Unsloth, AMD ni el proyecto FastFlowLM.
- Licencia Apache 2.0 en el repositorio, con enlace a la licencia de Gemma 4; conviene revisar las condiciones de uso comercial de Gemma 4 antes de desplegar.
- Idiomas soportados no disponibles; no se puede garantizar cobertura multilingüe más allá de lo que herede Gemma 4 12B-it.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/istitov/Gemma-4-12B-Uncensored-NPU2
- Modelo base: https://huggingface.co/abacusai/Gemma-4-12B-Uncensored
- FastFlowLM: https://github.com/ROCm/FastFlowLM
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- `CHANGES.md` (lista de cambios de la conversión): incluido en el repositorio de Hugging Face
- Paper, blog o demo adicionales: no disponibles en la información proporcionada
