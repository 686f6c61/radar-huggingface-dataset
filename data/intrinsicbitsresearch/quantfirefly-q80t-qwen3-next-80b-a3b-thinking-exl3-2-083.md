# IntrinsicBitsResearch/QuantFirefly-Q80T-Qwen3-Next-80B-A3B-Thinking-EXL3-2.083

## Resumen

QuantFirefly Q80T es una cuantizacion EXL3 (formato ExLlamaV3) del modelo Qwen/Qwen3-Next-80B-A3B-Thinking, publicada por IntrinsicBitsResearch. Se trata de un modelo de mezcla de expertos (MoE) orientado al razonamiento, con 80 mil millones de parametros totales y 3 mil millones activos por token, disenado para generar texto y cadenas de razonamiento extensas con una ventana de contexto de 262.144 tokens.

La ficha tecnica destaca porque reduce el peso de los expertos enrutados a 2,083 bits por peso (bpw) en tres particiones EXL3, dejando el checkpoint en 20,47 GiB de pesos, lo que permite ejecutar un modelo de 80B en una unica GPU RTX 4090 de 24 GiB con KV en 4 bits. Incluye un adaptador de salida de rango 16 en `head/` que debe cargarse junto a las tres particiones para reproducir el comportamiento del modelo base.

El checkpoint se publica como vista previa de razonamiento ("Thinking preview"): segun el autor, resolvio 1.094 de 1.441 preguntas en cuatro benchmarks con hasta 32.768 tokens generados por pregunta, frente a 1.133 del modelo BF16 original. La licencia Apache 2.0 y la compatibilidad con ExLlamaV3 lo hacen relevante para despliegues locales en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer; cuantizacion EXL3 (ExLlamaV3) |
| Parametros totales | 80B |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | 262.144 tokens (incluye entrada y salida) |
| Tipos de cuantizacion | EXL3, 2,083 bpw en expertos enrutados; KV cache en 4 bits |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (EXL3 de ExLlamaV3), con adaptador de salida rank-16 en `head/`; repo de 121,3 GB con todos los releases |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del Qwen3-Next-80B-A3B-Thinking: una mezcla de expertos con 80B parametros totales y 3B activos por token. La cuantizacion EXL3 reduce los expertos enrutados a 2,083 bpw, de modo que los pesos ocupan 20,47 GiB. La KV cache se cuantiza a 4 bits para sostener una ventana de 262.144 tokens en 24 GiB de VRAM. Se requiere cargar las tres particiones EXL3 junto al adaptador de salida rank-16 ubicado en `head/`; el demo incluido automatiza esa carga.

No se dispone de informacion detallada sobre los datos de entrenamiento, el proceso de alineamiento (RLHF/DPO) ni innovaciones de atencion o decodificacion especulativa del modelo base en la informacion proporcionada. El autor indica que el checkpoint es una vista previa de razonamiento, con una evaluacion sobre cuatro benchmarks y un presupuesto de hasta 32.768 tokens generados por pregunta.

## Capacidades

- Generacion de texto y modo razonamiento con cadenas extensas (etiquetas think).
- Resolucion de problemas de matematicas, logica y conocimiento general (evaluado en cuatro benchmarks, sin detalle por categoria).
- Ventana de contexto de 262.144 tokens, adecuada para documentos largos y conversaciones multi-turno extensas.
- Generacion de codigo: no hay evaluacion especifica publicada en la informacion disponible.
- Tool calling y uso de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; los idiomas soportados no estan documentados.
- Capacidades de vision o audio: no disponibles (modelo solo de texto).
- Requiere entorno con ExLlamaV3 1.7.0, PyTorch 2.9.0, CUDA 12.8, Transformers 4.57.6 y safetensors 0.8.0.

## Casos de uso

- Razonamiento matematico local en una sola GPU: el modelo puede resolver problemas de matematicas paso a paso con cadenas de hasta 32.768 tokens, lo que permite verificaciones extensas sin depender de la nube.
- Analisis de documentos largos: con 262.144 tokens de contexto, se puede introducir un informe o un repositorio completo y pedir extracciones, resumenes o comparaciones entre secciones en una sola pasada.
- Asistente de razonamiento para desarrolladores: integrado via ExLlamaV3 en un script local, puede analizar trazas de error y proponer hipotesis de depuracion, aprovechando el modo thinking para descartar causas.
- Investigacion sobre cuantizacion y degradacion: es un caso de estudio para medir el impacto de EXL3 a 2,083 bpw frente al modelo BF16, dado que el autor publica conteos comparativos (1.094 frente a 1.133 aciertos).
- Evaluacion de despliegue en hardware de consumo: el checkpoint cabe en una RTX 4090 de 24 GiB, por lo que sirve para validar si un MoE de 80B con 3B activos cumple requisitos de latencia y calidad en estaciones de trabajo sin GPUs de centro de datos.
- Generacion de explicaciones auditables: el modo de razonamiento emite la cadena de pensamiento, lo que facilita revisar como llega a una respuesta en entornos de educacion o analisis tecnico.
- Prototipado de pipelines de texto con presupuesto de memoria fijo: la combinacion de 20,47 GiB de pesos y KV en 4 bits permite planificar el despliegue con memoria acotada.

