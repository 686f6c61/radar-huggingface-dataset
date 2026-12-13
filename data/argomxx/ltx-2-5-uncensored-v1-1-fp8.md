# argomxx/LTX-2.5-uncensored-v1.1-FP8

## Resumen

LTX-2.5-uncensored-v1.1-FP8 es un modelo de generación de vídeo derivado de Lightricks/LTX-2.5, publicado por el usuario argomxx en Hugging Face. Se trata de un merge pre-fusionado de cinco fine-tunes sobre el modelo base: la LoRA Eros10 NSFW (strength 0.7), la LoRA DMD destilada (strength 1.0), la IC-LoRA oficial de LTXV (0.7), la IC-LoRA Detailer (0.45) y un adaptador Img2Vid (0.45). El resultado es un modelo de difusión de vídeo "turbo" que genera en tan solo 4 pasos (8 para máxima calidad) y que incorpora un encoder de texto Gemma4 12B sin censura con las proyecciones LTX ya integradas en los pesos.

El modelo soporta múltiples modalidades de entrada: texto a vídeo, imagen a vídeo, vídeo a vídeo, audio a vídeo y referencia a vídeo (REF2VA), además de combinaciones con audio (FL2VA, T2VA, I2VA). La build publicada es un GGUF cuantizado en FP8 escalado, con un tamaño de repositorio de 166,9 GB, lo que refleja la magnitud del pipeline completo (difusión de vídeo más encoder de texto de 12B parámetros).

Es relevante para quienes necesitan generación de vídeo de alta coherencia con control fino sobre la pista visual, el habla y los sonidos, y para quienes trabajan con contenido sin restricciones de censura. La licencia es "unknown", lo que introduce incertidumbre legal para uso comercial. El modelo está etiquetado como "not-for-all-audiences" por su contenido NSFW.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de difusión de vídeo (LTX-2.5) con encoder de texto Gemma4 12B y proyecciones LTX integradas; LoRAs pre-fusionadas (Eros10, DMD, IC-LoRA, IC-LoRA Detailer, Img2Vid) |
| Parámetros totales | No disponible (el repo incluye difusión de vídeo más encoder de texto de 12B; el total agregado no se especifica) |
| Parámetros activos | No disponible (no es MoE declarado) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | FP8 escalado (fp8_scaled); encoder de texto en int8; también se menciona build GGUF |
| Idiomas soportados | No disponible |
| Licencia | unknown |
| Formato de pesos | GGUF (library_name: gguf), con build FP8; el encoder de texto en int8 |
| Modalidades de entrada | texto, imagen, vídeo, audio, referencia |
| Pasos de inferencia | 4 pasos (mínimo), 8 pasos (mejor calidad) |

## Arquitectura y entrenamiento

El modelo se construye sobre LTX-2.5 de Lightricks, un modelo de difusión para generación de vídeo. Sobre esa base se han fusionado cinco adaptadores mediante merge de pesos: la LoRA Eros10 NSFW (conocida por coherencia y contenido explícito, aplicada a strength 0.7), la LoRA DMD destilada (strength 1.0, que aporta generación rápida en pocos pasos, mejor preservación facial en I2V y mejor seguimiento de instrucciones), la IC-LoRA oficial de LTXV (0.7, para adherencia a imagen de referencia), la IC-LoRA Detailer (0.45, que habilita control vídeo a vídeo sobre T2V e I2V) y un adaptador Img2Vid (0.45, para coherencia y facilidad en imagen a vídeo).

El encoder de texto es un Gemma4 12B sin censura con las proyecciones LTX ya integradas en los pesos, cuantizado en int8 para velocidad y precisión. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La innovación principal es la destilación DMD que permite inferencia en 4-8 pasos, junto con el formato de plantilla IC-LoRA que estructura el prompt en etiquetas [VISUAL], [SPEECH] y [SOUNDS] para control preciso de la generación audiovisual.

## Capacidades

- Generación de vídeo a partir de texto (T2V) con 4 pasos mínimos y 8 para mejor calidad.
- Generación de vídeo a partir de imagen (I2V) con preservación facial mejorada gracias a la LoRA DMD.
- Generación de vídeo a partir de vídeo (V2V) mediante la IC-LoRA Detailer.
- Generación de vídeo a partir de audio (A2V) y modalidades combinadas FL2VA, T2VA, I2VA y REF2VA.
- Generación de audio sincronizado: el modelo produce habla y sonidos descritos en el prompt, con soporte de etiquetas de cues vocales como [screams], [laughs], [sighs], [grunts].
- Soporte de multi-shot: permite describir cortes de cámara, por ejemplo "start off front view close-up, then cut to a rear wide-view".
- Control de banda sonora: el modelo ignora "no music", por lo que se debe usar el término "unscored" para forzar ausencia de música de fondo.
- Formato de prompt estructurado con etiquetas [VISUAL], [SPEECH] y [SOUNDS] para máxima precisión con la IC-LoRA.
- Contenido sin censura (NSFW) integrado en los pesos mediante la LoRA Eros10.

## Casos de uso

