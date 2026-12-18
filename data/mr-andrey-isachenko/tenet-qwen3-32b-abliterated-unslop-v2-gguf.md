# mr-andrey-isachenko/Tenet-Qwen3-32B-Abliterated-Unslop-v2-GGUF

## Resumen
Tenet-Qwen3-32B-Abliterated-Unslop-v2-GGUF es la cuantizacion oficial en formato GGUF del modelo Tenet-32B-Qwen3-Unslop-v2, un fine-tune quirurgico del Qwen/Qwen3-32B de Alibaba realizado por mr-andrey-isachenko mediante su pipeline Lancet. El objetivo declarado es eliminar los comportamientos de rechazo excesivo ("de-refusal") y el estilo verboso o relleno ("de-slop") del modelo base, manteniendo las capacidades conversacionales, de codigo, agentes y tool use.

El modelo conserva los 32.762.123.264 parametros del Qwen3-32B original y se distribuye exclusivamente como cuantizaciones GGUF compatibles con llama.cpp, Ollama, LM Studio y Jan, pensadas para inferencia local. La cuantizacion emplea una receta de precision mixta denominada CKA-protected en lugar de un pase uniforme de llama-quantize, lo que segun el autor preserva mejor las representaciones del modelo base.

Su relevancia practica radica en que ofrece un modelo de 32B con licencia Apache-2.0, orientado a uso conversacional y agentico, ejecutable en hardware de consumo mediante cuantizaciones de 4 bits, con soporte declarado de ingles, chino y ruso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen/Qwen3-32B) |
| Parametros totales | 32.762.123.264 (~32,8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF (receta CKA-protected de precision mixta; p. ej. Q4_K_M) |
| Idiomas soportados | en, zh, ru |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); tamano del repo: 123,9 GB |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3-32B, un transformer decoder-only denso de aproximadamente 32,8 mil millones de parametros. Sobre ese checkpoint el autor aplica un proceso de ajuste fino denominado Lancet, descrito como "surgical de-refusal / de-slop", orientado a reducir rechazos innecesarios y respuestas redundantes sin degradar capacidades de codigo, conversacion o uso de herramientas.

El ajuste se apoya en tres conjuntos de datos publicados por el autor: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR. La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. La innovacion tecnica destacada es la cuantizacion CKA-protected, que aplica precision mixta guiada por analisis de representaciones (CKA) en lugar de cuantizar todas las capas de forma uniforme.

## Capacidades
- Generacion de texto conversacional multi-turno en ingles, chino y ruso.
- Razonamiento y resolucion de problemas matematicos, con resultados medidos en GSM8K y MATH-500.
- Generacion de codigo y tareas de programacion (etiqueta "coding" declarada por el autor).
- Soporte de tool calling / function calling (etiqueta "tool-use").
- Flujos agenticos y razonamiento multi-paso (etiqueta "agentic").
- Seguimiento de instrucciones complejas, evaluado con IFEval.
- Capacidad de "thinking mode" heredada de la familia Qwen3 (etiquetas think), segun la model card del modelo base.
- No se declaran capacidades de vision ni de audio.

## Casos de uso
- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno en ingles, chino y ruso, y el ajuste de-refusal reduce los rechazos innecesarios ante consultas legitimas, lo que mejora la tasa de resolucion en primera linea.
- Generacion de codigo en produccion: con soporte de tool calling y etiqueta "coding", puede integrarse en pipelines de CI/CD para revision de codigo, generacion de tests o explicacion de errores.
- Agentes autonomos con uso de herramientas: la combinacion de tool-use y capacidades agenticas permite construir flujos que consulten APIs, bases de datos o sistemas de ficheros en varios pasos.
- Analisis de incidentes y consultas SQL: el dataset Tenet-Incident-SQL-RLVR sugiere entrenamiento especifico para tareas de diagnostico de incidentes y generacion de SQL, aplicable a herramientas de observabilidad y SRE.
- Asistentes locales en estaciones de trabajo: al distribuirse en GGUF y ejecutarse con Ollama o llama.cpp, es adecuado para entornos con requisitos de privacidad donde los datos no pueden salir de la maquina.
- Evaluacion de instrucciones en entornos controlados: sus resultados en IFEval (84,5 % prompt-level strict) lo hacen util como modelo de referencia en tareas de seguimiento estricto de instrucciones.
- Prototipado de chatbots especializados: la licencia Apache-2.0 facilita su uso comercial en productos derivados sin restricciones de atribucion adicionales mas alla de las de la licencia.

