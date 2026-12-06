# mr-andrey-isachenko/Tenet-GLM-4.5-Air-106B-A12B-Abliterated-Unslop-v3-GGUF

## Resumen

Tenet-GLM-4.5-Air-106B-A12B-Abliterated-Unslop-v3-GGUF es una cuantizacion GGUF oficial del fine-tune Tenet-106B-A12B-GLM4.5-Unslop-v3, construido sobre el modelo base zai-org/GLM-4.5-Air de Z.ai. El autor, mr-andrey-isachenko, lo presenta como un ajuste quirurgico de "de-refusal" y "de-slop" realizado con su motor Lancet, orientado a eliminar rechazos excesivos y respuestas genericas sin destruir las capacidades de razonamiento, codigo y uso de herramientas del modelo original.

Arquitectura Mixture-of-Experts con 110.468.824.832 parametros totales y 12B activos (designacion A12B), pensada para despliegue en llama.cpp, Ollama, LM Studio y Jan. El modelo conserva las etiquetas think del modelo base, soporte de tool calling, capacidades agenticas y decodificacion especulativa mediante MTP (multi-token prediction).

La relevancia actual radica en que ofrece una alternativa sin censura con licencia Apache 2.0 y una receta de cuantizacion mixta protegida por CKA que preserva el router MoE en F16 y las capas quirurgicas en Q6_K/Q8_0, evitando la degradacion tipica de las cuantizaciones uniformes a 4 bits. El repositorio acumula 14.805 descargas en pocos dias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture-of-Experts) con MTP y decodificacion especulativa |
| Parametros totales | 110.468.824.832 (~110B) |
| Parametros activos | 12B (A12B) |
| Longitud de contexto | no disponible (el ejemplo de llama-cli usa `-c 16384`) |
| Tipos de cuantizacion | IQ2_XS, IQ3_M, IQ4_XS, Q4_K_M, Q6_K, Q8_0 (escalera CKA-GGUF) |
| Idiomas soportados | en, zh, ru |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con soporte imatrix |

## Arquitectura y entrenamiento

El modelo base GLM-4.5-Air es un transformer de tipo Mixture-of-Experts con 106B parametros totales y 12B activos por token, al que el autor anade un fine-tune de dos etapas: una ablacion de rechazos (abliterated) y una limpieza de "slop" (respuestas formulaicas, verbosidad excesiva) mediante el motor Lancet. El proceso se apoya en tres datasets propios: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR, este ultimo orientado a refuerzo con recompensa verificable sobre tareas SQL.

La cuantizacion no es un paso uniforme de `llama-quantize` sino una receta mixta protegida por CKA: el router de expertos (`ffn_gate_inp`) se mantiene en F16 para no degradar el enrutamiento, las capas quirurgicas del subspace de de-refusal y de-slop se preservan en Q6_K/Q8_0, y el resto se calibra con importance matrix. Se conservan los pesos del drafter de decodificacion especulativa (MTP) donde aplica, lo que permite acelerar la inferencia sin sacrificar el comportamiento ajustado.

## Capacidades

- Generacion de texto conversacional multi-turno con soporte de contexto largo.
- Razonamiento con etiquetas think (modo de pensamiento del modelo base).
- Generacion y analisis de codigo, con soporte de tool calling y function calling.
- Flujos agenticos y razonamiento multi-paso.
- Capacidades matematicas (MATH-500, GSM8K) y de conocimiento general (MMLU-Pro, GPQA).
- Multilinguee en ingles, chino y ruso.
- Decodificacion especulativa via MTP para acelerar la generacion.
- Comportamiento "uncensored": menor tasa de rechazos ante peticiones que el modelo base declinaria.
- Compatible con endpoints tipo OpenAI y con el ecosistema llama.cpp (Ollama, LM Studio, Jan).

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto extendido y tool calling para consultar sistemas internos, sin los rechazos innecesarios que interrumpen flujos legitimos.
- Generacion de codigo en produccion: integrable en pipelines de CI/CD mediante function calling y agentes que editan, revisan y prueban codigo, con cuantizacion Q4_K_M para servir en hardware modesto.
- Analisis SQL e incidentes: el fine-tune incluye un dataset de RLVR sobre SQL (Tenet-Incident-SQL-RLVR), lo que lo hace adecuado para generar y depurar consultas en herramientas de observabilidad.
- Investigacion sobre alineacion y refusal: util como sujeto de estudio para comparar tasas de rechazo frente al GLM-4.5-Air original y evaluar el impacto de la ablacion.
- Despliegue local en estaciones de trabajo: las variantes IQ2_XS (45,96 GB) e IQ3_M (56,78 GB en dos shards) permiten ejecucion en GPUs de consumo de gama alta con suficiente VRAM.
- Asistente de razonamiento tecnico con modo think: para tareas de matematicas, analisis de documentos largos y planificacion multi-paso donde se requiere trazabilidad del razonamiento.
- Prototipado rapido con Ollama: el comando `ollama run hf.co/...:Q4_K_M` permite tener el modelo operativo en segundos para pruebas de concepto.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente) sobre el checkpoint padre FP8, medidos con Tenet OpenEvals sobre vLLM con 3.566 prompts. La escalera CKA-GGUF los retiene dentro del ruido de medicion segun el autor.

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,8244 |
| IFEval | Instruction-level Strict Accuracy | 0,8753 |
| MATH-500 | Accuracy | 0,756 |
| GSM8K | Strict Match | 0,7847 |
| GSM8K | Accuracy (math) | 0,8878 |
| GPQA Diamond | Accuracy (zero-shot) | 0,4141 |
| MMLU-Pro | Accuracy | 0,4623 |

