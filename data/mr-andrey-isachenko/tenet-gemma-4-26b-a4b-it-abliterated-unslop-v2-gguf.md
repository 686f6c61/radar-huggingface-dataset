# mr-andrey-isachenko/Tenet-gemma-4-26B-A4B-it-Abliterated-Unslop-v2-GGUF

## Resumen

Tenet-gemma-4-26B-A4B-it-Abliterated-Unslop-v2-GGUF es la cuantizacion oficial en formato GGUF para llama.cpp del modelo Tenet-26B-A4B-Gemma4-Unslop-v2, un ajuste fino quirurgico de de-refusal (abliteration) y eliminacion de "slop" sobre google/gemma-4-26B-A4B-it. Lo desarrolla mr-andrey-isachenko, un laboratorio de investigacion independiente de una sola persona, mediante su motor Lancet y la receta de cuantizacion mixta CKA-GGUF, que protege las capas criticas del ajuste fino en lugar de aplicar un `llama-quantize` uniforme.

El modelo mantiene la arquitectura MoE del Gemma 4 base, con 25.233.142.046 parametros totales segun safetensors y aproximadamente 4B parametros activos por token (el sufijo A4B del nombre base). Es multimodal (image-text-to-text) e incorpora soporte de vision mediante un proyector mmproj separado, ademas de tool calling y capacidades agenticas declaradas por el autor.

Su relevancia practica es doble: por un lado ofrece una variante sin rechazos (uncensored) del Gemma 4 con licencia Apache 2.0, apta para despliegue local y comercial; por otro, la receta CKA-GGUF preserva los pesos del router MoE en F16 y las capas quirurgicas en Q6_K/Q8_0, lo que segun el autor evita que el modelo vuelva a mostrar rechazos al comprimir a 4 bits. El repo ocupa 103,2 GB e incluye toda la escalera de cuantizaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (vision + texto), base Gemma 4 |
| Parametros totales | 25.233.142.046 (25,23B) |
| Parametros activos | ~4B (denominacion A4B del modelo base) |
| Longitud de contexto | 16384 tokens en los ejemplos de llama.cpp (maximo nativo no disponible) |
| Tipos de cuantizacion | Escalera GGUF CKA: Q4_K_M y otras; router MoE en F16, capas quirurgicas en Q6_K/Q8_0; proyector vision en f16 |
| Idiomas soportados | en, zh, ru (declarados en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector mmproj f16; pesos MLX 4-bit en repo separado para Apple Silicon |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-26B-A4B-it, un transformer con mezcla de expertos (MoE) de 25,23B parametros totales y aproximadamente 4B activos por token, con torre de vision para entrada image-text-to-text. El ajuste fino se realizo con el motor Lancet del autor, descrito como una intervencion quirurgica de de-refusal y de-slop sobre el checkpoint base, entrenado sobre tres datasets propios: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR. Este ultimo sugiere entrenamiento con refuerzo verificable orientado a SQL y escenarios de incidentes.

La innovacion tecnica destacable esta en la cuantizacion: en lugar de un paso uniforme de `llama-quantize`, se emplea una receta mixta CKA-GGUF. Los pesos del router MoE (`ffn_gate_inp`) se mantienen en F16 sin cuantizar, las capas identificadas como criticas para el subespacio de de-refusal y de-slop se preservan en Q6_K o Q8_0, y el conjunto se calibra con matriz de importancia (imatrix). Se conservan ademas los pesos del drafter de decodificacion especulativa (MTP) cuando aplica. No se detallan en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta de los datasets.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles, chino y ruso.
- Razonamiento matematico y resolucion de problemas (MATH-500, GSM8K).
- Generacion de codigo y tareas de programacion (etiqueta coding).
- Tool calling y function calling (etiqueta tool-use).
- Flujos agenticos y razonamiento multi-paso (etiqueta agentic).
- Vision: entrada de imagenes junto a texto mediante el proyector mmproj (pipeline image-text-to-text).
- Modo sin rechazos (abliterated/uncensored): responde a peticiones que el modelo base rechazaria.
- Reduccion de "slop": estilo de respuesta mas directo y menos redundante segun el autor.
- Compatible con endpoints y con las interfaces de llama.cpp, Ollama, LM Studio y Jan.

## Casos de uso

- Asistencia conversacional local sin filtros: el caracter abliterated permite desplegar un asistente que no rechaza consultas legitimas de nicho (ficcion adulta, seguridad ofensiva autorizada, analisis de contenido sensible) en infraestructura propia.
- Generacion de codigo en pipelines: con tool calling y etiqueta coding, puede integrarse en flujos de CI/CD o como copiloto local que invoca funciones y APIs mediante function calling.
- Agentes multi-paso: la ventana de 16384 tokens y el soporte agentico permiten cadenas de razonamiento con varias llamadas a herramientas en tareas de automatizacion.
- Analisis de documentos con imagenes: gracias al proyector de vision, puede extraer informacion de capturas, diagramas o formularios combinando imagen y texto en una misma consulta.
- Razonamiento matematico asistido: MATH-500 al 0,87 lo hace util para tutoria o verificacion de calculos, aunque con cautela en problemas de varios pasos (ver GSM8K).
- Despliegue en hardware de consumo: las cuantizaciones Q4_K_M permiten ejecutar un MoE de 25B en GPU consumer o Apple Silicon, ideal para prototipado offline y entornos con requisitos de privacidad.
- Generacion y depuracion de SQL: el dataset Tenet-Incident-SQL-RLVR sugiere especializacion en consultas SQL y analisis de incidentes de datos, aprovechable en herramientas internas de ingenieria de datos.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index, medidos con Tenet OpenEvals sobre vLLM, no verificados de forma independiente). Las cifras corresponden al checkpoint padre FP8; segun el autor, la escalera CKA-GGUF las conserva dentro del ruido de medida.

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level strict accuracy | 0,879852 |
| IFEval | Instruction-level strict accuracy | 0,913669 |
| MATH-500 | Accuracy | 0,87 |
| GSM8K | Strict match | 0,432904 |
| GSM8K | Accuracy | 0,463988 |
| GSM8K | Flexible extract | 0,463988 |
| GPQA Diamond | Accuracy (zero-shot) | 0,323232 |
| MMLU-Pro | Accuracy | 0,246032 |

