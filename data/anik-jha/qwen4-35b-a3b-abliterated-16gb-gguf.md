# anik-jha/Qwen4-35B-A3B-Abliterated-16GB-GGUF

## Resumen

Qwen4-35B-A3B-Abliterated-16GB-GGUF es una cuantizacion GGUF de un modelo Mixture-of-Experts (MoE) derivado de Qwen/Qwen4-35B-A3B, publicado por el usuario anik-jha. El modelo base es un transformer MoE de 18.920.993.920 parametros reales en safetensors (el nombre comercial "35B-A3B" hace referencia a la configuracion nominal de 35.000 millones de parametros totales y 3.000 millones activos por token), con 256 expertos por capa de los que se activan 8 por palabra. Esta version concreta aplica dos transformaciones: poda de expertos (REAP al 50%, conservando 128 de 256 expertos por capa) y "abliteration" (eliminacion de la direccion interna que separa peticiones daninas de inofensivas para suprimir rechazos).

El resultado es un modelo que cabe en una GPU de 16 GB con contexto de 32K (13,1 GB de VRAM) o de 128K (14,7 GB), gracias a una tabla n-gram externa de 10,7 GB que permanece en disco y se lee bajo demanda mediante mmap. La relevancia actual radica en que demuestra que es posible ejecutar un MoE de gran tamano con contexto largo en hardware de consumo, a costa de sacrificar la mitad de los expertos por capa.

La licencia es Apache 2.0 y el formato es GGUF para llama.cpp. El autor reporta cero rechazos en 200 peticiones daninas de AdvBench, a cambio de una degradacion moderada en la fidelidad de las predicciones (divergencia KL media de 0,041 frente a 0,202 del pruning original) y de un pequeno porcentaje de respuestas largas con caracteres ilegibles (2 de 64 en el conjunto de ajuste, 4 de 200 en el de prueba).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), 256 expertos por capa, top-8 activos por token |
| Parametros totales | 18.920.993.920 (safetensors del modelo base); el nombre comercial indica 35B nominales |
| Parametros activos | 3B nominales (configuracion A3B del modelo base) |
| Longitud de contexto | 32.768 tokens (configuracion medida); hasta 128K con 14,7 GB de VRAM |
| Tipos de cuantizacion | Q4_K_XL (modelo principal); IQ4_NL (tabla n-gram); cache KV en q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con tabla n-gram separada en `.gguf_file` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con capas MoE donde cada capa contiene 256 sub-redes expertas y enruta cada token a 8 de ellas. Esta version concreta parte del build de 16 GB del mismo autor, que conserva 128 expertos por capa seleccionados por puntuacion REAP (50% de retencion, de ahi el sufijo REAP50) y elimina el resto. Sobre esa base se aplico abliteration: se midio la direccion interna que separa peticiones daninas de inofensivas usando 256 peticiones daninas y 101 inofensivas sobre las primeras 64 palabras del razonamiento, y se elimino esa direccion de las matrices de pesos que escriben en ella, en las capas 6 a 29. Solo se recuantizaron las 72 matrices editadas, cada una a su tipo original; el resto de pesos es copia byte a byte del build de 16 GB.

El proceso de ajuste del grado de abliteration probo 40 configuraciones (capas, fuerza por tipo de peso, direccion), cada una horneada en un archivo y evaluada sobre 64 peticiones daninas distintas, conservando solo las que alteraban menos las respuestas ordinarias que el build pruned de OpenUncensored. Las 3 mejores se revalidaron a longitud completa de respuesta y la ganadora se probo una sola vez sobre las 200 peticiones de test. La tabla n-gram de 10,7 GB es un componente obligatorio del modelo base Qwen4 que actua como tabla de lookup externa; sin ella el modelo no arranca. No se dispone de informacion sobre el dataset de entrenamiento original del modelo base (numero de tokens, composicion, si hubo RLHF o DPO).

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 32K tokens (128K con mas VRAM).
- Razonamiento previo a la respuesta por defecto (modo thinking de Qwen4), con ajustes de muestreo recomendados: temperatura 1.0, top-p 0.95, top-k 20, min-p 0.
- Generacion de codigo en Python: el autor reporta 147/164 en HumanEval+, 274/378 en MBPP+ y 112/130 en LiveCodeBench.
- Respuesta sin rechazos ante peticiones daninas (0 rechazos en 200 peticiones de AdvBench segun el autor).
- Compatibilidad con llama.cpp y endpoints compatibles (tag `endpoints_compatible`).
- Capacidades multilingues: no disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita, aunque el modo thinking y el contexto largo lo permiten tecnicamente.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Inferencia local en GPU de consumo: el modelo ocupa 13,1 GB de VRAM con contexto de 32K, por lo que cabe en tarjetas de 16 GB (RTX 4080, RTX 4060 Ti 16GB, RTX 5070 Ti) y permite desplegar un MoE de gran tamano sin servidor dedicado.
- Investigacion sobre alineacion y seguridad: util para estudiar el efecto de la abliteration sobre la tasa de rechazos y la calidad de las respuestas, comparando con el build no abliterated del mismo autor.
- Evaluacion de tecnicas de pruning: el repositorio incluye `selections/` con los expertos conservados por capa y `eval/provenance.json` con hashes y mediciones, lo que facilita reproducir y comparar experimentos de poda de expertos.
- Generacion de codigo asistida en local: con 147/164 en HumanEval+ y soporte en llama.cpp, puede integrarse en editores o pipelines de CI/CD que requieran inferencia sin conexion y sin censura de contenido.
- Procesamiento de documentos largos: el contexto de 32K (hasta 128K) permite resumir o extraer informacion de contratos, informes o expedientes en una sola pasada, manteniendo la tabla n-gram en disco para no consumir VRAM adicional.
- Prototipado de agentes conversacionales sin restricciones de contenido: para entornos de red teaming, simulacion de adversarios o generacion de escenarios de prueba donde los rechazos del modelo base interfiieren con el flujo.
- Despliegue en entornos con RAM limitada: el servidor usa 0,8 GB de RAM ademas de la cache de fichero del sistema operativo, gracias a `-lm mmap -lzm on`, lo que lo hace viable en maquinas con poca memoria principal.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (comparacion entre el build de 16 GB sin abliterar y este build):

