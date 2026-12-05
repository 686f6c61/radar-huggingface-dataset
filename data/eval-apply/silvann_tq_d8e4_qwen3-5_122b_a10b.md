# eval-apply/silvann_tq_D8E4_qwen3.5_122b_a10b

## Resumen

silvann_tq_D8E4_qwen3.5_122b_a10b es una reempaquetación cuantizada del modelo Qwen/Qwen3.5-122B-A10B, publicada por el usuario eval-apply. No se trata de un modelo nuevo ni de un fine-tuning: los pesos son los del modelo original de Qwen, pero almacenados en el formato propietario `silvann-packed-v3` del motor SiLVANN (el intérprete GPU de Eval-Apply y su librería de redes neuronales). El objetivo es hacer viable la inferencia de un modelo de 122.000 millones de parámetros totales en una GPU de consumo de 12 GB.

La política de cuantización es mixta y se resume en el sufijo D8E4: las matrices de los expertos enrutados se guardan a 4 bits por peso mediante TurboQuant con escala por fila, mientras que las proyecciones de atención y DeltaNet, el experto compartido, el embedding y la cabeza de salida se guardan a 8 bits, cada una rotada a lo largo de su eje de entrada con una rotación bloqueada de Hadamard y signos. Normas, router y tensores pequeños se conservan sin pérdida. El resultado comprime 233 GiB de pesos crudos en 62,8 GiB.

