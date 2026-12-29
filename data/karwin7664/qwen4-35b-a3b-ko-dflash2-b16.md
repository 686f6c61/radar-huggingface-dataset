# karwin7664/Qwen4-35B-A3B-KO-DFlash2-B16

## Resumen

Qwen4-35B-A3B-KO-DFlash2-B16 es un drafter (modelo borrador) de decodificacion especulativa por difusion de bloques en paralelo, destilado de forma especifica para el modelo base Qwen4-35B-A3B. Lo publica el usuario karwin7664 en Hugging Face y esta disenado para funcionar con los motores de inferencia de su ecosistema Xceed (CUDAXceed y sus forks por arquitectura, como AmpereXceed v0.3.0+).

Su funcion no es generar texto final, sino proponer bloques de hasta 16 tokens que el modelo objetivo Qwen4-35B-A3B verifica despues, acelerando la generacion sin perdida de calidad con `--no-relax`. El drafter tiene 5 capas, 81 tensores en BF16, dimension oculta H = 2048, intermediate = 6144, 16 cabezas de atencion, 2 cabezas KV y ventana deslizante de 2048, con un total de 395.158.784 parametros de pesos y un tamano de repositorio de 0,8 GB.

Es relevante porque amplia el horizonte de bloque de DFlash2 de `block_size = 8` a `block_size = 16` sobre Qwen4-35B-A3B, y el autor reporta un rendimiento de hasta 799,8 tok/s en 2x A100-SXM4-80GB con cuantizacion de 4,2 bpw y temperatura 0,0, y 1.314 tok/s en modo batcheado C8 con cargas estructuradas. Ademas incluye seleccion compacta de vocabulario para coreano e ingles (128K EN+KO o 64K KO).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter DFlash2 de difusion de bloques en paralelo, 5 capas, tipo transformer con atencion de ventana deslizante (block_size = 16) |
| Parametros totales | 395.158.784 (metadatos del Hub); 81 tensores BF16 |
| Parametros activos | No aplica (el drafter no es MoE; el modelo objetivo Qwen4-35B-A3B si lo es) |
| Longitud de contexto | No disponible como contexto de generacion; ventana deslizante de 2048 en las capas de atencion y horizonte de bloque de 16 tokens |
| Tipos de cuantizacion | Pesos publicados en BF16; el autor menciona compresion opcional en tiempo de ejecucion Q4_0 (variable `VX_DFLASH2_Q4=2`) y ejecucion con modelo objetivo a 4,2 bpw |
| Idiomas soportados | Coreano (ko) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (81 tensores BF16) |

## Arquitectura y entrenamiento

El modelo es un drafter de decodificacion especulativa basado en la tecnica DFlash2, que propone bloques de tokens en paralelo mediante difusion de bloques en lugar de predecir token a token. Consta de 5 capas con dimension oculta 2048, capa intermedia de 6144, 16 cabezas de atencion y 2 cabezas KV, con ventana deslizante de 2048. Toma caracteristicas de las capas 19, 23, 27, 31 y 35 del modelo objetivo Qwen4-35B-A3B (`target_layer_ids = [19, 23, 27, 31, 35]`), de modo que el borrador se condiciona a representaciones intermedias del modelo grande.

El autor lo describe como un drafter "custom-distilled" derivado de Qwen/Qwen4-35B-A3B y de RadixArk/Qwen4-35B-A3B-Dflash2, especializado en coreano e ingles. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Si se documentan innovaciones de despliegue: extension nativa a `block_size = 16`, seleccion compacta de cabezas de vocabulario de 128K (EN+KO) o 64K (KO), compresion Q4_0 opcional en tiempo de ejecucion, y soporte de ejecucion en la misma GPU con copia cero y de tensor parallelism automatico sobre PCIe (Pure-PCIe Auto-TP con `--stages auto`).

## Capacidades

- Generacion de tokens candidatos en bloques de hasta 16 para acelerar la decodificacion del modelo objetivo Qwen4-35B-A3B.
- Decodificacion especulativa sin perdida cuando se usa el modo estricto `--no-relax` del motor.
- Especializacion bilingue coreano-ingles, con ficheros de seleccion de vocabulario compacto incluidos (128K EN+KO y 64K KO).
- Funcionamiento en Linux y Windows sobre GPUs Ampere (sm_80 y sm_86).
- Compatibilidad con copia cero en una misma GPU y con tensor parallelism automatico entre varias GPUs conectadas por PCIe.
- Integracion con los motores del ecosistema Xceed: CUDAXceed, AmpereXceed, VoltaXceed, TuringXceed, AdaXceed, HopperXceed y BlackwellXceed.
- Capacidades de razonamiento, codigo, matematicas, vision o tool calling: no disponibles (el drafter no las implementa por si mismo; dependen del modelo objetivo Qwen4-35B-A3B).

## Casos de uso

