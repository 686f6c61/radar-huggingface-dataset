# nabshah/Muse-Glimmer-1.5-30B-MLX-11.2G-QAD

## Resumen

Muse-Glimmer-1.5-30B-MLX-11.2G-QAD es una cuantizacion mixta de precision en formato nativo MLX, generada por el usuario nabshah, del modelo base `meta-models/Muse-Glimmer-1.5-30B`. Emplea una tecnica de destilacion consciente de cuantizacion (QAD, Quantization-Aware Distillation) para reducir el peso del modelo a 11,17 GiB (12,00 GB), entre 5 y 7 GiB menos que las build estandar de 4 bits en MLX (16,2-18,2 GiB).

El objetivo practico de esta version es hacer viable la inferencia local de un modelo de aproximadamente 27,7B parametros de columna vertebral de texto en Macs Apple Silicon con 16-24 GB de RAM unificada, usando los kernels Metal nativos de MLX sin la sobrecarga de conversion a `llama.cpp`. El autor reporta un KLD de 0,23309 frente al maestro en BF16, un 35,6% inferior al de cuantizaciones MLX por debajo de 10 GiB como PokeBench oQe-9.2G.

Su relevancia radica en que las etiquetas del repositorio lo orientan a razonamiento, generacion de codigo y uso de herramientas (tool use), lo que convierte esta build en una opcion para desarrolladores que necesitan capacidades de agente o codigo en equipos de sobremesa personal, sin GPU dedicada NVIDIA. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | aproximadamente 27,7B en la columna vertebral de texto (segun la model card); cifra del recuento de parametros sin verificar |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | mezcla de precision mixta orientada a QAD, con etiqueta de 4 bits; el repo indica aproximadamente 11,17 GiB en formato MLX |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato nativo MLX (libreria `mlx`) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura del modelo base: no se especifica si es transformer denso, MoE o hibrido, ni el numero de capas, dimensiones de atencion o mecanismo de attention. Tampoco se aporta informacion sobre el corpus de entrenamiento, el numero de tokens, ni si hubo etapas de RLHF o DPO.

