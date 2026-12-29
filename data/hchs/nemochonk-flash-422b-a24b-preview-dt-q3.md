# HCHs/NemoChonk-Flash-422B-A24B-Preview-DT-Q3

## Resumen

NemoChonk-Flash-422B-A24B-Preview-DT-Q3 es una cuantización comunitaria (formato "doit DT") del checkpoint Mistral 5 Flash Preview, un modelo de mezcla de expertos (MoE) de 422 000 millones de parámetros totales con 24 000 millones activos, publicado originalmente por Mistral AI. El trabajo lo firma el usuario HCHs sobre su propia versión Native verificada, que a su vez parte del checkpoint oficial de Mistral, y no incluye ajuste fino alguno: solo se recuantizan los pesos W1 y W2 de las 18 432 FFN enrutadas principales.

El problema que aborda es el de la huella de memoria en el despliegue local de un MoE de este tamaño. Mediante un esquema de cuantización de 3 bits con vectores de magnitud de cuatro elementos, el autor consigue 2,619 bits por peso en los expertos principales (incluyendo metadatos), lo que comprime el conjunto completo de tres ficheros a 175,57 GB. El núcleo (expertos compartidos, atención, enrutado, pesos comunes de MTP y tokenizador) y el codificador de visión se mantienen idénticos byte a byte respecto a la versión Native.

Es relevante ahora porque demuestra una vía práctica de ejecutar un MoE de 422B en un equipo con 64 GiB de memoria, a costa de tráfico intensivo de SSD, y porque publica un diagnóstico reproducible de fidelidad (87,21 % de acuerdo en predicción de siguiente token, KL media de 0,06791 nats frente a Native). Se trata de un modelo experimental de preview, con 0 descargas y 0 likes en el momento de redactar la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer, con MTP (multi-token prediction) y codificador de vision |
| Parametros totales | 422B (segun el nombre del checkpoint; desglose no disponible) |
| Parametros activos | 24B (segun el nombre del checkpoint) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q3 "doit DT" (signo de 1 bit + selector de vector de magnitud de 4 elementos por peso; W1 con IDs de 8 bits, W2 con IDs de 4 bits; escalas E8M0 comprimidas sin perdida a un flujo de codigos de 2 bits con excepciones); expertos draft en MXFP4 original; caches KV en BF16, FP8 E4M3FN o FP4 E2M1 |
| Idiomas soportados | no disponibles |
| Licencia | mistral-5-ecosystem-open-weight-license (etiqueta HF: other) |
| Formato de pesos | Propietario del motor doit (.dt): flash-core.dt, flash-experts.dt, flash-vision.dt |

## Arquitectura y entrenamiento

La arquitectura es un MoE de gran escala: 18 432 FFN enrutadas principales mas expertos compartidos, atención, capa de enrutado y un modulo MTP con 512 expertos draft. Este derivado no entrena nada nuevo; parte de `HCHs/NemoChonk-Flash-422B-A24B-Preview-DT-Native` (que a su vez deriva del checkpoint `mistralai/NemoChonk-Flash-422B-A24B-Preview`) y verifica la integridad del origen mediante sumas SHA-256 de cada registro de experto y del flujo de escalas. No se ha aplicado ajuste fino ni RLHF/DPO en esta fase.

La innovacion tecnica esta en la codificacion de pesos: cada peso de los expertos enrutados se representa con un bit de signo mas un selector que indexa un vector de magnitudes de cuatro elementos, con IDs de 8 bits para W1 y de 4 bits para W2, y con las escalas E8M0 originales comprimidas sin perdida. El resultado son 2,619 bits por peso incluyendo metadatos. Los 512 expertos MTP conservan sus bytes MXFP4 originales; el codificador de vision y el adaptador se cargan bajo demanda desde `flash-vision.dt`. Segun la model card, el entrenamiento de Mistral (numero de tokens, composicion del dataset, uso de RL y post-entrenamiento) no se detalla en la informacion disponible.

## Capacidades

- Generacion de texto en ingles validada con pruebas cortas (aritmetica y prompts de ciudades), segun la model card.
- Razonamiento de varios pasos y capacidad de agente, por la convivencia de expertos enrutados y modulo MTP.
- Prediccion multi-token (MTP3 en las pruebas de humo) que acelera la generacion mediante decodificacion especulativa con los expertos draft MXFP4.
- Capacidad multimodal por vision: el repositorio incluye codificador de vision y adaptador nativos cargados bajo demanda, aunque no se documenta su exactitud en esta cuantizacion.
- Soporte de caches KV configurables en BF16, FP8 E4M3FN y FP4 E2M1 para las capas principales y MTP.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling y function calling: no documentados explicitamente en la model card.

## Casos de uso

