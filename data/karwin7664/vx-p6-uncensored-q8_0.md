# karwin7664/VX-P6-Uncensored-Q8_0

## Resumen

VX-P6-Uncensored-Q8_0 es un repack cuantizado en GGUF de 8 bits (8,50 bpw) del modelo orcarouter/Qwen3.8-Flash-Next-Uncensored, a su vez derivado de Qwen/Qwen3.8-Flash-Next. Lo publica el usuario karwin7664 dentro de su ecosistema de motores de inferencia Xceed (CUDAXceed, VoltaXceed y forks por arquitectura). El modelo es de tipo MoE (mixture of experts), con 176.943.899.520 parametros totales segun los metadatos del Hub, y esta orientado a generacion de texto conversacional sin censura ("uncensored").

La relevancia practica del artefacto no esta tanto en el modelo base como en el empaquetado: reduce el peso de un Q8_0 monolitico de 188,2 GB a 162,49 GB dividiendolo en 7 shards de menos de 20 GB (133,69 GB en Q8_0 no-PLE) mas una tabla PLE en IQ4_NL de 28,80 GB residente en RAM, y convierte todas las matrices densas 2D restantes de F32 a BF16. Ademas incluye un drafter especulativo universal `mtp.vxd` de 1,89 GB y soporte nativo para GPUs Volta (Tesla V100).

El modelo maneja ingles, coreano y chino, y se distribuye bajo licencia qwen-community-1.0 (etiquetada como "other" en el Hub).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), base Qwen3.8-Flash-Next; cuantizacion GGUF Q8_0 |
| Parametros totales | 176.943.899.520 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (los benchmarks se miden a 4K, 16K y 32K de KV) |
| Tipos de cuantizacion | Q8_0 (8,50 bpw no-PLE); tabla PLE en IQ4_NL; matrices densas 2D en BF16 |
| Idiomas soportados | en, ko, zh |
| Licencia | qwen-community-1.0 (license: other en el Hub) |
| Formato de pesos | GGUF (7 shards < 20 GB + shard 8 con PLE IQ4_NL) + `mtp.vxd` (1,89 GB) |
| Tamano del repo | 164,4 GB |
| Peso total en disco/RAM | 162,49 GB (133,69 GB Q8_0 + 28,80 GB PLE IQ4_NL) |
| Decodificacion especulativa | Si, drafter `mtp.vxd` de 1 capa (fingerprint 5a393b88a1ee86be) |
| Modelo base | Qwen/Qwen3.8-Flash-Next |
| Descargas / likes | 330 / 0 |

## Arquitectura y entrenamiento

Se trata de un modelo de arquitectura MoE derivado de Qwen3.8-Flash-Next (`qwen4exp`), en un linaje de cuantizacion que pasa por orcarouter/Qwen3.8-Flash-Next-Uncensored y mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF. La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron etapas de RLHF o DPO en el modelo base.

La intervencion tecnica del autor consiste en un reempaquetado completo en 8 bits: todas las matrices densas 2D F32 restantes se convierten a BF16 (quedando 0 matrices 2D en F32), se separa la tabla PLE de 28,80 GB en IQ4_NL en un shard propio y se divide el conjunto en shards de menos de 20 GB para descarga fiable y prefetch mmap en paralelo. El artefacto es 100 % compatible con GGUF estandar y con `llama.cpp`, y ademas corre de forma nativa en VoltaXceed (>= v0.1.3, prefill T64 Q8_0 en Volta y offload AVX2 de 4,06 GB/s por nucleo). Incluye un `mtp.vxd` universal con 0 mismatches de fingerprint para decodificacion especulativa de una capa.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, tag `conversational`).
- Razonamiento y generacion de codigo: no disponible como capacidad documentada explicitamente en la informacion facilitada.
- Tool calling / function calling: no disponible en la informacion facilitada.
- Agentes y razonamiento multi-paso: no disponible como capacidad documentada; el autor enfatiza la decodificacion especulativa (`mtp`) y el soporte MoE.
- Multilingue limitado a ingles, coreano y chino.
- Modo sin censura ("uncensored"), heredado de orcarouter/Qwen3.8-Flash-Next-Uncensored.
- Decodificacion especulativa mediante `mtp.vxd` (drafter de 1 capa, 1,89 GB).
- Compatibilidad declarada con endpoints (`endpoints_compatible`).
- Vision, audio y otras modalidades: no disponible.

## Casos de uso

- Investigacion sobre alineacion y censura: el modelo es un fine-tune "uncensored" del Qwen3.8-Flash-Next, adecuado para estudios comparativos de comportamiento entre un modelo alineado y su variante sin filtros, siempre que se cumpla la qwen-community-1.0.
- Ejecucion en GPUs Volta (Tesla V100 16 GB o 32 GB): el repack esta optimizado para VoltaXceed, con benchmarks reales sobre configuraciones de 1 y 4 V100; se puede desplegar en infraestructura antigua de centros de calculo sin migrar a Hopper o Blackwell.
- Despliegue multilingue en ingles, coreano y chino: generacion de texto conversacional en estos tres idiomas para aplicaciones de atencion al cliente o internas.
- Servicio autoalojado con cuantizacion completa de 8 bits: los shards de menos de 20 GB permiten descarga reanudable y prefetch mmap en paralelo, util en entornos con ancho de banda limitado o repositorios espejo.
- Aceleracion de inferencia mediante decodificacion especulativa: el drafter `mtp.vxd` de una capa reduce el coste de decode sin reentrenar el modelo objetivo.
- Evaluacion de rendimiento y reproduccion de benchmarks: el autor publica cifras de decode y prefill sobre 4x V100-16GB (PP-4), 4x V100-16GB NVLink y 1x V100-32GB/16GB, lo que permite validar el stack de inferencia en topologias concretas.
- Integracion en motores CUDAXceed/VoltaXceed con tags `endpoints_compatible`: para entornos que ya usan el ecosistema Xceed y necesitan un artefacto GGUF estandar compatible con `llama.cpp`.

