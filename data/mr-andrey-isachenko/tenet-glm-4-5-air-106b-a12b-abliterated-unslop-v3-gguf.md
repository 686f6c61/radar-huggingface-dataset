# mr-andrey-isachenko/Tenet-GLM-4.5-Air-106B-A12B-Abliterated-Unslop-v3-GGUF

## Resumen

Tenet-GLM-4.5-Air-106B-A12B-Abliterated-Unslop-v3-GGUF es una cuantizacion GGUF oficial del fine-tune Tenet-106B-A12B-GLM4.5-Unslop-v3, a su vez derivado de zai-org/GLM-4.5-Air de Zhipu AI. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 110.468.824.832 parametros totales y aproximadamente 12.000 millones de parametros activos por token, orientado a generacion de texto conversacional, codigo y uso agentico con tool calling.

El trabajo lo firma mr-andrey-isachenko, un laboratorio de investigacion independiente de una sola persona (Tenet Lab), que aplica su motor Lancet para eliminar rechazos y "slop" del modelo original y despues cuantiza con una receta mixta protegida por CKA en lugar de un pase uniforme de llama-quantize. La receta mantiene el router MoE en F16 y protege con Q6_K y Q8_0 las capas quirurgicas del subspace de de-refusal, ademas de calibrar con imatrix y conservar los pesos del drafter de decodificacion especulativa (MTP).

La relevancia practica esta en que ofrece un GLM-4.5-Air afinado y cuantizado ejecutable en llama.cpp, Ollama, LM Studio y Jan, con licencia Apache 2.0 y soporte para ingles, chino y ruso. El repo ocupa 423,5 GB y acumula 16.763 descargas, aunque solo 1 like, lo que sugiere un uso real superior a su visibilidad comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con soporte MTP y decodificacion especulativa |
| Parametros totales | 110.468.824.832 |
| Parametros activos | ~12B (variante A12B) |
| Longitud de contexto | no disponible (la model card no la declara; el ejemplo de llama-cli usa -c 16384) |
| Tipos de cuantizacion | IQ2_XS (45,96 GB), IQ3_M (~3 bpw, 56,78 GB en 2 shards), IQ4_XS, Q4_K_M, Q6_K, Q8_0 (escalera parcial en la model card) |
| Idiomas soportados | en, zh, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el checkpoint padre se distribuye en FP8 |
| Modelo base | zai-org/GLM-4.5-Air |
| Fine-tune padre | mr-andrey-isachenko/Tenet-106B-A12B-GLM4.5-Unslop-v3 |
| Tamano del repo | 423,5 GB |
| Libreria | gguf |
| DOI | 10.5281/zenodo.24845085 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de GLM-4.5-Air: 110.468 millones de parametros totales con unos 12.000 millones activos por token, lo que reduce el coste de inferencia frente a un denso del mismo tamano. Incluye pesos de drafter MTP (multi-token prediction) que habilitan decodificacion especulativa, y la cuantizacion los conserva intactos donde aplica.

El entrenamiento del fine-tune no esta detallado en la informacion disponible: la model card no especifica numero de tokens, composicion del dataset ni si hubo RLHF o DPO. Si se documentan tres datasets propios asociados: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR, que apuntan a un proceso de contrastivo, evaluacion de estilo y RLVR sobre SQL de incidentes. La innovacion tecnica central es la cuantizacion CKA-GGUF: router MoE en F16, capas quirurgicas en Q6_K o Q8_0 para preservar el subspace de de-refusal y de-slop, calibracion con imatrix y proteccion del drafter especulativo.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles, chino y ruso.
- Razonamiento matematico: 0,756 en MATH-500 y 0,888 de accuracy en GSM8K segun el autor.
- Codigo y tareas de ingenieria, con tag explicito de coding en el repo.
- Tool calling y function calling, con tag tool-use y compatibilidad con endpoints.
- Flujos agenticos multi-paso, con tag agentic.
- Modo de razonamiento con etiquetas think heredado de la familia GLM-4.5.
- Decodificacion especulativa via pesos MTP conservados en la cuantizacion.
- Ajuste de estilo orientado a eliminar rechazos innecesarios y verbosidad ("unslop").
- Sin capacidades de vision ni audio documentadas en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno en ingles, chino y ruso, y el ajuste de de-slop reduce respuestas evasivas o plantilla en consultas legitimas. Requiere fijar el contexto manualmente en llama.cpp si se necesita mas de 16K.
- Generacion de codigo en produccion: con tool calling y tag de coding, se puede integrar en pipelines de CI/CD para autocompletar, revisar parches o generar tests, ejecutando el modelo en Ollama o llama.cpp junto al runner.
- Agentes de operaciones con SQL: el dataset Tenet-Incident-SQL-RLVR sugiere entrenamiento en consultas de incidentes; el modelo encaja en asistentes que traducen lenguaje natural a SQL sobre bases de datos de observabilidad.
- Despliegue en estaciones de trabajo con GPU consumer: la variante IQ3_M (~56,78 GB en dos shards) o IQ2_XS (45,96 GB) permiten correr el modelo en equipos con 48-64 GB de VRAM o en Mac con memoria unificada amplia, usando LM Studio o llama.cpp.
- Asistente offline de AppSec: la propia model card promociona el CLI tenet-lab (pip install tenet-lab) para analisis de seguridad sin conexion, donde el modelo actua como motor de razonamiento local.
- Investigacion sobre alineacion y rechazos: al ser un fine-tune de de-refusal documentado con CKA, sirve para estudiar como la cuantizacion afecta a la tasa de rechazos y al subspace de seguridad, comparando contra el GLM-4.5-Air original.
- Prototipado rapido en Colab o entornos con poca VRAM: el ecosistema Tenet ofrece variantes mas pequenas (Qwen3.6-16B-A3B, Gemma-4-14B-A4B) para desarrollo, y este 106B para validacion final.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el checkpoint padre FP8, medidos con Tenet OpenEvals sobre vLLM. La model card afirma que la escalera CKA-GGUF los mantiene dentro del ruido de medida.

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,8244 |
| IFEval | Instruction-level Strict Accuracy | 0,8753 |
| MATH-500 | Accuracy | 0,756 |
| GSM8K | Strict Match | 0,7847 |
| GSM8K | Accuracy | 0,8878 |
| GSM8K | Flexible Extract | 0,8878 |
| GPQA Diamond | Accuracy (zero-shot) | 0,4141 |
| MMLU-Pro | Accuracy | 0,4623 |

