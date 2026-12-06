# Kelsey1217/LTX-Video-2B-0.9.8-distilled-NPU-BFP16

## Resumen

LTX-Video 2B 0.9.8 distilled NPU BFP16 es un paquete de pesos derivado de Lightricks/LTX-Video, un modelo de difusion text-to-video desarrollado originalmente por Lightricks. Esta version concreta la publica el usuario Kelsey1217 y esta empaquetada especificamente para VigenFlow, un runner de generacion de video sobre las NPU de los procesadores AMD Ryzen AI (arquitectura beta-5). No se trata de un modelo nuevo entrenado desde cero, sino de una conversion y cuantizacion de los pesos originales de LTX-Video 0.9.8 destilado, orientada a ejecutar inferencia en hardware NPU en lugar de GPU.

El paquete incluye el denoiser (transformer de difusion), el decodificador VAE de 132 tensores en BF16, el upscaler espacial latente y el codificador de texto T5-XXL (procedente de FLUX.1-schnell) junto con su tokenizador. Los pesos lineales del T5 se han convertido a un formato NPU round-to-nearest (BFP) de 168 tensores, y el conjunto se distribuye en cuatro shards con un total de 17,33 GiB descomprimidos. El repositorio reporta 18.602.988.990 parametros reales en safetensors y un tamano de 18,6 GB.

