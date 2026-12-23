# eidonix/NemoChonk-Flash-422B-A24B-Preview-VLCE8-2.55bpw-TP2-FLARE

## Resumen

NemoChonk-Flash-422B-A24B-Preview-VLCE8-2.55bpw-TP2-FLARE es una publicacion de investigacion (research preview) de un modelo multimodal de tipo Mixture-of-Experts derivado de `mistralai/NemoChonk-Flash-422B-A24B-Preview`, cuantizado por el usuario eidonix a 2,55 bits por peso (bpw) mediante una tecnica propia denominada Variable-Length E8 Lattice Encoding (VLC-E8). El modelo conserva los pesos no-MoE en BF16 sin perdida y aplica la cuantizacion mixta solo a los expertos enrutados, lo que reduce el peso del repositorio a 357,6 GB frente a los cientos de GB que exigiria el modelo original en precision nativa.

La relevancia del artefacto es fundamentalmente de despliegue: esta configurado para ejecutarse en dos GPU NVIDIA RTX PRO 6000 Blackwell de 96 GB con paralelismo tensorial (TP2) y paralelismo de contexto (DCP2), e incluye vision Pixtral completa y decodificacion especulativa nativa MTP-5 en MXFP4. Segun la model card, el modelo mantiene un 95,6 % de Top-1 respecto al MXFP4 nativo con una KL macro de 0,0331, y ofrece una piscina de KV de 1,64 millones de tokens con 15,0 GiB.

Se trata de un artefacto de evaluacion comunitaria, con 62 descargas y 0 likes en el momento de la consulta, no de un modelo listo para produccion general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal con vision Pixtral y decodificacion especulativa MTP-5; etiquetas del autor: `moe`, `vision`, `mtp`, `tp2`, `dcp2`, `flare` |
| Parametros totales | 422B (segun el nombre del modelo) |
| Parametros activos | 24B (segun el nombre del modelo) |
| Longitud de contexto | No disponible como limite nominal; la model card reporta una piscina de KV util de 1.638.400 tokens (15,0 GiB) con MTP-5 |
| Tipos de cuantizacion | VLC-E8 mixta de 2,55 bpw en expertos enrutados; BF16 sin perdida en capas no-MoE; MTP-5 nativo en MXFP4 |
| Idiomas soportados | No disponible |
| Licencia | `mistral-5-ecosystem-open-weight-license` (etiquetada como `other` en Hugging Face) |
| Formato de pesos | No disponible (el repositorio ocupa 357,6 GB; no se especifica safetensors ni GGUF) |
| Hardware objetivo | 2x NVIDIA RTX PRO 6000 Blackwell de 96 GB (`sm_120`), TP2 + DCP2 |
| Runtime | Flare CLI (stock, sin modificaciones), driver NVIDIA 595+ (CUDA 13.2) |
| Almacenamiento requerido | Aproximadamente 170 GiB en SSD NVMe local |
| Pipeline | `image-text-to-text` |

## Arquitectura y entrenamiento

La arquitectura es un transformer Mixture-of-Experts multimodal con 422B parametros totales y 24B activos por token, heredado del modelo base `mistralai/NemoChonk-Flash-422B-A24B-Preview`. El autor anade una capa de vision Pixtral completa y un modulo de prediccion multi-token (MTP-5) en MXFP4 que actua como borrador para decodificacion especulativa. La innovacion central de esta publicacion es la cuantizacion VLC-E8: una codificacion en retícula E8 de longitud variable que asigna 2,55 bits por peso de media a los expertos enrutados, mientras que el resto de capas (atencion, embeddings, cabezas, vision) permanece en BF16 sin perdida. El artefacto esta empaquetado para ejecutarse con paralelismo tensorial de grado 2 y paralelismo de contexto de grado 2 sobre dos GPU Blackwell.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base paso por RLHF o DPO. Tampoco se detalla el proceso de calibracion empleado para derivar los factores de cuantizacion VLC-E8. La model card reporta unicamente metricas de fidelidad frente al MXFP4 nativo: KL macro de 0,0331, KL mediana de 0,0156 y 95,6 % de Top-1 en ocho dominios.

