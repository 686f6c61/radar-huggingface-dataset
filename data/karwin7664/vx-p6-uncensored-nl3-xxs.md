# karwin7664/VX-P6-Uncensored-NL3-XXS

## Resumen

VX-P6-Uncensored-NL3-XXS es una cuantización personalizada de 3 bits no lineal (`NL3_32`, tipo 51) del modelo MoE Qwen/Qwen3.8-Flash-Next en su variante sin censura (orcarouter/Qwen3.8-Flash-Next-Uncensored), publicada por el usuario karwin7664 bajo el ecosistema de motores de inferencia Xceed (VoltaXceed, CUDAXceed y forks por arquitectura). El modelo pesa algo más de 176.900 millones de parámetros totales, declara cerca de 1400 descargas y ocupa 77,2 GB en el repositorio del Hub.

El objetivo de esta ficha cuantizada es caber en el escalón de 48 GB de VRAM: usa un shard de GPU de 46,52 GB y un componente PLE (parameter lookup embeddings) `IQ4_NL` de 28,80 GB residente en RAM. Se trata de una cuantización recién generada (`copied_from_base_models_bytes = 0`), no una recopilación de bytes previos, y está pensada específicamente para VoltaXceed >= v0.1.1, con soporte de decodificación especulativa mediante el fichero universal `mtp.vxd`.

La relevancia actual es doble: por un lado, permite ejecutar un MoE de gran tamaño en GPUs Volta (V100) mediante pesos de 2,96 bits por peso; por otro, el tipo de cuantización `NL3_*` no está soportado por `llama.cpp` estándar, lo que limita su uso a los motores propios del autor. La licencia declarada es `qwen-community-1.0`, con restricciones que deben verificarse antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) transformer, según etiquetas `moe` y `qwen4exp`; detalles internos no disponibles |
| Parametros totales | 176.943.899.520 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el autor reporta pruebas de prefill hasta 32K) |
| Tipos de cuantizacion | `NL3_32` (tipo 51, 3 bits no lineal empaquetado L4) para expertos; `IQ4_NL` para PLE; fuente `Q8_0` |
| Idiomas soportados | en, ko, zh |
| Licencia | other / qwen-community-1.0 |
| Formato de pesos | GGUF (dos shards: `VX-P6-Uncensored-NL3-XXS-00001-of-00002.gguf` y `00002`) |

## Arquitectura y entrenamiento

La model card identifica el modelo como un MoE derivado de Qwen3.8-Flash-Next, con etiquetas `qwen4exp`, `moe` y `speculative-decoding`, y lo cuantiza a un formato propietario `NL3_32` de 3 bits no lineal con empaquetado L4, decodificado de forma nativa por VoltaXceed. Adicionalmente emplea una estrategia de descarga de embeddings PLE (`IQ4_NL`, 28,80 GB) a RAM para que el shard de GPU quepa en 48 GB. El modelo incorpora soporte de predicción multi-token (`mtp.vxd`) para decodificación especulativa, con un modo nominal `chain7c0.5` en la configuración TP-4+EP-4.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre procesos de RLHF, DPO o abliteration aplicados al modelo base sin censura. El proceso de cuantización sí está documentado: se partió de un `Q8_0` del modelo base no censurado y se generó una nueva cuantización, con `0` bytes copiados directamente de los modelos base, orientada a Volta V100 (sm_70) y a la familia de motores Xceed.

## Capacidades

- Generación de texto conversacional multilingüe en inglés, coreano y chino.
- Modelo de tipo MoE con gran capacidad de parámetros totales (cerca de 177B) y activación dispersa.
- Decodificación especulativa mediante MTP (`mtp.vxd`) para acelerar la generación autoregresiva.
- Ejecución en GPUs Volta (V100, Titan V), Turing, Ampere, Ada, Hopper y Blackwell a través de los distintos forks de Xceed.
- Soporte en el ecosistema `vx chat` y `vx serve` de VoltaXceed, con servidor HTTP en el puerto 8080.
- Capacidades de razonamiento multi-paso, código y matemáticas: no documentadas específicamente en la información disponible.
- Soporte de tool calling / function calling: no disponible.
- Capacidades de visión o audio: no disponibles.
- Capacidad de modo "thinking" y etiquetas think: no mencionada en la model card.

