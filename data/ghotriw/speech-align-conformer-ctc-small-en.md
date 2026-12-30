# ghotriw/speech-align-conformer-ctc-small-en

## Resumen

Conjunto de artefactos derivados del modelo de reconocimiento automático del habla `stt_en_conformer_ctc_small` de NVIDIA, publicado por el usuario `ghotriw` bajo el identificador `ghotriw/speech-align-conformer-ctc-small-en`. No se trata de un modelo nuevo: es una redistribución empaquetada en varios formatos (Core ML, ONNX e ONNX optimizado para NPU) pensada para la librería `speech-align`, cuyo propósito es el alineamiento forzado (*forced alignment*) de texto inglés conocido sobre grabaciones de audio, es decir, determinar en qué instante se pronuncia cada palabra.

La relevancia de estos artefactos es práctica: permiten ejecutar un Conformer CTC de NVIDIA en entornos donde no hay acceso a PyTorch, como aplicaciones iOS y macOS (Core ML compilado para despliegue), Android y otras plataformas con CPU (ONNX con pesos de 8 bits) o dispositivos con NPU de Snapdragon (ONNX de entrada fija y valores ajustables a 16 bits). El repositorio ocupa unos 0,2 GB y está publicado con licencia CC BY 4.0, la misma del modelo original.

