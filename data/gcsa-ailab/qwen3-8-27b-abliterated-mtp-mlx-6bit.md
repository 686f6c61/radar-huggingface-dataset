# GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX-6bit

## Resumen

Qwen3.8-27B-Abliterated-MTP-MLX-6bit es una derivada comunitaria no oficial del modelo Qwen/Qwen3.8-27B, publicada por GCSA-AiLab en formato MLX cuantizado a 6 bits. El modelo base es un vision-language de 27.000 millones de parametros orientado a tareas image-text-to-text, y esta version incorpora dos modificaciones tecnicas: un ajuste experimental de comportamiento de rechazo (abliteration) y pesos MTP (multi-token prediction) para decodificacion especulativa, todo empaquetado para ejecucion en Apple Silicon mediante la libreria MLX y mlx-vlm.

El repositorio ocupa 23,1 GB e incluye seis archivos de pesos de aproximadamente 21,554 GiB en total. Por su naturaleza multimodal, su cuantizacion a 6 bits y su soporte de decodificacion especulativa, resulta relevante para experimentos de despliegue local en Mac con GPU integrada, donde el ahorro de memoria y la aceleracion de inferencia son criticos.

La ficha se basa exclusivamente en la informacion publicada en el repositorio; no se dispone de datos de entrenamiento, benchmarks ni especificaciones detalladas del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-language (familia Qwen3.5, tag qwen3_5); detalles concretos no disponibles |
| Parametros totales | No disponible (el ID indica 27B, pero el recuento no esta verificado y no se infiere de los pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 6 bits (formato MLX); no se listan otras variantes en este repositorio |
| Idiomas soportados | Multilingue (sin lista cerrada de idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), seis archivos de pesos mas archivos auxiliares |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Qwen3.8/Qwen3.5 de Qwen y se distribuye como modelo vision-language con pipeline image-text-to-text. La derivada de GCSA-AiLab anade pesos MTP (multi-token prediction) que permiten decodificacion especulativa, una tecnica que predice varios tokens por paso para reducir la latencia de generacion. Los pesos MTP deben mantenerse referenciados en el indice aunque la decodificacion especulativa este desactivada, y se requiere un build de MLX con soporte para Qwen3.8-27B.

La model card indica que se han aplicado "ajustes experimentales al comportamiento relacionado con el rechazo" (abliteration), lo que puede alterar las salvaguardas del modelo base. No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO. Tampoco se detalla la arquitectura interna (atencion, capas, dimensiones) mas alla de las etiquetas del repositorio.

## Capacidades

- Generacion de texto conversacional y multimodal (image-text-to-text).
- Comprension de imagenes y texto combinados, segun el pipeline declarado.
- Capacidades multilingues (lista de idiomas no especificada).
- Decodificacion especulativa mediante pesos MTP.
- Comportamiento de rechazo experimentalmente reducido (abliteration).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni modo thinking en la informacion disponible.

## Casos de uso

- Investigacion de comportamiento de modelos: el ajuste de abliteration permite estudiar como cambia la tasa de rechazo y la calidad de respuesta respecto al modelo base en entornos controlados de evaluacion.
- Despliegue local en Apple Silicon: al estar en formato MLX 6 bits, se puede ejecutar en Mac con memoria unificada para tareas de vision-lenguaje sin depender de GPU dedicadas.
- Experimentos de decodificacion especulativa: los pesos MTP permiten medir el impacto en latencia y throughput frente a decodificacion estandar en entornos MLX.
- Prototipado de asistentes multimodales: el pipeline image-text-to-text sirve para construir demos de descripcion de imagenes o preguntas sobre imagenes en local.
- Evaluacion comparativa de cuantizacion: al ser una variante 6-bit, es util para estudiar la perdida de calidad frente al modelo base en tareas de vision y texto.
- Pruebas de seguridad y alineacion: el modelo permite analizar riesgos de reducir salvaguardas en modelos abiertos y disenar contramedidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 23,1 GB en disco (unos 21,554 GiB de pesos), lo que da una referencia del espacio de almacenamiento necesario.
- La VRAM o memoria unificada necesaria para inferencia no esta especificada; depende de la cuantizacion 6-bit y del runtime MLX, y no se infiere a partir del tamano del repo.
- El formato MLX esta orientado a Apple Silicon (chips M-series con memoria unificada); no se documenta compatibilidad con GPU NVIDIA.
- Opciones de despliegue: libreria MLX y mlx-vlm; se menciona oMLX como backend, pero la model card advierte de que una descarga correcta no garantiza que oMLX u otro backend pueda ejecutar el modelo.
- Se requiere un build con soporte para Qwen3.8-27B.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-Abliterated-MTP-MLX-6bit (este) | No verificado (ID indica 27B) | No disponible | MLX 6-bit safetensors | Apache-2.0 | Derivada comunitaria con abliteration y MTP |
| Qwen/Qwen3.8-27B (base) | No disponible | No disponible | No disponible | Apache-2.0 | Modelo oficial de referencia; sin abliteration ni cuantizacion MLX documentada |
| Qwen3.8-27B-Abliterated-MTP-MLX (variante sin cuantizar) | No disponible | No disponible | MLX safetensors | Apache-2.0 | Repositorio fuente citado en la model card; se desconoce el detalle de cuantizacion |

No se dispone de datos de rendimiento para establecer comparaciones cuantitativas con alternativas de la misma categoria.

## Limitaciones y advertencias

- Es una derivada comunitaria no oficial; no cuenta con el respaldo del proveedor del modelo base.
- El ajuste de abliteration puede alterar las salvaguardas del modelo base y reducir la tasa de rechazo; una menor tasa de rechazo no implica mayor precision ni capacidades intactas.
- Riesgo de alucinacion y de respuestas inexactas; la model card recomienda validar las salidas antes de usar el modelo.
- No se documentan la longitud de contexto, los idiomas exactos ni las capacidades de tool calling o agentes.
- La licencia Apache-2.0 exige conservar avisos de copyright y atribucion al redistribuir; el software de inferencia y las dependencias tienen sus propios terminos.
- El modelo se distribuye "AS IS", sin garantias.
- No se garantiza que oMLX u otros backends puedan ejecutar el modelo aunque la descarga se complete correctamente.
- Uso previsto: investigacion de comportamiento, evaluacion autorizada y experimentos de despliegue compatible; no debe usarse para actividades ilegales ni para causar dano.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Licencia Apache-2.0 del modelo base: https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/LICENSE
- Repositorio fuente (variante MLX sin cuantizar): https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX
- Guia original (README fuente): https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX/blob/b90572e345da612bc8aef503d838ef99c6c341fc/README.md
- Documentacion en ingles: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX-6bit/blob/main/docs/en.md
- Documentacion en chino simplificado: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX-6bit/blob/main/docs/zh-CN.md
- Documentacion en chino tradicional: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX-6bit/blob/main/docs/zh-TW.md
- Documentacion en japones: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX-6bit/blob/main/docs/ja.md
- Documentacion en coreano: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX-6bit/blob/main/docs/ko.md
- Documentacion en frances: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX-6bit/blob/main/docs/fr.md
- Documentacion en portugues: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX-6bit/blob/main/docs/pt.md