## Benchmarks y rendimiento

Resultados verificados publicados por el autor sobre Tesla V100, con 12 prompts de 512 tokens (`#120`), KV f16 y `relax 0.30`:

| Hardware y topologia | Decode (+ `mtp.vxd`) | S4 prefill (`pf_hi`) |
|---|---:|---:|
| 4x V100-16GB (PP-4, multi-root PCIe x8, 877,5 MHz) | 88,14 tok/s | 32K: 742,3 tok/s |
| 4x V100-16GB NVLink (Gen3 x16, 1.053 MHz) | 78,69 tok/s | 4K: 206,2 / 16K: 376,8 tok/s |
| 1x V100-32GB (PCIe x16, 877,5 MHz) | 49,93 tok/s | 32K: 494,3 tok/s |
| 1x V100-16GB (PCIe x8, 877,5 MHz) | 30,60 tok/s | 32K: 392,3 tok/s |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el peso total en disco/RAM es de 162,49 GB (133,69 GB Q8_0 + 28,80 GB PLE IQ4_NL). La PLE reside en RAM; para carga completa con offload de la PLE, la VRAM necesaria es del orden de los 133,69 GB, lo que exige multi-GPU. Con offload adicional o ejecucion parcial en RAM las cifras no estan disponibles.
- GPUs recomendadas: configuraciones multi-GPU de Tesla V100 16 GB o 32 GB, con soporte nativo declarado en Volta (sm_70) y en los forks Ampere (A100, sm_80/86), Ada (L40S, RTX 40), Hopper (H100/H200) y Blackwell (B200, RTX 50) del hub CUDAXceed.
- Consumer GPU: 1x V100-16GB ya no es consumer; el README reporta 30,60 tok/s en una sola V100-16GB, pero con la PLE en RAM. No hay datos para RTX 4090 u otras consumer con la cuantizacion Q8_0 completa.
- Opciones de despliegue: CUDAXceed (hub unificado), VoltaXceed, TuringXceed, AmpereXceed, AdaXceed, HopperXceed y BlackwellXceed; tambien `llama.cpp` por compatibilidad GGUF estandar. Los tags indican `endpoints_compatible`.
- Latencia y throughput: ver la tabla de benchmarks anterior; el autor reporta 88,14 tok/s de decode con `mtp.vxd` en 4x V100-16GB y hasta 742,3 tok/s de prefill a 32K en la misma topologia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VX-P6-Uncensored-Q8_0 (este) | 176,9 B (MoE) | no disponible | Q8_0 + PLE IQ4_NL + BF16 | qwen-community-1.0 | Hugging Face, 330 descargas |
| Qwen/Qwen3.8-Flash-Next (base) | no disponible | no disponible | safetensors | qwen-community-1.0 | Hugging Face |
| orcarouter/Qwen3.8-Flash-Next-Uncensored | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF | no disponible | no disponible | GGUF (varias) | no disponible | Hugging Face |

No hay otros modelos de la misma categoria y tamano con especificaciones publicadas en la informacion disponible; los tres modelos comparables son todos predecesores directos del presente artefacto.

## Limitaciones y advertencias

- Modelo "uncensored": ha sido modificado para eliminar restricciones de contenido; no es adecuado para produccion sin filtros o moderacion adicionales.
- Riesgo de alucinacion: no hay benchmarks de calidad que permitan estimarlo; se recomienda evaluacion propia antes de uso en produccion.
- Idiomas: solo en, ko y zh; no se documenta castellano.
- Contexto: no se indica la longitud maxima soportada, aunque los benchmarks llegan a 32K.
- Licencia: qwen-community-1.0 (etiquetada como "other" en el Hub); hay que leer el archivo LICENSE antes de uso comercial, ya que la informacion disponible no aclara los terminos.
- Tamano: 162,49 GB en Q8_0 exigen infraestructura multi-GPU; no es desplegable en una sola consumer GPU.
- Dependencias: el rendimiento publicado depende del stack CUDAXceed/VoltaXceed; en `llama.cpp` estandar el rendimiento puede diferir.
- La tarjeta incluye enlaces de afiliado y promociones de servicios cloud (Vast.ai, RunPod) del autor; no afectan al modelo pero conviene separar el contenido tecnico del promocional.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-P6-Uncensored-Q8_0
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Variante uncensored: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- GGUF previo: https://huggingface.co/mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF
- CUDAXceed (hub): https://github.com/wjsghk7664/CUDAXceed
- VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- TuringXceed: https://github.com/wjsghk7664/TuringXceed
- AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- AdaXceed: https://github.com/wjsghk7664/AdaXceed
- HopperXceed: https://github.com/wjsghk7664/HopperXceed
- BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Simulador y setup GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Perfil X del autor del motor: https://x.com/CudaXceed
- Template cloud: https://github.com/wjsghk7664/cudaxceed-cloud
