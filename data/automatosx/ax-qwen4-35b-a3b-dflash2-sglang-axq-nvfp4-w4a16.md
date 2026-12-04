# AutomatosX/AX-Qwen4-35B-A3B-DFlash2-SGLang-AXQ-NVFP4-W4A16

## Resumen

AX-Qwen4-35B-A3B-DFlash2-SGLang-AXQ-NVFP4-W4A16 es una publicacion de pesos cuantizados del modelo base Qwen/Qwen4-35B-A3B, preparada por AutomatosX para su despliegue con SGLang sobre GPUs NVIDIA. El paquete combina los pesos objetivo completos en formato AXQ NVFP4 (W4A16, es decir, pesos en 4 bits y activaciones en 16 bits) con un lanzador configurado para decodificacion especulativa DFlash2, que descarga un drafter BF16 de RadixArk de 0,79 GB y verifica su hash antes de arrancar.

El modelo base es un transformer de tipo MoE (etiqueta qwen4_moe) con 35.000 millones de parametros nominales; el repositorio declara 56.823.261.843 parametros reales en los tensores safetensors, lo que sugiere un conteo que incluye componentes adicionales o expertos no activos. La publicacion resuelve un problema practico de despliegue: ofrecer una ruta reproducible para servir el modelo en cuantizacion NVFP4 con aceleracion especulativa sobre hardware Blackwell, empaquetada como imagen Docker de SGLang fijada por digest.

Es relevante ahora porque las cuantizaciones NVFP4 de 4 bits estan pensadas para las nuevas GPUs Blackwell (como la RTX PRO 6000 usada en la validacion del autor) y porque integra decodificacion especulativa de forma nativa en el lanzador. La licencia es Apache 2.0 y el repo ocupa 67,4 GB. No se trata de un modelo nuevo entrenado desde cero, sino de una distribucion cuantizada y un entorno de servicio del modelo Qwen4-35B-A3B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (etiqueta qwen4_moe), pesos objetivo en NVFP4 W4A16 |
| Parametros totales | 56.823.261.843 (segun safetensors); modelo base nominal 35B-A3B |
| Parametros activos | no disponible (el nombre del base indica A3B, ~3B activos, no confirmado en la informacion) |
| Longitud de contexto | no disponible para el modelo base; el lanzador DFlash2 usa 1.024 tokens de contexto de decodificacion |
| Tipos de cuantizacion | NVFP4 W4A16 (pesos 4 bits, activaciones 16 bits), formato compressed-tensors / AXQ |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), servido con SGLang; drafter BF16 alojado en RadixArk |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE), segun la etiqueta qwen4_moe del repositorio. Esta publicacion no entrena el modelo: toma los pesos del base y los convierte a cuantizacion NVFP4 con esquema W4A16, donde los expertos enrutados se almacenan en 4 bits y las activaciones se mantienen en 16 bits. El formato emplea compressed-tensors y la herramienta AXQ del autor. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO, ya que la model card no los detalla.

La innovacion tecnica principal es la integracion de decodificacion especulativa DFlash2 en el lanzador de SGLang. El script `serve_dflash2.py` activa DFlash2 por defecto con tamano de bloque 8, cache KV del drafter en BF16, verificacion por bloques, contexto de 1.024 tokens y una peticion concurrente. El drafter BF16 (0,79 GB) se descarga desde RadixArk y se verifica su configuracion y hash de pesos. Existe una opcion `--check` para validar tamanos de fichero y hashes antes de arrancar, y un modo offline con `--draft-dir`. La validacion del autor confirma que la generacion greedy directa y asistida coincide en prompts de aritmetica y geografia, pero diverge en una continuacion de codigo Python en el token 16 de 32, por lo que no se establece equivalencia exacta ni una mejora de velocidad medida.

## Capacidades

- Generacion de texto: el pipeline declarado es text-generation y la validacion incluye prompts de aritmetica, geografia y continuacion de codigo.
- Razonamiento aritmetico basico: el ejemplo de la model card resuelve "6 times 7" con temperatura 0.
- Continuacion de codigo: validada con un prompt de Python, aunque con divergencia respecto a la generacion directa a partir del token 16.
- Decodificacion especulativa: soporte nativo de DFlash2 con verificacion por bloques y drafter BF16.
- Servicio compatible con API OpenAI: el lanzador expone `/v1/chat/completions` en el puerto 30000.
- Capacidades multilingues: no disponibles en la informacion.
- Tool calling, function calling, agentes, vision, audio o modo thinking: no disponibles en la informacion proporcionada.

## Casos de uso