Lo que si documenta la model card es que este repositorio es una cuantizacion realizada mediante Quantization-Aware Distillation (QAD) sobre el checkpoint BF16 de `meta-models/Muse-Glimmer-1.5-30B`. La cuantizacion es de precision mixta y produce un unico fichero de pesos de aproximadamente 11,17 GiB. El autor reporta incluir el `generation_config.json` con los dos tokens EOS de Muse-Glimmer (identificadores 200001 y 200008) para un cierre de turno limpio en `mlx-lm`. Como referencia complementaria, la model card cita una build GGUF mas pequena del mismo autor (`nabshah/Muse-Glimmer-1.5-30B-GGUF-8.2G-MCKP-QAD`) de 8,15 GiB con un 90,0% de acierto (27/30) en AIME 2026, pero no aporta detalles tecnicos del entrenamiento del modelo base.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`).
- Razonamiento, segun las etiquetas del repositorio (`reasoning`).
- Generacion de codigo, segun las etiquetas del repositorio (`coding`).
- Uso de herramientas (function calling), segun las etiquetas del repositorio (`tool-use`).
- Capacidades multilingues: no disponible (no se declaran idiomas soportados).
- Capacidad de vision o audio: no disponible.
- Modo de pensamiento explicito: no disponible.

## Casos de uso

- Asistentes de codigo en local en Mac Apple Silicon: la build cabe en 16-24 GB de RAM unificada gracias a sus 11,17 GiB y las etiquetas `coding` y `tool-use`, lo que permite integrarla en flujos de autocompletado o generacion de parches en editores sin depender de la nube.
- Agentes con uso de herramientas en portatil: el soporte de `tool-use` y la ventana de contexto no especificada pero respaldada por un backbone de ~27,7B parametros permite encadenar llamadas a APIs locales, ejecucion de comandos y razonamiento multi-paso en un entorno de desarrollo personal.
- Prototipado de pipelines de razonamiento antes de desplegar en GPU: al mantener el checkpoint en formato MLX nativo, se puede validar en Mac el comportamiento de un modelo grande antes de mover el mismo modelo base a servidores con NVIDIA.
- Analisis y resumen de documentos largos moderados: si el modelo base soporta contextos extendidos (dato no especificado en esta ficha), la build puede usarse para resumir y responder preguntas sobre contratos o informes tecnicos en escritorio.
- Evaluacion comparativa de cuantizaciones: investigadores que estudian el impacto de QAD sobre modelos grandes pueden usar esta build junto con las metricas publicadas (KLD, Top-1 Agreement, PPL) como referencia reproducible para comparar su propio metodo de cuantizacion.
- Generacion de codigo en pipelines de CI/CD en entornos locales: por su tamano, puede levantarse como servidor MLX dentro de un runner con memoria unificada, generando tests o revisando diffs sin depender de servicios externos.
- Aprendizaje y educacion: al estar bajo Apache 2.0 y caber en hardware consumer, es util para demostraciones docentes de los efectos de la cuantizacion en la fidelidad de un modelo grande.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados), medidos sobre WikiText-2 con contexto de 512 tokens en modo full-vocab exacto:

| Metrica | Valor | Referencia |
|---|---|---|
| Forward KLD vs BF16 (menor es mejor) | 0,23309 | Un 35,6% inferior que PokeBench oQe-9.2G-MLX (0,36214) |
| Top-1 Agreement (%) | 83,10% | Precisado en la model card; no se indica la metrica del comparador para este dato |
| Perplexity en WikiText-2 | 9,7158 | Maestro BF16: 7,9477 |

La model card menciona ademas que la build GGUF hermana obtiene 27/30 (90,0%) en AIME 2026, pero no se publican en este repositorio resultados del modelo base ni de esta build concreta en tareas de razonamiento, codigo o matemeticas (MMLU, HumanEval, GSM8K, etc.).

## Requisitos de hardware

- VRAM/RAM unificada: aproximadamente 11,17 GiB solo para los pesos; la model card indica que la build esta pensada para Macs Apple Silicon con 16-24 GB de RAM unificada.
- GPU compatibles: exclusivamente Apple Silicon (M-series), ya que la libreria es `mlx` y los kernels son Metal nativos. No es una build para GPU NVIDIA o AMD.
- Cabe en GPU consumer: si, en Macs con 16 GB o mas de memoria unificada; en Macs de 16 GB conviene dejar margen para KV y sistema operativo (el autor sugiere su build GGUF de 8,15 GiB para esos casos).
- Opciones de despliegue: `mlx-lm` (libreria nativa indicada). No se anuncia soporte formal para vLLM ni Ollama; llama.cpp solo aplicaria a la build GGUF hermana, no a este repositorio.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad vs BF16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-MLX-11.2G-QAD | aproximadamente 27,7B (base) | no disponible | KLD 0,23309; Top-1 83,10% | Apache 2.0 | Hugging Face (MLX) |
| Muse-Glimmer-1.5-30B-GGUF-8.2G-MCKP-QAD | aproximadamente 27,7B (base) | no disponible | no disponible en esta ficha; 27/30 en AIME 2026 segun el autor | Apache 2.0 | Hugging Face (GGUF, mismo autor) |
| PokeBench oQe-9.2G-MLX | no disponible | no disponible | KLD 0,36214 (peor) | no disponible | Hugging Face |
| Builds MLX 4 bits estandar del mismo base | aproximadamente 27,7B (base) | no disponible | no disponible | Apache 2.0 (base) | Hugging Face (16,2-18,2 GiB) |

La comparativa se limita a las alternativas citadas en la model card; no se dispone de datos de otros modelos de tamano equivalente para comparar rendimiento en razonamiento o codigo.

## Limitaciones y advertencias

- Los resultados de benchmarks estan declarados por el autor y marcados como no verificados en el `model-index`.
- No se publican datos de la arquitectura del modelo base ni de su corpus de entrenamiento, lo que complica evaluar sesgos o comportamiento fuera de generacion de texto.
- Riesgo de alucinacion: no cuantificado; al ser una cuantizacion, la fidelidad cae respecto al maestro BF16 (PPL 9,7158 frente a 7,9477).
- La cuantizacion mixta QAD no tiene evaluacion publica en tareas agenticas ni de codigo en esta ficha; las etiquetas `tool-use` y `coding` provienen del modelo base, no de resultados medidos en esta build.
- Idiomas soportados no declarados: no se garantiza cobertura multilingue.
- La build requiere Apple Silicon y `mlx-lm`; no es portable a servidores con GPU dedicada sin otro formato.
- Licencia Apache 2.0: permite uso comercial siempre que se cumplan las obligaciones de atribucion y distribucion del aviso de licencia. No se ofrecen clausulas adicionales especificas para esta cuantizacion.
- En Macs de 16 GB de RAM unificada conviene medir el margen para KV cache; el propio autor recomienda su build GGUF de 8,15 GiB en ese escenario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nabshah/Muse-Glimmer-1.5-30B-MLX-11.2G-QAD
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Build GGUF hermana (8,15 GiB): https://huggingface.co/nabshah/Muse-Glimmer-1.5-30B-GGUF-8.2G-MCKP-QAD
- Dataset de evaluacion: https://huggingface.co/datasets/Salesforce/wikitext