## Benchmarks y rendimiento
Datos declarados por el autor (model-index de la model card, medidos sobre el checkpoint BF16 padre con Tenet OpenEvals en vLLM; no verificados de forma independiente):

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,844732 |
| IFEval | Instruction-level Strict Accuracy | 0,888489 |
| MATH-500 | Accuracy | 0,748 |
| GSM8K | Strict Match | 0,809704 |
| GSM8K | Accuracy | 0,921911 |
| GSM8K | Flexible Extract | 0,921911 |
| GPQA Diamond | Accuracy / Zero-shot Accuracy | 0,40404 |
| MMLU-Pro | Accuracy | 0,654762 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos en estos mismos benchmarks.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explicita en la model card; para un modelo denso de 32,8B en GGUF, las cuantizaciones de 4 bits (Q4_K_M) suelen requerir del orden de 18-20 GB de VRAM, y las de 8 bits alrededor de 34-36 GB (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: no especificadas por el autor. Por tamano, encajan A100 40/80 GB, H100, L40S o RTX 6000 Ada para precisiones altas; en consumer, RTX 4090 (24 GB) o RTX 3090 (24 GB) para cuantizaciones de 4 bits.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas de 24 GB con cuantizaciones de 4 bits; el autor promociona GGUFs "Compact/Edge" separados para GPUs de 4-16 GB, lo que sugiere que esta variante de 32B no esta pensada para ese rango.
- Opciones de despliegue: llama.cpp, Ollama (comando `ollama run hf.co/mr-andrey-isachenko/Tenet-Qwen3-32B-Abliterated-Unslop-v2-GGUF:Q4_K_M`), LM Studio, Jan y, segun la model card, evaluacion con vLLM sobre el checkpoint BF16 padre.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-Qwen3-32B-Abliterated-Unslop-v2-GGUF | 32,8B | no disponible | Apache-2.0 | GGUF | Fine-tune de-refusal/de-slop de Qwen3-32B |
| Qwen/Qwen3-32B | 32,8B | no disponible en esta ficha | Apache-2.0 | safetensors | Modelo base original de Alibaba |
| Tenet-32B-Qwen3-Unslop-v2 | 32,8B | no disponible | Apache-2.0 | safetensors (BF16) | Checkpoint padre del que deriva esta cuantizacion |

No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias
- El ajuste "Abliterated" elimina deliberadamente comportamientos de rechazo; esto puede aumentar el riesgo de generar contenido inapropiado o de no rechazar peticiones que deberian denegarse, por lo que se recomienda moderacion adicional en produccion.
- Los benchmarks son declarados por el autor y no estan verificados de forma independiente (campo "verified: false").
- El modelo solo declara soporte de ingles, chino y ruso; el rendimiento en castellano no esta evaluado.
- La longitud de contexto no se especifica en la informacion disponible; debe consultarse en la model card del modelo base Qwen3-32B antes de disenar aplicaciones con contexto largo.
- La cuantizacion GGUF introduce perdida de precision respecto al checkpoint BF16; los resultados de benchmarks se midieron sobre el padre BF16, no sobre los ficheros GGUF.
- Riesgo de alucinacion inherente a los modelos de 32B, no cuantificado en la informacion disponible.
- La model card incluye enlaces promocionales y de pago (Pro Pack, creditos Foundry); no afectan a la licencia Apache-2.0 del modelo, pero conviene distinguir el contenido tecnico del comercial.
- El repositorio ocupa 123,9 GB, lo que implica descargar solo la cuantizacion concreta necesaria.

## Enlaces
- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen3-32B-Abliterated-Unslop-v2-GGUF
- Modelo padre BF16: https://huggingface.co/mr-andrey-isachenko/Tenet-32B-Qwen3-Unslop-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3-32B
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Paquete PyPI: https://pypi.org/project/tenet-lab/
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Systems Report (DOI): https://doi.org/10.5281/zenodo.24845085
- Web del proyecto: https://tenet-lab.org
- Coleccion HF Tenet v2: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v2-thinking-safe-tri-anchor-unslop-and-domain-cka-gguf-6b00aec98d01429c224654d4
- Foundry: https://foundry.tenet-lab.org