Su relevancia es acotada pero concreta: demuestra la viabilidad de ejecutar un modelo de video de ~18.600 millones de parametros en NPU integradas de AMD, un nicho poco cubierto frente al ecosistema dominante de CUDA. La licencia es la LTXV Open Weights 0.X, con restricciones comerciales para entidades de ingresos anuales iguales o superiores a 10 millones de dolares, y el formato de pesos es propietario (`vgf-npu-weights-1`), no directamente consumible por vLLM, llama.cpp ni Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (denoiser) + VAE decoder + upscaler latente + codificador de texto T5-XXL |
| Parametros totales | 18.602.988.990 (segun safetensors del repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (VAE y T5), pesos lineales NPU round-to-nearest BFP (8-bit segun tags) |
| Idiomas soportados | no disponible (el codificador T5-XXL es multilingue en origen, pero la model card no lo declara) |
| Licencia | ltxv-open-weights-0.x (LTXV Open Weights License 0.X); T5 bajo Apache 2.0 |
| Formato de pesos | safetensors empaquetados en formato propietario `vgf-npu-weights-1` (4 shards, 17,33 GiB) |

## Arquitectura y entrenamiento

El modelo subyacente es LTX-Video de Lightricks en su variante 2B, version 0.9.8 destilada. La arquitectura es un transformer de difusion que opera en espacio latente, con un VAE que decodifica los latentes a video, un upscaler espacial para el refinado de resolucion y un codificador de texto T5-XXL que transforma el prompt en embeddings de condicionamiento. La variante destilada reduce el numero de pasos de muestreo necesarios en comparacion con el modelo base, lo que abarata la inferencia.

Esta publicacion no aporta informacion sobre el entrenamiento original (numero de tokens, composicion del dataset, uso de RLHF o DPO), ya que es una conversion de pesos, no un entrenamiento. La innovacion tecnica del paquete es el pipeline de conversion: los pesos del denoiser y del T5 se reescriben en formato NPU round-to-nearest, el VAE se mantiene en BF16 (132 tensores) y el upscaler se acompaña de estadisticas latentes por canal. El manifiesto de restauracion (`prepare_manifest.json`) registra los commits de origen, los digests SHA-256 del checkpoint fuente y el inventario de ficheros, lo que permite auditar la procedencia. El paquete contiene unicamente pesos: el ejecutable del worker y los programas NPU compilados provienen del runtime beta-5 de VigenFlow, no del repositorio.

## Capacidades

- Generacion de video a partir de texto (text-to-video): el pipeline produce clips MP4 a partir de un prompt, con semilla configurable (`--seed`).
- Decodificacion latente a video mediante VAE en BF16 y refinado con upscaler espacial.
- Condicionamiento de texto mediante T5-XXL, con tokenizador compatible con FLUX.1.
- Ejecucion en NPU de AMD Ryzen AI: el denoiser y los pesos lineales del T5 se ejecutan en la NPU, no en GPU.
- Inferencia destilada: la variante 0.9.8 destilada reduce los pasos de muestreo respecto al modelo base.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido; es un modelo generativo de video, no un LLM conversacional.

## Casos de uso

- Prototipado de video generativo en equipos AMD Ryzen AI sin GPU dedicada: el paquete permite ejecutar un modelo de video de ~18.600 millones de parametros directamente en NPU integradas, util para desarrolladores que trabajan en portatiles o mini-PC con esta plataforma.
- Evaluacion de la viabilidad de NPU para difusion de video: investigadores pueden medir latencia y calidad frente a la misma version en GPU, usando el manifiesto de restauracion para garantizar que comparan pesos identicos.
- Generacion de clips cortos para previsualizacion de guiones o storyboards: con un prompt y una semilla fija se obtienen MP4 reproducibles, adecuados para iterar rapidamente sobre ideas visuales.
- Integracion en pipelines de automatizacion locales: el worker se invoca por linea de comandos (`run.exe --weights_path ... --seed ... -o outputs/...`), lo que facilita encadenarlo con scripts de postproduccion o catalogacion.
- Reproducibilidad de experimentos: los checksums SHA-256 y el manifiesto permiten reconstruir exactamente el mismo conjunto de pesos en otra maquina, util para publicaciones o auditorias.
- Formacion y divulgacion: sirve como ejemplo didactico de conversion de un modelo de difusion a formato NPU, incluyendo cuantizacion round-to-nearest y separacion de componentes (denoiser, VAE, upscaler, text encoder).
- Despliegue en entornos con restricciones de energia o sin acceso a CUDA: al ejecutarse en NPU de bajo consumo, encaja en escenarios de generacion de video en el borde o en estaciones de trabajo sin GPU NVIDIA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra de VRAM, ya que el modelo esta disenado para ejecutarse en NPU de AMD Ryzen AI, no en GPU. El paquete descomprimido ocupa 17,33 GiB en disco.
- GPU recomendadas: no aplica para esta version; el runtime es especifico de NPU AMD Ryzen AI (beta-5). La version original de LTX-Video en GPU requeriria hardware distinto, no documentado aqui.
- Cabe en consumer GPU: no disponible para esta variante NPU; el requisito real es un procesador AMD Ryzen AI compatible con el runtime beta-5 de VigenFlow.
- Opciones de despliegue: exclusivamente el runner de VigenFlow (`prepare.exe` para descarga y desempaquetado, `run.exe` para inferencia). No es compatible con vLLM, llama.cpp, Ollama ni TGI, dado el formato propietario `vgf-npu-weights-1`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Formato |
|---|---|---|---|---|---|
| LTX-Video-2B-0.9.8-distilled-NPU-BFP16 (esta ficha) | 18.602.988.990 | no disponible | NPU AMD Ryzen AI (beta-5) | ltxv-open-weights-0.x | `vgf-npu-weights-1` (safetensors empaquetados) |
| Lightricks/LTX-Video (original) | no disponible en esta ficha | no disponible | GPU (CUDA) | ltxv-open-weights-0.x | safetensors / diffusers |
| Otros text-to-video open weights (p. ej. variantes de difusion de video de 2B) | no disponible | no disponible | GPU | variable | safetensors |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada; la comparativa se limita a parametros, hardware objetivo, licencia y formato.

## Limitaciones y advertencias

- Es un paquete de pesos para un runtime concreto (VigenFlow beta-5 sobre NPU AMD Ryzen AI); no es utilizable con frameworks estandar de difusion sin conversion adicional.
- El formato `vgf-npu-weights-1` es propietario y requiere el worker y los programas NPU compilados del runtime beta-5, que no se incluyen en el repositorio.
- Licencia restrictiva: la LTXV Open Weights 0.X incluye restricciones en el parrafo 4 y el Anexo A; el uso comercial por entidades con ingresos anuales iguales o superiores a 10 millones de dolares requiere un acuerdo separado con Lightricks. Los redistribuidores deben propagar esas restricciones, entregar la licencia, mantener la atribucion e identificar modificaciones.
- El codificador T5 y su tokenizador estan bajo Apache 2.0, con condiciones distintas a las del denoiser y el VAE.
- Riesgo de alucinacion y artefactos visuales inherente a los modelos de difusion de video; no se documentan evaluaciones de calidad en la model card.
- No se declaran idiomas soportados ni sesgos conocidos; el comportamiento multilingue depende del T5-XXL de origen y no esta verificado para este paquete.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion independiente.
- El paquete contiene solo pesos; la ausencia del ejecutable y de los programas NPU limita la reproducibilidad fuera del entorno beta-5.
- Fecha de creacion indicada como 2026-12-06, posterior a la mayoria de referencias del ecosistema; conviene verificar la integridad mediante `sha256sum -c SHA256SUMS` antes de usar los pesos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Kelsey1217/LTX-Video-2B-0.9.8-distilled-NPU-BFP16
- Modelo base Lightricks/LTX-Video: https://huggingface.co/Lightricks/LTX-Video
- Revision empaquetada de LTX-Video: https://huggingface.co/Lightricks/LTX-Video/tree/8984fa25007f376c1a299016d0957a37a2f797bb
- Codificador T5 desde FLUX.1-schnell: https://huggingface.co/black-forest-labs/FLUX.1-schnell/tree/741f7c3ce8b383c54771c7003378a50191e9efe9/text_encoder_2
- Codificador de texto google/t5-v1_1-xxl: https://huggingface.co/google/t5-v1_1-xxl
