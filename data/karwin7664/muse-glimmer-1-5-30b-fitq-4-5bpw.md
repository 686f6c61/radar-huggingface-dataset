# karwin7664/Muse-Glimmer-1.5-30B-FITQ-4.5bpw

## Resumen

Muse-Glimmer-1.5-30B-FITQ-4.5bpw es una cuantizacion del modelo multimodal meta-models/Muse-Glimmer-1.5-30B, publicada por el usuario karwin7664 en Hugging Face. El checkpoint emplea el formato propietario FITQ 1.0 (Fewest-Instruction Trellis Quantization), un esquema de cuantizacion con trellis que reduce los pesos del modelo original de 30.000 millones de parametros a un presupuesto efectivo de 4,50 bits por peso (bpw) y un tamano de repositorio de 18,81 GB.

El objetivo declarado es la portabilidad de hardware: el mismo fichero `.fitq` se ejecuta sin reconversion en GPUs CUDA sm_70, sm_80, sm_86, sm_89, sm_90, sm_100 y sm_120, asi como en Apple Metal. El presupuesto de VRAM objetivo es de 24 GiB con KV cache en `q8`, pensado para una NVIDIA RTX 3090 de 24 GB (sm_86), y con una longitud de contexto objetivo de 128k tokens en modo `--quality fast`.

Es relevante porque permite ejecutar un modelo de 30B de tipo image-text-to-text en una unica GPU de consumo, con contextos que la model card extiende hasta 1M tokens en modo autorregresivo, y porque la cuantizacion FITQ se presenta como neutral respecto a la arquitectura de GPU, evitando reconversiones por generacion de hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base image-text-to-text; la cuantizacion es FITQ 1.0 con trellis quantization) |
| Parametros totales | 30B (segun el nombre del modelo base: Muse-Glimmer-1.5-30B) |
| Parametros activos | no disponible |
| Longitud de contexto | 128k objetivo; la model card reporta capacidad de hasta 1M en modo autorregresivo con KV INT8 |
| Tipos de cuantizacion | FITQ 1.0, 4,50 bpw efectivos; KV cache `q8` (INT8) por defecto |
| Idiomas soportados | no disponible (la model card menciona suites de evaluacion en ingles y coreano, pero no declara lista oficial de idiomas) |
| Licencia | apache-2.0 (heredada del modelo base) |
| Formato de pesos | `.fitq` (FITQ 1.0); la model card menciona ademas un drafter `muse_glimmer_1_5_30b_dflash2_vtq_t4.gguf` para decodificacion especulativa |

## Arquitectura y entrenamiento

La informacion disponible corresponde a la cuantizacion, no al entrenamiento del modelo base. El checkpoint es una derivada cuantizada de meta-models/Muse-Glimmer-1.5-30B, convertida automaticamente en la "EPYC2 FITQ Model Factory" y verificada con `fitq verify PASS` (SHA-256 `49b3918f603133ad9f1f0ceb...`). La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO.

La innovacion tecnica destacable es FITQ 1.0 (Fewest-Instruction Trellis Quantization), un esquema de cuantizacion con trellis que la model card describe como determinista y neutral respecto al hardware: el mismo fichero se ejecuta en CUDA sm_80, sm_86, sm_89, sm_90, sm_100 y sm_120 y en Apple Metal sin reconversion especifica de arquitectura. La asignacion de cuantizacion depende solo del presupuesto de VRAM (24 GiB), el contexto (128k) y el tipo de dato de la KV cache (`q8`). La conversion se realizo en un servidor con hasta 6 Tesla V100-SXM2 (sm_70) en reposo usando el fork publico `wjsghk7664/fitq-Volta`, derivado de `Morrowmake/fitq`.

La model card describe la estructura de atencion del modelo convertido: 52 capas, de las cuales 39 usan sliding window attention (SWA) con ventana W=2048 y buffers de anillo fijos de unos 52 MiB, y 13 capas globales con KV en INT8 a 6,60 KiB por token. Ademas, el drafter DFlash-2 consta de 5 capas SWA con un consumo constante de 1,57 GiB de VRAM independientemente del contexto.

## Capacidades

