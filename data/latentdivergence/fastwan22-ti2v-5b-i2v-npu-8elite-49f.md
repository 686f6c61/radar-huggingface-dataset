# latentdivergence/fastwan22-ti2v-5b-i2v-npu-8elite-49f

## Resumen

FastWan2.2-TI2V-5B-i2v-npu-8elite-49f es una conversión para el NPU Hexagon del Snapdragon 8 Elite de un modelo de generación de vídeo a partir de imagen (image-to-video). Lo publica el usuario latentdivergence (Latent Divergence), que no es el autor original de la arquitectura ni de los pesos: parte de FastVideo/FastWan2.2-TI2V-5B-FullAttn-Diffusers, una destilación DMD de 3 pasos del Wan2.2-TI2V-5B de Wan-AI. El resultado es un paquete ONNX con context binaries QNN HTP compilados específicamente para el chip Hexagon v79 del Snapdragon 8 Elite, pensado para ejecutarse en un móvil Android.

El modelo resuelve un problema muy concreto: llevar la generación de vídeo por difusión a un dispositivo móvil sin GPU dedicada, aprovechando el acelerador neuronal del SoC. Genera 49 fotogramas (2 segundos a 24 fps) a 480×480 píxeles a partir de una única foto y un prompt corto de movimiento, con tan solo 3 pasos de muestreo DMD y sin guidance. El repositorio ocupa 12,7 GB y se distribuye con licencia Apache-2.0, aunque el autoencoder subyacente (taew2_2) es MIT.

Es relevante porque demuestra un pipeline completo de despliegue en NPU: exportación a ONNX estático, calibración en bf16, cuantización w8a16 y compilación de contextos QNN con QAIRT 2.51, con verificación numérica frente a bf16 en hardware real. La verificación reporta una similitud coseno de entre 0,9996 y 1,0 en las 11 partes del modelo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) con atención completa (FullAttn), destilación DMD de 3 pasos; autoencoder taew2_2 |
| Parámetros totales | no disponible (modelo base Wan2.2-TI2V-5B, aproximadamente 5B por nomenclatura) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vídeo; prompt de texto corto) |
| Tipos de cuantización | w8a16 (pesos int8, activaciones int16) para el DiT; UMT5-XXL en int8 ONNX en CPU |
| Idiomas soportados | no disponible (el prompt de texto usa el encoder UMT5-XXL; no se documenta cobertura lingüística) |
| Licencia | Apache-2.0 (autoencoder taew2_2 bajo MIT) |
| Formato de pesos | ONNX con context binaries QNN (`model.onnx` envolviendo `model.bin` por bloque) |

## Arquitectura y entrenamiento

El modelo es un Diffusion Transformer (DiT) de atención completa derivado de Wan2.2-TI2V-5B. La cadena de procedencia es: Wan-AI/Wan2.2-TI2V-5B (base) → FastVideo/FastWan2.2-TI2V-5B-FullAttn-Diffusers (destilación DMD de 3 pasos) → esta conversión a NPU. El encoder de texto es UMT5-XXL (google/umt5-xxl, tal como se distribuye con Wan2.2) en trozos int8 ONNX ejecutados en CPU; el autoencoder es taew2_2 de madebyollin (taehv), también en ONNX sobre CPU.

El proceso de conversión consta de cuatro fases documentadas. Primero, exportación a ONNX estático fp32 con `wan_export.py` (WAN_FR=13, WAN_SPLIT=3), mapeando el checkpoint de Diffusers al layout de Wan y verificando los 756 tensores. Segundo, calibración con `fastwan_calib.py`: muestreo DMD de 3 pasos en bf16 en PC con 6 clips de calibración y 2 de validación. Tercero, cuantización w8a16 y compilación de contextos QNN HTP para el 8 Elite con QAIRT 2.51 mediante Qualcomm AI Hub. Cuarto, verificación en dispositivo real comparando con bf16: las 11 partes alcanzan coseno entre 0,9996 y 1,0 (la peor, 0,99957). El muestreo usa 3 pasos DMD con timesteps 1000, 757 y 522 (esquema flow shift-5) y sin guidance. No se documenta el entrenamiento original en esta model card; los detalles de entrenamiento corresponden a los modelos upstream.

## Capacidades

- Generación de vídeo a partir de imagen (image-to-video): convierte una foto fija más un prompt corto de movimiento en un clip de 49 fotogramas (2 s a 24 fps) a 480×480.
- Muestreo rápido: 3 pasos DMD sin guidance, lo que reduce el coste computacional para ejecución en dispositivo.
- Ejecución en NPU: contextos QNN HTP compilados para el Hexagon v79 del Snapdragon 8 Elite, con carga de un bloque del grafo a la vez (unos 4,6 GB de RAM libres necesarios).
- Codificación de texto mediante UMT5-XXL en int8 sobre CPU.
- Decodificación de latentes mediante autoencoder taew2_2 en ONNX sobre CPU.
- No soporta tool calling, agentes, razonamiento multi-paso, visión general, audio ni modo thinking: es exclusivamente un modelo de generación de vídeo image-to-video.
- Forma fija: solo admite entrada cuadrada de 480 px y 49 fotogramas.

## Casos de uso

