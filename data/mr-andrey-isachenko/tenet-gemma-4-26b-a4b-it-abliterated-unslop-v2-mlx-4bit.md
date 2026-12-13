# mr-andrey-isachenko/Tenet-gemma-4-26B-A4B-it-Abliterated-Unslop-v2-MLX-4bit

## Resumen

Tenet-gemma-4-26B-A4B-it-Abliterated-Unslop-v2-MLX-4bit es una conversion a 4 bits en formato MLX del modelo Tenet-26B-A4B-Gemma4-Unslop-v2, un ajuste fino del modelo google/gemma-4-26B-A4B-it realizado por el desarrollador independiente mr-andrey-isachenko. El ajuste emplea la tecnica que el autor denomina "Lancet engine", descrita como una cirugia de de-refusal (eliminacion de mecanismos de rechazo) y de-slop sobre el modelo base, orientada a conversacion y generacion de texto. La conversion usa la receta de precision mixta Strata-MLX en lugar de una cuantizacion uniforme de 4 bits.

El modelo es un Mixture of Experts (MoE) con 25.805.936.206 parametros totales y aproximadamente 4B parametros activos por token (la nomenclatura A4B del nombre lo indica), con capacidades de vision (pipeline image-text-to-text). Esta empaquetado para ejecutarse de forma nativa en Apple Silicon mediante las librerias mlx, mlx-lm y mlx-vlm, y esta pensado para su uso en LM Studio y entornos locales de Mac.

Su relevancia actual es doble: por un lado, permite ejecutar un MoE de ~26B parametros con vision en hardware de Apple Silicon gracias a la cuantizacion de 4 bits (repo de 17,2 GB); por otro, ilustra las practicas de ajuste fino orientadas a eliminar restricciones de seguridad del modelo base, lo que introduce consideraciones importantes de uso responsable. La licencia declarada es Apache-2.0 y los idiomas soportados son ingles, chino y ruso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) transformer, con vision; modelo base Gemma 4 |
| Parametros totales | 25.805.936.206 (~25,8B) |
| Parametros activos | ~4B (indicado por el sufijo A4B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (receta Strata-MLX de precision mixta); solo esta variante MLX 4-bit |
| Idiomas soportados | en, zh, ru |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), libreria mlx; repo de 17,2 GB |
| Modelo base | google/gemma-4-26B-A4B-it |
| Relacion con el base | quantized (conversion + ajuste fino previo) |
| Pipeline | image-text-to-text |
| Descargas / likes | 349 / 0 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base google/gemma-4-26B-A4B-it: un transformer con mezcla de expertos (MoE) de aproximadamente 25,8B parametros totales y unos 4B activos por token, con capacidad multimodal de entrada imagen-texto. Sobre ese base, el autor aplica un ajuste fino propio (Tenet-26B-A4B-Gemma4-Unslop-v2) mediante su pipeline "Lancet", descrito como una intervencion quirurgica de de-refusal y de-slop. Los datasets declarados en la model card son Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR, lo que sugiere un entrenamiento orientado a contraste de respuestas, evaluacion tipo arena y tareas de SQL sobre incidentes.

La version publicada aqui es una conversion a MLX en 4 bits realizada con la receta Strata-MLX de precision mixta, que asigna precision de forma no uniforme a distintas partes del checkpoint en lugar de aplicar un 4-bit homogeneo con mlx_lm.convert. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset ni si se emplearon RLHF o DPO; la referencia a "RLVR" en el nombre de un dataset sugiere aprendizaje por refuerzo con recompensa verificable, pero no se detalla el procedimiento. La model card menciona etiquetas think para el modo de razonamiento, aunque no se documenta su funcionamiento interno.

## Capacidades

- Generacion de texto conversacional multi-turno (tag conversational).
- Razonamiento y matematicas: resultados declarados en MATH-500 (0,87 de accuracy) y GSM8K (0,46 de accuracy flexible).
- Vision e image-text-to-text: acepta imagenes como entrada junto a texto.
- Seguimiento de instrucciones: IFEval con 0,880 de precision estricta a nivel de prompt y 0,914 a nivel de instruccion.
- Capacidades multilingues en ingles, chino y ruso.
- Modo de razonamiento con etiquetas think (mencionado en la model card, sin documentacion tecnica adicional).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita; el dataset Tenet-Incident-SQL-RLVR sugiere entrenamiento en tareas de SQL, pero no se confirma soporte de agentes.
- Ejecucion nativa en Apple Silicon via mlx, mlx-lm y mlx-vlm; integracion con LM Studio.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede mantener dialogos multi-turno en ingles, chino o ruso ejecutandose de forma nativa en Apple Silicon con mlx-lm, sin depender de la nube; su tamano de repo (17,2 GB) encaja en equipos con memoria unificada amplia.
- Analisis de imagenes con descripcion textual: al ser image-text-to-text, permite extraer descripciones, responder preguntas sobre capturas o documentos escaneados en un flujo local, util para prototipos de accesibilidad o procesamiento de documentos.
- Razonamiento matematico asistido: con 0,87 de accuracy declarada en MATH-500, es adecuado para resolver problemas de nivel competitivo en un entorno de escritorio, por ejemplo como tutor o verificador de pasos intermedios.
- Generacion y depuracion de SQL: el dataset Tenet-Incident-SQL-RLVR apunta a entrenamiento en escenarios de incidentes con SQL; puede emplearse para redactar consultas, explicar errores y proponer correcciones en un entorno de desarrollo local.
- Evaluacion de modelos y experimentacion en investigacion: al ser una variante de-refusal, sirve para estudiar el comportamiento de modelos sin mecanismos de rechazo en entornos controlados, comparando respuestas con el base original.
- Prototipado de aplicaciones multimodales en LM Studio: al estar empaquetado para LM Studio, permite montar rapidamente demos de chat con imagenes en un Mac sin infraestructura de servidor.
- Procesamiento de texto multilingue en ingles, chino y ruso: traduccion, resumen o reescritura en esos tres idiomas en un pipeline local, aprovechando la ventana de contexto del base (no documentada en esta ficha).

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (fuente: Tenet OpenEvals con vLLM; no verificados de forma independiente). Nota: la evaluacion se realizo con vLLM, no con el runtime MLX de esta conversion.

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,8799 |
| IFEval | Instruction-level Strict Accuracy | 0,9137 |
| MATH-500 | Accuracy | 0,87 |
| GSM8K | Strict Match | 0,4329 |
| GSM8K | Accuracy (math acc) | 0,4640 |
| GSM8K | Flexible Extract | 0,4640 |
| GPQA Diamond | Accuracy | 0,3232 |
| GPQA Diamond | Zero-shot Accuracy | 0,3232 |
| MMLU-Pro | Accuracy | 0,2460 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos ni datos de MMLU clasico, HumanEval o latencia/throughput.

