# AutomatosX/AX-Qwen3.5-0.8B-decision-MLX-AXQ-MXFP8-MTP

## Resumen

AX-Qwen3.5-0.8B-decision-MLX-AXQ-MXFP8-MTP es un checkpoint cuantizado en formato MLX Safetensors para Apple Silicon, publicado por AutomatosX a partir del modelo base `mlx-community/Qwen3.5-0.8B-decision`. No es un modelo conversacional: se trata de un modelo de decisión que puntúa una cabeza de esquema conjunta (joint schema head) y que incorpora una torre de visión y una cabeza de predicción multi-token (MTP) preservadas en BF16. La parte lingüística se ha cuantizado con el toolkit propietario AXQuant 2.1.0 en precisión mixta, con un presupuesto de almacenamiento de clase MXFP8.

El modelo declara 852,99 millones de parámetros lógicos y 752.393.024 parámetros reales en los safetensors, con un BPW medido de 9,1693 en el modelo principal y 9,3292 incluyendo la cabeza MTP. El contexto máximo configurado es de 262.144 tokens, aunque los límites prácticos dependen de la memoria unificada del equipo Apple Silicon. El repositorio ocupa 1,1 GB y los pesos suman 1,02 GB.

Es relevante ahora porque ejemplifica una tendencia concreta: la publicación de packs cuantizados de precisión mixta para hardware de consumo con trazabilidad de artefactos, aunque el propio autor lo etiqueta explícitamente como evidencia de desarrollo y no como certificado de calidad. No publica resultados de calidad, de contexto largo, de velocidad de kernels ni de aceleración MTP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (dense), con torre de visión y cabeza MTP |
| Parametros totales | 852,99 M lógicos; 752.393.024 reales en safetensors |
| Parametros activos | no aplica (modelo dense) |
| Longitud de contexto | 262.144 tokens configurados; límite práctico según memoria unificada |
| Tipos de cuantizacion | AXQuant 2.1.0, precisión mixta; clase MXFP8; BPW medido 9,1693 (principal) y 9,3292 (total con MTP); embeddings en 8-bit affine; visión, MTP y norms en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX Safetensors (no incluye PyTorch ni GGUF) |

## Arquitectura y entrenamiento

El modelo base es un transformer dense de la familia Qwen 3.5 con arquitectura `Qwen3_5ForConditionalGeneration`, que combina una ruta de lenguaje con una torre de visión, lo que lo convierte en un modelo condicional multimodal. Sobre esa base, AutomatosX aplica dos transformaciones: primero fusiona un LoRA de rango 16 con escala 1.0 en los pesos BF16 del lenguaje (el adaptador no se incluye en el pack) y después cuantiza la ruta de lenguaje con AXQuant 2.1.0 en precisión mixta. La torre de visión, la cabeza MTP y las capas de normalización permanecen en BF16.

La innovación técnica principal es el esquema de cuantización AXQ: los nombres de los packs describen una clase de presupuesto de almacenamiento, no una precisión uniforme. Los tensores protegidos se mantienen en mayor precisión para cumplir un presupuesto total aproximado, por lo que el BPW medido es el dato autoritativo. La cabeza de decisión (`joint_head.safetensors`) se copia sin cambios desde el modelo base, junto con `joint_head_config.json` y `decision_config.json`. No se detalla la composición del dataset de entrenamiento, el número de tokens ni si hubo RLHF o DPO. El artefacto registra MLX 0.32.1 y MLX-LM 0.31.3 en el momento de la conversión.

## Capacidades

- Puntuación de un esquema de decisión conjunto mediante la cabeza `joint_head`; no es un modelo de chat y `mlx_lm.generate` produce texto que no constituye la salida del modelo.
- Procesamiento de visión a través de la torre preservada en BF16.
- Predicción multi-token (MTP) mediante el sidecar `mtp.safetensors`, consumible con runtimes compatibles como oMLX 0.6.3rc2 o superior y MTPLX.
- Contrato de ejecución canónico `qwen3-next-mtp` declarado en `mtplx_runtime.json`.
- Soporte de contexto largo configurado hasta 262.144 tokens.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling, function calling y razonamiento multi-paso: no disponibles en la información proporcionada.

## Casos de uso

