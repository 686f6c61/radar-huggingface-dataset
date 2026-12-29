# istitov/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NPU2

## Resumen

NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NPU2 es una conversión cuantizada en formato q4nx del modelo NVIDIA Nemotron 3.5 Lightning 30B-A3B, publicada por el usuario istitov para ejecutarse localmente sobre la NPU AMD XDNA 2 mediante la extensión comunitaria FastFlowLM 1.0.17 en Linux XRT. El modelo base, desarrollado por NVIDIA, es un modelo de texto orientado a chat, razonamiento y programación con 30.000 millones de parámetros totales y unos 3.000 millones activos por token.

Su relevancia radica en que permite ejecutar un modelo de arquitectura híbrida Mamba-2, atención y mezcla de expertos en hardware de aceleración no NVIDIA, algo poco habitual en la categoría. La conversión aplica cuantización Q4_1 a las proyecciones, mantiene tensores en BF16 y sesgos de enrutamiento en FP32, y reduce el peso total a 22,14 GB en un único archivo `model.q4nx` que contiene las 52 capas base.

Esta conversión no es funcionalmente equivalente al modelo original: limita la longitud de contexto a 4.096 tokens por defecto y 8.192 como máximo, desactiva el modo de razonamiento en la plantilla de chat, elimina el soporte de tool calling y omite los tensores de predicción multi-token usados para decodificación especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: capas Mamba-2, atención y mezcla de expertos (Nemotron-H), 52 capas base |
| Parametros totales | ~30.000 millones |
| Parametros activos | ~3.000 millones por token |
| Longitud de contexto | 4.096 por defecto; 8.192 máximo en esta conversión (hasta 1 millón en configuraciones soportadas del BF16 original) |
| Tipos de cuantizacion | Q4_1 en proyecciones (formato q4nx), BF16 en tensores, FP32 en sesgos de enrutamiento |
| Idiomas soportados | Según NVIDIA: inglés y lenguajes de programación como foco principal, con soporte de español, francés, alemán, italiano y japonés (no evaluados en esta conversión) |
| Licencia | OpenMDW-1.1 (heredada del modelo base) |
| Formato de pesos | `model.q4nx` (22,14 GB), más seis archivos de configuración, tokenización y chat; repositorio de 22,2 GB totales |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura Nemotron-H de NVIDIA, que combina capas Mamba-2 con capas de atención y capas de mezcla de expertos. El modelo tiene aproximadamente 30.000 millones de parámetros, con unos 3.000 millones activos por token durante la inferencia. La representación publicada del original es en BF16 y está pensada para GPU NVIDIA.

La conversión de istitov se centra exclusivamente en la inferencia cuantizada: no hay información disponible sobre el conjunto de datos de entrenamiento, número de tokens procesados ni uso de técnicas de alineación como RLHF o DPO. La publicación tampoco detalla métodos de entrenamiento de la cuantización ni datos sobre calibración. El autor indica que la extensión añade la tag `nemotron3.5-lightning:30b-a3b` a FastFlowLM y que el peso se descarga en tiempo de ejecución mediante `flm pull`.

## Capacidades

- Generación de texto en modo conversacional para un único hilo de conversación a la vez.
- Chat y razonamiento (el modo de razonamiento está desactivado en la plantilla de chat de esta conversión).
- Programación y generación de código en lenguajes de programación.
- Capacidades multilingües limitadas: el autor advierte que no se ha evaluado la conversión en todos los idiomas declarados por NVIDIA.
- No admite tool calling ni function calling en esta conversión.
- No incluye predicción multi-token (draft tensors omitidos).
- No hay visión, audio ni capacidades multimodales.

## Casos de uso