## Casos de uso

- Generación de código en pipelines de desarrollo: un MoE de cerca de 177B parámetros en 2,96 bpw es viable para asistencia de programación en entornos con GPUs V100 16GB encadenadas por NVLink, permitiendo despliegue en clústeres Legacy sin depender de GPUs más modernas.
- Atención al cliente automatizada en inglés, coreano y chino: el modelo soporta conversación multi-turno en los tres idiomas etiquetados, útil para empresas que atienden a esos mercados y prefieren un modelo sin censura para dominios sensibles (por ejemplo, contenido médico o legal).
- Investigación en interpretabilidad y red-teaming: la variante "uncensored/abliterated" facilita estudios sobre comportamiento no filtrado y evaluación de riesgos de modelos base sin restricciones, dado el punto de partida `orcarouter/Qwen3.8-Flash-Next-Uncensored`.
- Evaluación de cuantizaciones extremas (2,96 bits por peso): útil para investigadores que miden pérdida de calidad entre `Q8_0`, `NL3_32` y `NL3_CNY256` en un MoE de gran tamaño, comparando throughput y perplejidad en V100.
- Despliegue de servidor de inferencia en entornos con V100: `vx serve` expone una API conversacional compatible con endpoints, permitiendo sustituir modelos más pequeños en aplicaciones internas sin cambiar la interfaz.
- Benchmarking de decodificación especulativa (`mtp.vxd`) en configuraciones TP-4+EP-4: apropiado para ingenieros que miden la ganancia del modo `chain7c0.5` frente a decodificación estándar en clústeres de 4× V100-16GB NVLink.
- Investigación de modelos largos: la configuración permite prefill hasta 32K, útil para tareas de resumen o pregunta-respuesta sobre documentos largos en los idiomas soportados.

## Benchmarks y rendimiento

Los únicos datos de rendimiento reportados en la model card son de infraestructura en `V100-SXM2-16GB @ 1,053 MHz`, con `#120` prompts de 12 y 512 tokens, KV en f16, `relax 0.30`, `0 mismatches`:

| Configuración | Decode (+ mtp.vxd) | Prefill 4K | Prefill 16K | Prefill 32K |
|---|---|---|---|---|
| 3× V100-16GB NVLink (48 GB, PP-3, 97,9 % VRAM) | 187,24 tok/s (32,75 s) | 1.421,7 tok/s | 2.965,2 tok/s | 3.528,2 tok/s (9,29 s) |
| 4× V100-16GB NVLink (64 GB, TP-4+EP-4) | 272,70 tok/s (`chain7c0.5`; `c3`: 257,67) | 4.511,9 tok/s | 5.863,5 tok/s | 5.841,5 tok/s (5,61 s) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM mínima: 46,52 GB para el shard de GPU en el escalón de 48 GB (configuración de 3× V100-16GB NVLink con `PP-3` alcanza el 97,9 % de ocupación incluyendo MTP); adicionalmente se requieren 28,80 GB de RAM para el componente PLE `IQ4_NL`.
- Configuración recomendada de mayor rendimiento: 4× V100-16GB NVLink con `TP-4+EP-4` (64 GB, todo en VRAM).
- GPUs compatibles: Volta (V100, Titan V), Turing (RTX 6000/8000, 2080 Ti, T4), Ampere (A100, RTX 30), Ada (RTX 40, L40S, RTX 6000 Ada), Hopper (H100/H200/GH200) y Blackwell (B200, RTX PRO 6000, RTX 50, DGX Spark), siempre que se use el fork Xceed correspondiente.
- GPUs de consumo: no cabe en una RTX 4090 (24 GB) ni en GPUs únicas de 32 GB; el modelo está diseñado para 48 GB o más de VRAM agregada (multi-GPU).
- Motores de despliegue: VoltaXceed >= v0.1.1 (obligatorio para pesos `NL3_*`), CUDAXceed y forks por arquitectura; `llama.cpp` estándar no soporta `NL3_*`.
- Throughput de referencia (V100): 187,24 tok/s en 3× V100 y 272,70 tok/s en 4× V100 para decode; prefill hasta 5.863,5 tok/s en 16K.
- El autor recomienda la variante `VX-P6-Uncensored-NL3-CNY256` (55,5 GB) si se dispone de 64 GB+ de VRAM por su mayor precisión.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VX-P6-Uncensored-NL3-XXS (este) | 176,94B | no disponible | 187–273 tok/s decode en V100, hasta 5,86K tok/s prefill | qwen-community-1.0 | Hugging Face (karwin7664) |
| VX-P6-NL3-XXS (versión base) | 176,94B | no disponible | Comparte tamaño (48 GB VRAM, 2,96 bpw) | otras condiciones | Hugging Face (karwin7664) |
| VX-P6-Uncensored-NL3-CNY256 | 176,94B | no disponible | No disponible (55,5 GB, mayor precisión) | qwen-community-1.0 | Hugging Face (karwin7664) |
| Qwen/Qwen3.8-Flash-Next (base) | no disponible | no disponible | No disponible | qwen-community-1.0 | Hugging Face |