- Servicio de inferencia de Qwen4-35B-A3B con baja latencia: acoplar este drafter al modelo objetivo en AmpereXceed permite reducir el tiempo por token en cargas de texto y codigo, con un rendimiento reportado de hasta 799,8 tok/s en 2x A100-SXM4-80GB a 4,2 bpw.
- Despliegue multiusuario en produccion: el modo batcheado C8 alcanza 1.314 tok/s en cargas estructuradas, lo que resulta adecuado para endpoints que atienden peticiones concurrentes de generacion.
- Asistentes conversacionales en coreano e ingles: los ficheros de vocabulario compacto (128K EN+KO y 64K KO) reducen el coste de la cabeza de prediccion en aplicaciones bilingues de atencion al cliente o soporte.
- Aceleracion de cargas de codigo y salidas estructuradas: el autor reporta un horizonte de aceptacion E[tau] de 9,1 a 10,7 en cargas de codigo y datos estructurados, escenario tipico de generacion JSON y completado de codigo.
- Investigacion sobre decodificacion especulativa con difusion de bloques: el modelo sirve como referencia reproducible de un drafter con block_size = 16, util para comparar contra el drafter original de block_size = 8 de RadixArk.
- Reciclado de GPUs de generacion anterior: el soporte nativo en sm_80 y sm_86 permite usar este drafter con Qwen4-35B-A3B en A100 o GPUs RTX 30 para reducir el coste por token sin cambiar de hardware.
- Configuraciones multi-GPU economicas: con Pure-PCIe Auto-TP y `--stages auto`, se puede activar DFlash2 en equipos con varias GPUs unidas por PCIe, sin interconexion NVLink.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay datos de MMLU, HumanEval, GSM8K ni similares). Los unicos datos de rendimiento aportados por el autor son de decodificacion especulativa:

| Metrica | Valor | Condiciones |
|---|---|---|
| Horizonte de aceptacion E[tau] | 9,1 - 10,7 | Cargas estructuradas y de codigo |
| Throughput maximo | 799,8 tok/s | 2x A100-SXM4-80GB, modelo objetivo a 4,2 bpw, T=0,0, modo estricto `--no-relax` |
| Throughput batcheado | 1.314 tok/s | Modo C8, cargas estructuradas |
| Tamano del drafter | 790 MB | 81 tensores BF16 |

## Requisitos de hardware

- VRAM del drafter: aproximadamente 0,79 GB en BF16 (395.158.784 parametros). Con compresion Q4_0 en tiempo de ejecucion, el consumo seria inferior, aunque no se publica la cifra exacta.
- VRAM total: depende del modelo objetivo Qwen4-35B-A3B; el autor usa el objetivo a 4,2 bpw en 2x A100-SXM4-80GB, pero no se detalla la huella exacta de memoria combinada.
- GPUs recomendadas: A100 SXM4 80GB y A100 PCIe (sm_80), GPUs RTX 30 (sm_86) segun el soporte declarado de AmpereXceed; los forks permiten tambien V100 (sm_70), T4/2080 Ti (sm_75), RTX 40 (sm_89), H100/H200 (sm_90a) y Blackwell (sm_100a/103a/120a/121a).
- GPUs de consumo: el drafter cabe con holgura en cualquier GPU moderna; el cuello de botella es el modelo objetivo, no el drafter. No se dispone de datos concretos sobre si el conjunto objetivo mas drafter cabe en una unica GPU de consumo.
- Opciones de despliegue: CUDAXceed v1.1.0 (hub unificado) y AmpereXceed v0.3.0+ con `vx pull` y `vx serve`; compatibilidad con vLLM, llama.cpp, Ollama o TGI no disponible.
- Latencia y throughput: los valores reportados son de hasta 799,8 tok/s y 1.314 tok/s en las condiciones indicadas; la latencia no se publica.

## Comparativa con modelos similares

| Modelo | Rol | Parametros | Contexto / horizonte | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-KO-DFlash2-B16 | Drafter DFlash2 B=16 para Qwen4-35B-A3B | 395,2M | Block size 16; ventana 2048 | Apache 2.0 | Hugging Face (karwin7664) |
| RadixArk/Qwen4-35B-A3B-Dflash2 | Drafter DFlash2 de referencia | No disponible | Block size 8 segun el autor | No disponible | Hugging Face (RadixArk) |
| Qwen/Qwen4-35B-A3B | Modelo objetivo (MoE) | 35B totales, A3B activos | No disponible | No disponible en esta ficha | Hugging Face (Qwen) |

## Limitaciones y advertencias

- El modelo no es un generador autonomo: solo funciona como drafter acoplado a Qwen4-35B-A3B y a los motores del ecosistema Xceed. Fuera de ese entorno no produce texto util.
- No se han publicado datos de sesgos, tasa de alucinacion ni evaluaciones estandarizadas de calidad; la verificacion se delega en el modelo objetivo.
- Cobertura linguistica limitada a coreano e ingles; otros idiomas no estan soportados de forma declarada.
- El rendimiento reportado (799,8 tok/s y 1.314 tok/s) corresponde a configuraciones muy concretas (2x A100-SXM4-80GB, 4,2 bpw, T=0,0, C8) y no necesariamente se traslada a otros equipos o cargas.
- La ventana deslizante de 2048 y el horizonte de bloque de 16 condicionan la aceleracion en contextos muy largos; el autor no publica datos en ese regimen.
- Licencia Apache 2.0, en principio permisiva para uso comercial, pero sujeta a las condiciones de la licencia del modelo base Qwen/Qwen4-35B-A3B y del drafter origen RadixArk, que no se detallan en la informacion disponible.
- El repositorio tiene 790 descargas y 0 likes, y la documentacion esta centrada en el ecosistema del autor; conviene verificar la reproducibilidad de las cifras de rendimiento de forma independiente.
- El uso de la compresion Q4_0 en tiempo de ejecucion puede afectar a la tasa de aceptacion del borrador; no se publican metricas de perdida en ese modo.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/Qwen4-35B-A3B-KO-DFlash2-B16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter origen: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Hub CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Fork AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- Fork VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Fork TuringXceed: https://github.com/wjsghk7664/TuringXceed
- Fork AdaXceed: https://github.com/wjsghk7664/AdaXceed
- Fork HopperXceed: https://github.com/wjsghk7664/HopperXceed
- Fork BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Configuracion interactiva y simulador de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Perfil en X: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
