# arnavprabhu/LFM3-1.7B-GoMLX-W6S

## Resumen

LFM3-1.7B-GoMLX-W6S es una cuantizacion de 6 bits del modelo LiquidAI/LFM3-1.7B, desarrollada por arnavprabhu mediante el motor GoMLX. El modelo base pertenece a la familia LFM3 de Liquid AI, disenada para despliegue en el borde (edge) con arquitectura de tipo liquid, y este checkpoint aplica una cuantizacion simetrica por bloques de enteros (symmetric block-integer) con rotacion Hadamard fusionada, pensada especificamente para las unidades matriciales NAX de los chips Apple M5 con Metal 4.

La relevancia de esta publicacion es fundamentalmente de ingenieria de inferencia: el autor afirma que el formato W6S supera al MXFP8 nativo de MLX en las cuatro metricas clave (calidad KL, prefill, decode y tamano) sobre un Apple M5 Pro. El checkpoint ocupa 1,65 GB, frente a los 2,04 GB del MXFP8, y conserva 98,1 % de coincidencia Top-1 con BF16 segun los datos de la model card.

El modelo conserva las capacidades del LFM3-1.7B original (generacion de texto conversacional, soporte multilingue en 16 idiomas, contexto y arquitectura liquid), pero anade una dependencia fuerte de un stack de software concreto (GoMLX mas oMLX) y de hardware Apple Silicon. No es un checkpoint generico de llama.cpp ni de vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de tipo liquid (LFM3), heredada del modelo base; cuantizacion simetrica block-integer con FWHT-128 fusionada |
| Parametros totales | 549.202.688 (segun safetensors del checkpoint cuantizado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | W6S: entero simetrico de 6 bits por bloque (GS=128), escala FP16/BF16, sin zero-point, con rotacion Hadamard FWHT-128 |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | safetensors (libreria mlx, con custom_code y quant_method `gomlx_sym_block_int`) |

## Arquitectura y entrenamiento

El checkpoint no entrena un modelo nuevo: cuantiza el LFM3-1.7B de Liquid AI, que emplea una arquitectura de tipo liquid orientada a eficiencia en el borde. Sobre esa base, GoMLX aplica un esquema de cuantizacion simetrica por bloques de 128 elementos: cada bloque almacena enteros con signo (W6S dividido en 4+2 bits) y una unica escala FP16/BF16, sin metadatos de zero-point ni suma de codigos de activacion. Las unidades NAX de M5 acumulan en INT32 exacto a lo largo de los 128 elementos (8 pasos NAX) antes de aplicar una epilogo FP32 con la escala.

La innovacion tecnica destacable es la rotacion ortonormal Fast Walsh-Hadamard de 128 puntos fusionada en registros dentro de la etapa A, que redistribuye los canales atipicos de forma uniforme por cada bloque y reduce la divergencia KL (segun el autor, 6,7 veces en W4S). La decodificacion de un solo token usa un GEMV simetrico (`sym_qmv`) que no cuantiza activaciones: los pesos se desquantizan directamente en registros con una FMA por peso. No se detalla en la informacion disponible el volumen de tokens de entrenamiento ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del LFM3-1.7B.
- Soporte multilingue en 16 idiomas, incluidos espanol, ingles, arabe, chino, frances, aleman, italiano, japones, coreano, portugues, vietnamita, tailandes, indonesio, hindi, ruso y polaco.
- Inferencia optimizada para Apple Silicon: prefill acelerado con Metal 4 NAX en M5 y decode GEMV clasico en M1-M5.
- Cuantizacion de 6 bits con calidad cercana a BF16 (KL 0,00530 y 98,1 % Top-1 segun la model card).
- Capacidades de tool calling, function calling y agentes: no disponibles en la informacion proporcionada para este checkpoint.
- Modo thinking, vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue local en portatiles Apple Silicon: el checkpoint de 1,65 GB cabe en memoria unificada de cualquier Mac con M1 o superior, lo que permite ejecutar un modelo conversacional de 1,7B sin GPU dedicada.
- Prototipado de asistentes conversacionales en el borde: la ventana de contexto y el soporte de 16 idiomas permiten construir chatbots multilingues que corren integramente en el dispositivo, sin enviar datos a la nube.
- Evaluacion de tecnicas de cuantizacion: el checkpoint sirve como referencia reproducible para comparar W6S frente a MXFP8 y Q4 afin en terminos de KL, perplejidad y throughput con el comando `omlx quantize`.
- Investigacion en eficiencia de inferencia: util para medir el impacto de la rotacion Hadamard fusionada y del GEMV simetrico en cargas de decode token a token.
- Servicio local ligero con oMLX: `omlx serve` expone el modelo como endpoint compatible para pruebas de integracion en pipelines de generacion de texto.
- Educacion y demos offline: al no requerir conexion, es adecuado para talleres y entornos con requisitos de privacidad donde el texto no puede salir del equipo.
- Benchmarking de hardware Apple: permite caracterizar el rendimiento de prefill y decode en distintas generaciones de chips M1 a M5.

## Benchmarks y rendimiento

Datos medidos por el autor en un Apple M5 Pro de 64 GB (GPU de 20 nucleos, alimentacion de red, `powermode=2`):

| Formato | PPL | KL vs BF16 | Top-1 | Prefill 4K (tok/s) | Decode c1 (tok/s) | Tamano (GB) |
|---|---:|---:|---:|---:|---:|---:|
| BF16 (referencia) | 2,154 | 0,00000 | 100,0 % | 7.455 | 74,7 | 3,46 |
| MLX MXFP8 (E4M3, GS=32) | 2,170 | 0,00842 | 97,3 % | 6.992 | 112,7 | 2,04 |
| GoMLX W8S | 2,148 | 0,00102 | 99,3 % | 9.570 | 112,1 | 2,01 |
| GoMLX W6S (este modelo) | 2,173 | 0,00530 | 98,1 % | 8.727 | 129,3 | 1,65 |
| GoMLX Hybrid W6/W4 | 2,203 | 0,03553 | 96,0 % | 9.079 | 146,2 | 1,39 |
| MLX Affine Q4 (GS=64) | 2,200 | 0,06885 | 94,0 % | 7.409 | 161,3 | 1,35 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: aproximadamente 1,65 GB para los pesos en W6S; con overhead de runtime, se recomienda al menos 4-6 GB de memoria unificada.
- GPU recomendadas: Apple M5 Pro y M5 Max para aprovechar los kernels Metal 4 NAX en prefill; M1 a M4 funcionan con decode GEMV clasico.
- Cabe en GPU de consumo: si, en cualquier Mac con Apple Silicon; no esta pensado para GPUs NVIDIA o AMD.
- Opciones de despliegue: GoMLX (motor propio) y oMLX (fork de jundot/omlx). No compatible con llama.cpp, vLLM ni Ollama segun la informacion disponible.
- Latencia y throughput: 8.727 tok/s de prefill en 4K y 129,3 tok/s de decode en M5 Pro segun el autor; el rendimiento en M1-M4 no esta documentado.
- Requisitos de software: macOS 26.2 o superior para la aceleracion NAX de M5; Xcode Metal Toolchain para compilar GoMLX.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| LFM3-1.7B-GoMLX-W6S | 549 M (cuantizado) | No disponible | LFM 1.0 | Hugging Face | Solo Apple Silicon, motor GoMLX |
| LFM3-1.7B (BF16) | 1,7 B | No disponible | LFM 1.0 | Hugging Face | Referencia sin cuantizar, 3,46 GB |
| LFM3-1.7B-GoMLX-W8S | No disponible | No disponible | LFM 1.0 | Hugging Face | Mayor calidad (KL 0,00102), 2,01 GB |
| LFM3-1.7B-GoMLX-Hybrid-W6-W4 | No disponible | No disponible | LFM 1.0 | Hugging Face | Menor tamano (1,39 GB), mayor decode (146,2 tok/s) |

La comparacion con modelos de otros ecosistemas (Llama, Qwen, Gemma en el rango de 1-2B) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia de hardware: el checkpoint esta optimizado para Apple Silicon y no se puede ejecutar en GPUs NVIDIA, AMD ni en CPU convencional con los motores habituales.
- Dependencia de software: requiere GoMLX y oMLX; no funciona con llama.cpp, vLLM, TGI ni Ollama.
- Version de macOS: la aceleracion NAX de prefill en M5 exige macOS 26.2 o superior; en versiones anteriores se degrada al decode clasico.
- Riesgo de alucinacion: inherente a los modelos de 1,7B; no hay evaluaciones de fidelidad publicadas en la informacion disponible.
- Sesgos: no documentados en la informacion proporcionada; se heredan los del modelo base LFM3-1.7B.
- Licencia: LFM Open License v1.0; conviene revisar las condiciones de uso comercial antes de desplegar en produccion.
- Divergencia respecto a BF16: KL de 0,00530 y 98,1 % de Top-1 implican una perdida pequena pero no nula de calidad frente al modelo sin cuantizar.
- Madurez: repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay validacion independiente de los resultados del autor.
- Idiomas: aunque se declaran 16 idiomas, el rendimiento por idioma no esta cuantificado en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/arnavprabhu/LFM3-1.7B-GoMLX-W6S
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Repositorio GoMLX: https://github.com/arnavprabhu/GoMLX
- Especificacion tecnica GoMLX: https://github.com/arnavprabhu/GoMLX/blob/main/docs/SYM_BLOCK_INT.md
- Motor oMLX (upstream): https://github.com/jundot/omlx
- Variante W8S: https://huggingface.co/arnavprabhu/LFM3-1.7B-GoMLX-W8S
- Variante Hybrid W6/W4: https://huggingface.co/arnavprabhu/LFM3-1.7B-GoMLX-Hybrid-W6-W4
- Licencia LFM 1.0: https://huggingface.co/arnavprabhu/LFM3-1.7B-GoMLX-W6S/blob/main/LICENSE