- Generacion de texto conversacional (pipeline `image-text-to-text`).
- Procesamiento de imagen y texto combinados, segun el pipeline declarado.
- Razonamiento multi-paso y generacion de codigo: la model card reporta evaluaciones especificas en tareas de codigo, JSON, prosa y "structured".
- Salida estructurada: la model card incluye pruebas de JSON y "Grammar JSON" en sus suites de benchmark.
- Decodificacion especulativa mediante el drafter DFlash-2 (5 capas, formato GGUF), con ganancias de throughput de hasta aproximadamente 10x frente a decodificacion autorregresiva pura en los datos reportados.
- Capacidad multilingue: las suites de evaluacion incluyen ingles (`sparkDash` EN) y coreano (`sparkDash-KO`).
- Contexto extenso: hasta 128k en el presupuesto objetivo de 24 GiB, y hasta 1M en modo autorregresivo segun las tablas de la model card.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional multimodal en estacion de trabajo: con 16,5 GiB de VRAM totales a 8K de contexto y 17,3 GiB a 128K, el modelo cabe completo en una RTX 3090 de 24 GB sin offload, lo que permite desplegar un asistente que alterna texto e imagen en local.
- Analisis de documentos largos: la KV cache INT8 ocupa 0,89 GiB a 128K y 3,40 GiB a 512K, de modo que se pueden procesar contratos, informes o expedientes de cientos de miles de tokens en una sola GPU de consumo.
- Generacion de codigo y salida JSON en pipelines: la model card valida tareas de codigo y JSON con decodificacion especulativa (hasta 473,71 tok/s en codigo EN con DFlash-2), adecuado para integrar el modelo en flujos que requieren respuestas estructuradas.
- Atencion al cliente automatizada: el contexto de 128k permite mantener conversaciones multi-turno con historial extenso y documentos de referencia adjuntos en una unica sesion.
- Prototipado e investigacion en entornos con hardware heterogeneo: al ser un formato neutral respecto a la GPU, el mismo checkpoint sirve en un portatil con Apple Metal, en una RTX 3090 o en un servidor con A100/H100 sin reconvertir.
- Evaluacion comparativa de cuantizaciones: investigadores que miden perdida de calidad frente al modelo base de 30B pueden usar este checkpoint como referencia de 4,5 bpw con verificacion de integridad SHA-256.
- Despliegue con decodificacion especulativa: el drafter DFlash-2 incluido permite servir el modelo con latencias reducidas en entornos de produccion con requisitos de throughput.

## Benchmarks y rendimiento

Los datos disponibles son mediciones del autor en una RTX 3090 de 24 GB (sm_86, 390 W, GDDR 839 GB/s, CUDA 12.6) con el runtime AmpereXceed-Dense v0.6.0 y el drafter `muse_glimmer_1_5_30b_dflash2_vtq_t4.gguf` (5 capas, B=16, 1,49 GB). No son benchmarks academicos comparables con MMLU o HumanEval.

| Workload | Metrica | Notas |
|---|---|---|
| DFlash-2 EN (M=16, lossless) | Structured 527,56 · Code 473,71 (T=0,7) / 417,03 (T=0,0) · JSON 288,21 · Prosa 157,43 tok/s | 20/20 lossless=yes, ronda media 30,95 ms |
| DFlash-2 KO (M=16, lossless) | Structured 525,42 · Code 397,73 · JSON 333,98 · Grammar JSON 326,76 · Prosa 107,13 tok/s | SpecInfer sin sesgo (T=0,7) y greedy (T=0,0) |
| Decodificacion AR pura (M=1) | 45,54-45,62 tok/s (21,92 ms/tok) | 85,9% del roofline efectivo de DRAM |
| Prefill puro (4K / 16K / 32K) | 2.527,2 (1,62 s) / 2.375,8 (6,90 s) / 2.223,2 tok/s (14,74 s) | 284,5 TOP/s FFN IMMA, retencion del 88,0% a 32K |

Capacidad de KV cache y VRAM total con DFlash-2 activado:

| Contexto | KV INT8 | VRAM total | Margen en 24 GB |
|---|---:|---:|---|
| 8K | 0,10 GiB | 16,48 GiB | +6,6 GiB libres |
| 32K | 0,26 GiB | 16,64 GiB | +6,4 GiB libres |
| 128K | 0,89 GiB | 17,27 GiB | +5,8 GiB libres |
| 256K | 1,73 GiB | 18,10 GiB | +5,0 GiB libres |
| 512K | 3,40 GiB | 19,78 GiB | uso completo, Windows y Linux OK |
| 1M | 6,75 GiB | 21,56 GiB (AR) | AR 1M; DFlash-2 ~1.012K (Linux) / ~867K (Windows) |

## Requisitos de hardware

