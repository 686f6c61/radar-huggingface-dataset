# JustAnotherUser1/Pixal3D-ROCm-INT4

## Resumen

Pixal3D-ROCm-INT4 es una cuantización del modelo TencentARC/Pixal3D, un sistema de generación image-to-3D basado en la familia TRELLIS. Lo publica el usuario JustAnotherUser1 como derivado del modelo original de Tencent ARC, con el objetivo de hacer viable la inferencia en GPUs AMD mediante ROCm. El paquete cuantiza los componentes de mayor coste computacional: los DiT de flujo (flow DiTs) a INT4, los decodificadores latentes a INT8 y el codificador de imagen DINOv3 a INT8.

La relevancia de esta ficha es acotada: se trata de un artefacto de cuantización con cero descargas y cero likes en el momento de la consulta, publicado en noviembre de 2026, sin benchmarks ni evaluación publicada. No aporta un modelo nuevo, sino una receta de compresión con calibración RoundBit (estilo AutoRound) sobre los pesos de Pixal3D, manteniendo el mismo formato y runtime que el trabajo previo del mismo autor TRELLIS.2-ROCm-INT4.

El repositorio ocupa 4,2 GB y contiene únicamente los tensores cuantizados de las capas lineales y convolucionales; el resto de componentes (normalizaciones, embeddings, decodificador de estructura dispersa) se cargan desde el modelo base. La licencia declarada es MIT, heredada de Pixal3D, aunque el código de runtime de RoundBit tiene sus propios términos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT de flujo (flow matching) sobre latentes TRELLIS, con decodificadores latentes y codificador de imagen DINOv3 ViT-L |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo image-to-3D, no lingüístico) |
| Tipos de cuantizacion | INT4 (group size 64) en DiTs; INT8 weight-only (group size 128) en decodificadores y codificador de imagen |
| Idiomas soportados | no disponible (modelo no lingüístico) |
| Licencia | MIT (pesos derivados de TencentARC/Pixal3D); el runtime RoundBit tiene licencia propia |
| Formato de pesos | archivos PyTorch empaquetados (.pt) con códigos INT y escalas de grupo fp16; no son safetensors |
| Tamano del repo | 4,2 GB |
| Pipeline | image-to-3d |
| Libreria | trellis |
| Modelo base | TencentARC/Pixal3D |

## Arquitectura y entrenamiento

El modelo base Pixal3D sigue el diseño de la familia TRELLIS: representación de estructura dispersa (sparse structure) combinada con latentes de forma (shape SLAT) y de textura (tex SLAT), generados mediante modelos de flujo (flow DiTs) y decodificados a geometría y apariencia. Esta versión cuantizada incluye cuatro DiT de 30 bloques cada uno: `sparse_structure_flow_model`, `shape_slat_flow_model_512`, `shape_slat_flow_model_1024` y `tex_slat_flow_model_1024`. No se incluye el `tex_slat_flow_model_512`.

La cuantización se realizó con RoundBit, un método de calibración bloque a bloque de estilo AutoRound: inicialización GPTQ seguida de aprendizaje del redondeo y de las escalas de grupo. Los DiT emplean INT4 con group size 64 y entre 30 y 50 iteraciones de calibración por bloque según el fichero. Los decodificadores latentes y el codificador DINOv3 ViT-L usan INT8 weight-only con group size 128. Cada fichero sustituye únicamente las capas lineales y convolucionales cuantizadas de su modelo; el resto de pesos se toma del repositorio original. No se documentan datos de entrenamiento, número de tokens ni procesos de RLHF o DPO, ya que se trata de un derivado de cuantización y no de un modelo entrenado desde cero.

## Capacidades

- Generación de mallas 3D y texturas a partir de una imagen de entrada (image-to-3D).
- Generación de estructura dispersa, latentes de forma a 512 y 1024 de resolución, y latentes de textura a 1024.
- Codificación de la imagen de condición mediante DINOv3 ViT-L cuantizado a INT8.
- Ejecución en GPUs AMD mediante ROCm, con el mismo formato y runtime que TRELLIS.2-ROCm-INT4.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: no es un modelo de lenguaje.
- Sin capacidades multilingües, de visión general, audio ni modo de razonamiento explícito.

