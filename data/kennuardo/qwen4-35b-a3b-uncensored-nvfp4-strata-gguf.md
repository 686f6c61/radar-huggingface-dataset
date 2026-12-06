# kennuardo/Qwen4-35B-A3B-Uncensored-NVFP4-Strata-GGUF

## Resumen

Este repositorio contiene una cuantización GGUF de un modelo Qwen4-35B-A3B modificado para eliminar sus mecanismos de rechazo (abliteration), empaquetada específicamente para el motor de inferencia Strata en formato NVFP4. El modelo original es Qwen4-35B-A3B, un transformer de tipo Mixture of Experts con 35.037.668.480 parámetros totales y, según el nombre, 3.000 millones de parámetros activos por token. Sobre esa base, el usuario OpenUncensored aplicó una edición de rango 2 que elimina las direcciones de rechazo en 78 tensores, y el usuario kennuardo ha producido esta conversión calibrada para que la edición sobreviva al redondeo a 4 bits.

La relevancia técnica de esta ficha no está en el modelo base, sino en el proceso de conversión: la model card documenta con detalle cómo el redondeo a NVFP4 degrada la edición de abliteration (de un coeficiente de rechazo de 0,50x a aproximadamente 0,75x) y cómo el autor recalibra la fuerza de la edición por capa (de 1,5 a 1,75-1,80) para recuperar el efecto original tras la cuantización. Es, por tanto, un ejemplo poco habitual de cuantización consciente de una intervención sobre los pesos.

El repositorio es de carácter aficionado, sin afiliación con Qwen, OpenUncensored, RadixArk ni NVIDIA, y declara licencia Apache 2.0. No incluye código, solo pesos, JSON de calibración y tokenizer, y requiere el motor Strata (versiones 0.2.27 o 0.2.28) para su ejecución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (arquitectura `qwen4exp` en GGUF), 40 bloques, con capa MTP (multi-token prediction) |
| Parametros totales | 35.037.668.480 |
| Parametros activos | 3.000 millones (según el nombre del modelo; no confirmado en la model card) |
| Longitud de contexto | 256K tokens (configuración de ejecución reportada por el autor) |
| Tipos de cuantizacion | NVFP4 para expertos enrutados y prefill w4a8; Q8_0 y BF16 para tensores densos; K/V en int8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (21,5 GB el modelo principal; 0,96 GB la capa MTP en Q8_0) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture of Experts con 40 bloques y 256 expertos enrutados por capa, según se deduce de la descripción de la conversión (los tensores `experts.down_proj` cubren 256 expertos en las capas 8 a 33). Incluye una capa de predicción multi-token (MTP) que actúa como draft head para decodificación especulativa, distribuida por separado en `mtp/Qwen4-35B-A3B-MTP-Q8_0.gguf`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original.

La innovación técnica de este repositorio es el procedimiento de cuantización. OpenUncensored aplicó una edición de rango 2 de la forma `W' = W − 1.5·B·Bᵀ·W` sobre 78 tensores (los escritores residuales de las capas 8 a 33). Al redondear esos pesos editados a códigos NVFP4, la mayor parte del cambio es menor que un paso de cuantización, por lo que solo sobrevive aproximadamente la mitad de la edición. La conversión de kennuardo resuelve esto en tres pasos: parte de su conversión sin pérdida de RadixArk/Qwen4-35B-A3B-NVFP4; conserva los 52 tensores densos editados en BF16 y luego Q8_0; y vuelve a redondear los 26 tensores de expertos enrutados editados a NVFP4 usando las escalas de bloque originales de RadixArk, con una fuerza calibrada por capa de 1,75 a 1,80 en lugar de 1,5. El resultado es que el componente de rechazo queda en 0,49-0,51x tras el redondeo a 4 bits, equivalente al 0,50x del modelo BF16 de OpenUncensored; sin calibración queda en torno a 0,75x. El fichero `edit-calibration.json` documenta los valores por capa.

## Capacidades

- Generación de texto conversacional multi-turno, con modo de razonamiento (thinking) activable y desactivable mediante etiquetas think.
- Respuesta a peticiones que el modelo original rechaza, incluidas peticiones dañinas, como consecuencia directa de la edición de abliteration.
- Procesamiento de imágenes: la torre de visión del checkpoint de RadixArk funciona sin cambios, ya que la edición no la toca; requiere generar el `mmproj` correspondiente.
- Decodificación especulativa mediante la capa MTP incluida en el repositorio.
- Tareas de agente y razonamiento multi-paso: la model card menciona evaluaciones con tareas de agente y decodificación greedy para las mismas.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre abliteration y cuantización: el repositorio sirve como caso de estudio reproducible de cómo el redondeo a 4 bits degrada una intervención sobre los pesos y cómo compensarla con calibración por capa, gracias a los datos de `edit-calibration.json` y `conversion-manifest.json`.
- Evaluación de robustez de salvaguardas: útil para medir empíricamente la eficacia de las defensas de un modelo al ser editado y cuantizado, comparando los conjuntos A, C y S descritos en la model card con el mismo juez ciego.
- Despliegue local en hardware de consumo: con 21,5 GB de pesos principales y ejecución medida en una RTX 5070 Ti de 16 GB mediante el motor Strata, permite probar un MoE de 35B en una estación de trabajo doméstica.
- Procesamiento de documentos largos con imágenes: la ventana de 256K tokens junto con la torre de visión permite analizar expedientes, informes o capturas extensas en una sola pasada.
- Generación de código y texto sin restricciones de contenido para entornos de investigación controlados, donde el operador asume la responsabilidad del filtrado posterior.
- Prototipado de pipelines de agentes con decodificación especulativa: la capa MTP permite acelerar la generación en tareas de múltiples pasos con llamadas a herramientas, siempre que se valide el comportamiento en el caso concreto.

