# istitov/Ornith-1.5-35B-A3B-NPU2

## Resumen

Ornith-1.5-35B-A3B-NPU2 es una conversión no oficial, realizada por el usuario istitov, del modelo ornith-ai/Ornith-1.5-35B-A3B a formato Q4NX para su ejecución sobre las NPU AMD XDNA 2 (familia Ryzen AI 300 y posteriores) mediante el runtime FastFlowLM. El modelo base es un transformer de mezcla de expertos (MoE) de 35.000 millones de parámetros totales con unos 3.000 millones activos por token, construido sobre la arquitectura Qwen3.6-35B-A3B y orientado a tareas de código y agentes. Esta conversión no entrena nada: solo recuantiza y reempaqueta los pesos originales para que encajen en los kernels de la familia qwen3.6-moe de FastFlowLM.

La relevancia de este repositorio es práctica: permite ejecutar un modelo MoE de 35B en un portátil con Ryzen AI, sin GPU dedicada, aprovechando la NPU integrada. El precio es una dependencia total del ecosistema FastFlowLM y del hardware AMD XDNA 2; no es un GGUF y no carga en Transformers, llama.cpp ni Ollama. El pipeline declarado es image-text-to-text, por lo que el modelo base acepta entradas de texto e imagen.

La ficha se basa únicamente en la información del repositorio y de la model card citada; los datos de capacidades, benchmarks y entrenamiento del modelo original provienen de las afirmaciones de ornith-ai recogidas en dicha card y no han sido verificados de forma independiente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), familia Qwen3.6-35B-A3B |
| Parámetros totales | 35B (aproximado, según denominación) |
| Parámetros activos | ~3B |
| Longitud de contexto | 8.192 tokens probados; por defecto en el registro 32.768; contextos mayores no evaluados |
| Tipos de cuantización | Q4NX (formato propietario de FastFlowLM, 4 bits) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Q4NX (no GGUF; no compatible con Transformers, llama.cpp ni Ollama) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 35B de parámetros totales y aproximadamente 3B activos por token, con un diseño tensorial idéntico al de Qwen3.6-35B-A3B, lo que permite reutilizar los kernels de esa familia en FastFlowLM. Según la model card, ornith-ai desarrolló Ornith-1.0 sobre Qwen3.5 y Gemma 4 mediante preentrenamiento continuado, mid-training y post-training, y Ornith-1.5 extiende ese bucle de auto-mejora; la familia está orientada a código y trabajo agéntico. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO.

La conversión de este repositorio elimina el bloque MTP (multi-token prediction) del modelo fuente, ya que los kernels de FastFlowLM para esta familia no lo utilizan. La plantilla de chat empleada es la propia de FastFlowLM para la familia, no la del GGUF de ornith-ai: la diferencia principal es que la de ornith-ai conserva el razonamiento de turnos anteriores en el historial de conversación, mientras que la de FastFlowLM lo omite. El registro de FastFlowLM marca el modelo como modelo de razonamiento con posibilidad de desactivarlo, aunque las pruebas se hicieron con los ajustes por defecto y las respuestas no incluyeron bloque de razonamiento.

## Capacidades

- Generación de texto conversacional multi-turno.
- Entrada de imágenes junto con texto (pipeline image-text-to-text).
- Razonamiento con modo de pensamiento activable o desactivable según el registro de FastFlowLM (etiquetas think), aunque no se examinó su comportamiento en las pruebas.
- Orientación declarada a código y flujos agénticos por parte de ornith-ai.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Ejecución exclusiva sobre NPU AMD XDNA 2 mediante FastFlowLM.

## Casos de uso

- Asistencia de código en portátil sin GPU dedicada: el modelo puede generar y revisar código en un Ryzen AI aprovechando la NPU, con un consumo energético muy inferior al de una GPU discreta y una velocidad de decodificación de 16,5 a 17,6 tokens/s.
- Prototipado agéntico local: al estar orientado a trabajo agéntico y aceptar contexto de hasta 8.192 tokens probados, sirve para cadenas de razonamiento y llamadas a herramientas en un entorno de desarrollo local sin depender de la nube.
- Procesamiento de documentos con imagen: el pipeline image-text-to-text permite extraer información de capturas, diagramas o documentos escaneados junto con instrucciones textuales.
- Desarrollo y pruebas de aplicaciones FastFlowLM: útil para validar cómo se comporta un fine-tune de la familia Qwen3.6-35B-A3B en la NPU antes de desplegarlo, ya que reproduce el layout tensorial del modelo stock.
- Asistente de escritorio con privacidad de datos: al ejecutarse íntegramente en local sobre la NPU, es adecuado para escenarios donde el contenido no puede salir del dispositivo.
- Evaluación comparativa de modelos MoE en hardware de consumo: permite medir latencia y throughput de un MoE de 35B en un Ryzen AI 9 HX 370 y contrastarlo con alternativas en GPU.

