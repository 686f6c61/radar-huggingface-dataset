# HCHs/NemoChonk-Flash-422B-A24B-Preview-DT-Native

## Resumen

NemoChonk-Flash-422B-A24B-Preview-DT-Native es una conversion comunitaria, sin perdida, del checkpoint Mistral 5 Flash Preview (mistralai/NemoChonk-Flash-422B-A24B-Preview) al formato nativo del motor doit (archivos `.dt`). La realiza el usuario HCHs y no introduce entrenamiento ni recuantizacion adicional: preserva los valores, formas, dtypes y los expertos MXFP4 empaquetados originales de Mistral.

El modelo base es un Mixture-of-Experts de 422B parametros totales y 24B activos, con capacidad de vision (encoder, patch merger y adaptador incluidos) y Multi-Token Prediction (MTP). Esta conversion es relevante para quienes quieren ejecutar el checkpoint en hardware modesto mediante el motor doit, que realiza lecturas de expertos en streaming desde SSD.

La inferencia de texto con Flash es experimental: solo se han validado dos generaciones cortas en una Radeon 8060S de 64 GiB, incluyendo MTP3. La calidad en vision y contexto largo no esta verificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (transformador) con vision encoder, MTP y expertos MXFP4 |
| Parametros totales | 422B (segun modelo base); repo de 258,3 GB |
| Parametros activos | 24B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 nativo de los expertos (sin recuantizacion adicional) |
| Idiomas soportados | no disponibles |
| Licencia | mistral-5-ecosystem-open-weight-license (etiqueta `license: other`) |
| Formato de pesos | nativo doit `.dt` (flash-core.dt, flash-experts.dt, flash-vision.dt); safetensors original reconstruible para verificacion |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE del checkpoint Mistral 5 Flash Preview: 18.432 expertos enrutados mas 512 expertos MTP, expertos compartidos, router y un MTP comun (Multi-Token Prediction). La vision se compone de un encoder, un patch merger y un adaptador. Los expertos enrutados se almacenan en MXFP4 empaquetado con sus escalas originales.

Esta publicacion no incluye entrenamiento ni ajuste: es una conversion "lossless" que reconstruye cada flujo de bytes safetensors y verifica su SHA-256 contra el manifiesto original. El verificador comprueba fidelidad de almacenamiento, no paridad de inferencia. El motor doit divide los pesos en tres archivos (nucleo de lenguaje, expertos y vision) y ejecuta lecturas de expertos en streaming con perfil de enrutado estatico y reutilizacion de prefijos de tokens.

## Capacidades

- Generacion de texto en un MoE de 422B con 24B activos.
- Vision: encoder, patch merger y adaptador incluidos en `flash-vision.dt` (calidad no verificada).
- Multi-Token Prediction (MTP), probado con MTP3 en los tests del autor.
- Reutilizacion exacta de prefijos de tokens y perfil de enrutado estatico en doit.
- Tool calling, agentes y razonamiento multi-paso: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Ejecucion local de un MoE de 422B en hardware de gama alta con 64 GiB: doit lee expertos desde SSD, de modo que el modelo puede cargarse en un equipo sin VRAM suficiente para 258 GB de pesos.
- Prototipado de inferencia experimental con MTP: permite evaluar la decodificacion con Multi-Token Prediction (MTP3) en un MoE grande.
- Verificacion de fidelidad de conversiones: el verificador reconstruye los safetensors originales y compara SHA-256, util para auditar pipelines de conversion `doit_dt.flash`.
- Investigacion de cuantizacion MXFP4: el repo preserva los expertos MXFP4 nativos de Mistral, aprovechable para estudiar el formato en un modelo de 422B.
- Servidor de chat experimental: `python server.py --model doit-flash` expone el modelo en la aplicacion web de doit con selector de modelo.
- Benchmark de rendimiento de expertos en streaming: la actualizacion de prefill pipelined reporta 19,46 s al primer token, frente a 40,32 s anterior, medido en software con SSD USB externo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La unica metrica medida es el tiempo al primer token en doit: 19,46 s en la primera solicitud de 26 tokens tras la carga, con Radeon 8060S de 64 GiB y SSD USB externo; la carga de estado restaurada tarda unos 0,15 s y la construccion inicial de plantilla unos 25 s.

