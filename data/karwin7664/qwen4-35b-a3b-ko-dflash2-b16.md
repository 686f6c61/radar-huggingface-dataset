# karwin7664/Qwen4-35B-A3B-KO-DFlash2-B16

## Resumen

Qwen4-35B-A3B-KO-DFlash2-B16 es un drafter de decodificacion especulativa por difusion de bloques (DFlash2) destilado a partir de Qwen4-35B-A3B, un modelo MoE de 35.000 millones de parametros totales con 3.000 millones activos. No es un modelo generativo autonomo: es un componente auxiliar de 5 capas y 790 MB que propone bloques de hasta 16 tokens que el modelo objetivo verifica en paralelo, acelerando la inferencia sin alterar la distribucion de salida (modo lossless estricto). Lo publica el usuario karwin7664 bajo licencia Apache 2.0, con soporte bilingue coreano-ingles.

Su relevancia radica en que extiende el horizonte de bloque del drafter base (RadixArk/Qwen4-35B-A3B-Dflash2) de 8 a 16 tokens, lo que eleva la longitud media aceptada por paso de verificacion a 9,1-10,7 tokens en cargas estructuradas y de codigo. Segun la model card, esto permite alcanzar hasta 799,8 tok/s en modo lossless estricto con dos A100-SXM4-80GB y 1.314 tok/s en modo batcheado C8. Esta disenado para el runtime AmpereXceed v0.3.0+ y sus forks CUDAXceed, y funciona tanto en Linux como en Windows sobre arquitecturas sm_80 y sm_86.

El modelo esta pensado para despliegues de Qwen4-35B-A3B en produccion donde la latencia de decodificacion es el cuello de botella, especialmente en entornos multi-GPU conectados por PCIe sin NVLink, gracias a la integracion con Pure-PCIe Auto-TP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2: drafter de difusion de bloques paralela, transformer de 5 capas con sliding window attention |
| Parametros totales | 395.158.784 (segun metadatos del Hub); 81 tensores BF16, 790 MB |
| Parametros activos | No aplica (el drafter no es MoE; el modelo objetivo Qwen4-35B-A3B tiene 3B activos) |
| Longitud de contexto | Sliding window de 2.048 tokens en el drafter; el contexto efectivo lo determina el modelo objetivo |
| Tipos de cuantizacion | Pesos en BF16; compresion en tiempo de ejecucion Q4_0 opcional via `VX_DFLASH2_Q4=2`; el modelo objetivo se distribuye en 4.2 bpw (FITQ) |
| Idiomas soportados | Coreano (ko) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16); el modelo objetivo asociado se sirve como GGUF |
| Dimension del modelo (H) | 2.048 |
| Dimension intermedia | 6.144 |
| Cabezas de atencion / KV | 16 cabezas de atencion, 2 cabezas KV |
| Block size | 16 tokens por bloque especulado |
| Capas objetivo | `target_layer_ids = [19, 23, 27, 31, 35]` |
| Vocabulario compacto | 128K EN+KO (`qwen4_enko_vocab128k_ids.txt`) o 64K KO (`qwen4_ko_vocab64k_ids.txt`) |
| Runtime requerido | AmpereXceed v0.3.0+ o forks CUDAXceed |

## Arquitectura y entrenamiento

El drafter emplea la arquitectura DFlash2, un esquema de decodificacion especulativa por difusion de bloques en el que un modelo pequeno propone un bloque completo de tokens de forma paralela y el modelo objetivo los verifica en una sola pasada. Consta de 5 capas con atencion de ventana deslizante de 2.048 tokens, 16 cabezas de atencion y 2 cabezas KV (GQA), con dimension oculta de 2.048 y dimension intermedia de 6.144. Toma representaciones intermedias de cinco capas del modelo objetivo (19, 23, 27, 31 y 35) como senal de condicionamiento, lo que le permite alinear sus propuestas con el estado interno de Qwen4-35B-A3B.

El entrenamiento es una destilacion personalizada a partir del drafter base RadixArk/Qwen4-35B-A3B-Dflash2, ampliando el horizonte de bloque de 8 a 16 tokens. La model card no detalla el volumen de datos de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esos datos no estan disponibles. La innovacion principal es el block size nativo de 16, que reduce el numero de pasos de verificacion necesarios por token generado, junto con la seleccion automatica de cabecera compacta de vocabulario (128K bilingue o 64K solo coreano) y el soporte de compresion Q4_0 en tiempo de ejecucion para reducir el consumo de memoria.

## Capacidades

- Generacion de propuestas de tokens para decodificacion especulativa sobre Qwen4-35B-A3B, con verificacion lossless estricta (modo `--no-relax`).
- Especulacion por bloques de hasta 16 tokens con horizonte nativo B=16.
- Soporte bilingue coreano-ingles mediante cabecera de vocabulario compacta de 128K entradas; variante de 64K solo para coreano.
- Coubicacion en la misma GPU sin copia de memoria (Same-GPU Zero-Copy), sin necesidad de GPU auxiliar.
- Funcionamiento en configuraciones multi-GPU con Pure-PCIe Auto-TP (`--stages auto`), sin requerir NVLink.
- Compresion de pesos en tiempo de ejecucion a Q4_0 para reducir huella de VRAM.
- Compatibilidad con Linux y Windows sobre sm_80 y sm_86.
- No soporta tool calling, agentes ni vision por si mismo: esas capacidades residen en el modelo objetivo.

## Casos de uso

