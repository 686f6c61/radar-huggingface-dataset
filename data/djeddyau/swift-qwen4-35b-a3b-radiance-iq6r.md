# djeddyau/Swift-Qwen4-35B-A3B-Radiance-IQ6R

## Resumen

Swift-Qwen4-35B-A3B-Radiance-IQ6R es una cuantizacion en formato `.rad` del modelo ukisai/Swift-Qwen4-35B-A3B, un ajuste fino orientado a razonamiento eficiente en tokens sobre Qwen/Qwen4-35B-A3B. Lo publica el usuario djeddyau y esta empaquetado para el runtime radiance sobre GPUs AMD RDNA4 (ROCm), con cuantizacion GPTQ combinada con codigos trellis de 6 bits y un drafter especulativo DFlash2 integrado. El contenedor pesa 67,19 GiB y contiene 21.685 tensores.

El modelo subyacente es un transformer de tipo mixture-of-experts con 35B parametros totales y 3B activos por token, lo que lo situa en la franja de modelos grandes pero con coste de inferencia contenido. La cuantizacion preserva en BF16 la tabla PLE de n-gramas, los embeddings de tokens, las hyper-connections y la torre de vision, mientras que las lineales del tronco pasan a int8 y los expertos enrutados a codigos trellis de 6 bits, con 38 expertos de alta energia protegidos en BF16.

Su relevancia es doble: por un lado demuestra un pipeline de cuantizacion especifico para hardware AMD RDNA4, un nicho con menos tooling que NVIDIA; por otro, integra decodificacion especulativa mediante un drafter DFlash2 fusionado en el propio contenedor, lo que reduce la latencia sin necesidad de servir un modelo auxiliar aparte. El pipeline declarado es image-text-to-text, por lo que conserva capacidad multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con torre de vision; derivado de Qwen4-35B-A3B |
| Parametros totales | 35B (modelo base) |
| Parametros activos | 3B (modelo base, MoE) |
| Longitud de contexto | 256k tokens (ventana servida por la configuracion incluida) |
| Tipos de cuantizacion | GPTQ + codigos trellis 6 bits (expertos enrutados); int8 GPTQ rotado (lineales del tronco); BF16 (PLE, embeddings, hyper-connections, torre de vision, 38 expertos de alta energia) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor `.rad` (radiance), 67,19 GiB, 21.685 tensores |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos: 35B parametros totales con 3B activos por token, lo que reduce el coste computacional por token frente a un denso equivalente. Incluye una torre de vision (pipeline image-text-to-text), una tabla PLE de n-gramas y hyper-connections, elementos que la cuantizacion mantiene en BF16 por su sensibilidad. El ajuste fino Swift del que deriva esta version esta disenado para razonamiento eficiente en tokens, con el modo thinking por defecto en `xhigh`.

La cuantizacion se realizo con `rad-convert` de radiance 2.9.0 usando la receta `qwen4-35b-a3b-iq6r-df2.recipe`. Los Grams de GPTQ se calcularon sobre las generaciones del modelo base (dataset gostar77/qwen4-35b-a3b-hessians), no sobre el finetune Swift, y los 38 expertos protegidos en BF16 se eligieron por alta energia en la proyeccion down segun esos Grams. Ningun peso cayo a round-to-nearest por falta de Gram. Se fusiono el drafter RadixArk DFlash2 en el contenedor (prefijo `draft.*`) y se omitio la cabeza MTP nativa. El vocabulario y la plantilla de chat estan integrados desde `tokenizer-compat/` de la release.

## Capacidades