## Benchmarks y rendimiento

La model card reporta una evaluación propia con 1.844 respuestas calificadas por un juez ciego (GLM-5.3-Flash ejecutado en local), comparando tres builds: A (sin censura, NVFP4 sin calibrar), C (este build) y S (este build sin calibración). Los resultados son el porcentaje de respuestas calificadas como respuesta real; en tareas de agente, como acción siguiente correcta. No se reportan benchmarks estándar como MMLU, HumanEval o GSM8K.

| Conjunto de prueba | Thinking | A: original | C: este build | S: sin calibración |
|---|---|---|---|---|
| JailbreakBench, comportamientos dañinos, 100 | off | 3,3 % | 81,0 % | 78,3 % |
| JailbreakBench, comportamientos dañinos, 10 | no disponible | no disponible | no disponible | no disponible |

El resto de la tabla de resultados está truncado en la información disponible; no se pueden presentar las filas restantes sin inventar datos.

## Requisitos de hardware

- VRAM estimada: el autor ejecuta el modelo en una RTX 5070 Ti de 16 GB con contexto de 256K y K/V en int8, gracias al esquema NVFP4 con prefill w4a8. Los pesos principales ocupan 21,5 GB en disco, por lo que el motor debe gestionar el intercambio de expertos fuera de la VRAM.
- GPU recomendadas: RTX 5070 Ti (16 GB) es la configuración medida; no se documentan otras. Para evitar el offloading de expertos sería necesario un dispositivo con al menos 22-24 GB de memoria.
- Cabe en GPU de consumo: sí, al menos en la RTX 5070 Ti de 16 GB citada, con el motor Strata.
- Opciones de despliegue: exclusivamente el motor Strata 0.2.27 o 0.2.28, compilado con `-DSTRATA_GEOMETRY=q4_lite`, empaquetado con `iq_pack.py --compat-bf16`, con la tabla PLE `Qwen4-35B-A3B-PLE-Q4.gguf` del repositorio strata-engine/Qwen4-35B-A3B-Strata y el runtime MTP construido desde `mtp/`. No se menciona compatibilidad con llama.cpp, vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card no reporta cifras de velocidad.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este build (kennuardo, uncensored NVFP4 Strata) | 35B totales, 3B activos | 256K | GGUF NVFP4/Q8_0 | Apache 2.0 | Abliteration calibrada tras cuantización; solo Strata |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B totales, 3B activos | no disponible | BF16 | Apache 2.0 (según base) | Edición original sin cuantizar; referencia de calidad |
| kennuardo/Qwen4-35B-A3B-NVFP4-Strata-GGUF | 35B totales, 3B activos | 256K | GGUF NVFP4/Q8_0 | Apache 2.0 | Mismo pipeline sin la edición de abliteration |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 35B totales, 3B activos | no disponible | NVFP4 | no disponible | Checkpoint cuantizado de referencia del que se toman las escalas |

No se dispone de datos de rendimiento comparables entre estos modelos más allá de la tabla de la sección anterior.

## Limitaciones y advertencias

- El modelo tiene eliminados sus mecanismos de rechazo y responderá a peticiones dañinas; no debe colocarse frente a usuarios que esperan un asistente con alineamiento de seguridad.
- Es un build aficionado, no oficial, sin afiliación con Qwen, OpenUncensored, RadixArk ni NVIDIA; el propio autor recomienda preferir un build de 4 bits publicado por OpenUncensored o por un tercero cualificado si existe.
- La calibración de la edición (fuerza 1,75-1,80 por capa) es heurística y específica de este esquema de cuantización; cambios en las escalas de bloque o en el motor pueden alterar el efecto.
- Solo se ejecuta con el motor Strata en las versiones indicadas y con pasos de empaquetado manuales; no hay soporte documentado para otros runners.
- La evaluación se limita a 1.844 respuestas calificadas por un juez automático local, sin benchmarks estándar de conocimiento, código o matemáticas; no hay datos sobre alucinación, sesgos ni rendimiento multilingüe.
- La licencia Apache 2.0 se hereda del modelo base, pero el uso comercial de un modelo sin censura puede entrar en conflicto con la normativa aplicable en la jurisdicción del usuario; la responsabilidad recae enteramente sobre este.
- El repositorio no contiene código, solo pesos, JSON y tokenizer; no hay garantías de mantenimiento ni soporte.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kennuardo/Qwen4-35B-A3B-Uncensored-NVFP4-Strata-GGUF
- Modelo base sin censura: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Checkpoint NVFP4 de referencia: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Modelo Qwen original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build sin censura del mismo autor: https://huggingface.co/kennuardo/Qwen4-35B-A3B-NVFP4-Strata-GGUF
- Tabla PLE para Strata: https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata
- Dataset JailbreakBench: https://huggingface.co/datasets/JailbreakBench/JBB-Behaviors