La comparativa con modelos externos de la misma categoría (MoE >100B) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- **Compatibilidad restringida**: los pesos `NL3_32` (tipo 51) solo se decodifican de forma nativa en VoltaXceed y forks Xceed; `llama.cpp` estándar no los soporta. No es un GGUF convencional portable a todas las herramientas.
- **Modelo "uncensored/abliterated"**: el punto de partida no censurado aumenta el riesgo de generar contenido ofensivo, peligroso o ilegal. No es adecuado para producción sin filtros externos.
- **Licencia**: `qwen-community-1.0`, categoría "other". No hay confirmación explícita de uso comercial libre en la información disponible; debe revisarse el archivo `LICENSE` antes de desplegar.
- **Idiomas**: solo inglés, coreano y chino. No hay garantías de calidad en castellano ni en otros idiomas.
- **Calidad de cuantización**: 2,96 bpw es una cuantización muy agresiva; se espera degradación significativa frente a `Q8_0` o incluso frente a `NL3-CNY256` (55,5 GB), aunque la model card no cuantifica la pérdida.
- **Riesgo de alucinación**: no evaluado; el modelo no proporciona modos de "thinking" verificables. Los datos de benchmark publicados son exclusivamente de rendimiento (tok/s) y no de calidad.
- **Contexto**: no se documenta la longitud máxima efectiva del contexto; las pruebas de 32K son de prefill en hardware concreto, no garantizan calidad en esa ventana.
- **Hardware**: no cabe en GPUs de consumo habituales; la arquitectura efectiva en GPU (MoE + PLE en RAM) implica requisitos de memoria host de ~28,8 GB adicionales.
- **Mantenimiento**: el ID se publicó el 30-11-2026 y se actualizó el 28-12-2026, sin likes ni documentación sobre evolución a medio plazo. Depende de un ecosistema propio pequeño (karwin7664) con riesgo de discontinuidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/VX-P6-Uncensored-NL3-XXS
- Modelo base no censurado: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- GGUF previo del base: https://huggingface.co/mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF
- Modelo base original: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Variante base XXS: https://huggingface.co/karwin7664/VX-P6-NL3-XXS
- Motor principal CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Forks (VoltaXceed, TuringXceed, AmpereXceed, AdaXceed, HopperXceed, BlackwellXceed): https://github.com/wjsghk7664/VoltaXceed (y repositorio análogo para cada arquitectura)
- Simulador de configuración GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X / Twitter del autor: https://x.com/CudaXceed
- Sponsors: https://github.com/sponsors/wjsghk7664