- Servicio de inferencia en produccion sobre Blackwell: el paquete permite arrancar un endpoint compatible con la API de OpenAI mediante SGLang y Docker, adecuado para equipos que ya operan GPUs Blackwell y quieren servir el modelo con pesos de 4 bits.
- Evaluacion de cuantizacion NVFP4: util para investigadores que comparan la calidad de la cuantizacion W4A16 frente al modelo base BF16, ya que el autor documenta la divergencia de tokens entre generacion directa y asistida.
- Investigacion en decodificacion especulativa: el lanzador DFlash2 con tamano de bloque 8 y verificacion por bloques sirve como banco de pruebas para medir el impacto del drafter en latencia y calidad.
- Despliegue reproducible con imagen fijada: el uso de un digest concreto de la imagen de SGLang y la verificacion de hashes facilitan entornos de CI/CD y auditoria de pesos en produccion.
- Prototipado de asistentes de codigo: la validacion con continuacion de Python sugiere uso en autocompletado o generacion de codigo, siempre con verificacion posterior por la divergencia observada.
- Pruebas de integracion de API: el endpoint `/v1/chat/completions` permite conectar el modelo a frameworks existentes de agentes o chat sin adaptadores adicionales.
- Entornos con restricciones de memoria: la cuantizacion de 4 bits reduce el peso del modelo frente a BF16, lo que facilita su despliegue en GPUs con menos VRAM que las necesarias para el modelo completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta una validacion cualitativa con tres prompts sobre una RTX PRO 6000 Blackwell Server Edition, indicando que no se midieron velocidad de throughput, calidad en contexto largo ni ejecucion nativa de MTP.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repo pesa 67,4 GB y el drafter 0,79 GB, por lo que se requiere una GPU con al menos esa capacidad de memoria para cargar pesos y cache.
- GPU recomendadas: NVIDIA con soporte NVFP4, como la RTX PRO 6000 Blackwell Server Edition usada en la validacion. No se confirma compatibilidad con A100, H100 ni RTX 4090, ya que NVFP4 esta orientado a Blackwell.
- Consumer GPU: no disponible; el formato NVFP4 y el requisito de driver compatible limitan el uso a GPUs Blackwell.
- Despliegue: SGLang mediante Docker con NVIDIA Container Toolkit, imagen `lmsysorg/sglang` fijada por digest. Tambien se puede ejecutar con `--check` para validar antes de arrancar.
- Latencia y throughput: no disponibles; el autor no midio la mejora de velocidad de DFlash2 en esta ruta.
- Sistema operativo: Linux x86-64.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AX-Qwen4-35B-A3B-DFlash2-SGLang-AXQ-NVFP4-W4A16 | 56.823.261.843 (safetensors) | no disponible (DFlash2: 1.024) | NVFP4 W4A16 | Apache 2.0 | Hugging Face, SGLang |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B nominal | no disponible | BF16 (presumible) | Apache 2.0 | Hugging Face |
| AX-Qwen4-35B-A3B-AXQ-NVFP4-W4A16 | no disponible | no disponible | NVFP4 W4A16 | Apache 2.0 | Hugging Face (referenciado) |
| RadixArk/Qwen4-35B-A3B-Dflash2 (drafter) | 0,79 GB | no disponible | BF16 | no disponible | Hugging Face |

La comparativa se limita a variantes del mismo modelo base y su drafter, ya que la informacion no incluye modelos alternativos de otros autores con los que contrastar.

## Limitaciones y advertencias

- La validacion del autor es cualitativa y con tres prompts; no demuestra equivalencia exacta de salida ni mejora de velocidad de DFlash2.
- Divergencia observada en la continuacion de codigo Python a partir del token 16 de 32, lo que indica que la decodificacion asistida puede alterar la salida.
- No se midieron vision, calidad en contexto largo, throughput ni ejecucion nativa de MTP en esta ruta.
- El contexto de decodificacion DFlash2 es de solo 1.024 tokens y una peticion concurrente, lo que limita su uso en cargas concurrentes o contextos largos.
- Requiere hardware Blackwell con soporte NVFP4; no se confirma funcionamiento en GPUs Ampere o Hopper.
- La cuantizacion de 4 bits puede degradar la calidad frente al modelo base en tareas sensibles; no hay benchmarks publicados que lo cuantifiquen.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan evaluaciones de sesgo ni de seguridad.
- Idiomas soportados no disponibles; no se puede garantizar calidad multilingue.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del drafter de RadixArk, no indicada en la informacion.
- El drafter se descarga desde un repositorio externo; el lanzador verifica hashes, pero la disponibilidad upstream puede cambiar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AutomatosX/AX-Qwen4-35B-A3B-DFlash2-SGLang-AXQ-NVFP4-W4A16
- Pesos objetivo (provenance): https://huggingface.co/AutomatosX/AX-Qwen4-35B-A3B-AXQ-NVFP4-W4A16/tree/62609692d6ce2d0844912a4295d58276d97ff300
- Drafter RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2/tree/cb9d9b21871526620506c9a6fb4d3f5ffff1bdc7
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Configuracion DFlash2 del repo: `./dflash2_sglang.json`
- Verificacion CUDA: `./cuda_dflash2_check.json`