- VRAM estimada: 24 GiB para el presupuesto objetivo con KV `q8`; el consumo real medido es de 16,48 GiB a 8K de contexto y 17,27 GiB a 128K, ambos con el drafter DFlash-2 activado.
- GPU recomendada: NVIDIA GeForce RTX 3090 de 24 GB (sm_86) es la plataforma de referencia verificada.
- Compatibilidad de arquitecturas: CUDA sm_70 (V100), sm_80 (A100), sm_86, sm_89 (RTX 40), sm_90 (H100), sm_100, sm_120 (RTX 50) y Apple Metal, segun la especificacion FITQ 1.0.
- Cabe en GPU de consumo: si, en RTX 3090 de 24 GB y, por extension del formato neutral, en cualquier GPU con 24 GB o mas de las arquitecturas soportadas.
- Opciones de despliegue: runtime AmpereXceed-Dense (`axd` v0.6.0) con el formato `.fitq`; la model card menciona tambien un drafter en formato GGUF. No se documentan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput estimados: 45,5 tok/s en decodificacion autorregresiva pura; 157,43 tok/s en prosa EN y 107,13 tok/s en prosa KO con decodificacion especulativa; prefill de 2.527,2 tok/s a 4K.
- Nota de contexto: la model card indica que el margen de 24 GB se mantiene hasta 512K y que a 1M el modo autorregresivo consume 21,56 GiB, con limites ligeramente distintos para DFlash-2 en Linux y Windows.

## Comparativa con modelos similares

No se han publicado en la informacion disponible datos de modelos comparables de la misma categoria (30B multimodal cuantizado a ~4,5 bpw). La model card no incluye comparativas frente a otras cuantizaciones del mismo modelo base ni frente a modelos de otros autores.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-FITQ-4.5bpw | 30B (4,50 bpw, 18,81 GB) | 128k objetivo; hasta 1M en AR | apache-2.0 | Hugging Face, formato `.fitq` |
| meta-models/Muse-Glimmer-1.5-30B (base) | 30B | no disponible | apache-2.0 | Hugging Face (referenciado) |
| Otras cuantizaciones del base | no disponible | no disponible | apache-2.0 | no disponible |

## Limitaciones y advertencias

- El modelo es una derivada cuantizada a 4,50 bpw; la model card no cuantifica la perdida de calidad frente al modelo base de 30B.
- Los benchmarks publicados son mediciones del autor con un runtime concreto (AmpereXceed-Dense v0.6.0) y una GPU concreta (RTX 3090); no son resultados academicos independientes ni comparables con MMLU, HumanEval o GSM8K.
- El formato `.fitq` requiere el runtime FITQ/AmpereXceed-Dense; no hay soporte documentado en vLLM, llama.cpp, Ollama o TGI, lo que limita la portabilidad real a ese ecosistema.
- La model card esta parcialmente en coreano y no declara lista oficial de idiomas soportados; las pruebas multilingues se limitan a ingles y coreano.
- No hay informacion sobre sesgos, tasas de alucinacion, comportamiento en dominios sensibles ni evaluaciones de seguridad.
- El repositorio tiene 73 descargas y 0 likes en el momento de la consulta, sin evidencia de adopcion o validacion por terceros.
- La licencia apache-2.0 se hereda del modelo base; conviene verificar los terminos completos en el fichero LICENSE del repositorio antes de uso comercial.
- La fecha de publicacion indicada (2026-12-20) y el ecosistema de herramientas asociado (FITQ, AmpereXceed-Dense) no permiten confirmar la madurez del formato; se recomienda validar la integridad con `fitq verify` y el SHA-256 publicado antes de desplegar.
- El uso de contexto de 1M requiere modo autorregresivo y consume 21,56 GiB, dejando un margen minimo en GPU de 24 GB.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/Muse-Glimmer-1.5-30B-FITQ-4.5bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Especificacion FITQ 1.0: https://github.com/Morrowmake/fitq/blob/main/FORMAT.md
- Repositorio FITQ: https://github.com/Morrowmake/fitq
- Fork Volta de FITQ: https://github.com/wjsghk7664/fitq-Volta
- Runtime AmpereXceed-Dense v0.6.0: https://github.com/wjsghk7664/AmpereXceed-Dense/releases/tag/v0.6.0
- Fichero de sumas SHA-256: https://huggingface.co/karwin7664/Muse-Glimmer-1.5-30B-FITQ-4.5bpw/blob/main/SHA256SUMS.txt
- Licencia: https://huggingface.co/karwin7664/Muse-Glimmer-1.5-30B-FITQ-4.5bpw/blob/main/LICENSE