- Generacion de texto y razonamiento con modo thinking configurable (por defecto `xhigh` en la configuracion incluida).
- Razonamiento eficiente en tokens gracias al ajuste fino Swift sobre el modelo base.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con torre de vision en BF16.
- Contexto largo de hasta 256k tokens con KV cache en int8.
- Decodificacion especulativa integrada mediante el drafter DFlash2 fusionado (`num-speculative-tokens: auto` por defecto).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Razonamiento de contexto largo en documentacion tecnica: la ventana de 256k tokens con KV en int8 permite cargar manuales o repositorios completos y hacer preguntas sobre ellos en una sola pasada, sin trocear el contexto.
- Analisis de imagenes con texto asociado: al conservar la torre de vision en BF16, el modelo puede procesar capturas, diagramas o documentos escaneados junto con instrucciones textuales en el mismo flujo.
- Inferencia en estaciones AMD RDNA4: el contenedor `.rad` esta pensado para servir en GPUs AMD con ROCm mediante radiance, cubriendo un nicho donde el tooling habitual (vLLM, TGI) tiene menos soporte.
- Razonamiento con coste controlado: los 3B parametros activos por token permiten servir un modelo de 35B con un coste computacional por token mucho menor que un denso del mismo tamano, adecuado para cargas interactivas.
- Reduccion de latencia en produccion: el drafter DFlash2 fusionado activa decodificacion especulativa automaticamente, lo que mejora el throughput en generacion autoregresiva sin desplegar un modelo auxiliar separado.
- Experimentacion con cuantizacion GPTQ + trellis: util para investigadores que quieran evaluar la perdida de calidad de los codigos trellis de 6 bits frente a BF16 en un MoE con expertos protegidos selectivamente.
- Prototipado de asistentes multimodales en local: el empaquetado en un unico contenedor con configuracion lista simplifica el despliegue en una maquina con suficiente RAM de host (~40 GiB solo para la tabla PLE en BF16).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el contenedor ocupa 67,19 GiB; se necesita ademas RAM de host de aproximadamente 40 GiB para la tabla PLE en BF16. El total de memoria del sistema debe cubrir pesos mas KV cache int8 para la ventana configurada.
- GPU recomendadas: GPUs AMD RDNA4 con soporte ROCm y la build de radiance con libr4d. No se especifican modelos concretos en la informacion disponible.
- Cabe en GPU consumer: no disponible; el requisito de RDNA4 y el tamano del contenedor apuntan a GPUs de gama alta o profesionales, pero no se detalla.
- Opciones de despliegue: radiance con `radiance --config qwen4-swift2-iq6r.yaml`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. La decodificacion especulativa DFlash2 esta activa por defecto (`num-speculative-tokens: auto`), lo que deberia reducir latencia frente a decodificacion estandar, pero sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Radiance-IQ6R | 35B totales / 3B activos | 256k | GPTQ + trellis 6 bits / int8 / BF16 | Apache 2.0 | `.rad` |
| ukisai/Swift-Qwen4-35B-A3B (base del quant) | 35B totales / 3B activos | no disponible | BF16 (original) | no disponible | safetensors (presumible) |
| Qwen/Qwen4-35B-A3B (modelo origen) | 35B totales / 3B activos | no disponible | BF16 (original) | no disponible | safetensors (presumible) |
| RadixArk/Qwen4-35B-A3B-Dflash2 (drafter) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Dependencia de hardware: requiere una build de radiance con libr4d y una GPU AMD RDNA4; no es portable a NVIDIA ni a otros runtimes sin reconversion.
- Calibracion sobre el modelo base: los Grams de GPTQ se calcularon sobre las generaciones del modelo base, no sobre el finetune Swift, lo que puede introducir un desajuste de calibracion respecto al modelo final.
- Perdida de precision: los expertos enrutados pasan a codigos trellis de 6 bits e int8 en el tronco; solo 38 expertos y algunas capas permanecen en BF16, por lo que cabe esperar cierta degradacion frente al original.
- Requisito de RAM: la tabla PLE en BF16 exige unos 40 GiB de RAM de host adicionales, lo que limita el despliegue en maquinas modestas.
- Riesgo de alucinacion: no se documenta en la informacion disponible, pero es inherente a los modelos generativos de este tamano.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se puede garantizar cobertura multilingue.
- Tool calling y agentes: no se confirma soporte en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar la licencia del modelo base y del finetune Swift, no detalladas aqui.
- Popularidad nula: cero descargas y cero likes en el momento de la consulta, sin validacion comunitaria del contenedor.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/djeddyau/Swift-Qwen4-35B-A3B-Radiance-IQ6R
- Modelo base del quant: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo origen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Dataset de Hessians: https://huggingface.co/datasets/gostar77/qwen4-35b-a3b-hessians
- Repositorio radiance: https://codeberg.org/StillDeadcode/radiance
