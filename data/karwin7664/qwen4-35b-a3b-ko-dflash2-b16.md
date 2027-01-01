# karwin7664/Qwen4-35B-A3B-KO-DFlash2-B16

## Resumen
Qwen4-35B-A3B-KO-DFlash2-B16 es un borrador (*drafter*) de decodificacion especulativa de tipo block-diffusion paralelo, derivado de Qwen4-35B-A3B mediante destilacion propia del autor karwin7664. No es un modelo generativo completo, sino un modelo auxiliar de 5 capas y unos 395 millones de pesos (790 MB en BF16) que propone bloques de hasta 16 tokens en paralelo para que el modelo objetivo los verifique, reduciendo la latencia de generacion.

Su rasgo distintivo es el horizonte de bloque nativo de 16 tokens (`block_size = 16`), frente a los 8 habituales en la familia DFlash2, junto con un ajuste al coreano y al ingles. Segun la model card, alcanza una longitud media de aceptacion (`E[tau]`) de 9,1 a 10,7 en tareas estructuradas y de codigo, y un rendimiento de 799,8 tok/s en dos A100 SXM4 de 80 GB con cuantizacion 4,2 bpw y decodificacion estricta sin relajacion.

Resulta relevante ahora porque la decodificacion especulativa es una de las palancas mas efectivas para acelerar inferencia MoE de gran tamano sin degradar la salida; ademas, este borrador esta pensado para motores de inferencia concretos (AmpereXceed y los forks de CUDAXceed) y para entornos con GPUs Ampere (sm_80/sm_86) o configuraciones multi-GPU conectadas por PCIe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 5 capas con drafter de difusion de bloques DFlash2 (decodificacion especulativa paralela, block_size = 16) |
| Parametros totales | 395.158.784 |
| Parametros activos | no disponible (no aplica a este drafter; el modelo base Qwen4-35B-A3B es MoE) |
| Longitud de contexto | Ventana deslizante de 2048 tokens en el drafter; el contexto efectivo lo fija el modelo objetivo Qwen4-35B-A3B |
| Tipos de cuantizacion | BF16 (pesos publicados); compresion opcional en tiempo de ejecucion Q4_0 (`VX_DFLASH2_Q4=2`) |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (81 tensores BF16, 0,8 GB de repositorio) |
| Dimension oculta / intermedia | H = 2048 / intermediate = 6144 |
| Cabezas de atencion | 16 cabezas de atencion, 2 cabezas KV |
| Capas objetivo | target_layer_ids = [19, 23, 27, 31, 35] |

## Arquitectura y entrenamiento
El modelo es un borrador especulativo destilado de 5 capas que implementa el mecanismo DFlash2 de difusion de bloques paralelos. A partir de las representaciones intermedias del modelo objetivo —extraidas de las capas 19, 23, 27, 31 y 35 de Qwen4-35B-A3B—, el drafter propone de forma conjunta un bloque de hasta 16 tokens candidatos que el modelo base verifica en una sola pasada. Sus dimensiones internas son moderadas: 2048 de anchura, 6144 de capa intermedia, 16 cabezas de atencion y 2 cabezas KV, con una ventana deslizante de 2048 tokens que limita el coste de atencion.

El entrenamiento es una destilacion propia del autor a partir de Qwen4-35B-A3B y de RadixArk/Qwen4-35B-A3B-Dflash2 (el borrador DFlash2 original de block_size = 8), extendiendo el horizonte a 16 bloques. La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Si se documenta el ajuste al coreano y al ingles y dos vocabularios compactos para el modelo objetivo, de 128K entradas (EN+KO) y 64K (KO), que reducen el coste de la verificacion.

El soporte de ejecucion se reparte entre CUDAXceed (hub unificado) y sus forks por generacion de GPU: AmpereXceed (A100, RTX 30), VoltaXceed, TuringXceed, AdaXceed, HopperXceed y BlackwellXceed. Se menciona compatibilidad con Linux y Windows, con zero-copy en la misma GPU y Auto-TP sobre PCIe (`--stages auto`) como novedad de AmpereXceed v0.3.0.

## Capacidades
- Proposicion de tokens candidatos en bloques de hasta 16 para acelerar la generacion del modelo objetivo Qwen4-35B-A3B.
- Incremento de la longitud media de aceptacion (E[tau] = 9,1–10,7) en cargas estructuradas y de codigo, segun la model card.
- Soporte de cuantizacion Q4_0 en tiempo de ejecucion para reducir el peso en memoria del drafter.
- Vocabularios compactos de 128K (ingles+coreano) y 64K (solo coreano) para acelerar la cabeza de verificacion.
- Ejecucion multi-GPU con tensor parallelism automatico sobre PCIe.
- Compatibilidad multiplataforma: Linux y Windows en sm_80 y sm_86.
- No genera texto de forma autonoma: requiere siempre Qwen4-35B-A3B como modelo objetivo.

## Casos de uso
- Aceleracion de inferencia de Qwen4-35B-A3B en produccion: el drafter se acopla al modelo objetivo mediante `VX_DFLASH2_MODEL` y reduce el numero de pasos de decodificacion; con bloques de 16 tokens y E[tau] cercano a 10 en cargas estructuradas, el ahorro de latencia por token es apreciable.
- Generacion de codigo de baja latencia: los datos publicados muestran 799,8 tok/s en dos A100 SXM4 de 80 GB a 4,2 bpw y temperatura 0, con decodificacion estricta sin relajacion; es el escenario natural para asistentes de autocompletado en entornos con GPUs Ampere.
- Procesamiento por lotes de alta concurrencia: con prefijo `C8` en modo estructurado el rendimiento llega a 1.314 tok/s, adecuado para pipelines batch de generacion masiva de contenido.
- Servicio bilingue coreano-ingles: el uso con `--lang-guard auto` y la seleccion de vocabulario compacto de 128K (EN+KO) o 64K (KO) encaja en aplicaciones de atencion al cliente o resumen de documentos en coreano.
- Despliegue en infraestructura PCIe multi-GPU: la opcion Auto-TP (`--stages auto`) permite repartir el modelo y el drafter entre varias GPUs sin NVLink, tipico de servidores A100 PCIe o nodos con 2080 Ti/T4.
- Pruebas de optimizacion de decodificacion especulativa: investigadores que evaluan el impacto de block_size = 16 frente al borrador DFlash2 de block_size = 8 pueden reproducir los experimentos con los comandos de inicio rapido de la model card.

