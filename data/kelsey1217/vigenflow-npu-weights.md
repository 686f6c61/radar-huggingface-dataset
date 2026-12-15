# Kelsey1217/vigenflow-npu-weights

## Resumen

VigenFlow NPU weights es un repositorio de pesos convertidos y empaquetados para ejecutar modelos de generación de imagen texto-a-imagen sobre las NPU XDNA2 integradas en los procesadores AMD Ryzen AI 300. Lo mantiene el usuario Kelsey1217 y agrupa en un único repositorio tres paquetes derivados de modelos de terceros: FLUX.2-klein-4B, FLUX.1-schnell (ambos de Black Forest Labs) y Z-Image-Turbo (de Tongyi-MAI). El objetivo no es entrenar un modelo nuevo, sino adaptar los pesos originales al formato y la disposición de matrices que exigen los kernels de la NPU, en precisión BFP16.

El repositorio ocupa 69,9 GB e incluye los paquetes tanto en carpetas dentro del propio repo como en repositorios separados por modelo. Los pesos se distribuyen en el formato propietario `vgf-npu-weights-1`: shards safetensors con vectores de bytes U8 nombrados por rutas relativas, más un `model.safetensors.index.json`. No son checkpoints cargables directamente con Diffusers; requieren el proceso de desempaquetado de la herramienta VigenFlow (v0.2.0-beta.1 o superior).

La relevancia es acotada pero concreta: permite ejecutar generación de imagen local en hardware AMD con NPU, un nicho poco cubierto frente al ecosistema CUDA. La licencia declarada es Apache 2.0, heredada de los modelos originales, con la salvedad de que Krea 2 Turbo, alojado aparte, queda fuera de esa licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelos de difusion texto-a-imagen subyacentes; no se detalla en la informacion proporcionada) |
| Parametros totales | No disponible por paquete; el nombre de FLUX.2-klein-4B sugiere 4B, sin confirmacion en la ficha |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (texto-a-imagen) |
| Tipos de cuantizacion | BFP16 (matrices en formato BFP16 para kernels NPU) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (FLUX y Z-Image-Turbo); Krea 2 Turbo usa Krea 2 Community License Agreement |
| Formato de pesos | `vgf-npu-weights-1`: shards safetensors con vectores U8 + `model.safetensors.index.json`; no cargable directamente en Diffusers |

Tamaños por paquete:

| Modelo | Carpeta en el repo | Repositorio separado | Tamaño |
|---|---|---|---|
| FLUX.2-klein-4B | `flux2_klein_4B` | FLUX.2-klein-4B-NPU-BFP16 | 8,0 GiB |
| FLUX.1-schnell | `flux1_schnell` | FLUX.1-schnell-NPU-BFP16 | 26,6 GiB |
| Z-Image-Turbo | `z_image_turbo` | Z-Image-Turbo-NPU-BFP16 | 11,6 GiB |

## Arquitectura y entrenamiento

No se aporta información sobre la arquitectura interna de los modelos subyacentes ni sobre sus datos de entrenamiento en la información disponible. Lo que sí se documenta es el proceso de conversión: los pesos originales de FLUX.2-klein-4B, FLUX.1-schnell y Z-Image-Turbo se transforman a BFP16 y se reorganizan en la disposición de matrices requerida por los kernels de la NPU XDNA2 de los Ryzen AI 300. Los shards restaurados y los ficheros de índice coinciden byte a byte con los paquetes originales, según el autor.

El empaquetado usa el formato `vgf-npu-weights-1`, que almacena los ficheros como vectores de bytes U8 nombrados por ruta relativa dentro de shards safetensors. El desempaquetado restaura la carpeta del modelo preparada para su uso con VigenFlow. Cada carpeta incluye `LICENSE`, `NOTICE` y `SHA256SUMS` junto al índice y los shards. FLUX.2-klein-4B comparte el mismo paquete de pesos para generación texto-a-imagen y edición de imagen.

## Capacidades

- Generación de imagen a partir de texto (pipeline `text-to-image`) con los tres modelos incluidos.
- Edición de imagen con FLUX.2-klein-4B, que usa el mismo paquete de pesos para ambas tareas.
- Ejecución sobre NPU XDNA2 de procesadores AMD Ryzen AI 300 mediante kernels específicos en BFP16.
- Descarga pública y sin gate (no requiere inicio de sesión en Hugging Face) para los tres modelos FLUX y Z-Image-Turbo.
- Preparación automatizada de modelos mediante `prepare_base.exe` con la opción `--only` para seleccionar un modelo concreto o preparar todos los habilitados.
- Compatibilidad con configuración personalizada mediante `packed_repo`, `packed_revision` y `packed_path` en `prepare_models.jsonc`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo en la información disponible.

## Casos de uso

