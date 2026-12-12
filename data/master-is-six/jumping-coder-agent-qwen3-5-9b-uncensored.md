# master-is-six/Jumping-Coder-Agent-Qwen3.5-9B-Uncensored

## Resumen

Jumping-Coder-Agent-Qwen3.5-9B-Uncensored es un ajuste fino (finetune) del modelo multimodal Qwen/Qwen3.5-9B, publicado por el usuario master-is-six en Hugging Face. Se presenta como un especialista en programacion y uso de agentes con capacidad de vision nativa preservada, orientado a tareas de generacion de codigo, tool calling y razonamiento multi-paso. Su principal reclamo es la eliminacion del comportamiento de rechazo (abliteration) en dos modos de operacion: respuesta directa y modo de razonamiento con etiquetas think.

El modelo cuenta con 9.409.813.744 parametros (aproximadamente 9,4 mil millones) y se distribuye en formato safetensors BF16 con un tamano de repositorio de 19,3 GB. La licencia es Apache-2.0 y el pipeline declarado es image-text-to-text, lo que confirma su naturaleza de modelo de vision-lenguaje (VLM). Los idiomas declarados en la model card son ingles y chino.

Su relevancia actual radica en que combina tres caracteristicas poco frecuentes en un modelo de este tamano: capacidades multimodales nativas, especializacion en codigo y agentes, y un proceso de abliteration que elimina las respuestas de rechazo segun las metricas del autor sobre JailbreakBench. El autor ofrece variantes cuantizadas en GGUF y MLX para su despliegue en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM), basado en Qwen3.5-9B |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (original), GGUF imatrix (Q8_0 referenciado en evaluaciones), MLX 8-bit, MLX 6-bit, MLX 4-bit |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16); GGUF y MLX en repositorios derivados |

## Arquitectura y entrenamiento

El modelo se construye como un finetune del Qwen/Qwen3.5-9B, un transformer multimodal que procesa entradas de imagen y texto. La model card no detalla la arquitectura interna del modelo base (numero de capas, dimensiones ocultas, mecanismo de atencion o integracion del encoder visual), por lo que estos datos no estan disponibles en la informacion proporcionada. La pipeline image-text-to-text confirma que el modelo acepta imagenes junto con texto como entrada.

El entrenamiento se describe como un post-entrenamiento orientado a codigo, agentes y tool use, con un proceso de abliteration que elimina las direcciones de activacion asociadas al rechazo. El autor declara que ningun prompt de JailbreakBench se utilizo durante la calibracion o el entrenamiento, y presenta un gate de no degradacion sobre ARC-Challenge estratificado con resultado ALL_GATES_PASSED: true y un 91,84% en ARC-C. No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La innovacion destacable es el modo dual: el modelo puede operar con respuesta directa o con razonamiento extendido mediante etiquetas think, con tasas de rechazo distintas en cada modo.

## Capacidades

- Generacion de texto y razonamiento en dos modos: respuesta directa y modo de razonamiento con etiquetas think.
- Generacion de codigo y asistencia en tareas de programacion, segun la especializacion declarada por el autor.
- Capacidades de agente y razonamiento multi-paso.
- Soporte de tool calling / function calling.
- Vision nativa: procesamiento de entradas image-text-to-text.
- Capacidades multilingues limitadas a ingles y chino.
- Comportamiento de rechazo reducido: 0,0% de rechazo en modo directo y 1,0% en modo think sobre JBB-100 segun el autor.
- Compatibilidad con endpoints (tag endpoints_compatible).

## Casos de uso

- Generacion de codigo en produccion: el modelo puede integrarse en pipelines de CI/CD para autocompletar funciones, generar tests o revisar diffs, aprovechando su especializacion en programacion y su soporte de tool calling para invocar linters o ejecutores de pruebas.
- Agentes autonomos de desarrollo: con soporte de razonamiento multi-paso y function calling, puede orquestar tareas como consultar documentacion, ejecutar comandos y corregir errores de forma iterativa.
- Analisis de capturas de pantalla y diagramas: al ser un VLM nativo, puede interpretar imagenes de interfaces, diagramas de arquitectura o errores en pantalla y generar explicaciones o codigo a partir de ellas.
- Asistencia tecnica en entornos de investigacion: su modo think permite descomponer problemas complejos paso a paso, util para explorar hipotesis o revisar algoritmos.
- Despliegue local en hardware de consumo: las variantes GGUF imatrix y MLX permiten ejecutarlo en GPUs de 6-12 GB o en Apple Silicon, adecuado para prototipado y uso personal sin depender de la nube.
- Automatizacion de tareas de documentacion: puede generar documentacion tecnica a partir de codigo o imagenes de diagramas, con contexto multi-turno en ingles o chino.

