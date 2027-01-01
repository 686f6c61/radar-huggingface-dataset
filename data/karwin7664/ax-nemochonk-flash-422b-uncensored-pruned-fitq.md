# karwin7664/AX-NemoChonk-Flash-422B-Uncensored-Pruned-FITQ

## Resumen

AX-NemoChonk-Flash-422B-Uncensored-Pruned-FITQ es un checkpoint cuantizado en formato FITQ 1.0 (Fewest-Instruction Trellis Quantization, extensión `.fitq`) del modelo Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored, a su vez derivado de mistralai/NemoChonk-Flash-422B-A24B-Preview. Lo publica el usuario karwin7664 y su proposito es ofrecer una version portátil en hardware del modelo MoE de 422B parámetros totales con 24B activos, reduciendo el peso a 172,15 GB mediante cuantización mixta de 3,35 bits por peso y poda previa.

El problema que resuelve es el despliegue de un MoE de gran tamano en GPUs NVIDIA de varias generaciones (Volta, Ampere, Ada, Hopper, Blackwell) y en Apple Metal sin reconvertir el checkpoint, gracias a que el formato `.fitq` es determinista y neutro respecto a la arquitectura. La variante "Uncensored" elimina las capas de rechazo del modelo base, orientandola a casos de uso donde se requiere menos restriccion en las respuestas.

