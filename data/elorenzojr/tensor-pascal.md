# Elorenzojr/Tensor-Pascal

## Resumen

Tensor Pascal es un fork independiente de llama.cpp desarrollado por Tensor Games (identificador de build `pascal-v1.0`) orientado a la inferencia de modelos de lenguaje actuales en la tarjeta NVIDIA Tesla P100 de 2016. El repositorio de Hugging Face no contiene pesos de modelo ni binarios: es una release de codigo fuente (licencia MIT) que incluye un arbol completo y un parche de 53 archivos y unas 7.150 lineas anadidas sobre el fork de Kmic-68 de llama.cpp.

El problema que aborda es que la P100 tiene HBM2 rapida y buena aritmetica FP16, pero carece de tensor cores, de instrucciones de dot product entero y de soporte hardware para FP8 o BF16, por lo que los formatos actuales caen en rutas lentas o rotas. Tensor Pascal implementa rutas reales en Pascal para FP8 (E4M3 software exacto), NVFP4, MXFP4 y BF16, ademas de atencion que lee la cache K/V de 8 bits directamente, prompts de mezcla de expertos a traves del producto FP16 fold, memoria de chat compartida entre conversaciones y logits perezosos.

Su relevancia practica radica en las cifras declaradas por el autor con una sola P100-PCIE-16GB: Qwen3.5-9B en FP8 pasa de salida NaN con 16,1 tok/s a 831,8 / 40,9 tok/s correctos, y Qwen3.5-9B Q6_K en servidor sube a unos 89 / 95 tok/s con MTP, permitiendo ademas 8 chats compartiendo 294.031 tokens de contexto en la misma tarjeta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Motor de inferencia (fork de llama.cpp/ggml) con kernels CUDA para sm_60; no es un modelo de pesos |
| Parametros totales | no disponible (no distribuye pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | Depende del modelo cargado; validado con Qwen3.5-9B hasta 262.144 tokens por chat compartiendo memoria |
| Tipos de cuantizacion | FP8 (E4M3 por software), NVFP4, MXFP4, BF16, Q6_K (layout especifico para HBM2); soporte GGUF estandar de llama.cpp |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (cargado via llama.cpp); distribucion propia en tar.gz de fuente y archivo de parche |

## Arquitectura y entrenamiento

No es un modelo entrenado, sino un motor de inferencia. Parte de llama.cpp/ggml (carga de modelos, GGUF, backend CUDA, servidor) y del fork de Kmic-68 como base Pascal, del que hereda el producto matricial FP16 "fold" con codigo maquina colocado a mano, la atencion fold de Pascal, los kernels matricial-vectoriales FP16 y el trabajo de servidor con MTP. El trabajo propio aportado en `patches/` anade rutas exactas de FP8 (E4M3), NVFP4, MXFP4 y BF16; decodificacion de pesos dentro del producto matricial sin copia FP16 intermedia; atencion que lee la cache K/V de 8 bits a cualquier ancho; prompts MoE mediante el producto FP16 fold para todo formato con decodificador FP16; fusion de pasos de generacion; un layout de pesos Q6_K pensado para HBM2 (un 12 % mas rapido en generacion) y logits perezosos que solo envian los 128 valores superiores por el bus PCIe.

La memoria de chat compartida asigna un unico pool de memoria de la tarjeta a todas las conversaciones, comprometiendo pagina a pagina. No hay datos de entrenamiento ni de ajuste (RLHF/DPO) porque el artefacto no entrena ningun modelo; las capacidades disponibles dependen completamente del modelo GGUF que se cargue.

## Capacidades

- Inferencia de LLM sobre Tesla P100-PCIE-16GB (`sm_60`), una sola tarjeta (desarrollada, probada y usada en ese hardware).
- Ejecucion de modelos cuantizados en FP8, NVFP4, MXFP4, BF16 y Q6_K con rutas especificas para Pascal.
- Cache K/V de 8 bits leida directamente por la atencion en todos los anchos.
- Prompts de mezcla de expertos acelerados con el producto FP16 fold, con decodificacion de pesos fusionada en el producto matricial.
- Memoria de chat compartida: 8 conversaciones de hasta 262.144 tokens compartiendo un pool de 294.031 tokens en 16 GB.
- Servidor con soporte MTP para generacion acelerada.
- Logits perezosos: solo los 128 valores superiores cruzan el bus PCIe.
- Compatibilidad con la pila llama.cpp: carga GGUF, servidor y backend CUDA.

## Casos de uso

- Despliegue de LLM de 9B en hardware heredado: con Qwen3.5-9B Q6_K el servidor alcanza unos 89 / 95 tok/s en una P100, lo que permite servir modelos que antes caian en fallbacks lentos o producian NaN en FP8.
- Servicio multiusuario en una sola tarjeta: la memoria de chat compartida admite 8 conversaciones simultaneas de hasta 262.144 tokens con un pool de 294.031 tokens, reduciendo el consumo tras cargar el servidor de 14.053 MiB a 9.853 MiB.
- Procesamiento de contextos largos sin particion de memoria: la atencion que lee la cache K/V de 8 bits a cualquier ancho hace viable mantener ventanas de decenas de miles de tokens en 16 GB de HBM2.
- Inferencia MoE en Pascal: con gpt-oss-20B MXFP4 los lotes de prompt de 2.048 tokens pasan de 822 a 1.398 tok/s, util para cargas con prompts grandes y modelos de mezcla de expertos.
- Formatos modernos sin fallback roto: FP8 E4M3 en software, NVFP4 y MXFP4 corrigen la salida NaN que el fork base producia con Qwen3.5-9B FP8 (de NaN a 40,9 tok/s de generacion correctos).
- Recuperacion de estaciones de trabajo o servidores con P100 para entornos de desarrollo y pruebas: Linux x86-64 (Ubuntu 24.04), driver 580 y CUDA 12.x bastan para compilar y ejecutar el motor sin adquirir GPU con tensor cores.
- Evaluacion comparativa de cuantizaciones sobre hardware fijo: el repositorio incluye tablas detalladas en `docs/PERFORMANCE.md` que permiten medir el coste de FP8 frente a NVFP4, MXFP4, BF16 y Q6_K en la misma tarjeta.

## Benchmarks y rendimiento

Datos declarados por el autor en una Tesla P100-PCIE-16GB. "Antes" corresponde al fork Kmic-68 sin los parches o a un paso previo propio, segun indica el documento original.

| Medicion | Antes | Con Tensor Pascal |
|---|---|---|
| Qwen3.5-9B FP8, prompt / generacion | 657,5 / 16,1 tok/s, salida NaN | 831,8 / 40,9 tok/s, correcta |
| Qwen3.5-9B NVFP4, prompt / generacion | 444,8 / 46,0 tok/s | 826,7 / 52,4 tok/s |
| Qwen3.5-4B BF16, prompt / generacion | 831,3 / 36,1 tok/s | 1.410,8 / 51,5 tok/s |
| gpt-oss-20B MXFP4 (MoE), lotes de prompt de 2.048 tokens | 822 tok/s (paso previo propio) | 1.398 tok/s |
| Qwen3.5-9B Q6_K servidor, un chat con MTP | 76,4 / 81,2 tok/s (dos pasos antes) | unos 89 / 95 tok/s |
| Chats en una tarjeta de 16 GB (Qwen3.5-9B Q6_K) | 3 chats de 65.536 tokens, fijos | 8 chats de hasta 262.144 tokens, 294.031 compartidos |
| Memoria de la tarjeta tras cargar el servidor | 14.053 MiB | 9.853 MiB |

No hay benchmarks de calidad de modelo (MMLU, HumanEval, GSM8K) porque el repositorio no publica pesos; las cifras anteriores miden velocidad y correccion de ejecucion del motor.

## Requisitos de hardware

- VRAM: una P100-PCIE-16GB; el servidor Qwen3.5-9B Q6_K ocupa 9.853 MiB tras cargar con Tensor Pascal (frente a 14.053 MiB de la version comparada).
- GPU soportada: Tesla P100-PCIE-16GB (`sm_60`), una tarjeta, desarrollada y probada. Tesla P100 SXM2 y Quadro GP100 comparten arquitectura pero no han sido probadas. Dos P100 no estan validadas para la memoria compartida.
- GPU no soportadas: GTX 10 series, P40 y P4 (`sm_61`, FP16 lento); Volta usa Tensor Volta; AMD Radeon RX Vega usa Tensor Vega; NVIDIA mas recientes, otras AMD, Intel y Apple deben usar llama.cpp estandar.
- Software: Linux x86-64 (base Ubuntu 24.04), NVIDIA driver 580 (probado 580.178.04), CUDA 12.x (probado 12.0 con GCC 12). CUDA 13 elimina Pascal y no puede compilarlo.
- No cabe en GPU consumer: el proyecto solo apunta a P100; no se ha validado en tarjetas domesticas.
- Opciones de despliegue: compilacion CMake del arbol fuente o aplicacion del parche sobre Kmic-68/llama.cpp (commit `4990369e6e52b362b6e4011d7d9c856bb8d04e20`), con el servidor incluido de llama.cpp y soporte MTP. Linux x86-64 es el unico sistema descrito.
- Latencia y throughput: segun la tabla de benchmarks (hasta 1.410,8 tok/s de prompt en Qwen3.5-4B BF16 y 95 tok/s de generacion en Qwen3.5-9B Q6_K con MTP).

## Comparativa con modelos similares

| Motor / fork | Hardware objetivo | Formatos de peso | Memoria de chat compartida | Licencia | Estado |
|---|---|---|---|---|---|
| Tensor Pascal (pascal-v1.0) | Tesla P100-PCIE-16GB (`sm_60`) | FP8 E4M3, NVFP4, MXFP4, BF16, Q6_K, GGUF | Si, 8 chats en 16 GB, validado con Qwen3.5-9B | MIT | Publicado como fuente; 0 descargas, sin binarios |
| Fork Kmic-68 de llama.cpp | Pascal | GGUF, FP16 fold | No | Segun llama.cpp | Base de Tensor Pascal; la memoria compartida y los formatos nuevos son aportacion propia |
| Tensor Volta | Volta | no disponible | no disponible | MIT (segun el propio autor) | Disponible en Hugging Face (Elorenzojr/Tensor-Volta) |
| Tensor Vega | AMD Radeon RX Vega | no disponible | no disponible | MIT (segun el propio autor) | Disponible en Hugging Face (Elorenzojr/Tensor-Vega) |
| llama.cpp estandar | NVIDIA modernas, AMD, Intel, Apple | GGUF completo | Gestion por proceso o servidor | MIT | Recomendado por el autor para hardware no Pascal |

## Limitaciones y advertencias

- Es una release de fuente: no incluye pesos ni binarios precompilados. El directorio del repo ocupa 0,0 GB y hay que compilarlo.
- Solo valida una Tesla P100-PCIE-16GB con Linux x86-64, driver 580 y CUDA 12.x; CUDA 13 no compila el proyecto.
- La fusion de pasos de generacion esta escrita para las capas recurrentes de Qwen3.5; la memoria de chat compartida solo se ha probado con Qwen3.5-9B.
- Los dos P100 no estan validados para memoria compartida; SXM2 y Quadro GP100 no se han probado.
- No es un fork oficial: no tiene afiliacion ni respaldo de llama.cpp, del fork Kmic-68, de NVIDIA ni de Qwen; no se deben reportar incidencias a esos proyectos.
- Las cifras de rendimiento son del autor en su propia tarjeta y no se acompanan de benchmarks de calidad del modelo.
- Licencia MIT, sin restricciones comerciales adicionales declaradas, aunque el autor no publica garantias ni soporte.
- Sin datos de idiomas, sesgos o alucinacion: dependen por completo del modelo GGUF que se cargue, no del motor.
- El proyecto tiene 0 descargas y 0 likes en Hugging Face y fue actualizado en diciembre de 2026, por lo que la comunidad de usuarios y la validacion independiente son practicamente inexistentes.

## Enlaces

- [Hugging Face: Elorenzojr/Tensor-Pascal](https://huggingface.co/Elorenzojr/Tensor-Pascal)
- [Descarga fuente: pascal-v1.0-src.tar.gz](https://huggingface.co/Elorenzojr/Tensor-Pascal/resolve/main/pascal-v1.0-src.tar.gz)
- [Parche: patches/pascal-v1.0.patch](https://huggingface.co/Elorenzojr/Tensor-Pascal/resolve/main/patches/pascal-v1.0.patch)
- [Arbol de codigo fuente](https://huggingface.co/Elorenzojr/Tensor-Pascal/tree/main/source)
- [Checksums SHA256SUMS](https://huggingface.co/Elorenzojr/Tensor-Pascal/resolve/main/SHA256SUMS)
- [Tensor Games](https://arcade.tensorgames.org)
- [Fork base: Kmic-68/llama.cpp](https://github.com/Kmic-68/llama.cpp)
- [Proyecto upstream: llama.cpp](https://github.com/ggml-org/llama.cpp)
- [Tensor Volta](https://huggingface.co/Elorenzojr/Tensor-Volta)
- [Tensor Vega](https://huggingface.co/Elorenzojr/Tensor-Vega)
- Documentacion interna citada: `docs/PERFORMANCE.md`, `docs/CONTRIBUTIONS.md`, `p100-docs/`