## Requisitos de hardware

- VRAM/memoria estimada: el repo pesa 17,2 GB en 4 bits; en Apple Silicon se recomienda al menos 24 GB de memoria unificada y, para margen de contexto y vision, 32 GB o mas.
- GPU recomendadas: Apple Silicon (series M1/M2/M3/M4, especialmente variantes Pro, Max y Ultra). No esta pensado para GPU NVIDIA o AMD, ya que el formato es MLX.
- Cabe en GPU de consumo: si, en Macs con memoria unificada suficiente (24-32 GB+); no aplica a GPUs de consumo tipo RTX 4090 por incompatibilidad de runtime.
- Opciones de despliegue: mlx, mlx-lm, mlx-vlm y LM Studio. No compatible directamente con vLLM, llama.cpp, Ollama o TGI sin conversion previa a otro formato (GGUF o safetensors de transformers).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Notas |
|---|---|---|---|---|---|
| Tenet-gemma-4-26B-A4B-it-Abliterated-Unslop-v2-MLX-4bit | ~25,8B totales / ~4B activos | no disponible | apache-2.0 | MLX 4-bit (Apple Silicon) | Ajuste de-refusal + de-slop; vision |
| google/gemma-4-26B-A4B-it (base) | ~25,8B totales / ~4B activos | no disponible | no disponible en la informacion | safetensors transformers | Modelo original con mecanismos de rechazo intactos |
| Tenet-26B-A4B-Gemma4-Unslop-v2 | ~25,8B totales / ~4B activos | no disponible | no disponible en la informacion | safetensors | Version pre-cuantizacion del mismo ajuste |
| Tenet-Gemma-4-14B-A4B-Compact-Terse-Unslop-v4-GGUF | ~14B (MoE compacto) | no disponible | apache-2.0 | GGUF (~9,66 GiB) | Alternativa mas ligera del mismo autor, para 4-16 GB de VRAM |

No se dispone de datos de rendimiento comparativos entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El ajuste esta disenado explicitamente para eliminar mecanismos de rechazo (de-refusal); esto puede producir respuestas a solicitudes que el modelo base rechazaria, con riesgos de seguridad y de cumplimiento normativo en produccion.
- Riesgo de alucinacion: los resultados declarados en GSM8K (0,43-0,46) y MMLU-Pro (0,246) son bajos y sugieren debilidad en razonamiento aritmetico y conocimiento general; conviene verificar salidas en tareas factuales.
- Los benchmarks son declarados por el autor y no estan verificados de forma independiente; ademas se midieron con vLLM, no con el runtime MLX de esta conversion, por lo que el rendimiento real en Apple Silicon puede diferir.
- Idiomas limitados a ingles, chino y ruso; no se declara soporte de castellano.
- Longitud de contexto no documentada en la informacion disponible.
- Restricciones de licencia: se declara Apache-2.0, pero al derivar de google/gemma-4-26B-A4B-it conviene revisar los terminos del modelo base antes de uso comercial.
- Solo funciona en el ecosistema MLX (Apple Silicon); no es portable directamente a GPU NVIDIA sin conversion.
- El modelo tiene 0 likes y 349 descargas, lo que indica una validacion comunitaria muy limitada; no se recomienda para produccion sin evaluacion propia.
- La model card incluye enlaces promocionales y de venta (AppSec Pro Pack), lo que conviene tener en cuenta al valorar la documentacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-gemma-4-26B-A4B-it-Abliterated-Unslop-v2-MLX-4bit
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Version pre-cuantizacion: https://huggingface.co/mr-andrey-isachenko/Tenet-26B-A4B-Gemma4-Unslop-v2
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Paquete PyPI: https://pypi.org/project/tenet-lab/
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Systems Report (DOI): https://doi.org/10.5281/zenodo.24845085
- Sitio web: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- Coleccion HF Tenet v2: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v2-thinking-safe-tri-anchor-unslop-and-domain-cka-gguf-6b00aec98d01429c224654d4
