# Duckets/Qwen4-35B-A3B-MLX-mxfp4

## Resumen

Duckets/Qwen4-35B-A3B-MLX-mxfp4 es una conversión cuantizada en formato MLX MXFP4 del modelo Qwen4-35B-A3B, desarrollado originalmente por el equipo Qwen (Alibaba). Se trata de una variante MoE (mixture of experts) multimodal de tipo image-text-to-text, publicada bajo licencia Apache-2.0 y pensada para ejecución en hardware Apple Silicon mediante la librería MLX. La conversión la firma el usuario Duckets y emplea el parche de arquitectura `patch_qwen4_moe` publicado por Unsloth, ya que mlx-vlm no registra de forma nativa `qwen4_moe` hasta la versión 0.8.3.

El modelo conserva las etiquetas de arquitectura originales (`qwen4_moe`) y se distribuye en 6 shards safetensors con un total de 28 GB, lo que se traduce en una media de 4,346 bits por peso: la cuantización MXFP4 de 4 bits con grupo de 32 se aplica a la mayoría de tensores, mientras que el router MoE y las puertas de los expertos compartidos se mantienen en affine 8-bit. El repositorio declara 55.964.637.075 parámetros totales según los safetensors, aunque el nombre comercial del modelo base es 35B-A3B (35 mil millones totales, 3 mil millones activos por token).

Su relevancia actual radica en que permite ejecutar localmente un MoE multimodal de gran tamaño en Macs con memoria unificada, con soporte verificado de tool calling en formato Qwen y un rendimiento medido de 191-202 tok/s en la variante empaquetada para Splash sobre un M5 Max. No obstante, la decodificación especulativa MTP no funciona con este build y la carga en LM Studio stock todavía falla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (`model_type: qwen4_moe`), transformer con mezcla de expertos y capacidades multimodales image-text-to-text |
| Parametros totales | 55.964.637.075 (según safetensors); nombre comercial 35B-A3B |
| Parametros activos | 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 4-bit con group size 32; router MoE y puertas de expertos compartidos en affine 8-bit; media de 4,346 bits por peso |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (6 shards, 28 GB), librería MLX |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura de mezcla de expertos (MoE) que incorpora capacidades multimodales de entrada image-text-to-text. El nombre 35B-A3B indica 35 mil millones de parámetros totales con aproximadamente 3 mil millones activos por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamaño. El modelo base incluye pesos nativos de MTP (multi-token prediction), que el conversor de mlx-vlm extrae a un drafter independiente (`model_type: qwen4_exp_mtp`, 32 tensores) que no se incluye en este repositorio.

La conversión se realizó desde los pesos BF16 oficiales con mlx-vlm 0.8.1, aplicando el parche `patch_qwen4_moe` de Unsloth porque mlx-vlm carecía de registro nativo para `qwen4_moe`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base. La innovación técnica destacable de este build es la cuantización MXFP4 con preservación selectiva en 8-bit de los tensores críticos del router y las puertas de expertos, que mantiene la calidad de enrutamiento del MoE a coste de un tamaño final de 28 GB.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat propia incluida en el repositorio.
- Procesamiento multimodal image-text-to-text: acepta imágenes junto a texto según el pipeline declarado.
- Tool calling y function calling en formato estándar Qwen (`<tool_call><function=...><parameter=...>`), parseado a `tool_calls` estructurados por servidores basados en mlx-vlm.
- Soporte de agentes y razonamiento multi-paso: verificado con el harness Hermes contra los ficheros exactos del repositorio el 2026-12-04.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Razonamiento y matemáticas: no documentado explícitamente en la model card.
- Decodificación especulativa MTP: el drafter extraído carga y resuelve como tipo `mtp`, pero la generación se detiene en la comprobación de compatibilidad de mlx-vlm, que exige que el `model_type` del target empiece por `qwen4_exp`. No funciona con este build.

## Casos de uso

- Asistencia conversacional local en Mac: el modelo puede gestionar diálogos multi-turno en un Mac con memoria unificada suficiente (28 GB de pesos más overhead), sin depender de la nube ni de GPUs dedicadas, gracias a su formato MLX nativo.
- Agente con tool calling en producción interna: sirviendo el build a través de Unsloth Studio (que aplica el parche de Unsloth) o de un servidor mlx-vlm con el parche, se pueden conectar harnesses tipo Hermes que reciben `tool_calls` estructurados y ejecutan funciones externas.
- Análisis de documentos con imágenes: al ser image-text-to-text, permite extraer información de capturas, diagramas o formularios combinando visión y generación de texto en una sola pasada.
- Prototipado de asistentes sobre Apple Silicon: adecuado para equipos que desarrollan en Mac y necesitan un MoE de 35B con solo 3B activos por token, lo que reduce la latencia frente a alternativas densas del mismo tamaño.
- Evaluación de arquitecturas MoE multimodales: útil en investigación para comparar el comportamiento de un MoE cuantizado a 4 bits frente al BF16 original en tareas de razonamiento y visión.
- Despliegue en entornos con restricciones de privacidad: al ejecutarse íntegramente en local con licencia Apache-2.0, encaja en escenarios donde los datos no pueden salir del dispositivo, como análisis de documentación interna sensible.
- Integración en pipelines de automatización con LM Studio (vía GGUF): aunque este build MLX no carga en LM Studio stock, la ruta GGUF del mismo modelo base permite usar el modelo en ese entorno para tareas de generación y agentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El único dato de rendimiento medido es el de la variante empaquetada para Splash (`Duckets/Qwen4-35B-A3B-Splash-4bit`), que sostiene aproximadamente 191-202 tok/s en Splash 1.7.6 standalone con el drafter RadixArk sobre un M5 Max de 40 núcleos GPU. Este dato corresponde a otro empaquetado, no a este build MLX.