- Animación de fotos en apps móviles: el caso de uso principal, tal como lo plantea el autor (la función Animate de Latent Studio). El usuario sube una foto y un prompt corto y obtiene un clip de 2 s generado íntegramente en el dispositivo, sin subir la imagen a la nube.
- Privacidad por diseño: al ejecutarse en el NPU local, las imágenes del usuario no salen del teléfono, lo que resulta adecuado para aplicaciones de edición personal o contenido sensible.
- Prototipado de efectos de movimiento: generar clips cortos con movimientos de cámara suaves para previsualizar animaciones antes de producir versiones de mayor calidad en servidor.
- Creación de contenido para redes sociales: clips de 2 s en formato cuadrado listos para stories o publicaciones, generados en el propio móvil.
- Demostración técnica de despliegue en NPU: sirve como referencia de pipeline ONNX + QNN HTP para equipos que quieran portar modelos de difusión a Snapdragon.
- Integración en editores de vídeo móviles: añadir transiciones o "fotos vivas" generadas bajo demanda, aprovechando la baja latencia relativa del muestreo en 3 pasos.
- Investigación en eficiencia de modelos generativos: permite medir el impacto de la cuantización w8a16 y la compilación HTP sobre la calidad de salida frente a bf16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, dado que es un modelo de vídeo. Los únicos datos de rendimiento documentados son:

| Métrica | Valor |
|---|---|
| Similitud coseno frente a bf16 (11 partes) | 0,9996–1,0 (peor parte: 0,99957) |
| Tiempo por clip en 8 Gen 3 (OnePlus 12, build equivalente) | 199,8 s por clip de 2 s, con filtro de contenido activado |
| Tiempo por clip en 8 Elite | no medido por el autor (solo verificación numérica en dispositivo real vía AI Hub) |

## Requisitos de hardware

- Chip: Snapdragon 8 Elite (Hexagon v79). Los context binaries son específicos del chip y no son portables a otros SoC.
- Memoria: aproximadamente 4,6 GB de RAM libres; el modelo carga un bloque del grafo cada vez.
- Runtime: ONNX Runtime con el execution provider QNN, versión QNN 2.51 (los contextos se compilaron con QAIRT 2.51).
- Almacenamiento: repositorio de 12,7 GB.
- GPU de escritorio: no aplica para la inferencia objetivo; la verificación de referencia en bf16 se hizo en PC, pero no se documenta hardware concreto.
- Opciones de despliegue: ONNX Runtime + QNN EP en Android; Qualcomm AI Hub para compilación y verificación. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este modelo).
- Latencia: no medida en 8 Elite; como referencia, 199,8 s por clip en un 8 Gen 3.

## Comparativa con modelos similares

| Modelo | Parámetros | Resolución / duración | Pasos | Licencia | Plataforma objetivo |
|---|---|---|---|---|---|
| Este modelo (FastWan2.2-TI2V-5B NPU 8 Elite) | ~5B (nomenclatura) | 480×480, 49 frames | 3 (DMD) | Apache-2.0 | NPU Snapdragon 8 Elite |
| FastVideo/FastWan2.2-TI2V-5B-FullAttn-Diffusers | ~5B | no disponible en la información | 3 (DMD) | Apache-2.0 | GPU (Diffusers) |
| Wan-AI/Wan2.2-TI2V-5B | ~5B | no disponible en la información | 10 (base) | Apache-2.0 | GPU |

La comparativa se limita a los modelos de la cadena de procedencia, ya que la información proporcionada no incluye otros modelos de vídeo comparables con datos verificables de parámetros, contexto y rendimiento.

## Limitaciones y advertencias

- Forma fija: solo acepta entrada cuadrada de 480 px y 49 fotogramas; no admite otras resoluciones ni duraciones.
- Adherencia al prompt: los modelos destilados siguen el prompt con menos fidelidad que el modelo base de 10 pasos; el movimiento suele reducirse a un desplazamiento de cámara suave.
- Detalle: las manos y el texto pueden presentar imperfecciones.
- Alcance: es exclusivamente image-to-video; no genera vídeo desde texto ni realiza otras tareas.
- Dependencia de hardware: los context binaries están compilados para el Hexagon v79 del Snapdragon 8 Elite y no funcionan en otros chips; requieren QNN 2.51.
- Riesgo de alucinación visual: como modelo generativo, puede producir artefactos o movimientos incoherentes respecto a la imagen de entrada.
- Sesgos: no documentados en la información disponible; al derivar de Wan2.2, hereda los sesgos del dataset de entrenamiento original, no descritos aquí.
- Licencia: Apache-2.0 permite uso comercial, pero el autoencoder taew2_2 es MIT y conviene revisar el archivo NOTICE para el cumplimiento de atribuciones.
- Latencia no verificada en el chip objetivo: el autor no ha medido tiempos en un 8 Elite real; la referencia de 199,8 s corresponde a un 8 Gen 3.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/latentdivergence/fastwan22-ti2v-5b-i2v-npu-8elite-49f
- Modelo base (FastVideo): https://huggingface.co/FastVideo/FastWan2.2-TI2V-5B-FullAttn-Diffusers
- Modelo original (Wan-AI): https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- Encoder de texto (UMT5-XXL): https://huggingface.co/google/umt5-xxl
- Autoencoder taew2_2 (taehv): https://github.com/madebyollin/taehv
- Qualcomm AI Hub: https://aihub.qualcomm.com
