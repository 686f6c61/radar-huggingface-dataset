# DarkJoney/NemoChonk-Nano-95B-A7B-Preview-Sushi-STQ-2.5bpw

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Sushi-STQ-2.5bpw es un pack cuantizado del modelo Mistral 5 NemoChonk Nano Preview (95,2B de parametros totales, 6,7B activos, arquitectura MoE) publicado por DarkJoney bajo el formato Sushi, un runtime orientado a Apple Silicon y Metal. El pack re-redondea los expertos enrutados a STQ (Sushi Trellis Quant) a aproximadamente 2,5 bits por peso, reduciendo el tamano en disco a 34 GB frente a los 49 GiB del pack sin perdida original, de modo que el modelo cabe en Macs con memoria unificada limitada.

Es una cuantizacion de tipo fork-only: utiliza un layout STQ de un pull request cerrado en el repositorio de Sushi (beamivalice/sushi#1204) y solo carga con una build concreta del runtime (DarkJoney/sushi, rama m5-stq). La calidad frente a la matematica del modelo oficial se reporta como KLD medio de 0,044 nats y top-1 de 177/192, comparado con KLD 0,00084 y top-1 191/192 del release sin cuantizar servido por Sushi.

Su relevancia es acotada pero concreta: permite ejecutar un MoE de ~95B en hardware Apple Silicon con unos 40 GB o mas de memoria unificada, a costa de una perdida de calidad medible y de una dependencia estricta de una build no oficial del runtime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con expertos enrutados y cabeza MTP), formato Sushi `mistral5` |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | STQ K2.5 (`pair1-w16-v1`) en expertos enrutados; MXFP4 en expertos de la cabeza MTP; FAST6-G1/FAST8 en el trunk; BF16 en la cabeza |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (other) |
| Formato de pesos | Sushi `mistral5` pack (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo base es un MoE de 95,2B de parametros totales con 6,7B activos por token, con expertos enrutados y una cabeza MTP (multi-token prediction). En este pack, los expertos enrutados se re-redondean a STQ K2.5 con Hessian identidad, es decir, sin datos de calibracion; el resto de componentes mantiene el esquema del pack sin perdida upstream: trunk en FAST6-G1/FAST8, cabeza en BF16 y expertos de la cabeza MTP en MXFP4. El resultado ocupa 34 GB en disco.

La evaluacion de calidad se realizo contra un port en PyTorch CPU del forward oficial (codigo vLLM de `mistral/Mistral5-NemoChonk-Preview`, con expertos MXFP4 exactos, BF16 qscaled ajustado a FP8 y cache de atencion dispersa FP8), usando los pesos del release original como profesor. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto en el modelo base (capacidades detalladas del base no disponibles en la informacion proporcionada).
- Entrada multimodal de texto e imagenes, segun la model card.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo thinking y otras capacidades especiales: no disponible.

## Casos de uso

- Inferencia local en Mac con memoria unificada de 40 GB o mas: el pack permite cargar un MoE de 95,2B con expertos residentes en memoria, algo inviable con el pack sin perdida de 49 GiB en equipos de gama media de Apple Silicon.
- Prototipado de aplicaciones multimodales texto-imagen en estaciones de trabajo Mac: el modelo acepta texto e imagenes, por lo que sirve para validar pipelines de descripcion de imagenes o preguntas sobre documentos escaneados antes de pasar a produccion.
- Evaluacion comparativa de cuantizaciones: al conocerse el KLD medio (0,044 nats) y el top-1 (177/192) frente al release sin cuantizar, el pack es util como punto de referencia para medir el impacto de STQ 2,5 bpw en tareas propias.
- Desarrollo y depuracion del runtime Sushi: al requerir una build concreta (DarkJoney/sushi, rama m5-stq), el pack sirve para probar el soporte STQ de Mistral 5 y el flujo `bento pack-mistral5 --experts stq --experts-k 2.5 --identity-hessian`.
- Demostraciones offline sin conexion: al residir los pesos en disco local y no necesitar streaming desde SSD para los expertos STQ, es adecuado para entornos aislados con hardware Apple.
- Investigacion sobre cuantizacion sin calibracion: el uso de Hessian identidad en los expertos enrutados lo convierte en un caso practico para estudiar la degradacion de calidad cuando no hay datos de calibracion.

## Benchmarks y rendimiento

| Metrica | Este pack (STQ 2,5 bpw) | Release sin cuantizar en Sushi |
|---|---|---|
| KLD medio (nats) | 0,044 | 0,00084 |
| Top-1 (4 prompts x 48 tokens) | 177/192 | 191/192 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las cifras anteriores miden la fidelidad de la cuantizacion frente al forward oficial, no el rendimiento de la tarea.

## Requisitos de hardware

- Memoria unificada: aproximadamente 40 GB o mas para mantener los expertos residentes; el streaming de expertos desde SSD no esta soportado para expertos STQ.
- GPU recomendadas: Apple Silicon (Metal) exclusivamente; no hay soporte documentado para GPU NVIDIA o AMD.
- Cabe en GPU consumer: si, en Macs con memoria unificada de 40 GB o superior (por ejemplo, configuraciones de gama alta de Apple Silicon); no cabe en GPU consumer de 24 GB.
- Opciones de despliegue: solo Sushi compilado desde la rama `m5-stq` de DarkJoney; el Sushi publicado no lee este formato. No hay soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este pack (STQ 2,5 bpw) | 95,2B totales / 6,7B activos | no disponible | Sushi `mistral5` | mistral-5-ecosystem-open-weight-license | HF, requiere build fork de Sushi |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95,2B totales / 6,7B activos | no disponible | pesos originales | mistral-5-ecosystem-open-weight-license | HF, oficial |
| Pack sin perdida de Sushi (49 GiB) | 95,2B totales / 6,7B activos | no disponible | Sushi `mistral5` | mistral-5-ecosystem-open-weight-license | referenciado en la model card |

No se dispone de datos de benchmarks comparativos entre estas variantes mas alla del KLD y el top-1 indicados.

## Limitaciones y advertencias

- Dependencia de un fork: el pack usa un layout STQ de un PR cerrado y solo carga con una build concreta de Sushi; el runtime publicado no lo lee.
- Perdida de calidad medible: KLD medio de 0,044 nats frente a 0,00084 del release sin cuantizar, y top-1 de 177/192 frente a 191/192.
- Cuantizacion sin calibracion: los expertos enrutados usan Hessian identidad, lo que puede degradar mas en dominios alejados de los prompts de evaluacion.
- Sin streaming de expertos: los expertos STQ deben residir en memoria, lo que fija un minimo de unos 40 GB de memoria unificada.
- Restricciones de licencia: operar un negocio de Model-as-a-Service o el uso por organizaciones con ingresos anuales superiores a 1000 millones de dolares requiere un acuerdo separado con Mistral.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.
- Idiomas y contexto: no disponibles; no se puede asumir soporte multilingue ni una ventana concreta.
- Uso en produccion: el caracter preview del modelo base y del pack, junto con la dependencia de un fork, lo desaconseja para despliegues criticos.

## Enlaces

- Hugging Face: https://huggingface.co/DarkJoney/NemoChonk-Nano-95B-A7B-Preview-Sushi-STQ-2.5bpw
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Runtime Sushi: https://github.com/beamivalice/sushi
- PR de layout STQ: https://github.com/beamivalice/sushi/pull/1204
- Fork de Sushi requerido: https://github.com/DarkJoney/sushi/tree/m5-stq