## Benchmarks y rendimiento

Datos de rendimiento de la conversión recogidos en la model card:

| Métrica | Valor | Hardware |
|---|---|---|
| Decodificación | 16,5–17,6 tokens/s | Ryzen AI 9 HX 370 |
| Prefill (primer token) | 2–3 s con prompts de ~30 tokens | Ryzen AI 9 HX 370 |
| Contexto probado | 8.192 tokens | Ryzen AI 9 HX 370 |
| Descarga | 22,1 GB | — |
| Memoria | ~20,6 GB (huella del registro de FastFlowLM para el modelo stock) | — |

Datos de calidad reportados por ornith-ai para el modelo original, medidos antes de la conversión, con contextos largos y sus propios ajustes de muestreo:

| Benchmark | Ornith-1.5-35B-A3B | Qwen3.6-35B-A3B |
|---|---|---|
| SWE-bench Verified | 79 | 73,4 |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks para esta conversión concreta.

## Requisitos de hardware

- NPU AMD XDNA 2 obligatoria: Ryzen AI 300 series o posteriores.
- Memoria: aproximadamente 20,6 GB de huella según el registro de FastFlowLM; descarga de 22,1 GB.
- No funciona en GPU NVIDIA, GPU AMD discretas ni CPU: el formato Q4NX y los kernels xclbin son específicos de la NPU.
- Runtime: FastFlowLM 1.0.15 o superior (probado también con 1.0.14), en Linux; Windows no fue probado.
- Despliegue: `flm run` o `flm serve` con `--family qwen3.6-moe` y `--xclbin-folder Qwen3.6-35B-A3B-NPU2`; alternativa mediante la herramienta comunitaria `flm-add` 0.2.0.
- No compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 16,5–17,6 tokens/s de decodificación y 2–3 s hasta el primer token en prompts cortos, medidos en un Ryzen AI 9 HX 370.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-35B-A3B-NPU2 (esta conversión) | 35B totales / ~3B activos | 8.192 probados (32.768 por defecto) | Q4NX | MIT | Solo NPU AMD XDNA 2 con FastFlowLM |
| ornith-ai/Ornith-1.5-35B-A3B (original) | 35B totales / ~3B activos | no disponible | no disponible (GGUF mencionado) | MIT | Hugging Face; requiere runtime compatible con su formato |
| Qwen3.6-35B-A3B (stock) | 35B totales / ~3B activos | 32.768 por defecto en el registro | Q4NX y otros | no disponible | FastFlowLM y otros runtimes según formato |

La comparación de calidad disponible se limita a SWE-bench Verified: 79 para Ornith-1.5-35B-A3B frente a 73,4 para Qwen3.6-35B-A3B, según cifras de ornith-ai no verificadas de forma independiente.

## Limitaciones y advertencias

- Conversión no oficial: no está afiliada ni respaldada por ornith-ai, Qwen, AMD ni el proyecto FastFlowLM.
- Solo se ejecuta en NPU AMD XDNA 2; no es un GGUF y no carga en Transformers, llama.cpp ni Ollama.
- La ruta de instalación con `flm-add` no se probó de extremo a extremo para este repositorio.
- Con `FLM_XCLBIN_PATH` apuntando a `~/.config/flm`, FastFlowLM busca los kernels de todos los modelos en esa ruta y los modelos propios de FastFlowLM fallan al cargar si no se enlazan también sus carpetas de kernels.
- FastFlowLM advierte que no puede comprobar que los archivos del modelo coincidan con los kernels stock seleccionados.
- Contextos superiores a 8.192 tokens no fueron evaluados; el comportamiento más allá de esa longitud es desconocido.
- Solo se probó en Linux; Windows no fue validado.
- La plantilla de chat difiere de la del modelo original en el tratamiento del razonamiento de turnos anteriores, lo que puede alterar el comportamiento en conversaciones largas.
- El bloque MTP del modelo fuente fue eliminado, por lo que no hay decodificación especulativa multi-token.
- Riesgo de alucinación y sesgos: no hay información específica publicada en la información disponible.
- Licencia MIT para el artefacto de conversión; las condiciones del modelo base deben consultarse en su repositorio original.
- El número de descargas (10) y de likes (0) indica una adopción muy temprana y escasa validación comunitaria.

## Enlaces

- Repositorio de la conversión: https://huggingface.co/istitov/Ornith-1.5-35B-A3B-NPU2
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- FastFlowLM: https://github.com/ROCm/FastFlowLM
- Herramienta flm-add: https://pypi.org/project/flm-add/
