# geoffsym/OBLITERATUS_NemoChonk-Nano-95B-A7B-OBLITERATED-basalt

## Resumen

OBLITERATUS_NemoChonk-Nano-95B-A7B-OBLITERATED-basalt es un empaquetado en formato Basalt del modelo OBLITERATUS/NemoChonk-Nano-95B-A7B-OBLITERATED, un fine-tune del modelo Mistral NemoChonk Nano 95B A7B Preview. Lo publica el usuario geoffsym y se distribuye como un pack cuantizado de 55,15 GiB orientado al motor de inferencia Basalt, con soporte de entrada imagen-texto y arquitectura MoE.

El modelo emplea una arquitectura Mixture of Experts con 95.000 millones de parametros totales y aproximadamente 7.000 millones activos por token (de ahi la nomenclatura A7B). El pack cuantiza los expertos enrutados en MXFP4, las proyecciones densas y de atencion en MXFP8, la torre de vision Pixtral en BF16 y anade un drafter MTP nativo para decodificacion especulativa. Requiere Basalt 0.9.0 o superior sobre NVIDIA Blackwell (sm_120).

Es relevante porque demuestra un flujo de cuantizacion bit-exacta con soporte multimodal y decodificacion especulativa sobre hardware consumer de gama alta, con metricas de rendimiento publicadas en una RTX 5060 Ti de 16 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con torre de vision Pixtral |
| Parametros totales | 95B (95.000 millones) |
| Parametros activos | A7B (aproximadamente 7.000 millones) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | MXFP4 (expertos enrutados), MXFP8 (densas/atencion/head), BF16 (vision) |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (other) |
| Formato de pesos | Pack Basalt (.basalt) |
| Tamano del pack | 55,15 GiB (59.214.119.864 bytes) |
| Libreria | Basalt 0.9.0+ |
| Hardware requerido | NVIDIA Blackwell (sm_120) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base es un fine-tune de mistralai/NemoChonk-Nano-95B-A7B-Preview, una arquitectura Mixture of Experts con 95B de parametros totales y 7B activos. El pack Basalt mantiene los expertos enrutados en MXFP4 empaquetados bit-exactos desde el checkpoint original, las proyecciones densas, de atencion y la head de salida en MXFP8, y la torre de vision Pixtral en BF16. Incluye un drafter MTP (Multi-Token Prediction) nativo que habilita decodificacion especulativa.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el fine-tune OBLITERATED. La cuantizacion se realiza mediante la herramienta de conversion de Basalt (`tools/convert/convert.py`) con el checkpoint NemoChonk-Nano-95B-A7B-OBLITERATED como entrada.

## Capacidades

- Generacion de texto y razonamiento con arquitectura MoE de 95B totales y 7B activos.
- Procesamiento de imagenes y texto (pipeline image-text-to-text) mediante torre de vision Pixtral.
- Contexto largo de hasta 131.072 tokens.
- Decodificacion especulativa mediante drafter MTP nativo (tasa de aceptacion del 42-53,7% segun profundidad de prompt).
- Vision dinamica configurable (`--vision dynamic`).
- No se ha documentado soporte explicito de tool calling, function calling o agentes multi-paso en la informacion disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Analisis de documentos extensos con imagenes: el modelo puede procesar hasta 131.072 tokens de contexto combinando texto e imagenes, lo que permite extraer informacion de informes, facturas o articulos con figuras en una sola pasada.
- Asistencia multimodal en escritorio con GPU consumer: con 13,26 GiB de VRAM en una RTX 5060 Ti de 16 GB, es viable desplegar un modelo de 95B MoE (7B activos) en hardware de gama alta consumer para tareas de vision-lenguaje.
- Generacion de descripciones y etiquetado de imagenes a escala: la torre Pixtral en BF16 permite procesar lotes de imagenes para catalogacion, accesibilidad o moderacion de contenido.
- Razonamiento sobre contexto largo: tareas que requieren correlacionar informacion dispersa en ventanas de hasta 128K tokens, como analisis de codigo o revision de documentacion tecnica.
- Prototipado de pipelines image-text-to-text: el pack Basalt con configuracion de servidor (`basalt-inference serve`) facilita pruebas de concepto con vision dinamica y KV en fp8.
- Investigacion en cuantizacion y decodificacion especulativa: el modelo sirve como referencia reproducible de cuantizacion MXFP4/MXFP8 bit-exacta con drafter MTP, con benchmarks publicados y SHA-256 del pack.