## Casos de uso

- Prototipado de activos 3D en GPUs AMD: permite ejecutar el pipeline image-to-3D de Pixal3D en estaciones con ROCm sin depender de CUDA, usando los ficheros INT4 e INT8 como sustituto directo de los pesos originales.
- Generación de mallas a partir de fotografías de producto: el DiT de forma a 1024 y el decodificador INT8 permiten reconstruir geometría y textura para catálogos de comercio electrónico en hardware de consumo AMD.
- Iteración rápida en investigación de cuantización: sirve como referencia reproducible de RoundBit aplicado a DiTs de flujo, con tamaños de fichero documentados por componente.
- Despliegue en entornos con memoria limitada: los DiT INT4 de aproximadamente 704-729 MB por fichero reducen la huella frente a los pesos en bf16, lo que facilita cargar el pipeline completo en GPUs de gama media.
- Pruebas de integración con la librería trellis: al mantener el mismo formato y runtime que TRELLIS.2-ROCm-INT4, se puede validar el flujo de carga de pesos empaquetados y decodificadores INT8 en pipelines existentes.
- Evaluación comparativa de calidad de cuantización: útil para medir la degradación de geometría y textura entre el modelo base y esta versión INT4/INT8, aunque el autor no publica dichas métricas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. La suma de ficheros cuantizados ronda los 4,2 GB, a lo que hay que añadir los pesos no cuantizados que se cargan desde TencentARC/Pixal3D (normalizaciones, embeddings y decodificador de estructura dispersa), por lo que la huella total será superior.
- GPU recomendadas: no disponibles. El autor orienta el paquete a GPUs AMD con ROCm, sin especificar modelos concretos (Radeon, Instinct MI series, etc.).
- Compatibilidad con GPU de consumo: no confirmada; el tamaño del repo sugiere que podría caber en GPUs de consumo con suficiente VRAM, pero no hay datos publicados.
- Opciones de despliegue: runtime de la librería trellis con soporte ROCm; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo image-to-3D).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Pixal3D-ROCm-INT4 | no disponible | no aplica | .pt empaquetado INT4/INT8 | MIT | Cuantización para ROCm de Pixal3D |
| TencentARC/Pixal3D (base) | no disponible | no aplica | safetensors/PyTorch | MIT | Modelo original sin cuantizar |
| JustAnotherUser1/TRELLIS.2-ROCm-INT4 | no disponible | no aplica | .pt empaquetado | no disponible | Mismo autor y runtime; incluye linear bridges, a diferencia de este |

No se dispone de datos de rendimiento para comparar la calidad de generación entre estas variantes.

## Limitaciones y advertencias

- No hay benchmarks ni evaluación de calidad publicados: se desconoce la degradación de geometría y textura frente al modelo base.
- Cero descargas y cero likes en el momento de la consulta: sin validación por parte de la comunidad.
- El repositorio no contiene los pesos completos; requiere descargar TencentARC/Pixal3D y combinar ambos, lo que añade complejidad de despliegue y dependencia del repo base.
- No se incluye `tex_slat_flow_model_512.pt`, por lo que la ruta de textura a resolución 512 no está cubierta por esta cuantización.
- Los ficheros son PyTorch empaquetados (.pt) y no safetensors, con implicaciones de seguridad al cargarlos (pickle) y de interoperabilidad con herramientas que esperan safetensors.
- La calibración de los DiT a 1024 usó 30 iteraciones por bloque frente a 50 en los demás, lo que puede implicar una calidad de cuantización desigual entre componentes.
- La licencia MIT cubre los pesos, pero el código de runtime de RoundBit tiene términos propios que deben revisarse antes de uso comercial.
- Orientado exclusivamente a GPUs AMD con ROCm; no se documenta soporte CUDA.
- Riesgo de alucinación geométrica inherente a los modelos generativos 3D: pueden producirse mallas con topología incorrecta o texturas inconsistentes, sin que esta versión documente mitigaciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/JustAnotherUser1/Pixal3D-ROCm-INT4
- Modelo base: https://huggingface.co/TencentARC/Pixal3D
- Trabajo previo del mismo autor: https://huggingface.co/JustAnotherUser1/TRELLIS.2-ROCm-INT4
