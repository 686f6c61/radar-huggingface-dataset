# mradermacher/NeuralExperiment-7b-MagicCoder-v7-GGUF

## Resumen

NeuralExperiment-7b-MagicCoder-v7-GGUF es la distribucion en formato GGUF del modelo Kukedlc/NeuralExperiment-7b-MagicCoder-v7, un ajuste fino orientado a generacion de codigo y matematicas construido sobre una base de 7.241.732.096 parametros. La publica mradermacher, un conocido cuantizador de la comunidad de Hugging Face que produce versiones estaticas e imatrix de modelos populares para su uso con llama.cpp y herramientas compatibles. El modelo original lo desarrolla Kukedlc, autor del ecosistema NeuralExperiment, y combina datos de instruccion de codigo y matematicas en ingles.

El interes practico de esta ficha radica en que la version GGUF permite ejecutar un modelo de 7B especializado en codigo en hardware de consumo, con cuantizaciones que van desde los 2,8 GB del Q2_K hasta los 14,6 GB del f16. Al estar basado en un transformer denso de 7B con licencia Apache 2.0, es desplegable en entornos locales y en produccion sin restricciones comerciales, lo que lo hace atractivo para asistentes de programacion autoalojados.

No se dispone de informacion publica sobre la longitud de contexto, la composicion exacta del dataset de entrenamiento ni resultados de benchmarks en la documentacion proporcionada, por lo que esos datos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (no se especifica la variante exacta en la informacion disponible) |
| Parametros totales | 7.241.732.096 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 (tambien disponibles quants imatrix en el repo i1-GGUF) |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (transformers como libreria declarada) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de aproximadamente 7.240 millones de parametros, resultado de un ajuste fino sobre una base no especificada en la informacion disponible. Los datasets declarados en la model card son microsoft/orca-math-word-problems-200k (problemas matematicos en lenguaje natural), ise-uiuc/Magicoder-Evol-Instruct-110K (instrucciones de codigo evolucionadas) y Vezora/Tested-22k-Python-Alpaca (instrucciones y respuestas de Python verificadas). Esta combinacion sugiere un entrenamiento orientado a instrucciones de programacion y razonamiento matematico, con enfasis en Python.

No se detalla en la informacion proporcionada el numero total de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF, DPO o similares. Tampoco se documentan innovaciones arquitectonicas especificas como atencion lineal o decodificacion especulativa. La version publicada por mradermacher es una cuantizacion estatica del modelo original, generada con el pipeline de conversion a GGUF (convert_type hf, output_tensor_quantised 1), sin modificaciones en los pesos mas alla de la cuantizacion.

## Capacidades