La relevancia práctica es la estrategia de reparto: la tarjeta retiene las matrices de capa (unos 4,3 GiB), la cabeza (0,7 GiB) y la caché de la conversación, el embedding se lee desde RAM y los aproximadamente 54 GiB de expertos se ejecutan en CPU, desde RAM o desde disco mediante la caché del propio motor. El repositorio ocupa 132,7 GB y requiere SiLVANN v0.18.0 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE basada en transformer con proyecciones DeltaNet y capa de predicción multi-token (según model card); detalles completos del modelo base no disponibles |
| Parametros totales | 122B (heredados del modelo base Qwen3.5-122B-A10B) |
| Parametros activos | 10B (heredados del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: expertos enrutados a 4 bits (TurboQuant, escala por fila); atención, DeltaNet, experto compartido, embedding y cabeza a 8 bits; normas, router y tensores pequeños sin pérdida |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `silvann-packed-v3` (pack.json, layers/NNN/, global.pkl); no compatible con transformers |

## Arquitectura y entrenamiento

El modelo base es un MoE de Qwen con 122B parámetros totales y 10B activos por token. La model card del reempaquetado menciona proyecciones de atención y DeltaNet, un experto compartido, expertos enrutados y una capa de predicción multi-token en la capa 0, lo que apunta a una arquitectura híbrida con componentes de atención lineal. No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de alineación (RLHF/DPO) del modelo original.

La innovación de este repositorio es exclusivamente de almacenamiento y ejecución. Cada experto enrutado se guarda como un registro independiente, dispuesto como lo espera el slot del motor, de modo que un experto leído desde disco requiere una sola lectura; según el autor, esa disposición permitió que el modelo de 122B respondiera un 15 % más rápido desde un array NVMe que con los packs anteriores, que apilaban los expertos por tensor y leían cada experto en cuatro piezas. Las rotaciones de Hadamard y signos por bloques se aplican sobre el eje de entrada de cada matriz para facilitar la cuantización. El tokenizador, la plantilla de chat y las configuraciones son los del modelo original.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Qwen3.5-122B-A10B; la model card no detalla capacidades específicas más allá de la arquitectura.
- Procesamiento de visión: el paquete `global.pkl` incluye la torre de visión, por lo que el modelo conserva la modalidad visual del original.
- Predicción multi-token: la capa correspondiente se conserva a 8 bits en la capa 0.
- Ejecución con expertos en CPU: el motor descarga los expertos enrutados a RAM o disco mientras la GPU mantiene las matrices densas.
- Soporte de tool calling, agentes, modo thinking o capacidades multilingües: no disponible en la información proporcionada; deben consultarse en la model card del modelo base.

## Casos de uso

- Inferencia de un MoE de 122B en estaciones de trabajo con GPU de 12 GB: el reparto entre GPU (matrices densas y caché), RAM (embedding y expertos) y disco (expertos bajo demanda) permite ejecutar el modelo en hardware que de otro modo no podría albergarlo.
- Despliegue en servidores con NVMe y CPU de muchos núcleos: la lectura de un experto como registro único reduce la latencia de carga desde disco, lo que encaja en entornos donde el almacenamiento rápido sustituye a la VRAM.
- Experimentación e investigación con modelos de gran escala: permite estudiar el comportamiento de un MoE de 122B/10B activos sin clúster de GPUs de gama alta.
- Evaluación comparativa de técnicas de cuantización: la política D8E4 con rotaciones de Hadamard sirve para medir la degradación de calidad frente a los pesos originales en tareas de razonamiento y generación.
- Prototipado de asistentes con capacidad visual: la torre de visión incluida en el paquete permite probar flujos multimodal en hardware modesto.
- Archivado y distribución comprimida del modelo: los 62,8 GiB empaquetados frente a los 233 GiB crudos facilitan el almacenamiento y la transferencia del modelo en entornos internos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento aportado por el autor es que la disposición por registros de los expertos mejoró un 15 % el tiempo de respuesta del modelo de 122B al leer desde un array NVMe, en comparación con los packs anteriores.

## Requisitos de hardware

- VRAM: unos 4,3 GiB para las matrices de capa más 0,7 GiB para la cabeza, además de la caché de conversación; el autor lo dimensiona para una tarjeta de 12 GB.
- Memoria del sistema: los expertos enrutados suman aproximadamente 54 GiB y se ejecutan en CPU desde RAM o desde disco.
- Almacenamiento: el repositorio ocupa 132,7 GB; se recomienda NVMe para la lectura de expertos desde disco.
- GPU: cualquier GPU con al menos 12 GB de VRAM que soporte el motor SiLVANN; no se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Despliegue: exclusivamente mediante SiLVANN v0.18.0 o superior; no es compatible con transformers, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles, salvo la mejora relativa del 15 % en lectura de expertos desde NVMe.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|---|
| silvann_tq_D8E4_qwen3.5_122b_a10b | 122B | 10B | no disponible | silvann-packed-v3 | Apache 2.0 | Requiere SiLVANN; expertos en CPU |
| Qwen/Qwen3.5-122B-A10B | 122B | 10B | no disponible | safetensors (presumible) | Apache 2.0 | Modelo original; requiere hardware de gama alta |
| Otras cuantizaciones del mismo base | 122B | 10B | no disponible | no disponible | Apache 2.0 | No se dispone de información sobre alternativas publicadas |

## Limitaciones y advertencias

- Dependencia total del motor SiLVANN: los pesos no se pueden cargar con transformers ni con las herramientas habituales de inferencia.
- La cuantización a 4 bits de los expertos puede degradar la calidad frente al modelo original; el autor no publica evaluaciones de calidad.
- El rendimiento depende críticamente del ancho de banda de RAM y disco: con expertos en CPU, la latencia será muy superior a la de una ejecución íntegra en GPU.
- El repositorio tiene 166 descargas y 0 likes, sin validación comunitaria documentada.
- Sesgos, riesgo de alucinación y limitaciones idiomáticas: no disponibles en la información proporcionada; deben evaluarse sobre el modelo base.
- Licencia Apache 2.0 heredada del modelo original, que permite uso comercial; el autor declara que todo el crédito del modelo pertenece al equipo de Qwen.
- La model card no detalla la longitud de contexto soportada ni los idiomas, lo que impide garantizar su comportamiento en produccion sin pruebas previas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/eval-apply/silvann_tq_D8E4_qwen3.5_122b_a10b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-122B-A10B