- Generación de vídeo publicitario de producto: a partir de una imagen de referencia del producto (I2V con REF2VA), el modelo genera un clip con movimiento de cámara controlado y audio descriptivo, usando 8 pasos para máxima calidad y la plantilla IC-LoRA para especificar la pista visual y sonora.
- Creación de vídeo narrativo con diálogo: el formato [SPEECH] permite especificar líneas de diálogo y cues vocales, generando un clip con habla sincronizada, útil para prototipos de animación o storyboards hablados.
- Postproducción y control vídeo a vídeo: la IC-LoRA Detailer habilita tomar un vídeo existente y aplicar control de estilo o detalle sobre la generación, integrándose en flujos de edición donde se parte de material rodado.
- Generación de audio a vídeo para doblaje o musicalización: la modalidad A2V permite sincronizar la generación visual con una pista de audio dada, útil para crear visuales reactivos a música o voz.
- Prototipado rápido de ideas visuales: con 4 pasos de inferencia, el modelo permite iterar rápidamente sobre prompts de texto para explorar conceptos antes de una generación final a 8 pasos.
- Contenido para adultos y nichos sin censura: el merge con Eros10 NSFW está orientado a creadores que necesitan generar material explícito, siempre que la legislación local y la licencia lo permitan (la licencia es "unknown", lo que exige verificación legal previa).
- Generación de B-roll y material de archivo: prompts como "epic drone shot side view, camera zooms out to aerial view" con "unscored b roll footage" producen clips sin música de fondo listos para insertar en edición.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio completo ocupa 166,9 GB, lo que incluye el modelo de difusión de vídeo y el encoder de texto Gemma4 12B en int8; se requiere almacenamiento en disco de al menos esa cifra más margen para caché.
- VRAM estimada para inferencia: no disponible de forma explícita. Por el tamaño del pipeline (difusión de vídeo más encoder de 12B en int8), no es viable en GPUs de consumo de gama media; se recomienda GPU de datacenter.
- GPU recomendadas: A100 (80 GB) o H100 (80 GB) para cargar el pipeline completo en FP8; configuraciones multi-GPU si se separa el encoder de texto del modelo de difusión.
- No cabe en GPUs de consumo habituales (RTX 4090 de 24 GB) para el pipeline completo; podría requerir offloading agresivo o ejecución por etapas, no confirmado en la información disponible.
- Opciones de despliegue: el modelo se distribuye en formato GGUF, por lo que es compatible con llama.cpp y derivados para el encoder de texto; para la difusión de vídeo se menciona ComfyUI en los ejemplos de la model card (archivos de muestra generados con ComfyUI). No se confirma soporte de vLLM ni TGI.
- Latencia y throughput: no disponibles. La generación en 4-8 pasos reduce el coste frente a modelos de difusión de decenas de pasos, pero no se aportan cifras de tiempo por clip.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Pasos de inferencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LTX-2.5-uncensored-v1.1-FP8 (este) | No disponible (encoder 12B + difusión) | No disponible | 4-8 | unknown | Hugging Face (argomxx) |
| Lightricks/LTX-2.5 (base) | No disponible | No disponible | No disponible | No disponible en la información | Hugging Face (Lightricks) |
| TenStrip/LTX2.3-10Eros | No disponible | No disponible | No disponible | No disponible en la información | Hugging Face (TenStrip) |
| TenStrip/LTX2.3_DMD_Lora | No disponible | No disponible | No disponible | No disponible en la información | Hugging Face (TenStrip) |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la información proporcionada, por lo que la comparación se limita a la procedencia y la licencia.

## Limitaciones y advertencias

- Licencia "unknown": no se especifican términos de uso comercial, lo que supone un riesgo legal para producción; es imprescindible verificar con el autor y con la licencia del modelo base Lightricks/LTX-2.5 antes de cualquier uso comercial.
- Contenido NSFW integrado: el modelo está etiquetado "not-for-all-audiences" y fusiona la LoRA Eros10; su uso debe cumplir la legislación local sobre contenido explícito y las políticas de las plataformas de distribución.
- Riesgo de alucinación visual y sonora: como modelo generativo, puede producir artefactos, incoherencias temporales o audio no solicitado; la model card advierte que el modelo ignora "no music" y exige usar "unscored".
- Dependencia de la plantilla IC-LoRA: para obtener precisión con la IC-LoRA es necesario formatear el prompt con las etiquetas [VISUAL], [SPEECH] y [SOUNDS]; un prompt mal formateado degrada el resultado.
- Idiomas soportados no disponibles: no se confirma el rendimiento multilingüe del encoder Gemma4 en esta build.
- Longitud de contexto no disponible: no se especifica cuántos tokens de prompt admite el encoder de texto.
- Tamaño del repositorio (166,9 GB) y requisitos de VRAM elevados: no apto para entornos con hardware limitado.
- Modelo derivado de un merge de LoRAs de terceros: la calidad y los sesgos heredan las características de Eros10, DMD e IC-LoRA, sin evaluación independiente publicada.
- Sin benchmarks ni evaluaciones: no hay métricas objetivas de calidad, coherencia temporal o fidelidad al prompt en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/argomxx/LTX-2.5-uncensored-v1.1-FP8
- Modelo base Lightricks/LTX-2.5: https://huggingface.co/Lightricks/LTX-2.5
- LoRA Eros10 (TenStrip/LTX2.3-10Eros): https://huggingface.co/TenStrip/LTX2.3-10Eros
- LoRA DMD (TenStrip/LTX2.3_DMD_Lora): https://huggingface.co/TenStrip/LTX2.3_DMD_Lora
- Ejemplos de muestra (T2V con habla): https://huggingface.co/ChrisColeTech/LTX-2.5-uncensored-v1.1-FP8/resolve/main/samples/ComfyUI_00380_.mp4
- Ejemplos de muestra (T2V sin habla): https://huggingface.co/ChrisColeTech/LTX-2.5-uncensored-v1.1-FP8/resolve/main/samples/ComfyUI_00317_.mp4
- Ejemplos de muestra (IC-LoRA con habla): https://huggingface.co/ChrisColeTech/LTX-2.5-uncensored-v1.1-FP8/resolve/main/samples/ComfyUI_00430_.mp4
