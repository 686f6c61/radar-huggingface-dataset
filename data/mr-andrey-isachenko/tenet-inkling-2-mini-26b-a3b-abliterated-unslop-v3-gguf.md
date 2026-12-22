# mr-andrey-isachenko/Tenet-Inkling-2-Mini-26B-A3B-Abliterated-Unslop-v3-GGUF

## Resumen

Tenet-Inkling-2-Mini-26B-A3B-Abliterated-Unslop-v3-GGUF es una cuantizacion GGUF oficial del modelo Tenet-26B-A3B-Inkling2-Unslop-v3, un fine-tune quirurgico de tipo "de-refusal / de-slop" realizado por mr-andrey-isachenko sobre el modelo base `thinkingmachines/Inkling-2-Mini`. Se distribuye en formato GGUF para su uso en llama.cpp, Ollama, LM Studio y Jan, con el objetivo de ofrecer un modelo conversacional, de codigo y agentico con soporte de tool calling y vision, ejecutable en hardware de consumo.

El modelo emplea una arquitectura Mixture-of-Experts (MoE) con 26.070.385.152 parametros totales y una designacion A3B que indica aproximadamente 3.000 millones de parametros activos por token. La cuantizacion se ha realizado con una receta de precision mixta protegida por CKA (CKA-protected mixed-precision recipe) en lugar de un pase uniforme de `llama-quantize`, segun declara el autor. El repositorio ocupa 153,9 GB e incluye multiples niveles de cuantizacion.

Su relevancia actual radica en que combina un modelo MoE de 26B con activacion reducida, capacidades multimodales (image-text-to-text) y soporte de agentes y tool use, todo bajo licencia Apache-2.0 y con cuantizaciones listas para ejecutar localmente. La model card declara resultados en IFEval, MATH-500, GSM8K, GPQA Diamond y MMLU-Pro evaluados con Tenet OpenEvals sobre vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer; designacion A3B (aprox. 3B activos) |
| Parametros totales | 26.070.385.152 (26,07 B) |
| Parametros activos | Aproximadamente 3 B (segun designacion A3B; cifra exacta no disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF con receta de precision mixta protegida por CKA (niveles concretos no detallados; la model card cita Q4_K_M como ejemplo de ejecucion) |
| Idiomas soportados | Ingles (en), chino (zh), ruso (ru) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors del modelo base no incluidos en este repo) |
| Modelo base | thinkingmachines/Inkling-2-Mini |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 153,9 GB |
| Descargas / likes | 24.513 descargas / 1 like |
| Fecha de creacion / actualizacion | 2026-11-28 / 2026-12-22 |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture-of-Experts con 26,07 B de parametros totales y una designacion A3B que apunta a unos 3 B de parametros activos por token, lo que reduce el coste computacional por token frente a un modelo denso de tamano equivalente. El modelo base es `thinkingmachines/Inkling-2-Mini`, sobre el que se ha aplicado un fine-tune denominado "Lancet" por el autor, descrito como un proceso quirurgico de de-refusal y de-slop. La cuantizacion se ha realizado con una receta de precision mixta protegida por CKA, en lugar de un pase uniforme de `llama-quantize`.

El autor declara tres datasets asociados al proceso: `Tenet-Contrast-TriAnchor`, `Tenet-Unslop-Arena-Bench` y `Tenet-Incident-SQL-RLVR`. El nombre del tercero sugiere el uso de RLVR (Reinforcement Learning with Verifiable Rewards) sobre tareas de SQL de tipo incidente, aunque la model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO adicionales. Tampoco se documentan innovaciones tecnicas especificas de decodificacion (decodificacion especulativa, atencion lineal, etc.) en la informacion disponible.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Generacion y asistencia de codigo (tag `coding`).
- Razonamiento agentico y multi-step (tags `agentic` y `tool-use`).
- Soporte de tool calling / function calling.
- Capacidades multimodales de vision: pipeline `image-text-to-text` y tag `vision`.
- Capacidades multilingues en ingles, chino y ruso.
- Modo conversacional optimizado tras el proceso de "unslop".
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documenta modo de razonamiento extendido (thinking mode) ni capacidades de audio en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con tool calling para consultar sistemas internos (pedidos, tickets, estado de cuenta) gracias a su soporte de function calling y su naturaleza conversacional. La longitud de contexto no esta documentada, por lo que habria que validarla antes de desplegar en produccion.
- Generacion de codigo en produccion: con el tag `coding` y soporte de tool use, puede integrarse en pipelines de CI/CD o asistentes de IDE para generar parches, explicar errores y proponer tests, ejecutandose localmente via llama.cpp u Ollama.
- Agentes autonomos multi-paso: el tag `agentic` y el soporte de tool calling permiten construir agentes que encadenan llamadas a herramientas (busqueda, ejecucion de codigo, APIs) en tareas de automatizacion.
- Analisis de imagenes y documentos: al ser un modelo image-text-to-text, puede emplearse para extraer informacion de capturas, diagramas o documentos escaneados y responder preguntas sobre ellos.
- Asistente de SQL y analisis de incidentes: el dataset `Tenet-Incident-SQL-RLVR` sugiere entrenamiento especifico en tareas de SQL orientadas a incidentes, util para generar consultas, diagnosticar fallos de datos o asistir en postmortems tecnicos.
- Despliegue local en estaciones de trabajo: las cuantizaciones GGUF permiten ejecutar el modelo en Ollama, LM Studio o Jan en equipos con GPU de consumo, ideal para entornos con requisitos de privacidad o sin acceso a la nube.
- Soporte multilingue en ingles, chino y ruso: adecuado para equipos que atienden a usuarios en esos tres idiomas, aunque la calidad por idioma no esta cuantificada en la informacion disponible.