- Asistente de chat local en estación de trabajo con NPU AMD: el modelo puede mantener una conversación formateada íntegramente en memoria de NPU y CPU, siempre que la suma de prompt, historial y respuesta no supere los 4.096 tokens por defecto.
- Generación de código en entornos aislados: útil como autocompletado y explicación de fragmentos en máquinas sin GPU NVIDIA, aprovechando los aproximadamente 3.000 millones de parámetros activos por token para reducir el consumo.
- Experimentación con arquitecturas híbridas Mamba-2 + MoE: sirve para medir el comportamiento real de Nemotron-H en hardware x86 con NPU, sin necesidad de GPU dedicada.
- Prototipado de asistentes que requieren privacidad de datos: al ejecutarse en local sobre Linux XRT, los datos no salen de la máquina, adecuado para pruebas de concepto con información sensible.
- Sustitución de modelos más grandes en tareas cortas: con un contexto máximo de 8.192 tokens y una sola conversación, encaja en tareas de extracción, resumen o clasificación de documentos breves.
- Evaluación de cuantización Q4 en hardware de borde: permite comparar calidad frente al BF16 original en tareas de chat y generación de texto corto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La ficha del autor menciona un apartado de benchmark con expertos en CPU, pero no incluye cifras numéricas de MMLU, HumanEval u otros conjuntos.

## Requisitos de hardware

- VRAM/almacenamiento: el archivo `model.q4nx` ocupa 22,14 GB; el conjunto de archivos del repositorio suma 22,16 GB. El autor recomienda al menos 23 GB libres en SSD local rápido.
- GPU recomendadas: no aplica. El formato está orientado a NPU AMD XDNA 2 más CPU x86-64 con soporte AVX-512 BF16 y x86-64-v4.
- GPU de consumo: no compatible con GPU NVIDIA o AMD vía FastFlowLM; no hay build para Windows ni HRX, solo Linux XRT.
- Opciones de despliegue: FastFlowLM 1.0.17 con la extensión `flm-nemotron` v0.1.1 (runtime `ubuntu24.04` o `gentoo`). También se ofrece una guía alternativa de instalación por Hugging Face Hub. El modelo expone servidor local OpenAI-compatible.
- Latencia y throughput: no disponibles como cifras numéricas en la documentación; el autor describe que por defecto la NPU ejecuta los expertos enrutados con seis pares en caché por capa y la CPU atiende atención, estado y lecturas de pesos.
- Consideraciones: requiere alimentación por corriente alterna y la NPU libre; la extensión admite una sola conversación a la vez y no tiene build para Windows.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Formato / licencia | Disponibilidad |
|---|---|---|---|---|---|
| NVIDIA Nemotron 3.5 Lightning 30B-A3B (BF16) | ~30B | ~3B | hasta 1M | BF16 / OpenMDW-1.1 | GPU NVIDIA |
| Esta conversión Q4NX NPU2 | ~30B | ~3B | 4K por defecto, 8K máx. | q4nx / OpenMDW-1.1 | AMD XDNA 2 + CPU x86-64 v4 |
| Nemotron Nano | no disponible | no disponible | no disponible | no disponible | también soportado por la extensión |

No se han proporcionado comparativas frente a otras familias de modelos.

## Limitaciones y advertencias

- La conversión pierde capacidades del original: sin tool calling, sin modo de razonamiento en la plantilla de chat, sin predicción multi-token y con contexto reducido a 8.192 tokens como máximo.
- Solo soporta una conversación a la vez; el límite de contexto incluye prompt formateado, historial y respuesta.
- La calidad de respuestas en contexto largo no ha sido evaluada por el autor.
- Capacidades multilingües no verificadas en esta conversión.
- Requiere Linux XRT, NPU AMD XDNA 2 y CPU con x86-64-v4 y AVX-512 BF16; no hay soporte Windows ni HRX.
- Restricciones de licencia: OpenMDW-1.1, heredada del modelo base; consultar sus términos antes de uso comercial.
- Riesgo de alucinación y sesgos propios de un modelo cuantizado a Q4_1 en las proyecciones; no hay evaluación cuantitativa publicada.
- La extensión ejecuta código nativo dentro del proceso de FastFlowLM, por lo que conviene verificar los checksums publicados en el repositorio antes de instalar.

## Enlaces

- Hugging Face: https://huggingface.co/istitov/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NPU2
- Modelo base BF16 (NVIDIA): https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Extensión FLM Nemotron en GitHub (release v0.1.1): https://github.com/istitov/flm-nemotron/releases/tag/v0.1.1
- FastFlowLM: https://github.com/ROCm/FastFlowLM/blob/v1.0.17/src/model_list.json
- Guía de instalación de la extensión (README de flm): https://github.com/istitov/flm-nemotron/blob/v0.1.1/BUILD.md