## Requisitos de hardware

- VRAM estimada: no disponible; el repo ocupa 258,3 GB y doit usa streaming de expertos, por lo que la VRAM depende del runtime.
- GPU: el autor ha probado en Radeon 8060S de 64 GiB (Windows). No hay datos de A100, H100 ni RTX 4090.
- Consumer GPU: cabe en GPU de 64 GiB compartida (Radeon 8060S) con trafico sustancial de SSD; en GPUs de menor VRAM no esta verificado.
- Despliegue: solo motor doit (`server.py --model doit-flash` o aplicacion web). No hay soporte documentado de vLLM, llama.cpp, Ollama ni TGI.
- Latencia: tiempo al primer token de 19,46 s para 26 tokens tras carga; throughput posterior no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview-DT-Native | 422B totales / 24B activos | no disponible | mistral-5-ecosystem-open-weight-license | doit `.dt` nativo | HF, 0 descargas, 1 like |
| mistralai/NemoChonk-Flash-422B-A24B-Preview (original) | 422B totales / 24B activos | no disponible | mistral-5-ecosystem-open-weight-license | safetensors | Checkpoint original |
| Modelos similares de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Conversion comunitaria, sin afiliacion con Mistral; los pesos siguen bajo la licencia original, que incluye condiciones comerciales separadas que hay que leer.
- La inferencia de texto con Flash es experimental; solo se validaron dos generaciones cortas.
- La calidad en vision y contexto largo no esta verificada.
- El verificador comprueba fidelidad de almacenamiento, no paridad de inferencia frente al original.
- Formato `.dt` especifico del motor doit: no es portable a otros runtimes.
- En sistemas de 64 GiB se espera trafico sustancial de SSD; las latencias dependen del prompt, la memoria y el almacenamiento.
- No hay datos sobre sesgos, alucinacion, idiomas soportados ni contexto maximo.
- Riesgo: modelo sin descargas ni evaluaciones de terceros (0 descargas, 1 like en HF).

## Enlaces

- Repositorio HF: https://huggingface.co/HCHs/NemoChonk-Flash-422B-A24B-Preview-DT-Native
- Modelo base original: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Motor doit: https://github.com/hanchangha1127/doit
- Guia de instalacion: https://github.com/hanchangha1127/doit/blob/main/agent.md
- Archivos del modelo: https://huggingface.co/HCHs/NemoChonk-Flash-422B-A24B-Preview-DT-Native/tree/main
- Checksums y reporte de reconstruccion: https://huggingface.co/HCHs/NemoChonk-Flash-422B-A24B-Preview-DT-Native/blob/main/flash-native.json
- Notas de setup y velocidad de Flash: https://github.com/hanchangha1127/doit/blob/main/docs/flash.md
- Notas de ejecucion y verificacion: https://github.com/hanchangha1127/doit/blob/main/docs/benchmarks.md
- Revision probada del codigo: https://github.com/hanchangha1127/doit/tree/721f85e5d0ef0a62ce6a0e1560d40c52451849ce
- Commit de prefill optimizado: https://github.com/hanchangha1127/doit/commit/721f85e5d0ef0a62ce6a0e1560d40c52451849ce
- Medidas de prefill: https://github.com/hanchangha1127/doit/blob/main/reports/flash-prefill.json
- Selector de chat y modelos: https://github.com/hanchangha1127/doit#model-switching
- Monitor: https://github.com/hanchangha1127/doit#monitor
- Licencia del codigo doit (MIT): https://github.com/hanchangha1127/doit/blob/main/LICENSE
- Licencia de pesos: https://huggingface.co/HCHs/NemoChonk-Flash-422B-A24B-Preview-DT-Native/blob/main/LICENSE.md
