# AutomatosX/AX-Qwen4-35B-A3B-DFlash2-SGLang-AXQ-NVFP4-W4A16

## Resumen

AX-Qwen4-35B-A3B-DFlash2-SGLang-AXQ-NVFP4-W4A16 es una distribución cuantizada del modelo Qwen4-35B-A3B de Qwen, publicada por AutomatosX. Se trata de una versión en formato NVFP4 (W4A16) de los pesos del modelo base, empaquetada junto con un launcher de SGLang configurado para decodificación especulativa DFlash2 sobre GPUs NVIDIA. El objetivo es ofrecer una ruta de despliegue lista para producción con pesos de 4 bits en los expertos enrutados y activaciones de 16 bits, reduciendo el peso en disco y memoria a cambio de una pérdida de precisión controlada.

El modelo base es un transformer de tipo MoE (mezcla de expertos) con 35B parámetros nominales, aunque el repositorio safetensors reporta 56.823.261.843 parámetros totales, lo que sugiere que la cifra "35B-A3B" del nombre alude a parámetros activos (~3B por token) y el total real es mayor. La distribución incluye además un drafter BF16 de RadixArk (0,79 GB) que se descarga aparte y se verifica por hash, habilitando decodificación especulativa con block size 8 y caché KV en BF16.

La relevancia de esta ficha es doble: por un lado, documenta una receta de cuantización NVFP4 con `compressed-tensors` para un MoE grande; por otro, muestra el estado del arte en despliegue con SGLang y decodificación especulativa en GPUs Blackwell. La licencia Apache 2.0 facilita su uso comercial, aunque la validación publicada por el autor es limitada y no incluye mediciones de throughput ni de calidad a contexto largo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con expertos enrutados cuantizados en NVFP4 |
| Parametros totales | 56.823.261.843 (según safetensors del repo) |
| Parametros activos | ~3B (según nomenclatura A3B del nombre; no confirmado en la model card) |
| Longitud de contexto | No disponible (el launcher usa 1.024 tokens para la verificación especulativa, no es el contexto del modelo) |
| Tipos de cuantizacion | NVFP4 W4A16 (pesos 4 bits en expertos, activaciones 16 bits); formato compressed-tensors |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), 67,4 GB en repo; drafter BF16 aparte (0,79 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura de mezcla de expertos (MoE), donde cada token activa un subconjunto de expertos (~3B parámetros activos según el nombre). La distribución de AutomatosX no reentrena el modelo: aplica cuantización AXQ NVFP4 sobre los pesos del modelo base, manteniendo las activaciones en 16 bits (W4A16). Los expertos enrutados son los que se cuantizan a 4 bits, mientras que el resto de componentes (atención, embeddings, capas densas) presumiblemente permanecen en mayor precisión, aunque la model card no detalla el esquema capa por capa.

La innovación técnica principal es el empaquetado con SGLang y decodificación especulativa DFlash2: un drafter BF16 de RadixArk genera borradores que el modelo objetivo verifica en bloque (block verification), con block size 8, caché KV del drafter en BF16 y una petición concurrente. El launcher verifica tamaños de fichero y hashes del drafter antes de arrancar. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO en el modelo base; esos datos corresponden a la model card original de Qwen, no incluida aquí.

## Capacidades

- Generación de texto: el pipeline declarado es `text-generation`; la model card solo valida tres prompts de texto (aritmética, geografía y continuación de código Python).
- Razonamiento aritmético y geográfico: en la validación del autor, la generación greedy directa y asistida produjo IDs de token idénticos en esos dos casos.
- Generación de código: la continuación Python divergió en el token 16 de 32 respecto a la generación directa, lo que indica que la decodificación especulativa no garantiza equivalencia exacta en todos los casos.
- Tool calling / function calling: no disponible en la información proporcionada.
- Agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; el campo de idiomas del repo está vacío.
- Capacidades especiales: decodificación especulativa DFlash2 con block size 8; no se midieron MTP nativo, visión ni calidad a contexto largo en esta ruta.

## Casos de uso

- Despliegue de inferencia de texto en GPUs Blackwell: el launcher de SGLang y los pesos NVFP4 están pensados para ejecutarse en una RTX PRO 6000 Blackwell Server Edition, lo que permite servir un MoE de ~57B parámetros totales en una sola GPU profesional con pesos de 4 bits.
- Servicio de chat con API compatible OpenAI: el endpoint `/v1/chat/completions` documentado permite integrar el modelo en aplicaciones existentes sin cambiar el cliente, usando `temperature=0` para respuestas deterministas.
- Pruebas de decodificación especulativa en producción: el paquete incluye verificación de hashes del drafter y un modo `--check`, útil para equipos que quieran evaluar DFlash2 antes de adoptarlo en un pipeline real.
- Prototipado de asistentes de código: la validación incluye una continuación de Python, y el formato de pesos permite servir el modelo para autocompletado o generación de código, siempre que se acepte la posible divergencia en la salida frente a la generación directa.
- Investigación en cuantización NVFP4: el repo sirve como referencia reproducible de una receta AXQ W4A16 sobre un MoE, con pesos y configuración de SGLang fijados por hash.
- Evaluación de infraestructura en contenedor: el comando Docker con `--shm-size=16g`, montaje de caché HF y puerto local facilita desplegar el modelo en entornos aislados o air-gapped montando el drafter previamente descargado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta una validación cualitativa sobre tres prompts (aritmética, geografía y continuación Python) en una RTX PRO 6000 Blackwell Server Edition, y advierte explícitamente que "this sample establishes neither exact output equivalence nor a measured speedup". No hay datos de MMLU, HumanEval, GSM8K ni de throughput o latencia medidos.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos del objetivo ocupan 67,34 GB en disco; con activaciones de 16 bits y caché KV, se necesita una GPU con al menos ~70-80 GB de memoria para cargar el modelo completo en NVFP4.
- GPU recomendadas: RTX PRO 6000 Blackwell Server Edition (la usada en la validación del autor); GPUs Blackwell con suficiente VRAM para alojar 67 GB de pesos.
- ¿Cabe en consumer GPU? No con los pesos completos en NVFP4; 67 GB excede la VRAM de cualquier GPU de consumo actual (RTX 4090 tiene 24 GB). No se documentan variantes GGUF ni cuantizaciones de menor tamaño en este repo.
- Opciones de despliegue: SGLang (imagen `lmsysorg/sglang` fijada por digest), con Docker y NVIDIA Container Toolkit; el drafter se descarga aparte desde RadixArk o se monta en modo offline con `--draft-dir`.
- Latencia y throughput: no disponibles; el autor no midió speedup ni throughput en esta ruta.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AX-Qwen4-35B-A3B-DFlash2 (este) | 56,8B totales / ~3B activos | No disponible | NVFP4 W4A16 | Apache 2.0 | Hugging Face, SGLang |
| Qwen4-35B-A3B (base) | 35B nominales / ~3B activos | No disponible | BF16 original | Apache 2.0 (según base) | Hugging Face |
| AX-Qwen4-35B-A3B-AXQ-NVFP4-W4A16 (sin DFlash2) | 56,8B totales | No disponible | NVFP4 W4A16 | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks para comparar rendimiento entre estas variantes. La diferencia principal entre las tres es el empaquetado: el modelo base en BF16, la versión NVFP4 sin decodificación especulativa y esta versión con DFlash2 y launcher de SGLang.

## Limitaciones y advertencias

- La validación publicada es muy limitada: tres prompts, sin medición de speedup, sin evaluación de calidad a contexto largo y sin pruebas de MTP nativo ni visión.
- La generación asistida por DFlash2 divergió de la generación directa en el token 16 de 32 en la continuación Python, por lo que no se garantiza equivalencia exacta de salida.
- No hay información sobre sesgos, riesgo de alucinación ni comportamiento multilingüe; el campo de idiomas está vacío en el repo.
- La cuantización NVFP4 W4A16 introduce pérdida de precisión respecto al modelo base en BF16; no se documenta la degradación medida.
- El launcher está fijado a una imagen Docker concreta por digest y a un drafter verificado por hash; cambios en el entorno pueden romper la reproducibilidad.
- La configuración por defecto usa 1.024 tokens de contexto y una sola petición concurrente para la verificación especulativa, lo que no representa un despliegue de producción a gran escala.
- Aunque la licencia es Apache 2.0, conviene verificar la licencia del modelo base Qwen4-35B-A3B y del drafter de RadixArk antes de uso comercial.
- El tamaño de 67,4 GB en disco y la necesidad de GPU Blackwell limitan el despliegue a infraestructura profesional.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/AutomatosX/AX-Qwen4-35B-A3B-DFlash2-SGLang-AXQ-NVFP4-W4A16
- Pesos del objetivo (provenance): https://huggingface.co/AutomatosX/AX-Qwen4-35B-A3B-AXQ-NVFP4-W4A16/tree/62609692d6ce2d0844912a4295d58276d97ff300
- Drafter RadixArk DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2/tree/cb9d9b21871526620506c9a6fb4d3f5ffff1bdc7
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Configuración DFlash2 fijada: `./dflash2_sglang.json` (en el repo)
- Contadores de verificación por prompt: `./cuda_dflash2_check.json` (en el repo)