## Benchmarks y rendimiento
La model card describe metricas de rendimiento de la decodificacion especulativa, que se resumen a continuacion tal como aparecen publicadas.

| Metrica | Configuracion | Valor publicado |
|---|---|---|
| Longitud media de aceptacion (E[tau]) | Cargas estructuradas / codigo | 9,1–10,7 |
| Throughput | 2x A100-SXM4-80GB, 4,2 bpw, T=0,0, estricto (`--no-relax`) | 799,8 tok/s |
| Throughput | Prefijo C8, batch estructurado | 1.314 tok/s |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K y similares) en la informacion disponible; el objeto del modelo es la aceleracion y no la evaluacion de capacidad generativa.

## Requisitos de hardware
- Peso del drafter: 790 MB en BF16, aproximadamente 395 millones de parametros; se puede operar con compresion Q4_0 en runtime (`VX_DFLASH2_Q4=2`) si se reduce aun mas la huella.
- GPU compatibles de forma nativa: Ampere (sm_80, sm_86) via AmpereXceed v0.3.0+, y por generacion con los forks CUDAXceed correspondientes a Volta (sm_70), Turing (sm_75), Ada (sm_89), Hopper (sm_90a) y Blackwell (sm_100a/103a/120a/121a).
- Escenarios publicados: 2x A100-SXM4-80GB con cuantizacion 4,2 bpw del modelo objetivo, y modo batch C8.
- Cabe en GPU de consumo: si, en tarjetas de la familia que cubren los forks (RTX 30 en AmpereXceed, RTX 40 en AdaXceed, RTX 50 en BlackwellXceed); el drafter en si ocupa menos de 1 GB, si bien el modelo objetivo Qwen4-35B-A3B con 4,2 bpw ocupa varios GB y el requisito principal es el del modelo base.
- Opciones de despliegue: `vx serve` de AmpereXceed (o los forks de la familia CUDAXceed) con la variable `VX_DFLASH2_MODEL`; tambien hay plantillas de despliegue en Vast.ai y RunPod enlazadas por el autor. No se documenta soporte directo en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 799,8 tok/s en el escenario dual A100 y 1.314 tok/s en modo batch C8, segun los datos de la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-KO-DFlash2-B16 (este) | 395 M (drafter) | Ventana deslizante 2048; bloque 16 | E[tau] 9,1–10,7; 799,8–1.314 tok/s | apache-2.0 | Hugging Face, motores CUDAXceed |
| RadixArk/Qwen4-35B-A3B-Dflash2 | no disponible | Ventana deslizante; bloque 8 | no disponible en esta ficha | no disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B (modelo objetivo) | 35 B totales, 3 B activos (MoE) | no disponible | No aplica como drafter | no disponible | Hugging Face |

No se dispone de datos comparativos de terceros para esta categoria (borradores especulativos de block-diffusion de Qwen4); los datos de los modelos comparables no aparecen en la informacion proporcionada.

## Limitaciones y advertencias
- No es un modelo de proposito general: solo funciona acoplado a Qwen4-35B-A3B y a los motores CUDAXceed/AmpereXceed; no puede usarse de forma autonoma en vLLM, llama.cpp, Ollama o TGI segun la informacion disponible.
- Idiomas limitados a coreano e ingles; no se documenta soporte de castellano ni de otros idiomas.
- Ajustado a un horizonte de bloque de 16; el rendimiento en otros block_size o con versiones futuras del modelo objetivo no esta validado.
- Sesgos y riesgos de alucinacion heredados de la destilacion de Qwen4-35B-A3B: la model card no documenta evaluaciones de sesgo ni de robustez.
- Las metricas de rendimiento (799,8 tok/s y 1.314 tok/s) corresponden a configuraciones concretas de hardware y cuantizacion; no son extrapolables sin reproduccion.
- No se documenta el volumen ni la composicion del corpus de destilacion, lo que dificulta evaluar la cobertura y la calidad de las propuestas del drafter.
- Licencia apache-2.0 declarada para el drafter; el autor no detalla si existen restricciones derivadas del modelo base Qwen4-35B-A3B o del drafter original de RadixArk.
- La verificacion del drafter depende de la cabecera de vocabulario compacta (128K EN+KO o 64K KO), que debe coincidir con el tokenizer empleado en produccion.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/karwin7664/Qwen4-35B-A3B-KO-DFlash2-B16
- Repositorio CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Repositorio AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- Simulador y configuracion de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Cuenta en X: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
- Plantilla de despliegue en Vast.ai: https://cloud.vast.ai/create/?template_id=f6573c917af02626ce43018beaf2dbfd&ref_id=901170&hf_model_id=karwin7664%2FQwen4-35B-A3B-KO-DFlash2-B16
- Despliegue en RunPod: https://runpod.io?ref=f5b5tjov
- Plantilla y requisitos de hardware: https://github.com/wjsghk7664/cudaxceed-cloud
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter de origen: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