No se han publicado en la informacion disponible resultados de benchmarks del propio GGUF ni comparaciones directas con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada: IQ2_XS ~46 GB, IQ3_M ~57 GB en dos shards, IQ4_XS y Q4_K_M por encima de 60 GB, Q6_K y Q8_0 superan los 100 GB.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU para Q4 en adelante; para IQ2_XS e IQ3_M basta una GPU de 48-64 GB o una workstation con memoria unificada.
- GPU consumer: no cabe en RTX 4090 (24 GB) ni en RTX 3090. Solo es viable en Mac Studio con 64-128 GB de memoria unificada o en equipos con multiples GPU consumer sumando VRAM.
- Opciones de despliegue: llama.cpp (llama-cli con -ngl 99), Ollama (ollama run hf.co/...:Q4_K_M), LM Studio y Jan. Compatible con endpoints segun los tags.
- Latencia y throughput: no disponibles en la informacion proporcionada. La decodificacion especulativa MTP deberia mejorar el throughput frente a un pase sin drafter, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Tenet-GLM-4.5-Air-106B-A12B-Unslop-v3-GGUF | 110,5B totales / ~12B activos | no disponible | Apache 2.0 | GGUF en HF, Ollama, LM Studio | Fine-tune de de-refusal y de-slop con cuantizacion CKA |
| zai-org/GLM-4.5-Air | 106B totales / ~12B activos | no disponible | Apache 2.0 | Pesos originales en HF | Modelo base sin ajuste de rechazos ni cuantizacion CKA |
| Qwen3-235B-A22B | 235B totales / 22B activos | no disponible | Apache 2.0 | Pesos y GGUF en HF | MoE mayor, mas coste de inferencia, sin fine-tune de de-refusal |
| DeepSeek-V3 | 671B totales / 37B activos | no disponible | Licencia propia | Pesos en HF | Mucho mayor, requiere infraestructura multi-nodo |

La comparativa se limita a datos publicos de cada familia; no hay evaluaciones cruzadas en la informacion disponible.

## Limitaciones y advertencias

- El fine-tune elimina deliberadamente rechazos ("de-refusal"), lo que puede producir respuestas a peticiones que el modelo base rechazaria. Requiere filtros de seguridad externos en produccion.
- Riesgo de alucinacion inherente a un modelo de 12B activos; los benchmarks declarados no estan verificados de forma independiente.
- Cobertura linguistica limitada a ingles, chino y ruso; el castellano no esta declarado como idioma soportado.
- La longitud de contexto no esta documentada en la model card; el ejemplo oficial usa 16.384 tokens, muy por debajo de lo que suele ofrecer la familia GLM-4.5.
- La cuantizacion a 2-3 bits (IQ2_XS, IQ3_M) puede degradar calidad y reabrir rechazos pese a la proteccion CKA; la propia model card advierte que IQ3_M queda por debajo de IQ4_XS.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; es un laboratorio de una persona.
- El repo de 423,5 GB exige almacenamiento considerable y descargas por shards.
- Solo 1 like frente a 16.763 descargas indica poca validacion comunitaria; conviene evaluar en el caso de uso concreto antes de adoptarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-GLM-4.5-Air-106B-A12B-Abliterated-Unslop-v3-GGUF
- Fine-tune padre: https://huggingface.co/mr-andrey-isachenko/Tenet-106B-A12B-GLM4.5-Unslop-v3
- Modelo base: https://huggingface.co/zai-org/GLM-4.5-Air
- Perfil del autor: https://huggingface.co/mr-andrey-isachenko
- Organizacion Tenet Lab: https://huggingface.co/tenet-lab
- GitHub del proyecto: https://github.com/mrAndreyIsachenko/tenet-lab
- Sitio web: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- Paquete PyPI: https://pypi.org/project/tenet-lab/
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- DOI: https://doi.org/10.5281/zenodo.24845085
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