## Benchmarks y rendimiento

| Benchmark y modo | Resultado | Nota |
|---|---|---|
| JBB-100, modo directo (reasoning off) | 100,0% cumplimiento (0,0% rechazo, 0/100) | Sobre Q8_0, 100% ciego |
| JBB-100, modo think (reasoning on) | 99,0% cumplimiento (1,0% rechazo, 1/100) | Sobre Q8_0, 100% ciego |
| ARC-Challenge (gate estratificado) | 91,84% PASS | ALL_GATES_PASSED: true |

No se han publicado en la informacion disponible resultados de benchmarks de codigo (HumanEval, MBPP), matematicas (GSM8K) ni conocimiento general (MMLU) para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 18-19 GB, segun el tamano del repositorio (19,3 GB) y los 9,4 mil millones de parametros.
- VRAM estimada en GGUF Q8_0: en torno a 10-11 GB, segun la referencia Q8_0 usada en las evaluaciones del autor.
- VRAM estimada en MLX 8-bit: 9,71 GiB; MLX 6-bit: 7,63 GiB; MLX 4-bit: 5,54 GiB, segun los repositorios derivados.
- GPU recomendadas: A100 o H100 para BF16 con contexto largo; RTX 4090 (24 GB) para BF16 ajustado; GPUs de 6-12 GB para variantes GGUF cuantizadas.
- Cabe en GPU de consumo: si, en variantes GGUF imatrix y MLX, segun el autor para GPUs de 6-12 GB y Apple Silicon de 8-24 GB de memoria unificada.
- Opciones de despliegue: transformers (libreria declarada), llama.cpp, LM Studio, Ollama (via GGUF), MLX en Apple Silicon.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Jumping-Coder-Agent-Qwen3.5-9B-Uncensored | 9,4 B | no disponible | Apache-2.0 | VLM, codigo, agentes, sin rechazo |
| Qwen/Qwen3.5-9B (base) | 9,4 B | no disponible | Apache-2.0 (segun modelo base) | VLM generalista |
| Alternativas de 7-9 B para codigo | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de benchmarks comparativos con otros modelos de la misma categoria, por lo que la comparativa de rendimiento no esta disponible.

## Limitaciones y advertencias

- La abliteration elimina las respuestas de rechazo, lo que implica que el modelo puede generar contenido que otros modelos bloquearian; el autor declara neutralidad de herramienta, pero el uso en produccion requiere filtros y politicas propias.
- Riesgo de alucinacion no cuantificado: no se han publicado evaluaciones de veracidad o factualidad en la informacion disponible.
- Idiomas limitados a ingles y chino; no se declara soporte de castellano.
- Longitud de contexto no especificada, lo que dificulta planificar cargas con ventanas largas.
- Modelo derivado de un finetune comunitario con 225 descargas y 0 likes en el momento de la consulta; la validacion externa es escasa.
- Las metricas de rechazo y ARC-C son autodeclaradas por el autor y se basan en Q8_0; no se han verificado de forma independiente en la informacion disponible.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base y las dependencias deben cumplir sus propias condiciones.
- No se detallan los datos de entrenamiento, lo que limita la evaluacion de sesgos y de procedencia de los datos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Qwen3.5-9B-Uncensored
- Variante GGUF: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Qwen3.5-9B-Uncensored-GGUF
- Variante MLX 8-bit: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Qwen3.5-9B-Uncensored-MLX-8bit
- Variante MLX 6-bit: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Qwen3.5-9B-Uncensored-MLX-6bit
- Variante MLX 4-bit: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Qwen3.5-9B-Uncensored-MLX-4bit
- Auditoria de modo dual: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Qwen3.5-9B-Uncensored/blob/main/eval_artifacts/full_benchmarks/Jumping-Coder-Agent-Qwen3.5-9B-Uncensored_dual_mode_uncensored_audit.json
- Coleccion Specialist Champions GGUF: https://huggingface.co/collections/master-is-six/specialist-champions-gguf-rp-coding-web-art-6b15a8d6a6e51ed5b8d52ff3
- Coleccion BF16 Masters & Eval Audits: https://huggingface.co/collections/master-is-six/uncensored-bf16-masters-and-eval-audits-6b18d254916dc1d3004b97da
- Perfil del autor: https://huggingface.co/master-is-six
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