Es relevante ahora porque demuestra que un MoE de 422B puede ejecutarse con un unico archivo de pesos portátil usando la toolchain CUDAXceed y el cuantizador fitq, aunque el ecosistema de ejecución es propio del autor y no los runners estándar (vLLM, llama.cpp, Ollama).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (derivada de mistralai/NemoChonk-Flash-422B-A24B-Preview) |
| Parametros totales | 422B (modelo base); checkpoint cuantizado y podado a 3,35 bpw |
| Parametros activos | 24B (indicado en el nombre del modelo base: A24B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ 1.0 / FITQ-128 trellis quantization, precisión mixta, objetivo 3,35 bits por peso (`--prefer-speed`, `--quality fast`, `--effort keep256`) |
| Idiomas soportados | en, ko, zh, ja |
| Licencia | mistral-5-ecosystem-open-weight-license (etiqueta `other`) |
| Formato de pesos | `.fitq` (modelo principal `model.fitq`, 172.145.477.126 bytes / 160,32 GiB) |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts de 422B parámetros totales con 24B activos por token, segun la nomenclatura del propio checkpoint (422B-A24B). El proceso de generacion de este checkpoint ha consistido en una poda previa (`prune_flash_422b_for_fitq.py --align 128`) y una cuantizacion posterior con `fitq v1.0.2` mediante el comando `fitq quantize --bpw 3.35 --prefer-speed --cards 2 --vision omit --mtp omit --quality fast --effort keep256`. El argumento `--vision omit` indica que el encoder de vision no se incluye en la cuantizacion, y `--mtp omit` que se omite el modulo de predicción multi-token del modelo original.

La cuantizacion FITQ 1.0 emplea una representacion trellis determinista y neutra respecto al hardware: el mismo archivo `.fitq` se ejecuta en CUDA con compute capabilities `sm_70`, `sm_80`, `sm_86`, `sm_89`, `sm_90`, `sm_100` y `sm_120`, y en Apple Metal a traves de CUDAXceed, sin reconversion especifica por arquitectura. La verificacion de integridad se realiza con `python -m fitq.verify --write-sha256`, `vx inspect` y un archivo `SHA256SUMS.txt`; el SHA-256 de `model.fitq` comienza por `2676dcbb...`. No se detalla en la informacion disponible la composicion del dataset de entrenamiento, el numero de tokens, ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto en ingles, coreano, chino y japones (segun los idiomas declarados en la model card).
- Razonamiento y codigo: capacidades heredadas del modelo base NemoChonk-Flash-422B-A24B-Preview, aunque no se documentan resultados concretos en esta ficha.
- Modo "Uncensored": los filtros de rechazo del modelo base se han eliminado en la variante Xylolabs previa a la cuantizacion, lo que permite obtener respuestas sobre temas que el modelo original rechazaria.
- Ejecucion portatil en hardware: un unico `.fitq` funciona en GPUs NVIDIA de Volta a Blackwell y en Apple Metal mediante CUDAXceed.
- Soporte de tool calling, function calling y agentes: no disponible (no se documenta en la informacion proporcionada).
- Capacidades multimodales: el encoder de vision se ha omitido en el proceso de cuantizacion, por lo que este checkpoint no es multimodal.
- Modo de razonamiento explicito (thinking mode): no se documenta.

## Casos de uso

- Despliegue de un MoE de 422B en una o dos GPUs de generacion media: con 3,35 bpw el checkpoint ocupa 172,15 GB, de modo que cabe en dos A100 80 GB o en configuraciones equivalentes usando CUDAXceed y sin reconvertir pesos.
- Ejecucion en Apple Silicon: el formato `.fitq` es compatible con Apple Metal, lo que permite ejecutar el mismo archivo en un Mac equipado con suficiente memoria unificada (por encima de 172 GB para carga completa en FP16 de pesos cuantizados), util para prototipado sin GPU NVIDIA.
- Investigacion sobre cuantizacion trellis: el checkpoint sirve como referencia reproducible (SHA-256 verificado, receta exacta de conversion) para comparar calidad frente a otros esquemas de cuantizacion como GGUF o AWQ.
- Generacion de texto sin restricciones editoriales: aplicable a escenarios creativos, generacion de ficcion o analisis de contenido sensible donde las politicas de rechazo del modelo alineado son un obstaculo.
- Evaluacion de modelos de codigo en produccion: el modelo base tiene capacidad de generacion de codigo; con CUDAXceed puede servir como backend de un servicio de autocompletado o generacion en pipelines internos, siempre que se valide la salida al estar la variante sin censura.
- Inferencia multilingue en el arco asiatico-oriental: soporta en, ko, zh, ja, adecuado para sistemas de traduccion o generacion en chino, japones y coreano en entornos donde se controla el hardware.
- Portabilidad entre generaciones de GPU: gracias a que el `.fitq` es neutro respecto al hardware, el mismo checkpoint puede pasar de un nodo con V100 a uno con A100 o H100 sin reconvertir.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 172,15 GB (160,32 GiB), por lo que se necesita al menos esa cantidad de memoria para cargar todos los pesos; no se documenta el overhead de runtime ni el consumo por contexto.
- GPU recomendadas: segun la model card, el modelo es ejecutable mediante CUDAXceed en Volta (V100, Titan V), Ampere (A100, CMP 170HX, RTX 30), Turing (T4, Quadro RTX 6000/8000, 2080 Ti), Ada (RTX 40, L40S, RTX 6000 Ada), Hopper (H100 SXM5/PCIe/NVL, H200, GH200) y Blackwell (B200, B300 Ultra, RTX PRO 6000, RTX 50, DGX Spark).
- Cabe en consumer GPU: no en una unica tarjeta, dado el tamano del checkpoint; solo en configuraciones multi-GPU o con memoria unificada muy grande.
- Opciones de despliegue: CUDAXceed (unico soportado) y forks por arquitectura como AmpereXceed, VoltaXceed, TuringXceed, HopperXceed, AdaXceed y BlackwellXceed. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| AX-NemoChonk-Flash-422B-Uncensored-Pruned-FITQ | 422B totales / 24B activos (cuantizado a 3,35 bpw) | no disponible | mistral-5-ecosystem-open-weight-license | Hugging Face, via CUDAXceed |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422B totales / 24B activos | no disponible | no disponible | Hugging Face (modelo base) |
| Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored | 422B totales / 24B activos | no disponible | no disponible | Hugging Face (variante sin censura previa) |

No se dispone de informacion sobre benchmarks comparativos ni sobre otros modelos cuantizados equivalentes en la misma categoria.

## Limitaciones y advertencias

- La condicion "uncensored" implica ausencia de mecanismos de rechazo: el modelo puede generar contenido inapropiado o sensible, lo que exige filtrado y supervision en produccion.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad y la cuantizacion agresiva a 3,35 bpw puede degradar la precision respecto al modelo base; no hay datos disponibles para cuantificarlo.
- El ecosistema de ejecucion es propio del autor (CUDAXceed y sus forks); no hay integracion documentada con vLLM, llama.cpp, Ollama o TGI, lo que limita la adopcion en infraestructuras estandar.
- El encoder de vision se ha omitido en la cuantizacion, por lo que el modelo no puede procesar imagenes aunque el base pudiera hacerlo.
- La licencia mistral-5-ecosystem-open-weight-license condiciona el uso comercial; debe revisarse el archivo LICENSE.md antes de desplegar.
- La ventana de contexto no esta documentada en la informacion disponible.
- El modelo solo soporta cuatro idiomas (en, ko, zh, ja); no se documenta soporte para espanol.
- La cuantizacion se ha realizado con `--quality fast`, lo que prioriza la velocidad de conversion sobre la calidad final frente a una conversion mas lenta.
- El checkpoint procede de un modelo "Preview" de su autor original, por lo que su comportamiento puede no ser representativo de una version final.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/AX-NemoChonk-Flash-422B-Uncensored-Pruned-FITQ
- Modelo base (sin censura): https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored
- Modelo base original: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Hub CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Simulador y guia de configuración GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Perfil en X: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
- Forks por arquitectura: https://github.com/wjsghk7664/AmpereXceed, https://github.com/wjsghk7664/VoltaXceed, https://github.com/wjsghk7664/TuringXceed, https://github.com/wjsghk7664/HopperXceed, https://github.com/wjsghk7664/AdaXceed, https://github.com/wjsghk7664/BlackwellXceed
- Cuantizador fitq-Volta: https://github.com/wjsghk7664/fitq-Volta
- Plantilla de despliegue en cloud: https://github.com/wjsghk7664/cudaxceed-cloud