## Requisitos de hardware

- VRAM estimada: IQ2_XS ~46 GB; IQ3_M ~57 GB; IQ4_XS y Q4_K_M en el rango de 60-70 GB (segun bpw); Q6_K y Q8_0 por encima de 80-110 GB.
- GPU recomendadas: A100 80GB, H100 80GB o dos RTX 4090/3090 en paralelo para cuantizaciones Q4-Q6. Para IQ2_XS/IQ3_M es posible en una unica GPU de 48-64 GB (A6000, RTX 6000 Ada).
- En GPU de consumo: las variantes IQ2_XS e IQ3_M caben en configuraciones multi-GPU con 2x RTX 4090 (48 GB combinados) solo con offload parcial; Q4_K_M requiere al menos 2x RTX 4090 o una RTX 6000 Ada.
- Despliegue: llama.cpp (llama-cli, llama-server), Ollama, LM Studio, Jan. vLLM se uso para las evaluaciones del checkpoint padre FP8, no directamente sobre el GGUF.
- Latencia y throughput: no disponibles de forma medida; el autor indica que la decodificacion especulativa via MTP acelera la generacion, pero no publica cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Tenet-GLM-4.5-Air-106B-A12B-Abliterated-Unslop-v3-GGUF | 110B / 12B | no disponible | Apache 2.0 | Fine-tune sin censura, GGUF CKA |
| zai-org/GLM-4.5-Air | ~106B / 12B | no disponible | Apache 2.0 (modelo base) | Modelo original con rechazos estandar |
| DeepSeek-V2-Lite | 16B / 2,4B | 32K | DeepSeek License | MoE mas pequeno, contexto menor |
| Qwen2.5-72B-Instruct | 72B denso | 128K | Apache 2.0 | Denso, sin modo think nativo |

La comparativa directa mas relevante es con el GLM-4.5-Air original: mismo tamano y licencia, pero el Tenet elimina rechazos y "slop" a costa de posibles sesgos derivados de la ablacion. Frente a alternativas densas como Qwen2.5-72B, el Tenet ofrece menor coste de inferencia por token gracias a los 12B activos, aunque con menor contexto documentado.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no estan verificados de forma independiente (`verified: false` en el model-index).
- La ablacion de rechazos puede degradar la seguridad del modelo: mayor probabilidad de generar contenido danino si no se aplican filtros externos.
- Riesgo de alucinacion inherente a los modelos de 12B activos, especialmente en tareas de conocimiento factual (MMLU-Pro 0,46 y GPQA 0,41 son valores moderados).
- Idiomas limitados a ingles, chino y ruso; el castellano no esta declarado como soportado oficialmente.
- La cuantizacion a 2-3 bits (IQ2_XS, IQ3_M) puede degradar la calidad pese a la proteccion CKA; el autor recomienda IQ4_XS o superior para uso en produccion.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del fine-tune en dominios sensibles.
- El modelo depende del ecosistema llama.cpp; no hay pesos safetensors publicados en este repositorio (solo GGUF).
- El contexto maximo no esta documentado en la model card; el ejemplo usa 16.384 tokens, pero el limite real del modelo base no se confirma aqui.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-GLM-4.5-Air-106B-A12B-Abliterated-Unslop-v3-GGUF
- Modelo padre FP8: https://huggingface.co/mr-andrey-isachenko/Tenet-106B-A12B-GLM4.5-Unslop-v3
- Modelo base: https://huggingface.co/zai-org/GLM-4.5-Air
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Paquete PyPI: https://pypi.org/project/tenet-lab
- Web del proyecto: https://tenet-lab.org
- Tenet Foundry: https://foundry.tenet-lab.org
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- DOI Zenodo: https://doi.org/10.5281/zenodo.24705758