- Clasificación y enrutamiento de decisiones estructuradas: la cabeza de esquema conjunto permite puntuar decisiones con un formato predefinido, adecuado para pipelines donde la salida debe ser una etiqueta o un objeto validable, no texto libre.
- Preprocesamiento multimodal en local: la torre de visión en BF16 permite procesar imágenes junto a texto en un equipo Apple Silicon sin depender de la nube, útil para prototipos de inspección visual o extracción de campos.
- Aceleración de inferencia con MTP en desarrollo: el sidecar MTP permite experimentar con decodificación especulativa en runtimes como MTPLX, aunque el autor no publica métricas de velocidad.
- Evaluación de cuantización en hardware de consumo: sirve como banco de pruebas para comparar el pack MXFP8 con su hermano MXFP4 en términos de tamaño y fidelidad, dado que ambos comparten política de roles.
- Despliegue embebido en macOS: con 1,05 GB de descarga aproximada, encaja en portátiles Apple Silicon para tareas de decisión de baja latencia sin GPU dedicada.
- Investigación sobre modelos de decisión pequeños: al ser un checkpoint de 0,75 a 0,85 mil millones de parámetros con licencia Apache 2.0, es adecuado para estudiar el comportamiento de cabezas de esquema en modelos compactos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que el pack no publica evidencia medida de calidad, contexto largo, velocidad de kernels ni velocidad de MTP, y que no repite las puntuaciones OptiQ del modelo base.

## Requisitos de hardware

- VRAM estimada: al ser MLX sobre memoria unificada, el consumo ronda el tamaño de los pesos, aproximadamente 1,02 GB en BF16/8-bit mixto, más el overhead del runtime y la caché KV para el contexto utilizado.
- GPU recomendadas: cualquier chip Apple Silicon (series M1, M2, M3, M4 y posteriores) con al menos 8 GB de memoria unificada; se recomienda 16 GB o más para contextos largos.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon; no está pensado para GPU NVIDIA ni AMD, ya que el formato es MLX Safetensors.
- Opciones de despliegue: MLX-LM como runtime principal; oMLX 0.6.3rc2 o superior para importar el sidecar MTP; MTPLX para consumir directamente el sidecar con perfil `stable` y profundidad 1. AX Engine no está validado en esta release al no incluir un `model-manifest.json` nativo.
- Latencia y throughput: no disponibles; el autor no publica mediciones de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| AX-Qwen3.5-0.8B-decision-MLX-AXQ-MXFP8-MTP | 752,4 M reales / 853 M lógicos | 262.144 | MLX Safetensors | Apache 2.0 | Precisión mixta MXFP8, visión y MTP en BF16 |
| AX-Qwen3.5-0.8B-decision-MLX-AXQ-MXFP4-MTP | mismos parámetros | 262.144 | MLX Safetensors | Apache 2.0 | Mismo modelo base con formato de bloque MXFP4; trade-off de tamaño frente a fidelidad |
| mlx-community/Qwen3.5-0.8B-decision | mismos parámetros | 262.144 | MLX Safetensors | Apache 2.0 | Modelo base BF16 sin cuantizar, referencia de fidelidad |

No se dispone de datos de rendimiento comparado entre estos tres checkpoints en la información proporcionada.

## Limitaciones y advertencias

- El propio autor califica el pack como evidencia de desarrollo, no como certificado de calidad; no debe interpretarse la etiqueta AXQ como una afirmación de benchmark.
- El repositorio se reconstruirá con una versión mejorada de AXQuant y se reemplazará como nueva revisión; conviene fijar un commit concreto en despliegues reproducibles.
- No es un modelo de chat: usar `mlx_lm.generate` sobre el backbone produce texto que no es la salida del modelo; la salida correcta proviene de la cabeza de esquema conjunto.
- El adaptador LoRA original no se incluye en el pack, solo sus pesos fusionados.
- La ejecución en AX Engine no está establecida; los campos de `axquant_runtime.json` describen un contrato de compatibilidad previsto, no evidencia observada.
- El sidecar MTP no lo carga MLX-LM estándar; requiere runtimes conscientes del sidecar como oMLX o MTPLX y un directorio local escribible.
- No se publican datos sobre sesgos, riesgo de alucinación ni cobertura idiomática.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de métricas de calidad traslada al integrador la responsabilidad de validar el comportamiento en producción.

## Enlaces

- [Hugging Face: AutomatosX/AX-Qwen3.5-0.8B-decision-MLX-AXQ-MXFP8-MTP](https://huggingface.co/AutomatosX/AX-Qwen3.5-0.8B-decision-MLX-AXQ-MXFP8-MTP)
- [Modelo base: mlx-community/Qwen3.5-0.8B-decision](https://huggingface.co/mlx-community/Qwen3.5-0.8B-decision/tree/36e166ca10c4d16471a231d66cfc22d80039fe34)
- [Hermano MXFP4](https://huggingface.co/AutomatosX/AX-Qwen3.5-0.8B-decision-MLX-AXQ-MXFP4-MTP)
- [Colecciones de AutomatosX](https://huggingface.co/AutomatosX/collections)
- [Índice completo del catálogo MLX de AutomatosX](https://huggingface.co/collections/AutomatosX/automatosx-mlx-model-catalog)