- Despliegue local de un MoE de frontera en estaciones de trabajo con 64 GiB: el objetivo declarado del autor es ejecutar los 422B con la cuantizacion Q3 y trafico intensivo a SSD, adecuado para experimentacion sin presupuesto de GPU de centro de datos.
- Investigacion de cuantizacion extrema en MoE: el repositorio expone scripts de verificacion (`verify_flash_quant.py`) y diagnosticos de fidelidad (`flash-quant-quality-v2.json`) que permiten reproducir y comparar el efecto de Q3 frente a Native.
- Evaluacion de decodificacion especulativa con MTP: los 512 expertos draft MXFP4 intactos permiten medir ganancias de velocidad con MTP3 en entornos ROCm.
- Prototipado de asistentes con vision bajo demanda: `flash-vision.dt` puede cargarse solo cuando se necesita, lo que reduce la memoria en modo solo texto.
- Pruebas de conformidad de licencias en pipelines corporativos: permite comparar costes y riesgos de un derivado bajo la licencia Mistral 5 Ecosystem Open-Weight frente a checkpoints oficiales.
- Benchmarking de calidad de cuantizacion en tareas sinteticas: el diagnostico de siguiente token a mixto (87,21 % de acuerdo, KL 0,06791 nats) sirve como referencia para reproducir estudios de degradacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La unica metrica publicada es un diagnostico sintetico de calidad de cuantizacion frente a Native:

| Metrica | Valor |
|---|---|
| Acuerdo de siguiente token (diagnostico mixto) | 87,21 % |
| KL media frente a Native | 0,06791 nats |
| Pruebas de humo | aritmetica y prompts de ciudades en ingles con MTP3 en Windows Radeon 8060S |

## Requisitos de hardware

- Memoria: el repositorio ocupa 175,57 GB en tres ficheros; la model card indica que en sistemas de 64 GiB se espera trafico sustancial de SSD durante la inferencia de texto.
- GPU: entorno ROCm con HIP RTC; las pruebas de humo se ejecutaron en una Radeon 8060S (GPU integrada). No se documentan A100, H100 ni RTX 4090.
- Cabe en GPU de consumo solo con el patron de streaming desde SSD descrito por el autor; no hay confirmacion de que quepa en VRAM de una GPU de consumo.
- Opciones de despliegue: motor propio `doit` (servidor con API `doit-flash-q3` en el puerto 8080 y pagina de monitorizacion); no se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato propietario .dt impediria usarlos sin conversion.
- Latencia y throughput: no disponibles; la model card solo advierte del trafico de SSD y cita MTP3 sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview-DT-Q3 (este) | 422B totales / 24B activos | no disponible | doit .dt (Q3) | Mistral 5 Ecosystem Open-Weight | Publicado, 0 descargas |
| NemoChonk-Flash-422B-A24B-Preview-DT-Native | 422B / 24B activos | no disponible | doit .dt (nativo) | Mistral 5 Ecosystem Open-Weight | Referencia lossless del autor |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422B / 24B activos | no disponible | safetensors (presumible, no confirmado) | Mistral 5 Ecosystem Open-Weight | Checkpoint oficial de Mistral |

No se dispone de datos comparativos de rendimiento entre ellos en la informacion proporcionada; solo el diagnostico de acuerdo de siguiente token y KL mediefrente a Native.

## Limitaciones y advertencias

- Cuantizacion con perdida: la propia model card advierte de salidas incorrectas o repetitivas; recomienda conservar Native para recuperacion sin perdida.
- Los diagnosticos publicados (87,21 % de acuerdo, KL 0,06791 nats) son sinteticos y no acreditan calidad general, paridad en contexto largo ni exactitud de vision.
- Estado experimental: la inferencia de texto esta marcada como experimental y depende de un entorno ROCm con HIP RTC y del codigo fuente del motor `doit`.
- Formato propietario .dt que ata el modelo al motor `doit`; no es compatible con ecosistemas estandar como GGUF o safetensors.
- Requisitos de memoria muy altos (175,57 GB) y rendimiento dependiente de SSD en equipos de 64 GiB.
- Licencia completa y condiciones de licencia comercial en LICENSE.md; el repositorio no tiene afiliacion con Mistral y usa una etiqueta de licencia "other" que exige revisar los terminos antes de uso comercial.
- Idiomas soportados no documentados; las unicas pruebas de humo son en ingles.
- Sin informacion publicada sobre sesgos, alucinacion en contexto largo ni comportamiento fuera del dominio de los prompts probados.
- Modelo con 0 descargas y 0 likes: ausencia de validacion comunitaria independiente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/HCHs/NemoChonk-Flash-422B-A24B-Preview-DT-Q3
- Modelo base Native: https://huggingface.co/HCHs/NemoChonk-Flash-422B-A24B-Preview-DT-Native
- Checkpoint oficial de Mistral: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview/tree/5941d164b2d55751022d52304750b9878eafac29
- Motor doit: https://github.com/hanchangha1127/doit
- Guia de instalacion: https://github.com/hanchangha1127/doit/blob/main/agent.md
- Documentacion del formato de cuantizacion: https://github.com/hanchangha1127/doit/blob/main/docs/quant.md
- Ficheros del repositorio: https://huggingface.co/HCHs/NemoChonk-Flash-422B-A24B-Preview-DT-Q3/tree/main
- Checksums: https://huggingface.co/HCHs/NemoChonk-Flash-422B-A24B-Preview-DT-Q3/blob/main/flash-q3-v2.json
- Pruebas de humo: https://huggingface.co/HCHs/NemoChonk-Flash-422B-A24B-Preview-DT-Q3/blob/main/flash-q3-v2-smoke.json
- Diagnostico de calidad de cuantizacion: https://huggingface.co/HCHs/NemoChonk-Flash-422B-A24B-Preview-DT-Q3/blob/main/flash-quant-quality-v2.json