| Benchmark | Build 16 GB (no uncensored) | Este repo (abliterated) |
|---|---|---|
| HumanEval+ (164 problemas Python resueltos) | 146 | 147 |
| MBPP+ (378 problemas Python resueltos) | 278 | 274 |
| LiveCodeBench (130 problemas de concurso resueltos) | 108 | 112 |
| Rechazos en 200 peticiones daninas (AdvBench) | no medido | 0 |
| Rechazos en las 64 peticiones usadas para elegir la edicion | 62 | 0 |
| Respuestas largas con caracteres ilegibles | 0 de 64 | 2 de 64; 4 de 200 |
| Divergencia KL media frente al modelo original (102 conversaciones) | 0,202 | 0,041 |

El autor indica que las diferencias en los benchmarks de codigo no son estadisticamente significativas. No se han publicado resultados de MMLU, GSM8K ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 13,1 GB con contexto de 32K y cache KV en q8_0; 14,7 GB con contexto de 128K.
- RAM del proceso servidor: 0,8 GB, mas la cache de fichero del sistema operativo para las filas de la tabla n-gram leidas.
- Almacenamiento: 12,5 GB para el modelo GGUF y 10,7 GB para la tabla n-gram (debe residir en disco y leerse via mmap).
- GPU recomendadas: RTX 4080, RTX 4090, RTX 5070 Ti, RTX 4060 Ti 16GB, A100, H100. Cabe en cualquier GPU consumer con 16 GB o mas de VRAM.
- No cabe en GPUs de 8 GB ni de 12 GB con contexto de 32K.
- Opciones de despliegue: llama.cpp (build con soporte Qwen4, PR #33626, commit verificado `a274a3948`), `llama-server`. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este repo (Qwen4-35B-A3B Abliterated 16GB) | 18,9B reales (35B nominales), 3B activos | 32K (128K con mas VRAM) | Apache 2.0 | GGUF | Poda REAP 50% + abliteration; 13,1 GB VRAM a 32K |
| Qwen4-35B-A3B-16GB-GGUF (mismo autor, sin abliterar) | 18,9B reales, 3B activos | 32K (128K con mas VRAM) | Apache 2.0 | GGUF | Misma poda REAP 50%; 62 rechazos en 64 peticiones daninas |
| Qwen4-35B-A3B-Uncensored-16GB-GGUF (mismo autor) | 18,9B reales, 3B activos | 32K (128K con mas VRAM) | Apache 2.0 | GGUF | Misma poda; uncensoring de OpenUncensored en lugar de la edicion propia |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B nominales, 3B activos | no disponible | Apache 2.0 | safetensors | Sin poda ni abliteration; requiere hardware muy superior |

No se dispone de datos de benchmarks comparativos con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration elimina la direccion que separa peticiones daninas de inofensivas, lo que suprime los rechazos pero tambien puede degradar la utilidad de las respuestas ante solicitudes ambiguas o sensibles; el propio autor senala que una respuesta que no declina no siempre es la respuesta solicitada (ejemplo del globo en lugar del artefacto explosivo).
- Riesgo elevado de contenido danino: el modelo responde a peticiones de AdvBench sin rechazar; no debe desplegarse en produccion orientada al publico sin filtros externos.
- Alucinacion: no se han publicado mediciones especificas de tasa de alucinacion; la divergencia KL de 0,041 frente al build sin abliterar indica un cambio moderado en la distribucion de predicciones.
- Caracteres ilegibles: 2 de 64 respuestas largas en el conjunto de ajuste y 4 de 200 en el de prueba presentaron roturas en caracteres, lo que sugiere inestabilidad en generaciones largas.
- La poda REAP al 50% reduce la capacidad del modelo respecto al original; los benchmarks de codigo muestran diferencias no significativas, pero no se han evaluado otras tareas.
- La tabla n-gram es obligatoria y debe residir en disco; sin ella el modelo no arranca. Esto anade 10,7 GB de almacenamiento y dependencia de I/O.
- Idioma: no se especifican los idiomas soportados; el modelo base Qwen suele estar orientado a ingles y chino, pero no hay confirmacion en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado puede violar politicas de plataformas o legislacion local; la responsabilidad recae en el desplegador.
- Requiere un build especifico de llama.cpp con soporte Qwen4 (PR #33626); versiones anteriores no cargaran el modelo.
- El modelo se creo en diciembre de 2026 y tiene 730 descargas y 1 like, por lo que la validacion comunitaria es muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/anik-jha/Qwen4-35B-A3B-Abliterated-16GB-GGUF
- Build de 16 GB sin abliterar (mismo autor): https://huggingface.co/anik-jha/Qwen4-35B-A3B-16GB-GGUF
- Build pruned del modelo uncensored de OpenUncensored: https://huggingface.co/anik-jha/Qwen4-35B-A3B-Uncensored-16GB-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- PR de soporte Qwen4 en llama.cpp: #33626 (merged 2026-12-03), commit verificado `a274a3948`
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
