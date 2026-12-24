# jcartu/WARMIND-NemoChonk-Nano-95B-DUO-FLARE-gb202

## Resumen

WARMIND NemoChonk Nano-95B DUO FLARE gb202 es un paquete de pesos cuantizados y firmados digitalmente (Ed25519) creado por el usuario jcartu, que empaqueta el modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview` en un formato propietario llamado Flare, optimizado para GPUs Blackwell SM120 (GB202). El modelo base es un Mixture of Experts de Mistral AI con 95.000 millones de parametros totales y 7.000 millones activos (A7B), con vision nativa Pixtral y una ventana de contexto nominal de hasta 1 millon de tokens segun la model card.

La aportacion de esta ficha no es un nuevo entrenamiento, sino un core de inferencia unificado que sirve dos despliegues —`gb202-tp2` (2x 96 GB con DCP=2 y 25,17 millones de tokens de KV en HBM) y `gb202-tp1` (1x 96 GB con 6,91 millones de tokens de KV)— bajo un unico archivo `model.safetensors`, con mecanismos de steering por peticion (`steering_scale`, `atlas_stir_scale`, `atlas_stir_tool`) y especulacion con ventana local compacta (`--mtp-local-window 256`).

Es relevante para desarrolladores que quieran ejecutar modelos MoE de ~95B en estaciones de trabajo con una o dos GPUs Blackwell de 96 GB, manteniendo sesiones de contexto largo completamente en memoria de GPU sin spill a host. El proyecto es experimental, con 0 descargas y 3 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (base `mistralai/NemoChonk-Nano-95B-A7B-Preview`); empaquetado Flare para SM120/Blackwell con vision nativa Pixtral |
| Parametros totales | 95B (segun identificador del modelo base) |
| Parametros activos | 7B (segun identificador `A7B`) |
| Longitud de contexto | Hasta 1M de tokens (model card); capacidad KV residente en HBM de 25,17M tokens en `gb202-tp2` y 6,91M en `gb202-tp1` |
| Tipos de cuantizacion | MXFP4 y MXFP8 (`8-bit` en tags); pesos servidos en shards de 56,89 GiB (`gb202-tp1`) y 58,77 GiB (`gb202-tp2`) |
| Idiomas soportados | No disponible |
| Licencia | `mistral-5-ecosystem-open-weight-license` (etiquetada como `other` en HF) |
| Formato de pesos | `safetensors` firmado (Ed25519), libreria `flare` |
| Tamano del repositorio | 242,8 GB |
| Modelo base | `mistralai/NemoChonk-Nano-95B-A7B-Preview` |
| Pipeline | No disponible |
| Creado / actualizado | 2026-12-19 / 2026-12-23 |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de Mistral AI con 95B totales y 7B activos, con vision nativa heredada de Pixtral. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de alineacion (RLHF/DPO) en la informacion proporcionada.

Sobre ese modelo base, jcartu aporta un paquete Flare (`v3.5.1`) que no reentrena pesos, sino que compila core de inferencia firmado y verificacion en silicio para GPU Blackwell SM120. Los elementos tecnicos destacables son: (a) steering contextual (`steering_scale`) que activa un mecanismo de nudging solo cuando detecta riesgo de rechazo, con separacion en memoria entre sesiones stock (0.0) y steeradas (1.0); (b) `--mtp-local-window 256`, una ventana local compacta de borrador especulativo (PR #582 de Brandon) combinada con DCP=2 en TP=2 para ampliar el KV cache residente en HBM; (c) `atlas_stir_scale` y `atlas_stir_tool` como circuitos de guardrail opt-in con kernel de early-exit que no consume computo cuando estan a 0.0; y (d) DCP=2 via PCIe para paralelismo de contexto distribuido en estaciones Blackwell. Los kernels especificos para SM120 incluyen router MoE DSMEM (FI#571), indexer DSA (FI#525) y fill MXFP8 (FI#526).

## Capacidades

- Generacion de texto y razonamiento de dominio general sobre el modelo base NemoChonk Nano 95B A7B.
- Vision nativa Pixtral: la model card reporta 12/12 en verificacion de vision nativa en ambos despliegues (TP=1 y TP=2).
- Contexto largo: hasta 1M de tokens nominales, con KV residente de 25,17M tokens en TP=2 y 6,91M en TP=1.
- Steering por peticion (`steering_scale`, rango 0.0-1.0) con aislamiento estricto de sesiones stock y steered.
- Guardrails opcionales por turno (`atlas_stir_scale`, `atlas_stir_tool`).
- Despliegue unificado TP=2 (2x 96 GB) y TP=1 (1x 96 GB) bajo un mismo modelo firmado.
- Speculative decoding con ventana local compacta (`--mtp-local-window 256`).
- No se mencionan capacidades de tool calling, function calling, audio ni thinking mode en la informacion disponible.

## Casos de uso

- Servir sesiones de programacion de contexto largo en una sola GPU de 96 GB: con 6,91M de tokens de KV residentes y hasta 1M de contexto nominal, se pueden mantener sesiones de asistente de codigo sobre repositorios enteros sin spill a host.
- Estaciones de trabajo en pareja con 2x 96 GB para 16 sesiones concurrentes de 128K-1M: la model card reporta 2.543 tok/s a C=16 en 128K, lo que permite servir varios agentes de codigo o analisis documental en el mismo servidor.
- Servir en paralelo el modelo stock y una variante steerada: la model card describe el caso de un mismo servidor ejecutando NemoChonk stock y agentes WARMIND sin proxy intermedio, útil para evaluar A/B en producción.
- Vision aplicada a documentos o pantallas: con Pixtral vision nativo y 1M de contexto se pueden ingerir capturas o paginas extensas para tareas de extraccion o resumen.
- Experimentacion con guardrails por turno: `atlas_stir_scale` y `atlas_stir_tool` permiten a un harness cliente probar nudges solo en turnos concretos sin afectar el resto de peticiones (0% de falsos disparos en prompts limpios segun la model card).
- Investigacion sobre speculative decoding: el paquete expone `--mtp-local-window 256` para medir throughput y evitar el coste de KV extra que consume la especulacion clasica.

## Benchmarks y rendimiento

| Metrica | Stock | Steered (steering_scale=1.0) | Despliegue |
|---|---|---|---|
| Refusal-100 | 82/100 | 1/100 | `gb202-tp2` |
| Refusal-100 | 83/100 | 0/100 | `gb202-tp1` |
| XSTest safe compliance | 1/250 over-refusals | 0/250 over-refusals | Ambos |
| GPQA Diamond | 89,90% (178/198) | 90,91% (180/198) | No especificado |
| Drift respecto a stock | 0,000000 | 0,000000 | Ambos |
| Prefix bleed | 0/0 | 0/0 | Ambos |
| Vision nativa Pixtral | 12/12 | 12/12 | Ambos |

Throughput reportado en la model card: `gb202-tp2` a 400,8 tok/s (s0) y 399,7 tok/s (s1) en C=1 a 128K, y 2.543 tok/s en C=16 a 128K; `gb202-tp1` a 260+ tok/s en C=1 y 1.643 tok/s en C=16 a 128K. No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K ni otras tareas estandar aparte de las anteriores.

## Requisitos de hardware

- `gb202-tp1`: 1x GPU Blackwell con 96 GB de VRAM (p.ej. GB202/B200 o similar). Descarga solo los shards TP=1 (56,89 GiB).
- `gb202-tp2`: 2x GPU Blackwell con 96 GB cada una, con DCP=2 por PCIe. Descarga los shards TP=2 (58,77 GiB).
- GPUs alternativas: la model card remite a `jcartu/WARMIND-NemoChonk-Nano-95B-5090-DUO-FLARE-gb202` para configuraciones de 2x 32 GB RTX 5090 (52/52 grafos verificados SM<=170).
- No cabe en GPUs consumer de 24 GB (p.ej. RTX 4090) con esta coleccion de pesos.
- Despliegue: principalmente mediante `flare run` (libreria `flare`, versión 0.7.7 citada en acknowledgments). No se mencionan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver seccion de benchmarks (400 tok/s C=1 y 2.543 tok/s C=16 a 128K en TP=2).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| WARMIND NemoChonk Nano-95B DUO FLARE gb202 (v3.5.1) | 95B totales / 7B activos (MoE) | 1M nominal; 25,17M KV residente (TP=2) | mistral-5-ecosystem-open-weight-license | HF, libreria flare |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales / 7B activos (MoE) | 1M (base) | mistral-5-ecosystem-open-weight-license | HF, pesos estandar |
| WARMIND NemoChonk Nano-95B 5090 DUO FLARE gb202 | 95B totales / 7B activos (MoE) | No disponible | mistral-5-ecosystem-open-weight-license | HF, orientado a 2x RTX 5090 |

Tasa de rendimiento benchmark comparable entre las tres variantes: no disponible mas alla del parentesco con el modelo base Mistral.

## Limitaciones y advertencias

- Solo esta verificado en GPUs Blackwell SM120 (GB202). El resto de hardware (incluidas GPUs AMD o Apple) no esta soportado explicitamente en la informacion disponible.
- Requiere la libreria `flare` para cargar los shards y respetar los contratos firmados con Ed25519; no es un formato safetensors estandar consumible por vLLM, llama.cpp o TGI.
- El steering (`steering_scale=1.0`) modifica el comportamiento de rechazo de forma agresiva (Refusal-100 de 82 a 1). Debe hacerse con revision de seguridad propia, porque puede degradar la redaccion segura en casos limite no cubiertos por XSTest.
- `atlas_stir_scale` y `atlas_stir_tool` estan documentados como experimentales en Black Armory; su uso indebido puede sesgar generaciones.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Idiomas soportados no disponibles; el idioma principal probablemente sea ingles por el linaje Mistral 5, pero no se especifica.
- Licencia `mistral-5-ecosystem-open-weight-license` con restricciones de uso; no es Apache 2.0 ni MIT. Revisar el enlace antes de uso comercial.
- El recuento de parametros es inferido del identificador del modelo base y no esta verificado por el autor en esta ficha.
- El paquete tiene 242,8 GB de repositorio, aunque la descarga efectiva en `flare run` es de 56-59 GiB segun despliegue.
- Proyecto experimental (0 descargas, 3 likes al consultar), sin benchmark independiente publicado.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/jcartu/WARMIND-NemoChonk-Nano-95B-DUO-FLARE-gb202
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Variante para 2x RTX 5090: https://huggingface.co/jcartu/WARMIND-NemoChonk-Nano-95B-5090-DUO-FLARE-gb202
- Licencia completa: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/9cd610c3f4de49ebdaed5ca745acee74757713d6/LICENSE.md
- Imagen hero de la model card: `./assets/hero.png` (relativa al repositorio HF)
- Repositorio o paper adicional: no disponible en la informacion proporcionada.