- Generacion de codigo en ingles, con especial enfasis en Python segun los datasets de entrenamiento declarados.
- Resolucion de problemas matematicos en lenguaje natural, apoyada por el dataset orca-math.
- Generacion de texto general e instrucciones de programacion.
- Razonamiento paso a paso en tareas de codigo y matematicas.
- No se documenta soporte de tool calling ni function calling en la informacion disponible.
- No se documenta soporte de agentes ni razonamiento multi-paso explicito.
- Capacidades multilingues limitadas al ingles segun el campo language de la model card.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Asistente de programacion autoalojado: el modelo puede generar y completar funciones en Python e integrarse en editores mediante llama.cpp u Ollama, aprovechando las cuantizaciones Q4_K_M (4,5 GB) para ejecucion en portatiles con GPU de consumo.
- Generacion de tests unitarios: dado un fragmento de codigo Python, el modelo puede proponer casos de prueba, apoyado por el entrenamiento en el dataset Tested-22k-Python-Alpaca.
- Resolucion de problemas matematicos en entornos educativos: el ajuste sobre orca-math-word-problems-200k lo hace adecuado para explicar pasos intermedios en problemas aritmeticos y algebraicos basicos.
- Automatizacion de documentacion tecnica: generacion de docstrings y comentarios de codigo en ingles a partir de firmas de funciones, en pipelines de CI/CD que invoquen el modelo via API local.
- Prototipado rapido en entornos con recursos limitados: el quant Q2_K (2,8 GB) permite ejecutar el modelo en GPUs con 4 GB de VRAM o incluso en CPU, util para pruebas de concepto sin infraestructura dedicada.
- Traduccion de pseudocodigo a Python: conversion de descripciones en lenguaje natural a implementaciones en Python, aprovechando la combinacion de instrucciones de codigo y matematicas del entrenamiento.
- Fine-tuning posterior: al estar bajo licencia Apache 2.0 y en formato GGUF, sirve como base para experimentos de ajuste o para comparar el efecto de la cuantizacion en tareas de codigo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3 GB con Q2_K, 4,5-5 GB con Q4_K_M, 6-6,5 GB con Q6_K y 8-9 GB con Q8_0, considerando overhead de contexto y cache KV.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 o superiores para cuantizaciones altas; A100 o H100 no son necesarias para un modelo de 7B.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas con 8 GB o mas para Q4_K_M y superiores; el Q2_K y Q3_K_S caben en GPUs de 4-6 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF; los quants imatrix estan en el repo i1-GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del hardware y de la cuantizacion elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| NeuralExperiment-7b-MagicCoder-v7-GGUF | 7,24 B | No disponible | Apache 2.0 | GGUF | Especializado en codigo y matematicas en ingles |
| Codellama-7B (Meta) | 7 B | 16k (variantes instruct) | Llama 2 Community | GGUF, safetensors | Base ampliamente usada, multilingue parcial |
| DeepSeek-Coder-6.7B | 6,7 B | 16k | DeepSeek License | GGUF, safetensors | Entrenado en 2T tokens de codigo, fuerte en benchmarks |
| Qwen2.5-Coder-7B | 7,6 B | 128k | Apache 2.0 | GGUF, safetensors | Contexto largo y soporte multilingue amplio |

La comparativa se basa en caracteristicas publicas de modelos de la misma categoria; no se dispone de datos de rendimiento comparativo del modelo NeuralExperiment frente a estas alternativas.

## Limitaciones y advertencias

- Solo soporta ingles segun la model card; el rendimiento en castellano u otros idiomas no esta garantizado.
- No se documenta la longitud de contexto, lo que dificulta planificar su uso en tareas con entradas largas.
- Riesgo de alucinacion en codigo y matematicas: al ser un ajuste fino de 7B sin benchmarks publicados, la fiabilidad en produccion debe validarse empiricamente.
- La cuantizacion introduce perdida de calidad, especialmente en Q2_K y Q3; se recomienda Q4_K_M o superior para uso serio.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base subyacente no se especifica, por lo que conviene verificar la procedencia de los pesos originales.
- El repo GGUF ocupa 63,9 GB por incluir todas las cuantizaciones; descargar solo el archivo necesario.
- La fecha de actualizacion del repo (2026-12-08) es posterior a la de creacion (2024-12-18); conviene revisar si hubo cambios en los quants.

## Enlaces

- Repo GGUF: https://huggingface.co/mradermacher/NeuralExperiment-7b-MagicCoder-v7-GGUF
- Modelo base: https://huggingface.co/Kukedlc/NeuralExperiment-7b-MagicCoder-v7
- Quants imatrix: https://huggingface.co/mradermacher/NeuralExperiment-7b-MagicCoder-v7-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#NeuralExperiment-7b-MagicCoder-v7-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Dataset orca-math: https://huggingface.co/datasets/microsoft/orca-math-word-problems-200k
- Dataset Magicoder-Evol-Instruct: https://huggingface.co/datasets/ise-uiuc/Magicoder-Evol-Instruct-110K
- Dataset Tested-22k-Python-Alpaca: https://huggingface.co/datasets/Vezora/Tested-22k-Python-Alpaca
