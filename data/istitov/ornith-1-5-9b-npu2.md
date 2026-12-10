# istitov/Ornith-1.5-9B-NPU2

## Resumen

Ornith-1.5-9B-NPU2 es una conversión no oficial de los pesos de ornith-ai/Ornith-1.5-9B al formato Q4NX de FastFlowLM, empaquetada por el usuario istitov para ejecutarse exclusivamente sobre las NPU AMD XDNA 2 (familia Ryzen AI 300 y posteriores) mediante el runtime FastFlowLM. No entrena nada: solo recuantiza y reempaqueta los pesos originales de un modelo denso de 9B con arquitectura Qwen3.5-9B, cuyo layout de tensores coincide con el del modelo estándar Qwen3.5-9B que FastFlowLM ya soporta de fábrica.

El modelo base, desarrollado por ornith-ai, se presenta como una evolución de Ornith-1.0 (construido sobre Qwen3.5 y Gemma 4 con pretraining continuado, mid-training y post-training) orientada a tareas de código y flujos agénticos. Esta conversión concreta permite ejecutar ese fine-tune en local sobre hardware AMD con NPU, algo que el catálogo oficial de FastFlowLM no cubre, ya que solo distribuye modelos estándar.

La relevancia de esta ficha es doble: por un lado documenta una ruta práctica para llevar un modelo de 9B multimodal a una NPU de portátil con unas cifras de rendimiento medidas (9,5–9,6 tokens/s en decodificación y unos 420 tokens/s en prefill sobre un Ryzen AI 9 HX 370); por otro, deja claro que no es un GGUF y que no funciona en Transformers, llama.cpp ni Ollama, lo que restringe mucho su público objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con arquitectura Qwen3.5-9B (layout de tensores compatible con los kernels estándar de FastFlowLM) |
| Parametros totales | 9B (según el nombre del modelo base) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 8.192 tokens probados; por defecto en el registro 32.768; contextos mayores no testeados |
| Tipos de cuantizacion | Q4NX (cuantización propia de FastFlowLM, ~4 bits) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Q4NX (formato propietario de FastFlowLM; no es GGUF ni safetensors) |
| Tamano de descarga | 8,2 GB |
| Memoria en ejecución | ~7,6 GB (huella de registro de FastFlowLM para el modelo estándar) |
| Runtime | FastFlowLM 1.0.15 o superior, Linux, NPU AMD XDNA 2 |
| Hardware objetivo | AMD Ryzen AI 300 series y posteriores (probado en Ryzen AI 9 HX 370) |
| Modalidad | image-text-to-text (texto e imágenes) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer denso de 9B parámetros con la arquitectura Qwen3.5-9B. Esta conversión no modifica ni reentrena pesos: solo recuantiza a Q4NX y reempaqueta los tensores para que encajen con los kernels estándar de FastFlowLM para la familia Qwen3.5-9B (`--family qwen3.5`, `--xclbin-folder Qwen3.5-9B-NPU2`). Según la model card, el bloque MTP (multi-token prediction) del modelo fuente se descartó porque los kernels de FastFlowLM para esta familia no lo utilizan.

Sobre el entrenamiento del modelo original, la información disponible es la que traslada la propia model card: ornith-ai describe Ornith-1.0 como un modelo desarrollado sobre Qwen3.5 y Gemma 4 mediante pretraining continuado, mid-training y post-training, y Ornith-1.5 como una extensión de su bucle de auto-mejora. No se detallan en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La model card de la conversión remite a la ficha de ornith-ai para capacidades, benchmarks y consejos de prompting.

## Capacidades

- Generación de texto conversacional multi-turno, con plantilla de chat propia de FastFlowLM para esta familia (copiada sin cambios, distinta de la del GGUF de ornith-ai en el tratamiento del razonamiento de turnos anteriores).
- Razonamiento con modo thinking: el registro de FastFlowLM marca el modelo como thinking model con posibilidad de desactivar el razonamiento. En las pruebas con los ajustes por defecto las respuestas llegaron sin bloque de razonamiento y el thinking no se examinó.
- Entrada multimodal de texto e imágenes (pipeline image-text-to-text).
- Capacidades de código y trabajo agéntico, según el enfoque declarado de la familia Ornith.
- No se documenta en la información disponible soporte explícito de tool calling, function calling ni agentes multi-paso más allá de la orientación general de la familia hacia tareas agénticas.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Asistente de código en portátil con NPU: ejecutar el modelo en local sobre un Ryzen AI 300 para autocompletado, explicación y refactorización de código sin conexión a la nube, aprovechando la orientación de la familia Ornith hacia tareas de programación y su licencia MIT.
- Automatización agéntica de tareas de desarrollo: usar el modelo como planificador local en flujos de varios pasos (lectura de repositorio, propuesta de parches, verificación) en entornos donde no se permite enviar código a servicios externos.
- Procesamiento de documentación con imágenes: al aceptar entradas image-text-to-text, puede extraer y resumir información de capturas, diagramas o documentación escaneada en un portátil con NPU.
- Atención al cliente en local para pymes: desplegar un asistente conversacional con 8.192 tokens de contexto probados sobre hardware de escritorio AMD, manteniendo los datos en la máquina.
- Prototipado y evaluación de fine-tunes en NPU: servir como referencia para desarrolladores que quieran medir cómo se comporta un fine-tune de Qwen3.5-9B en la NPU antes de invertir en infraestructura GPU.
- Laboratorio docente y de investigación: estudiar el comportamiento de modelos de 9B cuantizados a 4 bits en aceleradores NPU, con métricas de prefill y decodificación reproducibles en un portátil.
- Inferencia de bajo consumo en entornos sin GPU: escenarios de despliegue en los que la GPU dedicada no está disponible y la NPU integrada ofrece un consumo mucho menor a costa de menor throughput.