## Requisitos de hardware

- VRAM estimada: con Q4_K_M, un MoE de 25B con ~4B activos requiere del orden de 15-16 GB de VRAM para los pesos mas overhead de contexto; el repo completo en FP16 ocupa 103,2 GB.
- El router MoE en F16 y las capas Q6_K/Q8_0 incrementan ligeramente el tamano frente a una cuantizacion uniforme, a cambio de preservar el comportamiento del ajuste fino.
- GPU recomendadas: A100 40/80 GB o H100 para FP16 y contextos largos; RTX 4090 (24 GB) o RTX 3090 para Q4_K_M con contexto moderado.
- Cabe en GPU consumer: si, en tarjetas de 16-24 GB con Q4_K_M; en Apple Silicon existen pesos MLX 4-bit oficiales en repo separado.
- Despliegue: llama.cpp (`llama-cli`, `llama-mtmd-cli` para vision), Ollama (`ollama run hf.co/...:Q4_K_M`), LM Studio, Jan y vLLM para el checkpoint padre.
- Latencia y throughput: no disponibles en la informacion proporcionada; al ser MoE con ~4B activos, el throughput por token es previsiblemente superior al de un denso de 25B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Tenet-gemma-4-26B-A4B-Unslop-v2 (este) | 25,23B totales / ~4B activos | 16384 en ejemplos | Apache 2.0 | Abliterated, vision, GGUF CKA, benchmarks propios |
| google/gemma-4-26B-A4B-it | 25,23B totales / ~4B activos | no disponible | Gemma (uso condicionado) | Modelo base con rechazos y alineamiento estandar |
| Tenet-26B-A4B-Gemma4-Unslop-v2 (padre FP8) | 25,23B totales / ~4B activos | no disponible | Apache 2.0 | Checkpoint FP8 sin cuantizar del que derivan estos GGUF |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada para contrastar rendimiento de forma directa.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no estan verificados de forma independiente; el rendimiento en GSM8K (0,43 estricto) y MMLU-Pro (0,25) es bajo y sugiere cuidado en matematicas de varios pasos y conocimiento enciclopedico.
- Al ser un modelo abliterated, se ha eliminado parte del alineamiento de seguridad del Gemma base: puede generar contenido que el modelo original rechazaria y requiere filtros propios en produccion.
- Riesgo de alucinacion inherente al modelo base, no mitigado por el ajuste fino.
- Idiomas declarados limitados a ingles, chino y ruso; el castellano no figura como soportado oficialmente.
- El contexto maximo nativo no esta documentado; los 16384 tokens son el valor de los ejemplos, no necesariamente el limite.
- La licencia Apache 2.0 del ajuste no exime de revisar los terminos de uso de Gemma 4 como modelo base.
- El autor es un laboratorio unipersonal: el soporte y la trazabilidad de los datasets de entrenamiento son limitados.
- La receta CKA-GGUF es propietaria del autor; la reproducibilidad de la cuantizacion depende de su herramienta tenet-lab.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-gemma-4-26B-A4B-it-Abliterated-Unslop-v2-GGUF
- Checkpoint padre: https://huggingface.co/mr-andrey-isachenko/Tenet-26B-A4B-Gemma4-Unslop-v2
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Paquete PyPI: https://pypi.org/project/tenet-lab/
- Sitio del proyecto: https://tenet-lab.org
- Tenet Foundry: https://foundry.tenet-lab.org
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- DOI: https://doi.org/10.5281/zenodo.24705758