El modelo es monolingüe (inglés), de la categoría *small* de NVIDIA NeMo, y se distribuye en un único repo que agrega los cuatro formatos mencionados. Se publicó el 28 de diciembre de 2026 y no cuenta con descargas ni valoraciones en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer CTC (modelo base: nvidia/stt_en_conformer_ctc_small) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (audio; segun arquitectura base, no especificado en la model card) |
| Tipos de cuantizacion | pesos de 8 bits en ONNX (conformer.onnx); version NPU con entrada fija y valores ajustados a 16 bits; Core ML compilado |
| Idiomas soportados | ingles (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | Core ML (conformer.mlmodelc compilado y conformer.mlpackage.zip), ONNX (conformer.onnx, conformer-npu.onnx) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un Conformer CTC, un modelo híbrido que combina bloques de auto-atención con convoluciones que modelan contexto local, entrenado con la función de pérdida CTC (Connectionist Temporal Classification) para la transcripción automática de voz en inglés. Los pesos y la capacitación no son de `ghotriw`: el modelo original es `stt_en_conformer_ctc_small` de NVIDIA, cuyos detalles de entrenamiento (horas de audio, dataset, estrategia de regularización) no están documentados en la model card de este repositorio derivado y deben consultarse en la página de NVIDIA.

Los cambios respecto al original son únicamente de exportación y empaquetado: `conformer.mlpackage.zip` se generó con `tools/export_conformer.py` de `speech-align`; `conformer.mlmodelc` es el mismo artefacto compilado con `coremlcompiler`; `conformer.onnx` es una exportación con pesos de 8 bits procedente de `csukuangfj/sherpa-onnx-nemo-ctc-en-conformer-small`; y `conformer-npu.onnx` se construyó con `benchmarks/android/tools/make_models.py` de `speech-align` para forzar una entrada de tamaño fijo y valores representables en 16 bits.

## Capacidades

- Reconocimiento automático del habla en inglés con un Conformer CTC entrenado con pérdida CTC.
- Alineamiento forzado: dado un texto en inglés y una grabación, determina el instante de inicio y fin de cada palabra mediante marcas CTC.
- Emisión de marcas temporales a nivel de token/palabra (empleado en `speech-align`).
- Inferencia sin PyTorch en iOS y macOS mediante Core ML (`conformer.mlmodelc` y `conformer.mlpackage.zip`).
- Inferencia en CPU para Android y otras plataformas mediante ONNX con pesos de 8 bits (`conformer.onnx`).
- Inferencia en NPU de Snapdragon mediante `conformer-npu.onnx` (solo probado en el benchmark de Android de `speech-align`).
- Soporte multilingüe: no, únicamente inglés (`en`).
- Tool calling / function calling: no aplica a este tipo de modelo.
- Capacidades de agente y razonamiento multisalto: no aplica.
- Capacidades especiales (visión, audio generativo, modo de razonamiento): no; el modelo es de ASR/alineamiento.

## Casos de uso

- Alineamiento de audiolibros o pódcasts en inglés: dado el guion o la transcripción de referencia y el audio, `conformer.mlmodelc` se ejecuta en una app de iOS o macOS para obtener las marcas temporales de cada palabra, útiles para navegación sincronizada y resaltado de subtítulos.
- Subtitulado sincronizado en aplicaciones móviles offline: integrar `conformer.mlpackage.zip` en Xcode permite compilar el modelo dentro de la app y calcular tiempos de palabra sin conexión a red, valga para Android vía `conformer.onnx`.
- Aplicaciones de lectura acompañada (karaoke de lectura, aprendizaje de inglés): al conocer el texto y el audio, el modelo localiza cada palabra para iluminarla en pantalla en tiempo real, usando el formato Core ML para iOS o ONNX para Android.
- Verificación de pronunciación en herramientas de idiomas: comparando las marcas CTC del modelo con las fronteras esperadas por el texto, se pueden detectar palabras omitidas o desalineadas en una lectura o una locución.
- Benchmarking en dispositivos: el repo incluye `conformer-npu.onnx`, de entrada fija, para medir latencia en la NPU de Snapdragon con el benchmark Android de `speech-align`; y las variantes Core ML para evaluar en el Neural Engine de Apple.
- Investigación sobre alineamiento forzado: usar los artefactos como línea base reproducible sin PyTorch en servidores CPU (ONNX de 8 bits) para comparar algoritmos de alineamiento derivados de CTC.
- Integración en pipelines de transcripción: el modelo original sirve como ASR en inglés de baja huella; los ONNX de este repo permiten ejecutarlo en `onnxruntime` en dispositivos con poca memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no reporta WER, latencia ni comparativas numéricas; tampoco se indican métricas de alineamiento.

## Requisitos de hardware

- VRAM estimada: no disponible numéricamente. El repo pesa 0,2 GB incluyendo los cuatro formatos; cada formato individual es más pequeño, y el ONNX de 8 bits reduce el peso respecto a los 32 bits del original. La categoría *small* de NeMo Conformer CTC suele estar muy por debajo de 1 GB, pero no hay cifra confirmada en la información proporcionada.
- GPU recomendadas: no especificadas. El empaquetado está orientado a ejecución en CPU (ONNX), Neural Engine/CPU de Apple (Core ML) y NPU de Snapdragon (`conformer-npu.onnx`), no a GPU de servidor.
- Cabe en GPU de consumo: no se documenta; por el tipo de destino (móvil y CPU) presumiblemente es viable, pero no hay confirmación en la ficha del autor.
- Opciones de despliegue: Core ML (`conformer.mlmodelc` / `conformer.mlpackage.zip` en aplicaciones Apple; compilación con Xcode o `coremlcompiler`), ONNX Runtime (`conformer.onnx` en Android y CPU), NPU de Snapdragon (`conformer-npu.onnx`).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ghotriw/speech-align-conformer-ctc-small-en` | Conformer CTC (inglés) | no disponible | no disponible | CC BY 4.0 | 4 formatos (Core ML, ONNX, ONNX NPU) |
| `nvidia/stt_en_conformer_ctc_small` | Conformer CTC (inglés) | no disponible | no disponible en esta ficha (consultar NVIDIA) | CC BY 4.0 | `.nemo` / modelo PT de referencia de NVIDIA |
| `csukuangfj/sherpa-onnx-nemo-ctc-en-conformer-small` | Conformer CTC (inglés) | no disponible | no disponible | no disponible | Conversión ONNX del modelo NVIDIA (origen de `conformer.onnx`) |

La única diferencia documentada entre estas variantes es de empaquetado y formato, no de pesos ni de entrenamiento: las tres proceden del mismo `stt_en_conformer_ctc_small`.

## Limitaciones y advertencias

- No es un modelo oficial de NVIDIA: la model card indica que el modelo original es de NVIDIA y que esta redistribución compartida por `ghotriw` no es una publicación oficial de NVIDIA.
- Solo inglés: no cubre otros idiomas ni code-switching.
- No se reportan métricas de WER ni de precisión de alineamiento; no hay datos cuantitativos que permitan juzgar calidad sobre otros conjuntos.
- La variante NPU (`conformer-npu.onnx`) exige entrada de tamaño fijo y valores ajustados a 16 bits; no es intercambiable con la variante ONNX general y solo se ha probado en el benchmark Android de `speech-align`.
- `conformer.onnx` usa pesos de 8 bits, con la degradación de precisión implícita frente a los pesos originales en 32 bits; no se cuantifica el impacto en esta ficha.
- Licencia CC BY 4.0: permite uso comercial y modificación, pero exige atribución a NVIDIA por el modelo subyacente y el cumplimiento de la licencia original.
- Repositorio reciente y sin tracción (0 descargas, 0 likes): no hay validación comunitaria.
- El alineamiento forzado requiere el texto correcto de referencia; errores tipográficos o discrepancias entre texto y audio degradan las marcas temporales.
- Para sistemas de producción en GPU o servidor, este paquete no está pensado para ello (no hay `safetensors` ni soporte de vLLM/TGI).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ghotriw/speech-align-conformer-ctc-small-en
- Proyecto `speech-align`: https://github.com/ghotriw/speech-align
- Modelo original de NVIDIA: https://huggingface.co/nvidia/stt_en_conformer_ctc_small
- Repositorio de sherpa-onnx usado como origen: https://huggingface.co/csukuangfj/sherpa-onnx-nemo-ctc-en-conformer-small
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