## Capacidades

- Generacion de texto y razonamiento en un modelo MoE de 422B parametros totales con 24B activos.
- Comprension de imagenes mediante la torre de vision Pixtral incluida, con pipeline `image-text-to-text`.
- Decodificacion especulativa nativa MTP-5 en MXFP4, con longitud especulativa realizada de 1,14 a 1,88 tokens por paso segun concurrencia.
- Servidor compatible con la API de OpenAI en `http://127.0.0.1:8000/v1`, con entrada de texto e imagen.
- Gestion de concurrencia hasta C=64 con planificador configurable (`--scheduler-policy throughput`).
- Modo no especulativo opcional (`--mtp-draft-tokens 0`) con grafos CUDA precompilados y unos 45K tokens extra de KV.
- Verificacion de integridad de pesos en arranque (`--verify-weights`).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponible en la informacion proporcionada.
- Cobertura multilingue: no disponible.

## Casos de uso

- Evaluacion de cuantizacion extrema en MoE: el artefacto sirve para medir la perdida de calidad al comprimir expertos a 2,55 bpw frente al MXFP4 nativo, usando las metricas de KL y Top-1 reportadas como referencia.
- Investigacion de decodificacion especulativa: permite estudiar el impacto de MTP-5 frente a MTP-0 en latencia y throughput con cargas de concurrencia variables (C=1 a C=64) sobre hardware Blackwell.
- Analisis de documentos largos con vision: la piscina de KV de 1,64M tokens y la torre Pixtral permiten procesar lotes de imagenes y texto extenso en una sola sesion, util para revision de informes tecnicos o contratos con anexos graficos.
- Prototipado de asistentes multimodales en local: el endpoint compatible con OpenAI facilita integrar el modelo en aplicaciones existentes sin cambiar el cliente, siempre que se disponga de dos RTX PRO 6000 Blackwell.
- Benchmarking de infraestructura Blackwell: los datos de prefill (hasta 5.067 tok/s a 600 W) y decode (70,4-72,3 tok/s a C=1) sirven para validar configuraciones TP2/DCP2 y comparar perfiles de 300 W y 600 W.
- Estudio de escalado de concurrencia: las tablas de C=1 a C=64 con throughput agregado sostenido (hasta 236,5 tok/s a C=16 en 300 W) permiten dimensionar despliegues con planificador de throughput.
- Generacion de codigo asistida: la carga "Realistic Coding" reportada alcanza 72,0 tok/s por peticion a C=1 con MTP-5, adecuada para asistentes de autocompletado en entornos de desarrollo internos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo reporta metricas de fidelidad de cuantizacion y de rendimiento de servicio.

| Metrica | Valor |
|---|---|
| KL macro vs. MXFP4 nativo | 0,0331 |
| KL mediana vs. MXFP4 nativo | 0,0156 |
| Top-1 vs. MXFP4 nativo (8 dominios) | 95,6 % |
| Prefill en frio, 8K, 600 W | 5.067 tok/s |
| Prefill en frio, 32K, 600 W | 5.050 tok/s |
| Prefill en frio, 32K, 300 W (MTP-5) | 4.094 tok/s |
| Prefill en frio, 32K, 300 W (MTP-0) | 4.250 tok/s |
| Decode C=1, 2K contexto, 600 W | 72,3 tok/s |
| Decode C=1, 32K contexto, 600 W | 70,4 tok/s |
| Decode C=4, 2K contexto, 600 W | 113,3 tok/s agregado (35,6 tok/s por peticion) |
| Decode C=16, 2K contexto, 300 W (MTP-5) | 236,5 tok/s agregado (18,5 tok/s por peticion) |
| Decode C=64, 2K contexto, 300 W (MTP-5) | 229,9 tok/s agregado (16,3 tok/s por peticion) |
| Aceptacion de borrador MTP-5 (profundidad 1) | 51,9 % - 69,9 % segun carga |

