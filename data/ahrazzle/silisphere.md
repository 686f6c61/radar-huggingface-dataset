# ahrazzle/SiliSphere

## Resumen

SiliSphere (HoloSphere-V5 15M) es un modelo de lenguaje a nivel de byte desarrollado por Moissanite Labs / Foundation-0, publicado bajo licencia Apache 2.0. Se trata de un modelo entrenado desde cero sobre arquitectura propia HoloSphere-V5, con 15.142.912 parametros efectivos y una configuracion de D=512, H=16, L=6 y d_ff=800. Su interes no reside en el rendimiento bruto, sino en la ingenieria de sistemas que incorpora: geometria de vocabulario sin tabla densa en HBM, cuantizacion SiliQuant A_16 con correccion de errores SECDED y un watchdog en dispositivo.

El modelo opera a nivel de byte (byte-level), lo que elimina la dependencia de un tokenizador y de una tabla de embeddings densa. Emplea 54 capas lineales cuantizadas empaquetadas en el retículo A_16 con rotacion Block-H4 Hadamard, y seis capas recurrentes que combinan holonomia exacta Cayley-SU(2), estado delta-rule FP32 y adaptadores Cayley-Woodbury. Todo el stack CUDA asociado compila con cero spills y cero uso de memoria local.

Es relevante ahora como referencia de investigacion en tecnicas de cuantizacion con tolerancia a fallos, correccion de errores en pesos y ejecucion bare-metal en GPUs consumer sm_86, mas que como modelo de proposito general. Su tamano (15M) y su corpus de entrenamiento (19,66M tokens) lo sitúan en la categoria de modelos pequenos experimentales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HoloSphere-V5 (hibrida: capas recurrentes con estado delta-rule + FFN SwiGLU, byte-level) |
| Parametros totales | 15.142.912 efectivos (1.556.992 reportados en safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explicita; evaluacion a T=8192 |
| Tipos de cuantizacion | SiliQuant A_16 (grupos de 16 pesos, Block-H4 Hadamard, retículo A_16 = 2Z^16 + C_[16,11,4]) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors, 9.020.624 B) y .slhs (silisphere_v5_15m.slhs, 9.942.656 B) |

## Arquitectura y entrenamiento

HoloSphere-V5 es una arquitectura hibrida de 6 capas (L=6) con dimension oculta D=512, 16 cabezas y FFN SwiGLU de d_ff=800. Cada capa recurrente incorpora holonomia exacta racional Cayley-SU(2) (deriva de norma 1.172e-7), un estado delta-rule S_fast de 32x32 en FP32, un anillo V_ring de 8 posiciones con restriccion de lookahead causal, un adaptador Cayley-Woodbury de rango 4 (256 B, deriva de norma 1.709e-8) y una guarda recurrente LoopCD-Hidden calibrada a K=1 y omega=0.0. La cabeza de salida usa un esquema Monarch-3 (16x32 -> 16x16 -> 16x16) con factores FP16 transmitidos a memoria compartida, eliminando la tabla de embeddings densa en HBM.

El entrenamiento se realizo sobre el corpus holosphere-v3-flagship-corpus con 19.660.800 tokens y cero solapamiento documental, con particiones disjuntas por offset de byte: train [0, 18336511), cal [18336511, 18402047) y held_out_eval sin tocar. La seleccion de rotacion (Block-H4 con cal_bpb=2.2554 frente a Sloane Had.16.3 con 2.2621, SQNR de 17.52 dB) y el pulido con estrategia evolutiva antithetica sin backprop (NLL de cal 1.51102 -> 1.51097) se hicieron estrictamente sobre calibracion, seguido de una unica pasada ciega sobre held_out_eval. No se menciona RLHF ni DPO. La innovacion tecnica principal es la correccion de errores SECDED Hamming(72, 64) sobre cada tile de pesos, con rollback fail-closed ante doble error, mas un watchdog Murmur3-fmix32 en dispositivo y verificacion CRC-32 IEEE de cabecera y payload del contenedor .slhs.

## Capacidades

- Generacion de texto a nivel de byte en ingles, sin tokenizador.
- Modelado de lenguaje autoregresivo con contexto evaluado hasta T=8192.
- Inferencia cuantizada con correccion de errores SECDED integrada en los kernels GEMV.
- Deteccion de fallos en memoria mediante watchdog Murmur3-fmix32 y rollback de estado verificado.
- Ejecucion bare-metal en GPUs sm_86 con kernels CUDA de bajo registro (<=40 registros, 0 spills).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo thinking.
- Capacidad multilingue limitada al ingles segun la model card.

## Casos de uso