## Benchmarks y rendimiento

| Evaluacion | Q80T (EXL3 2,083 bpw) | Qwen3-Next-80B-A3B-Thinking BF16 |
|---|---|---|
| Aciertos agregados en 4 benchmarks (hasta 32.768 tokens/pregunta) | 1.094 / 1.441 | 1.133 / 1.441 |

No se han publicado resultados desglosados por benchmark (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 20,47 GiB de pesos EXL3 mas la KV cache en 4 bits para 262.144 tokens, dentro del limite de 24 GiB de una RTX 4090, segun la configuracion probada por el autor.
- GPU recomendadas: RTX 4090 de 24 GiB (configuracion verificada). No hay datos publicados para A100, H100 u otras GPUs.
- Cabe en GPU de consumo: si, en RTX 4090 de 24 GiB con la configuracion indicada.
- Opciones de despliegue: ExLlamaV3 1.7.0 (motor recomendado para este checkpoint); el autor promociona QuantAll Runtime para servir una API de chat local. No se documentan soporte de vLLM, llama.cpp, Ollama ni TGI.
- Entorno verificado: Linux, Python 3.12, PyTorch 2.9.0 con CUDA 12.8, Transformers 4.57.6, safetensors 0.8.0.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QuantFirefly Q80T (este) | 80B totales / 3B activos, EXL3 2,083 bpw | 262.144 | 1.094/1.441 en evaluacion propia | Apache 2.0 | Hugging Face, repo de 121,3 GB |
| Qwen3-Next-80B-A3B-Thinking (BF16) | 80B totales / 3B activos | no disponible | 1.133/1.441 en la misma evaluacion | Apache 2.0 | Hugging Face |
| QuantFirefly Q80 Instruct (EXL3 2,000) | 80B totales / 3B activos | no disponible | no disponible | Apache 2.0 | Hugging Face |
| QuantFirefly Q30S (Muse-Glimmer-1.5-30B, EXL3 4,00) | 30B | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Es una vista previa de razonamiento y pierde calidad frente al BF16 original: 1.094 frente a 1.133 aciertos en la evaluacion del autor.
- Obliga a cargar el adaptador de salida rank-16 de `head/` junto a las tres particiones EXL3; omitirlo invalida el comportamiento esperado.
- Depende de ExLlamaV3 1.7.0 y de versiones concretas de PyTorch, CUDA y Transformers; otras combinaciones no estan verificadas.
- Riesgo de alucinacion inherente a los modelos de razonamiento con generaciones de hasta 32.768 tokens: una cadena de pensamiento larga no garantiza correccion.
- No hay informacion publicada sobre sesgos, idiomas soportados ni evaluaciones de seguridad.
- La cuantizacion a 2,083 bpw solo afecta a los expertos enrutados segun la model card; el resto de componente puede tener otro tratamiento.
- No se documenta soporte para tool calling, agentes ni integracion con vLLM, llama.cpp u Ollama.
- Para uso comercial aplica la licencia Apache 2.0 del modelo base; no se indican restricciones adicionales del autor de la cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/IntrinsicBitsResearch/QuantFirefly-Q80T-Qwen3-Next-80B-A3B-Thinking-EXL3-2.083
- Modelo base: https://huggingface.co/Qwen/Qwen3-Next-80B-A3B-Thinking
- Pesos: https://huggingface.co/IntrinsicBitsResearch/QuantFirefly-Q80T-Qwen3-Next-80B-A3B-Thinking-EXL3-2.083/tree/main/release/Q80T-RFT4-CE
- Web QuantFirefly: https://kelvinfkr.github.io/IntrinsicBitsResearch-QuantFirefly/
- Informe tecnico: https://kelvinfkr.github.io/IntrinsicBitsResearch-QuantFirefly/report.pdf?v=1219
- QuantAll Runtime (EN): https://kelvinfkr.github.io/IntrinsicBitsResearch-QuantAll-Runtime/?lang=en#quickstart
- QuantAll Runtime (ZH): https://kelvinfkr.github.io/IntrinsicBitsResearch-QuantAll-Runtime/?lang=zh#quickstart
- QuantAll Runtime: https://kelvinfkr.github.io/IntrinsicBitsResearch-QuantAll-Runtime/
- QuantFirefly Q30S: https://huggingface.co/IntrinsicBitsResearch/QuantFirefly-Muse-Glimmer-1.5-30B-EXL3-4.00-eb6
- Serie QuantFirefly: https://huggingface.co/IntrinsicBitsResearch/QuantFirefly
- Checkpoint alternativo 80B Instruct: https://huggingface.co/IntrinsicBitsResearch/QuantFirefly-Q80-Qwen3-Next-80B-A3B-Instruct-EXL3-2.000
- Licencia Apache 2.0: https://huggingface.co/Qwen/Qwen3-Next-80B-A3B-Thinking/blob/main/LICENSE