## Requisitos de hardware

- VRAM: se requieren 2 GPU de 96 GB (192 GB en total) para alojar los 357,6 GB de pesos cuantizados mas la piscina de KV de 15,0 GiB (1.638.400 tokens con MTP-5).
- GPU recomendadas: 2x NVIDIA RTX PRO 6000 Blackwell (`gb202`, `sm_120`), en edicion Server de 600 W o Workstation Max-Q de 300 W. No se mencionan A100, H100 ni otras GPU como soportadas.
- GPU de consumo: no cabe en ninguna GPU consumer; el modelo exige 192 GB de VRAM agregada y arquitectura Blackwell.
- Interconexion: se recomienda PCIe P2P nativo; las mediciones a 600 W se hicieron en un host sin P2P, por lo que hosts con P2P tienen margen adicional.
- Software: driver NVIDIA 595+ con CUDA 13.2, runtime Flare CLI sin modificar, aproximadamente 170 GiB de almacenamiento NVMe local.
- Despliegue: Flare CLI con `--deployment gb202-tp2 --gpus 0,1`, servidor OpenAI-compatible en el puerto 8000. No se mencionan vLLM, llama.cpp, Ollama ni TGI como opciones soportadas.
- Latencia y throughput: TTFT de 0,55 s para 2K y 8,01 s para 32K en MTP-5 a 300 W; throughput de decode de 70,4-72,3 tok/s a C=1 y hasta 236,5 tok/s agregados a C=16.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a caracteristicas estructurales.

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview-VLCE8-2.55bpw-TP2-FLARE | 422B totales / 24B activos | Piscina KV de 1,64M tokens | VLC-E8 2,55 bpw + BF16 + MXFP4 | mistral-5-ecosystem-open-weight-license | Hugging Face, 62 descargas |
| mistralai/NemoChonk-Flash-422B-A24B-Preview (base) | 422B totales / 24B activos | No disponible | MXFP4 nativo | mistral-5-ecosystem-open-weight-license | Hugging Face |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparacion documentada es frente al modelo base en MXFP4 nativo, con la fidelidad ya citada (KL macro 0,0331, 95,6 % Top-1).

## Limitaciones y advertencias

- Es una publicacion de investigacion (research preview) para evaluacion comunitaria; no hay garantia de estabilidad ni soporte para produccion.
- La licencia `mistral-5-ecosystem-open-weight-license` impone condiciones especificas de uso comercial que deben revisarse en el enlace de licencia antes de cualquier despliegue.
- El hardware es muy restrictivo: solo se documenta soporte para 2x RTX PRO 6000 Blackwell de 96 GB; no hay evidencia de funcionamiento en otras GPU.
- La cuantizacion a 2,55 bpw introduce degradacion medible frente al MXFP4 nativo (KL macro 0,0331, 95,6 % Top-1), con mayor riesgo en tareas sensibles a precision numerica.
- No se dispone de informacion sobre sesgos, idiomas soportados ni evaluaciones de seguridad.
- Riesgo de alucinacion no cuantificado; no hay benchmarks de razonamiento o veracidad publicados.
- El modelo depende del runtime Flare CLI y de un driver NVIDIA 595+ con CUDA 13.2, lo que limita la portabilidad.
- El repositorio ocupa 357,6 GB y requiere aproximadamente 170 GiB de NVMe local, lo que complica su distribucion y almacenamiento.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento explicito.
- La aceptacion de borradores MTP-5 cae hasta el 51,9 % en cargas de alta concurrencia, reduciendo la ventaja de la decodificacion especulativa.
- El modelo se actualizo por ultima vez el 20 de diciembre de 2026; no hay historial de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/eidonix/NemoChonk-Flash-422B-A24B-Preview-VLCE8-2.55bpw-TP2-FLARE
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Licencia: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview/blob/main/LICENSE.md
- Paper, blog, repositorio o demo adicionales: no disponible en la informacion proporcionada.