- Investigacion en cuantizacion tolerante a fallos: sirve como banco de pruebas reproducible para evaluar SiliQuant A_16 con SECDED sobre un modelo completo, comparando tasas de sindrome y latencia frente a esquemas sin ECC.
- Estudio de correccion de errores en pesos de red: los kernels a16_gemv_batch_secded72_sm86 permiten medir el coste real de Hamming(72, 64) por tile y validar estrategias de rollback fail-closed en produccion simulada.
- Validacion de geometria de vocabulario sin tabla densa: util para experimentar con cabezas Monarch-3 y vectores base ortogonales en lugar de embeddings convencionales, midiendo ahorro de HBM.
- Docencia y divulgacion de sistemas CUDA: el stack de 14 kernels con cero spills y <=40 registros es un ejemplo concreto para ensenar optimizacion de registros y memoria compartida en sm_86.
- Pruebas de integridad de artefactos: el formato .slhs con CRC-32 IEEE y digest Murmur3 permite ejercitar pipelines de verificacion de checkpoints en entornos con requisitos de integridad.
- Experimentos de modelado de lenguaje a nivel de byte en corpus pequenos: con 19,66M tokens de entrenamiento, es adecuado para estudiar BPB y PPL en regimen de bajo dato sin coste elevado de computo.

## Benchmarks y rendimiento

| Metrica | SiliSphere (HoloSphere-V5 15M) | HoloSphere-V4 15M (baseline) |
|---|---|---|
| Held-out NLL / BPB / PPL (T=8192) | 2.7350 BPB / 6.658 PPL | 2.7412 BPB |
| Calibracion BPB (Block-H4) | 2.2554 | no disponible |
| Calibracion BPB (Sloane Had.16.3) | 2.2621 | no disponible |
| SQNR de cuantizacion | 17.52 dB | no disponible |
| Escalado batch B=16 | 3.919x (objetivo >= 4.0x) | no disponible |
| Sobrecarga adaptador Woodbury | 3.245% (objetivo <= 3.0%) | no disponible |
| Paridad .slhs/PyTorch | 2.084e-4 (B=1), 2.632e-4 (B=16) | no disponible |

El autor registra un resultado de compuerta FAIL_GATE_WOODBURY_AND_B16_SPEEDUP: las pruebas de correccion, paridad, trampas SECDED/IRIS y suelos de throughput pasan, pero el escalado de batch y la sobrecarga del adaptador no alcanzan los objetivos declarados.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para inferencia; el checkpoint safetensors ocupa 8,60 MiB y el .slhs 9,48 MiB.
- GPU objetivo: arquitectura sm_86 (familia Ampere consumer, p. ej. RTX 3060, 3070, 3080, 3090).
- Cabe holgadamente en cualquier GPU consumer con sm_86; no requiere A100 ni H100.
- Despliegue: el modelo se publica con libreria transformers, pero la ruta optimizada depende de los kernels CUDA propios y del contenedor .slhs; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Throughput: no se publican cifras absolutas de tokens por segundo; solo se reporta el escalado relativo B=16 de 3.919x y la sobrecarga del adaptador del 3.245%.
- Latencia: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| SiliSphere (HoloSphere-V5 15M) | 15,14M efectivos | hasta T=8192 en evaluacion | Apache 2.0 | Byte-level, cuantizacion A_16 con SECDED |
| HoloSphere-V4 15M | 15M aprox. | no disponible | no disponible | Predecesor directo, sin SECDED de tile completo |
| Modelos byte-level pequenos de proposito general | variable | variable | variable | No disponible comparativa directa en la informacion |

No se dispone de comparativas con modelos de la misma categoria fuera de la familia HoloSphere en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de 15M parametros entrenado con solo 19,66M tokens: capacidad linguistica muy limitada, no apto para produccion de proposito general.
- Solo soporta ingles segun la model card.
- No se documentan sesgos evaluados; al ser byte-level y de corpus pequeno, el riesgo de alucinacion y de texto incoherente es alto.
- El autor declara un resultado de compuerta FAIL en escalado de batch B=16 y en sobrecarga del adaptador Woodbury, lo que indica que los objetivos de rendimiento no se cumplen.
- La ruta de inferencia optimizada depende de kernels CUDA propios para sm_86; no hay garantia de funcionamiento en otras arquitecturas ni en backends estandar.
- Aunque la licencia es Apache 2.0, el enlace de licencia apunta al repositorio GitHub de Moissanite Labs; conviene verificar los terminos exactos antes de uso comercial.
- El numero de parametros reportado por safetensors (1.556.992) difiere del efectivo declarado (15.142.912); hay que tenerlo en cuenta al estimar recursos.

## Enlaces

- Hugging Face: https://huggingface.co/ahrazzle/SiliSphere
- Coleccion SiliQuant Flagships: https://huggingface.co/collections/ahrazzle/siliquant-flagships-6b09fd348ec8b911eb469008
- GitHub Moissanite Labs Holosphere: https://github.com/Moissanite-Labs/holosphere
- Licencia: https://huggingface.co/ahrazzle/SiliSphere/blob/main/LICENSE