- Generación de imágenes local en equipos con Ryzen AI 300: el paquete permite ejecutar FLUX.1-schnell o Z-Image-Turbo directamente sobre la NPU XDNA2 sin depender de una GPU NVIDIA, útil en portátiles y equipos compactos con ese SoC.
- Prototipado de pipelines texto-a-imagen en entornos AMD: al estar los pesos en BFP16 y en la disposición que esperan los kernels NPU, se evita la conversión manual y se puede integrar en flujos de prueba con VigenFlow v0.2.0-beta.1 o superior.
- Edición de imagen con FLUX.2-klein-4B: al compartir paquete para generación y edición, un mismo despliegue cubre ambas tareas sin duplicar los 8,0 GiB de pesos.
- Despliegue en entornos sin acceso a CUDA: equipos de desarrollo o estaciones de trabajo con Ryzen AI 300 que necesitan generación de imagen offline y no disponen de GPU dedicada.
- Distribución reproducible de pesos: los `SHA256SUMS`, `LICENSE` y `NOTICE` incluidos en cada carpeta permiten verificar integridad y cumplir con las obligaciones de atribución al redistribuir.
- Automatización de preparación de modelos: el script `prepare_base.exe` con `--only` facilita descargar y desempaquetar solo el modelo necesario (por ejemplo, 8,0 GiB para FLUX.2-klein-4B) en lugar de los 69,9 GB completos.
- Evaluación comparativa de modelos de imagen en hardware AMD: al reunir tres modelos en un mismo formato y repositorio, se simplifica la comparación de FLUX.2-klein-4B, FLUX.1-schnell y Z-Image-Turbo bajo las mismas condiciones de ejecución.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- NPU XDNA2 integrada en procesadores AMD Ryzen AI 300 (requisito explícito del formato de pesos).
- Espacio en disco: 69,9 GB para el repositorio completo; 8,0 GiB para FLUX.2-klein-4B, 26,6 GiB para FLUX.1-schnell y 11,6 GiB para Z-Image-Turbo.
- VRAM estimada: no disponible en la información proporcionada; los pesos están preparados para ejecutarse en la NPU, no en GPU.
- GPU recomendadas: no aplica; el paquete está orientado a NPU XDNA2. No se documenta compatibilidad con A100, H100 ni RTX 4090.
- Opciones de despliegue: VigenFlow v0.2.0-beta.1 o versión compatible más reciente, con `prepare_base.exe` para descarga y desempaquetado. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Nota: los archivos no son checkpoints cargables directamente con Diffusers; requieren desempaquetado previo con VigenFlow.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos subyacentes en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. A continuación se resumen las diferencias de formato y disponibilidad entre los paquetes incluidos:

| Aspecto | FLUX.2-klein-4B (NPU) | FLUX.1-schnell (NPU) | Z-Image-Turbo (NPU) |
|---|---|---|---|
| Origen | Black Forest Labs | Black Forest Labs | Tongyi-MAI |
| Tamaño del paquete | 8,0 GiB | 26,6 GiB | 11,6 GiB |
| Tareas | Texto-a-imagen y edición | Texto-a-imagen | Texto-a-imagen |
| Licencia | Apache 2.0 | Apache 2.0 | Apache 2.0 |
| Gate de descarga | No | No | No |
| Formato | vgf-npu-weights-1 (BFP16) | vgf-npu-weights-1 (BFP16) | vgf-npu-weights-1 (BFP16) |

Krea 2 Turbo se aloja en un repositorio separado (`Kelsey1217/Krea-2-Turbo-NPU-BFP16`), con gate de licencia propio y sujeta a la Krea 2 Community License Agreement y a la Krea Acceptable Use Policy; no queda cubierta por la licencia Apache 2.0 de este repositorio.

## Limitaciones y advertencias

- Los pesos no son cargables directamente como checkpoints de Diffusers; es obligatorio desempaquetarlos con VigenFlow antes de usarlos.
- Requieren hardware AMD Ryzen AI 300 con NPU XDNA2; no se documenta funcionamiento en GPU NVIDIA, GPU AMD discretas ni CPU.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en 2026-09-30; no hay evidencia pública de validación por terceros.
- No se documentan sesgos, tasas de alucinación ni limitaciones de idioma de los modelos subyacentes en la información disponible.
- La licencia Apache 2.0 declarada en el repositorio no se aplica a los pesos de Krea 2 Turbo, que tienen su propio acuerdo y política de uso aceptable.
- Al redistribuir los paquetes hay que conservar los ficheros `LICENSE` y `NOTICE` de cada carpeta, que quedan fuera de los shards de pesos.
- La conversión y el empaquetado no sustituyen los términos de los modelos originales; son conversiones independientes y no cuentan con el respaldo oficial de los autores upstream.
- No se aportan datos de latencia, throughput ni calidad de imagen generada, por lo que no se puede garantizar el rendimiento en producción sin pruebas propias.
- El modelo base declarado incluye tres referencias (FLUX.2-klein-4B, FLUX.1-schnell y Z-Image-Turbo) sin detallar qué paquete deriva de cuál en todos los casos.

## Enlaces

- Repositorio principal: https://huggingface.co/Kelsey1217/vigenflow-npu-weights
- Repositorio FLUX.2-klein-4B-NPU-BFP16: https://huggingface.co/Kelsey1217/FLUX.2-klein-4B-NPU-BFP16
- Repositorio FLUX.1-schnell-NPU-BFP16: https://huggingface.co/Kelsey1217/FLUX.1-schnell-NPU-BFP16
- Repositorio Z-Image-Turbo-NPU-BFP16: https://huggingface.co/Kelsey1217/Z-Image-Turbo-NPU-BFP16
- Repositorio Krea-2-Turbo-NPU-BFP16: https://huggingface.co/Kelsey1217/Krea-2-Turbo-NPU-BFP16
- Código y releases de VigenFlow: https://github.com/jia1217/vigenflow
- Releases de VigenFlow: https://github.com/jia1217/vigenflow/releases
- Configuración de ejemplo `prepare_models.jsonc`: https://huggingface.co/Kelsey1217/vigenflow-npu-weights/resolve/main/prepare_models.jsonc?download=true
- Licencia de Krea 2 Turbo: https://huggingface.co/Kelsey1217/Krea-2-Turbo-NPU-BFP16/blob/main/LICENSE.pdf
- Política de uso aceptable de Krea: https://www.krea.ai/krea-2-use-policy
- Notice de Krea 2 Turbo: https://huggingface.co/Kelsey1217/Krea-2-Turbo-NPU-BFP16/blob/main/Notice
- Modelo base Tongyi-MAI/Z-Image-Turbo: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