## Benchmarks y rendimiento

Resultados declarados por el autor (Tenet OpenEvals sobre vLLM, `verified: false`):

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,6229 |
| IFEval | Instruction-level Strict Accuracy | 0,6151 |
| MATH-500 | Accuracy | 0,3260 |
| GSM8K | Strict Match | 0,7976 |
| GSM8K | Accuracy | 0,8992 |
| GSM8K | Flexible Extract | 0,8992 |
| GPQA Diamond | Accuracy | 0,4192 |
| GPQA Diamond | Zero-shot Accuracy | 0,4192 |
| MMLU-Pro | Accuracy | 0,6190 |

No se han publicado en la informacion disponible resultados comparativos frente a otros modelos, ni datos de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta. Con 26,07 B de parametros totales, una cuantizacion de 4 bits rondaria los 13-15 GB de pesos, mas overhead de contexto y KV cache; una cuantizacion de 8 bits rondaria los 26-28 GB. Estas cifras son estimaciones basadas en el tamano, no datos declarados por el autor.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, cabria esperar que una cuantizacion Q4_K_M encaje en GPU de consumo de 16-24 GB (por ejemplo, RTX 4090) y que las cuantizaciones mayores requieran A100 o H100, pero el autor no lo documenta.
- Cabe en GPU de consumo: probablemente si en cuantizaciones bajas (Q4_K_M) en tarjetas de 16-24 GB, segun la estimacion anterior; no confirmado por el autor.
- Opciones de despliegue: llama.cpp, Ollama (ejemplo documentado: `ollama run hf.co/mr-andrey-isachenko/Tenet-Inkling-2-Mini-26B-A3B-Abliterated-Unslop-v3-GGUF:Q4_K_M`), LM Studio y Jan. El autor menciona tambien vLLM para las evaluaciones, aunque este repo es GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-Inkling-2-Mini-26B-A3B-Abliterated-Unslop-v3-GGUF | 26,07 B totales / ~3 B activos (A3B) | No disponible | Apache-2.0 | GGUF | Fine-tune de-refusal/de-slop de Inkling-2-Mini con vision y tool use |
| thinkingmachines/Inkling-2-Mini (base) | No disponible | No disponible | No disponible | No disponible | Modelo base sin el fine-tune Tenet |
| Tenet-26B-A3B-Inkling2-Unslop-v3 | 26 B (A3B) | No disponible | Apache-2.0 | No especificado (pesos originales) | Version sin cuantizar del mismo fine-tune |
| Tenet-Inkling-2-Mini-14B-A3B-Compact-Terse-Unslop-v4-GGUF | 14 B (A3B) | No disponible | Apache-2.0 | GGUF | Version v4 Compact del mismo autor, orientada a <10 GiB |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que no es posible una comparacion cuantitativa de rendimiento.

## Limitaciones y advertencias

- El proceso de "de-refusal" (abliterated) implica que el modelo puede no rechazar peticiones que otros modelos alineados rechazarian; esto incrementa el riesgo de generar contenido inapropiado o peligroso y requiere filtros adicionales en produccion.
- Riesgo de alucinacion no cuantificado; los benchmarks declarados (MATH-500 en 0,326, GPQA Diamond en 0,419) indican un rendimiento moderado en razonamiento matematico y cientifico.
- La longitud de contexto no esta documentada, lo que impide garantizar el comportamiento en conversaciones o documentos largos.
- Soporte multilingue limitado a ingles, chino y ruso; no se declara soporte de castellano.
- Los resultados de benchmarks estan marcados como `verified: false` y proceden del propio autor, sin verificacion independiente.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y los datasets asociados pueden tener condiciones adicionales no detalladas en la informacion disponible.
- El repositorio ocupa 153,9 GB, lo que implica un coste de almacenamiento y descarga considerable si se quieren todas las cuantizaciones.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Inkling-2-Mini-26B-A3B-Abliterated-Unslop-v3-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Version sin cuantizar: https://huggingface.co/mr-andrey-isachenko/Tenet-26B-A3B-Inkling2-Unslop-v3
- GitHub tenet-lab: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- PyPI tenet-lab: https://pypi.org/project/tenet-lab/
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Systems Report (DOI): https://doi.org/10.5281/zenodo.24845085
- Website: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- Coleccion HF Tenet v3: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v3-strata-and-tier-aware-moe-lancet-h21-h22-6b095c687e525659415bd6f1
- Dataset SecGym-Eval: https://huggingface.co/datasets/tenet-lab/SecGym-Eval
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- Version v4 Compact 14B: https://huggingface.co/tenet-lab/Tenet-Inkling-2-Mini-14B-A3B-Compact-Terse-Unslop-v4-GGUF
