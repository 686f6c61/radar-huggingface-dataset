# Elorenzojr/Tensor-Pascal

## Resumen

Tensor Pascal es una bifurcación de llama.cpp orientada a acelerar la inferencia de modelos de lenguaje modernos en la NVIDIA Tesla P100 (arquitectura Pascal, `sm_60`, 16 GB de HBM2). La desarrolla Tensor Games y se apoya en la base previa de Kmic-68/llama.cpp. El problema que aborda es concreto: la P100 carece de tensor cores, de instrucciones de dot product entero y de soporte hardware para FP8 o BF16, de modo que los formatos actuales caen en rutas lentas o incorrectas (el FP8 de Qwen3.5-9B llegaba a producir NaN).

La propuesta añade rutas software exactas para FP8 (E4M3), NVFP4, MXFP4 y BF16, atención que lee directamente la caché K/V de 8 bits, prompts de mezcla de expertos a través del producto matricial FP16 del fork base, decodificación de pesos dentro del producto matricial, pasos de generación fusionados, un layout de pesos Q6_K optimizado para HBM2 y logits perezosos (solo los 128 valores superiores cruzan PCIe). Además introduce memoria de chat compartida: varios chats dibujan de un mismo pool de VRAM de la tarjeta.

Es relevante porque demuestra que una GPU de 2016 puede servir modelos de la generación actual con rendimiento utilizable: en una P100-PCIE-16GB, Qwen3.5-9B FP8 pasa de 16,1 tok/s con salida NaN a 40,9 tok/s correctos, y ocho chats de hasta 262.144 tokens comparten la memoria de una sola tarjeta. Es una release de código fuente (identificador de build `pascal-v1.0`, licencia MIT): no incluye pesos ni binarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo: es un motor de inferencia (bifurcación de llama.cpp/ggml) con kernels CUDA para Pascal |
| Parametros totales | No disponible (no incluye pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | Hasta 262.144 tokens por chat en la configuración validada (8 chats compartiendo 294.031 páginas de memoria en 16 GB) |
| Tipos de cuantizacion | FP8 (E4M3, software exacto), NVFP4, MXFP4, BF16 (software), Q6_K (layout específico para HBM2), caché K/V de 8 bits |
| Idiomas soportados | No disponible (depende del modelo cargado) |
| Licencia | MIT |
| Formato de pesos | GGUF (cargado por llama.cpp); el repositorio distribuye código fuente en `pascal-v1.0-src.tar.gz` y el parche `pascal-v1.0.patch` |

## Arquitectura y entrenamiento

Tensor Pascal no entrena ningún modelo. Es un conjunto de 53 archivos modificados y unas 7.150 líneas añadidas sobre el fork Kmic-68 de llama.cpp/ggml (commit base `4990369e6e52b362b6e4011d7d9c856bb8d04e20`). La contribución propia incluye: formatos de peso en Pascal (FP8 E4M3, NVFP4, MXFP4 y BF16 mediante rutas software exactas), memoria de chat compartida con asignación página a página, atención que lee la caché K/V de 8 bits directamente en todos los anchos, prompts MoE canalizados por el producto matricial "fold" FP16, decodificación de pesos dentro del producto matricial sin copia intermedia FP16, pasos de generación fusionados, un layout Q6_K pensado para el ancho de banda de HBM2 (alrededor de un 12 % más rápido en generación) y logits perezosos que envían solo los 128 valores superiores por el bus PCIe.

El fork base aporta el producto matricial FP16 "fold" con código máquina colocado a mano, la atención fold de Pascal, los kernels matricial-vector FP16 y el trabajo de servidor con MTP (multi-token prediction). La fusión de pasos de generación está escrita para las capas recurrentes de Qwen3.5, y la memoria de chat compartida solo se ha probado con Qwen3.5-9B. La validación se hizo en una única P100-PCIE-16GB bajo Linux x86-64 (base Ubuntu 24.04), driver NVIDIA de la serie 580 (probado 580.178.04) y CUDA 12.x (probado 12.0 con GCC 12 como compilador host); CUDA 13 eliminó soporte de Pascal y no puede compilarlo.

## Capacidades

- Inferencia de LLM en GGUF con llama.cpp y backend CUDA compilado para `sm_60`.
- Ejecución de modelos en FP8 (E4M3), NVFP4, MXFP4 y BF16 sin hardware nativo para esos formatos, con resultados numéricamente correctos.
- Servidor HTTP de llama.cpp con caché K/V de 8 bits y multi-chat con memoria de tarjeta compartida.
- Decodificación especulativa mediante MTP (multi-token prediction) en el servidor.
- Rutas de prompt para modelos MoE a través del producto matricial FP16 del fork base.
- Logits perezosos para reducir tráfico PCIe en la transferencia de salida.
- Layout Q6_K optimizado para HBM2.
- No es un modelo de lenguaje: no aporta generación de texto, visión, audio ni capacidades cognitivas por sí mismo; todo depende del GGUF cargado.

## Casos de uso

- Reutilización de parques de Tesla P100: sirve para poner a trabajar tarjetas de 16 GB compradas para cálculo científico en cargas de inferencia con modelos actuales, dentro de las limitaciones de formato y sin soporte de tensor cores.
- Servicio multi-chat sobre una sola tarjeta: con memoria compartida ya validada con Qwen3.5-9B Q6_K, ocho conversaciones de hasta 262.144 tokens conviven en 16 GB usando 9.853 MiB frente a 14.053 MiB antes.
- Ejecución de modelos cuantizados en FP8/NVFP4/MXFP4 en entornos sin hardware Blackwell/Hopper: los formatos que antes fallaban con NaN o caían a rutas lentas ahora producen salida correcta con mayor rapidez.
- Prototipado y evaluación de modelos MoE medianos (por ejemplo gpt-oss-20B MXFP4): los lotes de prompt de 2.048 tokens alcanzan 1.398 tok/s en la tarjeta de referencia.
- Despliegue on-premise con requisitos de soberanía del dato: al ser código MIT en local, puede instalarse en servidores internos sin depender de API externas.
- Investigación sobre kernels CUDA y cuantización: el parche de 53 archivos sirve como base para reproducir y extender técnicas de decodificación de pesos en el producto matricial y de layout de pesos ajustado al ancho de banda de memoria.
- Pruebas de integración continua con casos de regresión de formatos numéricos: los checksums (`SHA256SUMS`) y el identificador de build `pascal-v1.0` permiten fijar versiones reproducibles.

## Benchmarks y rendimiento

Mediciones publicadas en la model card, todas sobre una Tesla P100-PCIE-16GB; "antes" es el fork Kmic-68 sin los parches de Tensor Pascal o el paso propio anterior cuando la tabla lo indica.

| Medicion | Antes | Con Tensor Pascal |
|---|---|---|
| Qwen3.5-9B FP8, prompt / generacion | 657,5 / 16,1 tok/s, salida NaN | 831,8 / 40,9 tok/s, correcta |
| Qwen3.5-9B NVFP4, prompt / generacion | 444,8 / 46,0 tok/s | 826,7 / 52,4 tok/s |
| Qwen3.5-4B BF16, prompt / generacion | 831,3 / 36,1 tok/s | 1.410,8 / 51,5 tok/s |
| gpt-oss-20B MXFP4 (MoE), lotes de prompt de 2.048 tokens | 822 tok/s (paso anterior propio) | 1.398 tok/s |
| Qwen3.5-9B Q6_K en servidor, un chat con MTP | 76,4 / 81,2 tok/s (antes de los dos ultimos pasos) | alrededor de 89 / 95 tok/s |
| Chats en una tarjeta de 16 GB (Qwen3.5-9B Q6_K) | 3 chats de 65.536 tokens, fijos | 8 chats de hasta 262.144 tokens, compartiendo 294.031 |
| Memoria de tarjeta tras cargar el servidor | 14.053 MiB | 9.853 MiB |

No hay tablas de MMLU, HumanEval, GSM8K ni similares: no aplican porque no se publican pesos de modelo. El detalle completo está en `docs/PERFORMANCE.md` del repositorio.

## Requisitos de hardware

- GPU mínima y validada: una Tesla P100-PCIE-16GB con capacidad de cálculo `sm_60` y 16 GB de HBM2.
- Tesla P100 SXM2 y Quadro GP100: misma arquitectura, no probadas.
- Dos P100: la memoria de chat compartida está escrita para ello pero no validada.
- Otras Pascal (GTX 10, P40, P4, `sm_61`): no soportadas por su FP16 lento.
- Volta: el proyecto recomienda Tensor Volta; NVIDIA más reciente, AMD, Intel y Apple: llama.cpp estándar.
- Software: Linux x86-64, compilador GCC 12 como compilador host de CUDA, CUDA 12.x (CUDA 13 no compila Pascal), driver NVIDIA serie 580.
- Compilación: `cmake -DGGML_CUDA=ON -DCMAKE_CUDA_ARCHITECTURES=60` con `-DLLAMA_CUDA_NCCL=OFF`.
- VRAM estimada: depende del modelo cargado; con Qwen3.5-9B Q6_K y servidor de 8 chats, 9.853 MiB de ocupación de tarjeta.
- Throughput de referencia: 1.410,8 tok/s de prompt y 51,5 tok/s de generación con Qwen3.5-4B BF16; alrededor de 89 / 95 tok/s en servidor con Qwen3.5-9B Q6_K y MTP.
- Opciones de despliegue: servidor propio de llama.cpp incluido en el árbol fuente y compilación manual con CMake; no se distribuyen binarios precompilados.

## Comparativa con modelos similares

| Proyecto | Objetivo | Formatos clave | Memoria compartida | Licencia | Estado |
|---|---|---|---|---|---|
| Tensor Pascal (este) | Tesla P100 (`sm_60`, 16 GB) | FP8 E4M3, NVFP4, MXFP4, BF16 software, Q6_K HBM2 | Sí, 8 chats con pool común | MIT | Release de fuente, `pascal-v1.0` |
| Kmic-68/llama.cpp | Base Pascal de este proyecto | FP16 fold, atención fold | No (3 chats fijos con Qwen3.5-9B Q6_K) | MIT (inherida) | Commit `4990369e6e52b362b6e4011d7d9c856bb8d04e20` |
| Tensor Volta (mismo autor) | GPUs Volta | No disponible en la informacion | No disponible | No disponible | No disponible |
| llama.cpp estándar | NVIDIA reciente, AMD, Intel, Apple | FP16, BF16, cuantizaciones GGUF habituales | No disponible | MIT | Activo |

## Limitaciones y advertencias

- No incluye pesos ni binarios: es código fuente. Sin un GGUF no hay capacidad de lenguaje.
- La fusión de pasos de generación está escrita para las capas recurrentes de Qwen3.5; en otras arquitecturas la ganancia es menor o inexistente.
- La memoria de chat compartida solo se ha ejecutado con Qwen3.5-9B Q6_K; el caso de dos P100 no está validado.
- Solo funciona con CUDA 12.x y controladores de la serie 580; CUDA 13 no compila Pascal.
- No soporta Pascal `sm_61` (GTX 10, P40, P4) por su FP16 lento.
- Riesgo de alucinación y sesgos: dependen del modelo cargado y de su cuantización; las rutas software FP8/NVFP4/MXFP4/BF16 convierten aritmética en operaciones FP16, con posible pérdida de precisión frente a kernels nativos.
- No es un proyecto oficial de llama.cpp, del fork Kmic-68, de NVIDIA ni de Qwen; los errores deben reportarse a Tensor Games, con identificador de build `pascal-v1.0`.
- Rendimiento acotado por la ausencia de tensor cores: 40-52 tok/s de generación en modelos de 4-9B frente a lo que consiguen GPUs Ampere, Ada o Hopper.
- Licencia MIT: permisiva y apta para uso comercial, sin garantía y sin respaldo de ninguno de los proyectos upstream.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Elorenzojr/Tensor-Pascal
- Descarga del árbol fuente: https://huggingface.co/Elorenzojr/Tensor-Pascal/resolve/main/pascal-v1.0-src.tar.gz
- Parche: https://huggingface.co/Elorenzojr/Tensor-Pascal/resolve/main/patches/pascal-v1.0.patch
- Código fuente navegable: https://huggingface.co/Elorenzojr/Tensor-Pascal/tree/main/source
- Checksums: https://huggingface.co/Elorenzojr/Tensor-Pascal/resolve/main/SHA256SUMS
- Fork base: https://github.com/Kmic-68/llama.cpp
- llama.cpp oficial: https://github.com/ggml-org/llama.cpp
- Tensor Games: https://arcade.tensorgames.org
- Tensor Volta: https://huggingface.co/Elorenzojr/Tensor-Volta
