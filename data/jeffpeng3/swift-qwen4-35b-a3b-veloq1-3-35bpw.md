# jeffpeng3/Swift-Qwen4-35B-A3B-VeloQ1-3.35bpw

## Resumen

Swift-Qwen4-35B-A3B-VeloQ1-3.35bpw es una cuantizacion de 3,35 bits por peso del modelo Swift-Qwen4-35B-A3B, un ajuste de Qwen4-35B-A3B realizado por el usuario ukisai. El autor de esta ficha, jeffpeng3, ha trasplantado los 130 tensores de atencion que diferencian a Swift del modelo original dentro del pack cuantizado VeloQ1-3.35bpw de doth4580, manteniendo el nucleo denso en BF16 sin cuantizar y los expertos MoE cuantizados sin cambios.

El modelo sigue una arquitectura MoE con atencion hibrida: 30 capas GatedDeltaNet y 10 capas QSA (atencion cuadratica selectiva), segun se deduce de la descripcion del parcheo. El repositorio declara 3.325.242.003 parametros en safetensors, aunque la nomenclatura del modelo base sugiere 35B totales con 3B activos; esta discrepancia no se resuelve en la informacion disponible.

Su relevancia es practica: esta disenado para ejecutarse en DGX Spark (GB10) mediante el runtime veloGB10, y Swift esta ajustado para `reasoning_effort="xhigh"` consumiendo bastantes menos tokens de razonamiento que el Qwen4 original. La licencia es Apache 2.0. El autor advierte que el trasplante esta verificado a nivel de tensor pero no validado de extremo a extremo en hardware GB10 en el momento de la subida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (30 capas GatedDeltaNet + 10 capas QSA) |
| Parametros totales | 3.325.242.003 (segun safetensors); la nomenclatura del base indica 35B |
| Parametros activos | 3B (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3,35 bpw (VeloQ1); nucleo denso en BF16 sin cuantizar; esquema asym_tfq5_chalice_v1 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un transformer con mezcla de expertos (MoE) y atencion hibrida. Segun la model card, Swift difiere del Qwen4-35B-A3B original en exactamente 130 tensores de atencion: 30 capas GatedDeltaNet con `in_proj_qkv`, `in_proj_z` y `out_proj`, y 10 capas QSA con `q_proj`, `k_proj`, `v_proj` y `o_proj`. Los expertos, PLE, MTP, embeddings y el tower de vision son identicos bit a bit al modelo original.

El proceso de construccion consistio en parchear esos 130 tensores de atencion, byte a byte, dentro de los shards BF16 del pack VeloQ1-3.35bpw, usando el delta publicado en theideaisthere/Qwen4-35B-A3B-Swift-Delta. El autor reporta aproximadamente un 99,98 % de exactitud bit a bit frente al Swift BF16 completo tras el redondeo. Los expertos MoE cuantizados no se modifican respecto al pack original. El repositorio incluye `swift_patch_manifest.json` con hashes por tensor antes y despues del parcheo. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens ni si hubo RLHF o DPO en el ajuste Swift original.

## Capacidades

- Generacion de texto y razonamiento: el modelo esta ajustado para `reasoning_effort="xhigh"` y consume menos tokens de razonamiento que el Qwen4 original.
- Razonamiento multi-paso con modo thinking: la model card menciona etiquetas think y un ajuste especifico para esfuerzo de razonamiento alto.
- Capacidades multimodales: el modelo base incluye un tower de vision que se conserva intacto en este pack.
- Mezcla de expertos con 3B parametros activos, lo que reduce el coste de inferencia frente a un modelo denso del mismo tamano total.
- Atencion hibrida con capas GatedDeltaNet (eficientes en secuencias largas) y capas QSA.
- Decodificacion especulativa: compatible con el drafter DWarp-v2 segun la model card.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible.

## Casos de uso

- Inferencia local en DGX Spark: el pack esta disenado especificamente para ejecutarse con el runtime veloGB10 en hardware GB10, con un peso de 32,2 GB que encaja en la memoria unificada del dispositivo.
- Razonamiento con esfuerzo alto en estaciones de trabajo: el ajuste para `reasoning_effort="xhigh"` con menor consumo de tokens de pensamiento lo hace adecuado para tareas de analisis complejo donde el coste por token de razonamiento importa.
- Aceleracion con decodificacion especulativa: el uso opcional del drafter DWarp-v2 permite aumentar el throughput en despliegues veloGB10 sin cambiar el modelo objetivo.
- Prototipado de pipelines multimodales: al conservar el tower de vision intacto, puede emplearse en tareas que combinen texto e imagen, siempre que el runtime lo soporte.
- Evaluacion de tecnicas de cuantizacion extrema: con 3,35 bpw y nucleo denso en BF16, sirve como banco de pruebas para estudiar el impacto de cuantizar solo los expertos MoE.
- Despliegue con licencia permisiva: la licencia Apache 2.0 permite integrarlo en productos comerciales sin restricciones de atribucion mas alla de las habituales.
- Reproducibilidad de parcheos: el manifiesto de hashes por tensor facilita auditar y replicar el proceso de trasplante en otros packs cuantizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 32,2 GB, por lo que se necesita al menos esa cantidad de memoria para cargar los pesos; en DGX Spark (GB10) se usa memoria unificada.
- GPU recomendadas: DGX Spark con GB10 es el objetivo declarado; no se documentan otras GPU compatibles con el runtime veloGB10.
- GPU de consumo: no disponible; el formato y el runtime estan orientados a GB10, no a GPU de escritorio convencionales.
- Opciones de despliegue: veloGB10 (runtime especifico del pack), opcionalmente con el drafter DWarp-v2. No se menciona compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. El autor indica que el trasplante no estaba validado de extremo a extremo en hardware GB10 en el momento de la subida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-VeloQ1-3.35bpw | 3,3B declarados (35B nominales, 3B activos) | no disponible | 3,35 bpw | Apache 2.0 | Hugging Face |
| ukisai/Swift-Qwen4-35B-A3B | 35B (3B activos) | no disponible | BF16 | no disponible | Hugging Face |
| doth4580/Qwen4-35B-A3B-VeloQ1-3.35bpw | 35B (3B activos) | no disponible | 3,35 bpw | no disponible | Hugging Face |
| Qwen4-35B-A3B (original) | 35B (3B activos) | no disponible | BF16 y otras | no disponible | Hugging Face |

## Limitaciones y advertencias

- El trasplante esta verificado a nivel de tensor (130 de 130 parcheados, con comprobaciones numericas puntuales), pero no se ha validado de extremo a extremo en hardware GB10 en el momento de la subida.
- La exactitud bit a bit frente al Swift BF16 completo es de aproximadamente el 99,98 % tras el redondeo, no del 100 %.
- Existe una discrepancia entre los 3.325.242.003 parametros declarados en safetensors y la nomenclatura de 35B del modelo base; conviene verificar el conteo real antes de planificar el despliegue.
- La cuantizacion a 3,35 bpw de los expertos MoE puede degradar la calidad frente al modelo en BF16; no se han publicado evaluaciones que cuantifiquen esa perdida.
- Dependencia de un runtime especifico (veloGB10) y de hardware GB10; no se documenta portabilidad a otros stacks de inferencia.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni limitaciones de contexto.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el pack de origen deben verificarse por si imponen condiciones adicionales.
- El modelo tiene 0 descargas y 0 likes, y no hay validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jeffpeng3/Swift-Qwen4-35B-A3B-VeloQ1-3.35bpw
- Modelo base Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Pack cuantizado de origen: https://huggingface.co/doth4580/Qwen4-35B-A3B-VeloQ1-3.35bpw
- Delta de Swift: https://huggingface.co/theideaisthere/Qwen4-35B-A3B-Swift-Delta
- Runtime veloGB10: https://github.com/sf-stav/veloGB10