## Benchmarks y rendimiento

La model card de la conversión cita una cifra reportada por ornith-ai para el modelo original, medida antes de la conversión, con contextos largos y sus propios ajustes de muestreo:

| Benchmark | Ornith-1.5-9B | Qwen3.5-9B |
|---|---|---|
| SWE-bench Verified | 70,6 | 53,2 |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks para esta conversión concreta. Las cifras de rendimiento del runtime medido en Ryzen AI 9 HX 370 son:

| Métrica | Valor |
|---|---|
| Decodificación | 9,5–9,6 tokens/s en respuestas de 60 tokens o más; 7,4 tokens/s en una respuesta de 6 tokens |
| Prefill | ~420 tokens/s en un prompt de 2.358 tokens |
| Tiempo hasta el primer token | ~1 s en prompts de unos 30 tokens |
| Carga del modelo | 2–3 s desde SSD interno |

## Requisitos de hardware

- NPU AMD XDNA 2 obligatoria: Ryzen AI 300 series o posterior. Probado en Ryzen AI 9 HX 370.
- Memoria: ~7,6 GB de huella en ejecución; descarga de 8,2 GB.
- No cabe en GPU consumer al uso: no se ejecuta en CUDA, llama.cpp ni Ollama, por lo que las RTX 4090, A100 o H100 no son plataformas válidas para este artefacto.
- Runtime: FastFlowLM 1.0.15 o superior sobre Linux (Windows no probado). No funciona en Transformers, llama.cpp ni Ollama.
- Despliegue: `flm run` o `flm serve` con `--model-dir`, `--family qwen3.5`, `--xclbin-folder Qwen3.5-9B-NPU2` y `--ctx-len 8192`; alternativa con la herramienta comunitaria `flm-add` 0.2.0 para instalaciones registradas.
- Throughput medido: ~9,5 tokens/s de decodificación y ~420 tokens/s de prefill en el hardware de referencia; la latencia al primer token ronda 1 s en prompts cortos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / plataforma | Licencia | Notas |
|---|---|---|---|---|---|
| Ornith-1.5-9B-NPU2 (esta conversión) | 9B denso | 8.192 probados / 32.768 por defecto | Q4NX, NPU AMD XDNA 2 vía FastFlowLM | MIT | Conversión comunitaria; SWE-bench Verified 70,6 según ornith-ai |
| ornith-ai/Ornith-1.5-9B (original) | 9B denso | no disponible en esta información | Pesos originales (GGUF entre otros) | MIT | Modelo fuente; ejecutable en plataformas estándar |
| Qwen3.5-9B (modelo estándar de FastFlowLM) | 9B denso | 32.768 por defecto en el registro | Q4NX, NPU AMD XDNA 2 | no disponible en esta información | SWE-bench Verified 53,2 según ornith-ai; kernels idénticos a esta conversión |

## Limitaciones y advertencias

- Conversión no oficial: no está afiliada ni respaldada por ornith-ai, Qwen, AMD ni el proyecto FastFlowLM.
- Solo funciona en NPU AMD XDNA 2 con FastFlowLM; no carga en Transformers, llama.cpp ni Ollama, y no es un GGUF.
- La plantilla de chat es la de FastFlowLM, no la del GGUF de ornith-ai: difieren en si el razonamiento de turnos anteriores se conserva en el historial (ornith-ai lo mantiene, FastFlowLM lo omite), lo que puede alterar el comportamiento en conversaciones largas.
- El bloque MTP del modelo fuente se eliminó, por lo que no hay decodificación multi-token especulativa.
- Contextos superiores a 8.192 tokens no se probaron; el rendimiento y la estabilidad más allá de esa longitud son desconocidos.
- El thinking no se examinó en las pruebas; con los ajustes por defecto las respuestas llegaron sin bloque de razonamiento.
- La ruta de instalación con `flm-add` no se probó de extremo a extremo para este repositorio, y su configuración de variables de entorno puede romper la carga de los modelos estándar de FastFlowLM si no se enlazan también sus kernels.
- Windows no fue probado; solo Linux.
- No se dispone de información sobre sesgos, tasas de alucinación ni cobertura idiomática.
- Licencia MIT permite uso comercial, pero las cifras de benchmark citadas son del modelo original y fueron medidas antes de la conversión, con otros ajustes de muestreo.

## Enlaces

- Repositorio de la conversión: https://huggingface.co/istitov/Ornith-1.5-9B-NPU2
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- FastFlowLM: https://github.com/ROCm/FastFlowLM
- Herramienta flm-add: https://pypi.org/project/flm-add/