- Servicio de inferencia de baja latencia para Qwen4-35B-A3B: el drafter acelera la decodificacion en produccion manteniendo la salida identica a la del modelo objetivo en modo lossless estricto, lo que permite reducir coste por token servido.
- Generacion de codigo en pipelines de CI/CD: las cargas estructuradas y de codigo son donde el drafter alcanza mayor tasa de aceptacion (E[τ] de 9,1-10,7), por lo que es adecuado para autocompletado y generacion de tests en integracion continua.
- Asistentes conversacionales en coreano e ingles: la cabecera bilingue de 128K entradas cubre ambos idiomas sin penalizacion de vocabulario, adecuada para atencion al cliente multi-turno.
- Despliegue en servidores multi-GPU PCIe sin NVLink: la integracion con Pure-PCIe Auto-TP permite repartir el modelo objetivo y el drafter en nodos con interconexion PCIe convencional, habitual en infraestructura de coste contenido.
- Estaciones de trabajo Windows con GPU Ampere: el soporte de sm_86 y Windows permite usar el drafter en entornos de desarrollo locales con RTX 3090 o A6000, no solo en centros de datos Linux.
- Procesamiento por lotes de alto throughput: en modo batcheado C8 alcanza 1.314 tok/s, util para generacion masiva de documentacion, resumenes o traduccion EN-KO en cola.
- Investigacion en decodificacion especulativa: sirve como referencia reproducible para estudiar el efecto del block size en la tasa de aceptacion y en el throughput efectivo.

## Benchmarks y rendimiento

Los datos disponibles son mediciones de throughput del propio autor, no resultados de benchmarks academicos estandar (MMLU, HumanEval, GSM8K). No se han publicado resultados de benchmarks en la informacion disponible.

| Metrica | Valor | Configuracion |
|---|---|---|
| Longitud media aceptada E[τ] | 9,1-10,7 tokens | Cargas estructuradas y de codigo, B=16 |
| Throughput lossless estricto | 799,8 tok/s | 2x A100-SXM4-80GB, 4.2 bpw, T=0.0, `--no-relax` |
| Throughput batcheado | 1.314 tok/s | Modo C8, cargas estructuradas |
| Block size previo (modelo base) | 8 tokens | RadixArk/Qwen4-35B-A3B-Dflash2 |

## Requisitos de hardware

- VRAM del drafter: 790 MB en BF16; aproximadamente 400 MB con compresion Q4_0 (`VX_DFLASH2_Q4=2`).
- VRAM total: la del modelo objetivo Qwen4-35B-A3B en 4.2 bpw (FITQ, unos 18-19 GB estimados por el peso de 35B a 4,2 bits) mas la del drafter.
- GPU recomendadas: A100-SXM4-80GB (configuracion medida por el autor), H100 para mayor margen, y GPUs Ampere consumer o profesional sm_86 como RTX 3090, RTX 4090 (sm_89, verificar compatibilidad del runtime) o A6000.
- Cabe en GPU consumer: el drafter por si solo si; el conjunto con el modelo objetivo requiere al menos 24 GB de VRAM en cuantizacion 4.2 bpw, por lo que una RTX 3090 o 4090 es el minimo practico.
- Opciones de despliegue: AmpereXceed v0.3.0+ (`vx serve`, `vx pull`) y forks CUDAXceed. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Throughput estimado: 799,8 tok/s en lossless estricto con 2x A100 y 1.314 tok/s en C8; la latencia depende del modelo objetivo y del hardware.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Block size | Contexto | Licencia | Runtime |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-KO-DFlash2-B16 | Drafter DFlash2 destilado | 395 M | 16 | Ventana 2.048 | Apache 2.0 | AmpereXceed v0.3.0+ |
| RadixArk/Qwen4-35B-A3B-Dflash2 | Drafter DFlash2 base | No disponible | 8 | No disponible | No disponible | AmpereXceed |
| Drafters EAGLE / Medusa para Llama o Qwen | Drafter especulativo | Variable (tipicamente 100 M-1 B) | Arbol / multiple | No disponible | Variable | vLLM, TGI, llama.cpp |

La ventaja frente al drafter base es el doble horizonte de bloque y la cabecera bilingue compacta; frente a drafters genericos como EAGLE o Medusa, la diferencia principal es la integracion especifica con el runtime AmpereXceed y el modelo Qwen4-35B-A3B, a costa de menor portabilidad.

## Limitaciones y advertencias

- No es un modelo autonomo: solo funciona como drafter junto a Qwen4-35B-A3B y el runtime AmpereXceed v0.3.0+ o CUDAXceed; no puede usarse con vLLM, llama.cpp, Ollama ni TGI.
- Dependencia de version: requiere AmpereXceed v0.3.0 o superior; versiones anteriores no soportan block size 16.
- Cobertura limitada a coreano e ingles; el rendimiento en otros idiomas no esta documentado y probablemente degrade la tasa de aceptacion.
- Los datos de throughput proceden del autor y de una configuracion concreta (2x A100-SXM4-80GB, 4.2 bpw, T=0.0); no son extrapolables sin validacion propia.
- Sin datos publicados sobre sesgos, tasa de alucinacion o evaluaciones de calidad: al ser un drafter lossless, la calidad de salida hereda la del modelo objetivo, pero no hay evaluaciones independientes.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validacion comunitaria.
- La licencia Apache 2.0 permite uso comercial, pero la responsabilidad de cumplir las condiciones del modelo base Qwen4-35B-A3B recae en el integrador.
- El soporte en sm_89 (RTX 4090) no esta confirmado en la documentacion: la model card solo cita sm_80 y sm_86.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/Qwen4-35B-A3B-KO-DFlash2-B16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter base: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Runtime AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
