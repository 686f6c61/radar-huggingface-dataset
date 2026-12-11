# mradermacher/NeuralExperiment-7b-MagicCoder-v6-GGUF

## Resumen

NeuralExperiment-7b-MagicCoder-v6-GGUF es la distribucion en formato GGUF del modelo Kukedlc/NeuralExperiment-7b-MagicCoder-v6, un modelo de lenguaje de 7.241.732.096 parametros (aproximadamente 7,24 mil millones) orientado a generacion de codigo y matematicas. La cuantizacion la realiza mradermacher, un conocido creador de versiones GGUF de modelos abiertos, y esta pensada para su uso con llama.cpp y herramientas compatibles como Ollama o LM Studio.

El modelo base fue afinado por Kukedlc a partir de un modelo de 7B (la model card no especifica el modelo fundacional exacto) utilizando tres conjuntos de datos: microsoft/orca-math-word-problems-200k para matematicas, ise-uiuc/Magicoder-Evol-Instruct-110K para instrucciones de codigo y Vezora/Tested-22k-Python-Alpaca para Python. El resultado es un modelo especializado en tareas de programacion y razonamiento matematico, con licencia Apache 2.0.

Esta version GGUF es relevante porque permite ejecutar un modelo de 7B especializado en codigo en hardware de consumo, con cuantizaciones que van desde 2,8 GB (Q2_K) hasta 14,6 GB (f16). El repo acumula 123 descargas y no tiene likes, lo que sugiere un uso limitado pero funcional dentro del ecosistema de modelos cuantizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalle no disponible) |
| Parametros totales | 7.241.732.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (tambien safetensors en el modelo base) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de que es un transformer de 7B. No se especifica el modelo fundacional, el numero de capas, la dimension oculta ni el mecanismo de atencion. Tampoco se indica si se aplicaron tecnicas de RLHF, DPO o SFT mas alla del ajuste supervisado implicito en los datasets de instrucciones.

El entrenamiento del modelo base se apoya en tres datasets: microsoft/orca-math-word-problems-200k (problemas matematicos en lenguaje natural), ise-uiuc/Magicoder-Evol-Instruct-110K (instrucciones de codigo evolucionadas) y Vezora/Tested-22k-Python-Alpaca (ejemplos de Python verificados). No se dispone de informacion sobre el numero total de tokens de entrenamiento ni sobre la composicion exacta del dataset final. La cuantizacion GGUF realizada por mradermacher es estatica (quantize_version 2) y no incluye variantes imatrix en este repositorio; las versiones ponderadas estan en un repositorio separado (i1-GGUF).

## Capacidades

- Generacion de codigo en multiples lenguajes, con especial enfasis en Python gracias al dataset Tested-22k-Python-Alpaca.
- Razonamiento matematico y resolucion de problemas aritmeticos y algebraicos (entrenado con orca-math-word-problems-200k).
- Generacion de texto general e instrucciones en ingles.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explicito.
- Capacidades multilingues limitadas al ingles segun la model card.
- No se documenta modo thinking, vision ni audio.

## Casos de uso

- Asistente de programacion en local: el modelo puede generar fragmentos de codigo Python y explicar su funcionamiento, ejecutable en un portatil con GPU de 8 GB usando Q4_K_M (4,5 GB).
- Resolucion de problemas matematicos paso a paso: adecuado para tutoria automatizada de algebra y aritmetica gracias al entrenamiento con orca-math.
- Generacion de tests unitarios: puede producir casos de prueba a partir de funciones Python existentes, util en pipelines de CI/CD.
- Documentacion de codigo: generacion de docstrings y comentarios en ingles para bases de codigo existentes.
- Prototipado rapido en entornos sin conexion: al ser GGUF, se puede desplegar con llama.cpp en maquinas sin acceso a APIs externas.
- Educacion y aprendizaje: explicacion de conceptos de programacion y matematicas en ingles para estudiantes.
- Automatizacion de tareas de refactorizacion sencilla: sugerencias de mejora de codigo Python en editores integrados con Ollama o LM Studio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 3 GB (Q2_K, 2,8 GB) y 16 GB (f16, 14,6 GB), mas overhead de contexto.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 para cuantizaciones altas; A100 o H100 no son necesarias para un 7B.
- Cabe en GPU de consumo: si, desde GPUs de 6-8 GB con cuantizaciones Q4_K_S o Q4_K_M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| NeuralExperiment-7b-MagicCoder-v6-GGUF | 7,24B | no disponible | Apache 2.0 | GGUF | Especializado en codigo y matematicas, solo ingles |
| CodeLlama-7B | 7B | 16k (variantes) | Llama 2 custom | safetensors, GGUF | Modelo de codigo de Meta, multilingue en codigo |
| DeepSeek-Coder-6.7B | 6,7B | 16k | DeepSeek license | safetensors, GGUF | Fuerte en codigo, requiere licencia especifica |
| Qwen2.5-Coder-7B | 7,6B | 128k | Apache 2.0 | safetensors, GGUF | Contexto largo, multilingue, benchmarks publicos |

## Limitaciones y advertencias

- Solo soporta ingles; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- No se dispone de informacion sobre la longitud de contexto, lo que impide planificar tareas que requieran ventanas largas.
- Riesgo de alucinacion en codigo y matematicas: al ser un modelo de 7B afinado sobre datasets especificos, puede generar APIs inexistentes o resultados aritmeticos incorrectos.
- No se documentan sesgos conocidos, pero al entrenarse solo con datos en ingles puede reflejar sesgos culturales y linguisticos de esos datasets.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base no documenta los terminos del modelo fundacional subyacente, lo que introduce incertidumbre legal.
- Las cuantizaciones Q2_K y Q3_K_M degradan la calidad de forma notable; para produccion se recomienda Q4_K_M o superior.
- El repo tiene 0 likes y 123 descargas, lo que indica poca validacion por parte de la comunidad.
- No hay garantias de soporte ni mantenimiento por parte del autor de la cuantizacion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/NeuralExperiment-7b-MagicCoder-v6-GGUF
- Modelo base: https://huggingface.co/Kukedlc/NeuralExperiment-7b-MagicCoder-v6
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/NeuralExperiment-7b-MagicCoder-v6-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#NeuralExperiment-7b-MagicCoder-v6-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Dataset orca-math: https://huggingface.co/datasets/microsoft/orca-math-word-problems-200k
- Dataset Magicoder-Evol-Instruct: https://huggingface.co/datasets/ise-uiuc/Magicoder-Evol-Instruct-110K
- Dataset Tested-22k-Python-Alpaca: https://huggingface.co/datasets/Vezora/Tested-22k-Python-Alpaca
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
