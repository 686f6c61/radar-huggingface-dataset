# Hamb1y/NemoChonk-Nano-95B-A7B-Heretic-NCX

## Resumen

NemoChonk-Nano-95B-A7B-Heretic-NCX es un empaquetado listo para ejecución en formato NimbleChonkXModel (`.ncxmodel`) del modelo `synthetic0x/NemoChonk-Nano-95B-A7B-Heretic`, publicado por el usuario Hamb1y. Se trata de un modelo de arquitectura Mixture of Experts (MoE) de 95B parámetros totales con aproximadamente 7B activos por token, derivado de la familia Mistral 5 y cuantizado/compactado en formato MXFP4 para el runtime NimbleChonk. El paquete elimina el paso de reempaquetado local y el sobrecoste de unos 155 GB de disco temporal que exigiría preparar los expertos en el momento de la carga.

El objetivo declarado es ofrecer inferencia de alta velocidad (hasta 202 tok/s según la model card) en GPU Blackwell de 16 GB de VRAM, gracias a la compactación previa de los expertos dispersos con poda de unidades muertas y paleta de escalas optimizada para AVX-512. El repositorio ocupa 56,9 GB y separa los pesos densos en `dense.safetensors` (10,35 GB) de los expertos enrutados y MTP en `experts2.ncx` (46,51 GB).

Es relevante ahora por su orientación a despliegues con memoria muy limitada: permite servir un MoE de 95B en hardware de consumo con soporte Blackwell sin reempaquetado manual, a costa de depender de un runtime propietario (NimbleChonk) y de una licencia de modelo con condiciones específicas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) tipo transformer, con expertos compartidos, MTP y pesos densos en `safetensors` |
| Parámetros totales | 95B |
| Parámetros activos | ~7B (A7B) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | MXFP4 nativo en expertos; pesos densos en precisión original (opción `--dense-fp8 on/off`) |
| Idiomas soportados | no disponibles |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como `other`) |
| Formato de pesos | Safetensors (`dense.safetensors`) + `.ncx` propietario (`experts2.ncx`) + manifiesto `.ncxmodel` |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE con 95B parámetros totales y unos 7B activos por token. El paquete incluye pesos densos de atención, embedding, `lm_head`, expertos compartidos, GDP y MTP (multi-token prediction) en `dense.safetensors` (10,35 GB, 1.195 tensores), y los expertos enrutados junto con los de MTP en `experts2.ncx` (46,51 GB, 14.848 expertos). Los expertos se presentan en MXFP4 nativo, precompactados en el formato de NimbleChonk con poda de unidades muertas para AVX-512 y paleta de escalas, de modo que alimentan directamente tanto la arena de RAM como la VRAM de la GPU.

No consta en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO. El nombre "Heretic" del modelo base sugiere una variante derivada de una ablación o modificación sobre el modelo original, pero no se documenta en la información proporcionada. Tampoco se detallan innovaciones de atención o de decodificación especulativa más allá de la presencia de MTP.

## Capacidades

- Generación de texto autoregresiva con arquitectura MoE de alta capacidad (95B totales, 7B activos) y predicción multi-token (MTP).
- Soporte de cuantización mixta: expertos en MXFP4 y pesos densos en precisión original o FP8 según el flag de ejecución.
- Ejecución en hardware NVIDIA Blackwell con aceleración AVX-512 en CPU para las operaciones de expertos.
- No consta en la información disponible soporte explícito de tool calling, agentes, visión, audio ni modo de razonamiento extendido.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Servicio de chat conversacional en GPU de consumo: el paquete permite cargar un MoE de 95B en 16 GB de VRAM Blackwell con hasta 202 tok/s, lo que lo hace viable para asistentes interactivos de baja latencia en una sola máquina.
- Despliegue en entornos con disco limitado: al evitar el repacking local y los 155 GB de disco temporal, encaja en pipelines de CI o servidores con almacenamiento restringido.
- Prototipado de aplicaciones con modelos de gran capacidad en investigación: útil para evaluar el comportamiento de un MoE de 95B/A7B sin tener que preparar infraestructura de cuantización propia.
- Inferencia heterogénea CPU/GPU: los expertos compactados alimentan tanto la arena de RAM como la VRAM, lo que permite repartir carga entre ambos recursos.
- Experimentación con decodificación MTP: la inclusión de los expertos de MTP en el paquete facilita probar esquemas de predicción multi-token para reducir la latencia por token generado.
- Benchmarking de runtime: como referencia para medir throughput de NimbleChonk frente a vLLM u otras soluciones sobre el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo declara un rendimiento de hasta 202 tok/s en GPU Blackwell de 16 GB, sin cifras de MMLU, HumanEval, GSM8K ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada: unos 16 GB en GPU Blackwell, según la model card; los expertos MXFP4 compactados (46,51 GB) pueden residir parcial o totalmente en RAM y alimentar la VRAM bajo demanda.
- GPUs recomendadas: NVIDIA Blackwell; no consta soporte probado para A100, H100 ni RTX 4090 en la información disponible.
- Cabe en GPU de consumo Blackwell de 16 GB según el autor; para otras GPUs de consumo no hay datos.
- Opciones de despliegue: runtime NimbleChonk (`nimblechonk serve` tras `./install.sh --setup-pi`); no consta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: hasta 202 tok/s declarados en Blackwell de 16 GB; latencia no disponible.
- Almacenamiento: 56,9 GB de repositorio, sin necesidad de los 155 GB temporales del reempaquetado.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Heretic-NCX | 95B | ~7B | no disponible | mistral-5-ecosystem-open-weight-license | ncxmodel + safetensors |
| synthetic0x/NemoChonk-Nano-95B-A7B-Heretic | 95B | ~7B | no disponible | no disponible | safetensors (base) |
| Otras alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación documentada es con su propio modelo base `synthetic0x/NemoChonk-Nano-95B-A7B-Heretic`, del que este paquete difiere por la cuantización MXFP4 de expertos y el empaquetado `.ncxmodel` orientado a NimbleChonk.

## Limitaciones y advertencias

- El formato `.ncxmodel` y `experts2.ncx` son propietarios de NimbleChonk; la ejecución fuera de ese runtime no consta soportada.
- Solo probado y mantenido para NVIDIA Blackwell según el autor; otras GPUs requieren contribuciones externas no garantizadas.
- Idiomas y longitud de contexto no disponibles: no se puede asumir cobertura multilingüe ni ventanas extensas.
- No documentados sesgos conocidos ni procedencia de datos de entrenamiento; riesgo de alucinación inherente a un modelo base sin RLHF declarado.
- La licencia `mistral-5-ecosystem-open-weight-license` impone condiciones específicas de uso; conviene revisar `LICENSE.md` antes de uso comercial.
- El repositorio tiene 2 descargas y 0 likes: ecosistema de terceros, sin validación comunitaria ni pruebas de producción publicadas.
- El nombre "Heretic" alude a una variante del modelo base cuya modificación no se documenta, lo que añade incertidumbre sobre su comportamiento.
- No se especifica el pipeline de Hugging Face (`pipeline: no disponible`), por lo que las herramientas estándar no reconocerán automáticamente la tarea.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Hamb1y/NemoChonk-Nano-95B-A7B-Heretic-NCX
- Modelo base: https://huggingface.co/synthetic0x/NemoChonk-Nano-95B-A7B-Heretic
- Runtime NimbleChonk: https://github.com/hamb1y/nimblechonk
- Licencia en el repositorio: `LICENSE.md` (referenciada desde la model card)
