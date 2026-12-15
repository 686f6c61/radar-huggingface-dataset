# GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-6bit

## Resumen

Qwen3.8-Flash-Next-FP8-Abliterated-MLX-6bit es una cuantizacion comunitaria de 6 bits en formato MLX del modelo multimodal Qwen3.8-Flash-Next-FP8, publicada por GCSA-AiLab. El modelo base pertenece a la familia Qwen y esta orientado a tareas de imagen-texto-a-texto (vision-language), con soporte multilingue y arquitectura experimental `qwen4_exp`. La variante anadida "Abliterated" indica ajustes experimentales sobre el comportamiento de rechazo (refusal) del modelo original.

El repositorio contiene exclusivamente la distribucion MLX de 6 bits: 275 archivos de pesos que ocupan aproximadamente 191,401 GiB en disco, mas los ficheros de configuracion y metadatos. No es una publicacion oficial de Qwen, sino un derivado no oficial destinado a investigacion de comportamiento de modelos, evaluacion autorizada y experimentos de despliegue compatibles.

Su relevancia radica en que permite ejecutar un modelo multimodal de gran tamano en entornos Apple Silicon mediante MLX, con cuantizacion agresiva a 6 bits y soporte opcional de decodificacion especulativa mediante MTP (multi-token prediction). No obstante, el propio autor advierte de que la descarga correcta no garantiza que el modelo pueda ejecutarse en un backend concreto, y que se requiere soporte de `qwen4_exp`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen4_exp` (familia Qwen, multimodal vision-language) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits (MLX) |
| Idiomas soportados | multilingue |
| Licencia | Qwen Community License 1.0 (etiquetada como `other`) |
| Formato de pesos | safetensors (MLX, 275 archivos de pesos) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna mas alla de la etiqueta `qwen4_exp` y la naturaleza multimodal (vision-language, pipeline `image-text-to-text`). Se trata de un derivado cuantizado a 6 bits en formato MLX del modelo `Qwen/Qwen3.8-Flash-Next-FP8`, que a su vez es una version en FP8 del modelo Qwen3.8-Flash-Next. El autor indica que este export requiere soporte de `qwen4_exp` en el backend de ejecucion.

El repositorio incluye ficheros MTP (multi-token prediction) opcionales, separados del paquete principal, que permiten habilitar decodificacion especulativa si el runtime los soporta. No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. La modificacion "Abliterated" consiste en ajustes experimentales sobre el comportamiento de rechazo, que pueden alterar las salvaguardas del modelo base; el autor no documenta la metodologia concreta ni el impacto cuantitativo sobre capacidades.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `image-text-to-text`, etiqueta `conversational`).
- Comprension de imagenes y texto combinados (vision-language, multimodal).
- Soporte multilingue segun la etiqueta `language: multilingual`; no se detallan los idiomas concretos.
- Decodificacion especulativa mediante MTP opcional, si el backend lo soporta.
- Comportamiento de rechazo modificado experimentalmente (abliteracion), orientado a investigacion de comportamiento.
- No se documentan capacidades de tool calling, function calling, agentes o modo de razonamiento en la informacion disponible.

## Casos de uso

- Investigacion de comportamiento de modelos: el derivado abliterado permite estudiar como cambian las respuestas y las tasas de rechazo respecto al modelo base en entornos controlados de evaluacion autorizada.
- Evaluacion de cuantizacion a 6 bits en MLX: comparar la calidad de salida del modelo cuantizado frente al FP8 original en tareas de imagen-texto-a-texto, midiendo degradacion por cuantizacion.
- Experimentos de despliegue en Apple Silicon: probar la viabilidad de ejecutar un modelo multimodal de gran tamano con MLX y cuantizacion de 6 bits en hardware Apple.
- Pruebas de decodificacion especulativa: validar el rendimiento de los ficheros MTP opcionales en backends que soporten `qwen4_exp` y MTP.
- Analisis de robustez y seguridad: evaluar como la abliteracion afecta a la precision y a las salvaguardas en tareas de vision-lenguaje, siempre con validacion de salidas.
- Prototipado de pipelines multimodales en investigacion: generar descripciones o respuestas sobre imagenes en entornos de laboratorio con licencia comunitaria Qwen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa aproximadamente 191,401 GiB en disco (275 archivos de pesos); la memoria en tiempo de ejecucion es adicional y no se especifica. No se infiere el tamano a partir del recuento de parametros, que aparece sin verificar.
- GPU recomendadas: no disponible. El formato MLX esta orientado a Apple Silicon (chips de la serie M), no a GPU NVIDIA.
- Cabe en GPU consumer: no disponible; el tamano en disco de ~191 GiB excede con claridad la memoria de cualquier GPU consumer convencional, por lo que se requiere hardware de gran capacidad de memoria unificada o almacenamiento y memoria muy elevados.
- Opciones de despliegue: MLX (libreria declarada `mlx`), con soporte requerido de `qwen4_exp`; no se documentan vLLM, llama.cpp, Ollama ni TGI para este export.
- Latencia y throughput: no disponible. El autor advierte de que una descarga correcta no garantiza la ejecucion en oMLX u otro backend.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-6bit | no disponible | no disponible | MLX safetensors, 6 bits | Qwen Community License 1.0 | Derivado comunitario abliterado, ~191 GiB en disco |
| Qwen/Qwen3.8-Flash-Next-FP8 | no disponible | no disponible | FP8 | Qwen Community License 1.0 | Modelo base oficial |
| GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX | no disponible | no disponible | MLX | Qwen Community License 1.0 | Version MLX de referencia del mismo autor, con ficheros MTP |

No se dispone de datos de rendimiento ni de contexto para establecer comparaciones cuantitativas con alternativas de la misma categoria.

## Limitaciones y advertencias

- Derivado no oficial: no es una publicacion de Qwen; el autor lo destina a investigacion de comportamiento y evaluacion autorizada.
- Abliteracion: los ajustes experimentales sobre el rechazo pueden alterar las salvaguardas del modelo base; el autor advierte de que reducir el rechazo no implica mayor precision ni capacidades intactas.
- Riesgo de alucinacion: el autor indica que las salidas pueden ser inexactas y deben validarse en el entorno de uso.
- Requisito de backend: necesita soporte de `qwen4_exp`; el soporte MTP debe comprobarse antes de habilitar decodificacion especulativa.
- Licencia: Qwen Community License 1.0; es obligatorio conservar avisos de copyright y atribucion al redistribuir, y cumplir los terminos del modelo base.
- Tamano: ~191 GiB en disco mas memoria en tiempo de ejecucion, lo que restringe el despliegue a hardware de gran capacidad.
- Idiomas: etiqueta generica `multilingual` sin lista concreta; no se garantiza cobertura de idiomas especificos.
- Sin datos de benchmarks, contexto ni parametros verificados; no se deben asumir capacidades no documentadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-6bit
- Documentacion en ingles: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-6bit/blob/main/docs/en.md
- Documentacion en chino simplificado: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-6bit/blob/main/docs/zh-CN.md
- Documentacion en chino tradicional: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-6bit/blob/main/docs/zh-TW.md
- Documentacion en japones: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-6bit/blob/main/docs/ja.md
- Documentacion en coreano: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-6bit/blob/main/docs/ko.md
- Documentacion en frances: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-6bit/blob/main/docs/fr.md
- Documentacion en portugues: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-6bit/blob/main/docs/pt.md
- Ficheros MTP opcionales: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX/tree/966cd241b5db68d9a8c6e1a47cdb6e49b81c3c58/MTP
- Guia original: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX/blob/966cd241b5db68d9a8c6e1a47cdb6e49b81c3c58/README.md
- Ficheros fuente: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX/tree/966cd241b5db68d9a8c6e1a47cdb6e49b81c3c58
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next-FP8
- Licencia Qwen Community License 1.0: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE
