# mr-andrey-isachenko/Tenet-Qwen3.8-Flash-Next-125B-A6B-Abliterated-Unslop-v3-GGUF

## Resumen

Tenet-Qwen3.8-Flash-Next-125B-A6B-Abliterated-Unslop-v3-GGUF es la cuantización oficial en formato GGUF del modelo Tenet-125B-A6B-Qwen3.8-Unslop-v3, un ajuste fino del Qwen/Qwen3.8-Flash-Next llevado a cabo por mr-andrey-isachenko mediante su pipeline Lancet, orientado a la reducción de rechazos y a la eliminación de respuestas de relleno (lo que el autor denomina de-slop). El modelo base es una arquitectura Mixture-of-Experts de gran escala, con 179.551.050.368 parámetros totales según los pesos en safetensors, de los cuales solo una fracción se activa por token (la nomenclatura A6B indica aproximadamente 6.000 millones de parámetros activos).

El modelo se distribuye exclusivamente en formato GGUF, con el objetivo de ejecutarse en llama.cpp, Ollama, LM Studio y Jan, y está pensado para cargas conversacionales, de programación, agenticas y con uso de herramientas. Incorpora además capacidades de visión (pipeline image-text-to-text) y soporte para decodificación especulativa mediante MTP, lo que resulta relevante para reducir la latencia en despliegues de inferencia local o en servidores modestos.

La relevancia actual del modelo radica en que ofrece una alternativa cuantizada de un MoE de gran tamaño con licencia Apache 2.0, un recetario de cuantización mixta con protección CKA (en lugar del `llama-quantize` uniforme) y un ecosistema de herramientas propio (tenet-lab) para dimensionar VRAM, inspeccionar la salud de la cuantización de los expertos y podar checkpoints. El repositorio acumula 19.255 descargas y un tamaño de 1.056,9 GB, lo que refleja el interés por este tipo de artefactos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer, con soporte de decodificacion especulativa (MTP) |
| Parametros totales | 179.551.050.368 |
| Parametros activos | Aproximadamente 6.000 millones (denominacion A6B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con receta mixta protegida por CKA; se menciona Q4_K_M como ejemplo de ejecucion |
| Idiomas soportados | en, zh, ru |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors como origen del dato de parametros) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-Flash-Next, un transformer con arquitectura Mixture-of-Experts en el que cada token activa una fracción reducida de los 179.551 millones de parámetros totales (del orden de 6.000 millones, según la nomenclatura A6B). La model card menciona soporte de MTP (multi-token prediction) y decodificación especulativa, lo que sugiere que el modelo base incorpora cabezas auxiliares para acelerar la generación prediciendo varios tokens por paso. El pipeline declarado es image-text-to-text, por lo que el modelo conserva capacidades multimodales de visión.

El ajuste fino se realizó mediante el motor Lancet del autor, descrito como una cirugía de de-refusal y de-slop sobre el modelo base. Los datasets empleados son Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR, lo que apunta a un entrenamiento con preferencias contrastivas, evaluación de estilo conversacional y refuerzo con verificación (RLVR) sobre tareas de tipo SQL e incidentes. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon RLHF o DPO, por lo que esos datos deben considerarse no disponibles.

La innovación técnica más destacable es la cuantización CKA-protected, que sustituye el paso uniforme de `llama-quantize` por una receta de precisión mixta que preserva las capas y expertos más sensibles. El autor publica además herramientas de inspección (`tenet inspect`) para verificar la salud de la cuantización de los expertos tras el proceso.

## Capacidades

- Generación de texto conversacional multi-turno, con énfasis en respuestas directas y sin rechazos innecesarios.
- Razonamiento y matemáticas, con resultados declarados en GSM8K y MATH-500.
- Generación de código y tareas de programación, incluidas consultas SQL.
- Uso de herramientas y function calling, según las etiquetas tool-use y agentic.
- Razonamiento agéntico multi-paso.
- Capacidades multimodales de visión (image-text-to-text).
- Soporte multilingüe limitado a inglés, chino y ruso.
- Decodificación especulativa mediante MTP para acelerar la inferencia.
- Compatibilidad con endpoints y despliegue en llama.cpp, Ollama, LM Studio y Jan.

## Casos de uso