## Requisitos de hardware

- VRAM/memoria: 28 GB de pesos en 6 shards safetensors; se necesita memoria unificada suficiente para pesos más caché KV y overhead del runtime. En Apple Silicon, un equipo con 36-48 GB de memoria unificada es el mínimo razonable.
- GPU recomendadas: Apple Silicon (M-series) con memoria unificada amplia; el rendimiento medido de referencia es sobre M5 Max de 40 núcleos GPU. No está pensado para GPUs NVIDIA de forma nativa por el formato MLX.
- ¿Cabe en GPU consumer? En el ecosistema Apple, sí en configuraciones de gama alta (M5 Max y superiores); en GPUs consumer NVIDIA no aplica directamente este formato.
- Opciones de despliegue: mlx-vlm con el parche `patch_qwen4_moe` aplicado, Unsloth Studio (aplica el parche automáticamente), LM Studio únicamente cuando su runtime MLX incluya mlx-vlm 0.8.3 o superior (a fecha 2026-12-04 no lo incluye en instalaciones stock). Para LM Studio stock, usar la ruta GGUF.
- Latencia y throughput: no disponible para este build MLX concreto; la variante Splash 4-bit alcanza 191-202 tok/s en M5 Max.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Duckets/Qwen4-35B-A3B-MLX-mxfp4 (este) | 55.964.637.075 totales, 3B activos | no disponible | safetensors MLX MXFP4 | Apache-2.0 | Hugging Face, 395 descargas |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B | no disponible | BF16 | Apache-2.0 | Hugging Face |
| Duckets/Qwen4-35B-A3B-Splash-4bit | 35B-A3B | no disponible | Splash 4-bit | Apache-2.0 | Hugging Face, ejecutable en Splash |
| Duckets/Qwen4-35B-A3B-Splash-8bit | 35B-A3B | no disponible | Splash 8-bit | Apache-2.0 | Hugging Face, ejecutable en Splash |

No se dispone de datos de benchmarks para comparar el rendimiento relativo entre estas variantes. La diferencia principal entre ellas es el formato de empaquetado y el runtime compatible: MLX (mlx-vlm con parche), Splash (standalone) y GGUF (LM Studio stock).

## Limitaciones y advertencias

- La decodificación especulativa MTP no funciona con este build: el drafter extraído carga pero la generación se detiene en la comprobación de compatibilidad de mlx-vlm, que exige un `model_type` de target que empiece por `qwen4_exp`.
- No carga en LM Studio stock a fecha 2026-12-04: el runtime MLX de LM Studio no incluye mlx-vlm 0.8.3 o superior; para LM Studio debe usarse la ruta GGUF.
- Requiere aplicar el parche `patch_qwen4_moe` de Unsloth en mlx-vlm standalone; sin el parche, la carga falla.
- El drafter MTP no está incluido en el repositorio, por lo que no se puede activar decodificación especulativa con estos ficheros.
- Idiomas soportados no documentados: no se puede garantizar calidad multilingüe en producción sin evaluación previa.
- Longitud de contexto no documentada: no se puede planificar el uso en tareas de contexto largo sin verificarla empíricamente.
- Riesgo de alucinación inherente a los modelos generativos; la cuantización a 4 bits puede degradar ligeramente la fidelidad respecto al BF16 original, especialmente en tareas de razonamiento complejo.
- Sesgos conocidos: no documentados en la información proporcionada; deben evaluarse antes de uso en producción.
- Licencia Apache-2.0: permite uso comercial, pero se recomienda revisar los términos del modelo base Qwen4-35B-A3B y las condiciones de atribución (Qwen, Unsloth, mlx-vlm) indicadas por el autor.
- El repositorio tiene solo 1 like y 395 descargas, lo que sugiere una validación comunitaria limitada; conviene verificar el comportamiento en el hardware objetivo antes de adoptarlo.

## Enlaces

- Hugging Face (este build): https://huggingface.co/Duckets/Qwen4-35B-A3B-MLX-mxfp4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante Splash 4-bit: https://huggingface.co/Duckets/Qwen4-35B-A3B-Splash-4bit
- Variante Splash 8-bit: https://huggingface.co/Duckets/Qwen4-35B-A3B-Splash-8bit