## Benchmarks y rendimiento

Medidos en una RTX 5060 Ti de 16 GB (64 GB DDR4, headless) con Basalt 0.10.0.253.ge77f16cd9:

| Contexto | KV | Profundidad de prompt | Prefill (t/s) | Decode (t/s) | Aceptacion draft | VRAM (GiB) | RAM (GiB) | Flags |
| ---: | :--- | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| 131.072 | fp8 | 2.048 | 192,5 | 55,4 | 53,7% | 13,26 | 50,49 | --vision dynamic |
| 131.072 | fp8 | 16.384 | 1.187,3 | 51,9 | 42,0% | 13,18 | 51,24 | --vision dynamic |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 13,18-13,26 GiB con KV en fp8 y vision dinamica a 131.072 tokens de contexto (medido en RTX 5060 Ti 16 GB).
- RAM del sistema: 50,49-51,24 GiB en las mediciones publicadas.
- GPU recomendadas: NVIDIA Blackwell (sm_120) obligatorio por requisito del motor Basalt 0.9.0+. La RTX 5060 Ti 16 GB es la unica GPU con metricas publicadas.
- Cabe en GPU consumer: si, en RTX 5060 Ti 16 GB y previsiblemente en otras Blackwell con 16 GB o mas de VRAM.
- Opciones de despliegue: Basalt (`basalt-inference serve`) con flags `--max-context 131072 --kv fp8 --vision dynamic --vram-reserve-mib 1024`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este formato.
- Throughput medido: prefill de 192,5 t/s (prompt de 2.048 tokens) a 1.187,3 t/s (prompt de 16.384 tokens); decode de 51,9-55,4 t/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| OBLITERATUS_NemoChonk-Nano-95B-A7B-OBLITERATED-basalt | 95B totales / 7B activos | 131.072 | mistral-5-ecosystem-open-weight-license | Basalt (MXFP4/MXFP8) | Este modelo |
| OBLITERATUS/NemoChonk-Nano-95B-A7B-OBLITERATED | 95B totales / 7B activos | no disponible | mistral-5-ecosystem-open-weight-license | checkpoint original | Modelo base del que deriva este pack |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales / 7B activos | no disponible | no disponible | no disponible | Modelo original sobre el que se hizo el fine-tune |
| jesdga/Mistral-5-Nano-Basalt | no disponible | no disponible | no disponible | Basalt | Referencia de la misma receta de empaquetado |

## Limitaciones y advertencias

- Requiere hardware NVIDIA Blackwell (sm_120) y Basalt 0.9.0+; no es desplegable en GPUs anteriores ni en motores de inferencia estandar.
- El pack pesa 55,15 GiB en disco y requiere aproximadamente 50 GiB de RAM del sistema en las mediciones publicadas, lo que limita el despliegue a equipos con abundante memoria.
- La licencia mistral-5-ecosystem-open-weight-license puede imponer restricciones de uso comercial; es necesario revisar el archivo LICENSE antes de usarlo en produccion.
- No se han publicado resultados de benchmarks de calidad (razonamiento, codigo, matematicas), por lo que el rendimiento real en tareas no medidas es desconocido.
- No se documentan idiomas soportados ni sesgos conocidos.
- El modelo es un fine-tune de terceros (OBLITERATUS) sobre un preview de Mistral; no hay informacion sobre el proceso de fine-tune ni sobre posibles regresiones respecto al modelo original.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria nula.
- La tasa de aceptacion del drafter MTP cae del 53,7% al 42,0% con prompts mas profundos, reduciendo la ventaja de la decodificacion especulativa en contextos largos.

## Enlaces

- Hugging Face: https://huggingface.co/geoffsym/OBLITERATUS_NemoChonk-Nano-95B-A7B-OBLITERATED-basalt
- Modelo base: https://huggingface.co/OBLITERATUS/NemoChonk-Nano-95B-A7B-OBLITERATED
- Modelo original: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Referencia de receta Basalt: https://huggingface.co/jesdga/Mistral-5-Nano-Basalt
- Repositorio Basalt: https://github.com/jesdga95/basalt
- Documentacion de Basalt para Mistral 5: https://github.com/jesdga95/basalt/blob/main/docs/models/mistral5.md