- Asistencia conversacional en producción: el modelo puede mantener diálogos multi-turno con instrucciones estrictas y un estilo directo, adecuado para atención al cliente donde se penalizan las respuestas evasivas.
- Generación de código en pipelines de CI/CD: su soporte de tool calling y su orientación a programación permiten integrarlo en flujos de revisión automática, generación de parches y consultas a repositorios.
- Análisis de incidentes y consultas SQL: el dataset Tenet-Incident-SQL-RLVR sugiere un ajuste específico para tareas de diagnóstico y generación de consultas verificables, útil en equipos de SRE y bases de datos.
- Agentes autónomos multi-paso: la combinación de tool use, razonamiento agéntico y decodificación especulativa lo hace apto para orquestación de tareas con llamadas a APIs externas.
- Procesamiento de documentos con imágenes: al conservar visión, puede extraer información de capturas, diagramas o formularios y responder preguntas sobre ellos.
- Despliegue local en estaciones de trabajo con GPU de consumo: al distribuirse en GGUF y con cuantizaciones Q4_K_M, permite ejecutar un MoE de gran tamaño en hardware limitado mediante offloading de expertos.
- Evaluación comparativa de estilos de respuesta: útil para investigadores que estudian el efecto del de-refusal y del de-slop en la calidad conversacional.

## Benchmarks y rendimiento

Resultados declarados por el autor (Tenet OpenEvals con vLLM), no verificados de forma independiente:

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,665434 |
| IFEval | Instruction-level Strict Accuracy | 0,64988 |
| MATH-500 | Accuracy | 0,532 |
| GSM8K | Strict Match | 0,968916 |
| GSM8K | Accuracy | 0,969674 |
| GSM8K | Flexible Extract | 0,969674 |
| GPQA Diamond | Accuracy | 0,348485 |
| GPQA Diamond | Zero-shot Accuracy | 0,348485 |
| MMLU-Pro | Accuracy | 0,512897 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; el repositorio completo ocupa 1.056,9 GB, por lo que la cuantización Q4_K_M debe situarse en un rango de varias decenas de GB, aunque el dato exacto no se publica.
- GPU recomendadas: no disponible; por el tamaño del MoE, se requiere al menos una GPU con suficiente VRAM para los expertos activos y offloading del resto, o configuraciones multi-GPU tipo A100/H100.
- GPU de consumo: el autor promociona variantes Compact/Edge de otros modelos para GPUs de 4 a 16 GB, lo que sugiere que este modelo de 125B no cabe íntegramente en una GPU de consumo; sería necesario offloading a RAM o disco.
- Opciones de despliegue: llama.cpp, Ollama (`ollama run hf.co/...:Q4_K_M`), LM Studio, Jan y servidores compatibles con endpoints.
- Latencia y throughput: no disponibles; la decodificación especulativa MTP debería reducirlos, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-Qwen3.8-Flash-Next-125B-A6B-Unslop-v3-GGUF | 179,5B totales / ~6B activos | no disponible | Apache 2.0 | GGUF | Ajuste de-refusal con cuantización CKA |
| Qwen/Qwen3.8-Flash-Next (base) | 179,5B totales / ~6B activos | no disponible | Apache 2.0 | safetensors | Modelo original sin ajuste de estilo |
| Tenet-125B-A6B-Qwen3.8-Unslop-v3 | 179,5B totales / ~6B activos | no disponible | Apache 2.0 | safetensors | Version sin cuantizar del mismo ajuste |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparación de rendimiento queda como no disponible.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente (`verified: false`).
- El ajuste de de-refusal puede aumentar el riesgo de respuestas dañinas o inapropiadas en dominios sensibles; conviene evaluar su comportamiento antes de usarlo en producción.
- El modelo solo declara soporte para inglés, chino y ruso; el rendimiento en castellano no está garantizado.
- Riesgo de alucinación inherente a los modelos de lenguaje, agravado por el ajuste de estilo que reduce los rechazos.
- La longitud de contexto no se especifica en la información disponible.
- Aunque la licencia es Apache 2.0, el modelo incorpora el ecosistema comercial del autor (AppSec Pro Pack, Foundry), por lo que conviene revisar los términos de los servicios asociados.
- El tamaño del repositorio (1.056,9 GB) implica requisitos de almacenamiento considerables y descargas largas.
- No se han publicado cifras de latencia ni throughput, lo que dificulta planificar despliegues en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen3.8-Flash-Next-125B-A6B-Abliterated-Unslop-v3-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Version sin cuantizar: https://huggingface.co/mr-andrey-isachenko/Tenet-125B-A6B-Qwen3.8-Unslop-v3
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Paquete PyPI: https://pypi.org/project/tenet-lab/
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Systems Report (DOI): https://doi.org/10.5281/zenodo.24845085
- Sitio web: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- Coleccion HF Tenet v3: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v3-strata-and-tier-aware-moe-lancet-h21-h22-6b095c687e525659415bd6f1
