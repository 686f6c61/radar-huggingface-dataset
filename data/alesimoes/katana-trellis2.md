# alesimoes/katana-trellis2

## Resumen

`katana-trellis2` es un conjunto de conversiones a formato GGUF de los modelos de generación 3D a partir de una imagen de Microsoft (TRELLIS.2-4B y la parte de decodificador de estructura de TRELLIS-image-large), publicadas por alesimoes para su uso con **katana**, un motor de inferencia escrito desde cero en C. El pipeline recibe una fotografía y devuelve un objeto 3D texturizado en formato GLB, cubriendo las fases de flujo de estructura, flujo de forma, flujo de material y sus respectivos decodificadores.

El repo ocupa 9,8 GB y declara 474.231.463 parámetros de pesos completos en los metadatos del Hub, correspondientes al conjunto de ficheros del modo 512 (no incluye los dos modelos de flujo del modo 1024 ni los encoders del repositorio original). No hay reentrenamiento ni cuantización por debajo de 16 bits: los tensores grandes mantienen BF16 en los modelos de flujo y F16 en los decodificadores, y los pequeños se almacenan en F32.

Su relevancia es acotada pero concreta: permite ejecutar localmente una cadena image-to-3D completa desde un runtime mínimo en C, sin depender de PyTorch, aunque los nombres y layouts de tensores son propios de katana y no son portables a otras herramientas. El repo tiene 0 descargas y 0 likes en el momento de la consulta y se publicó el 29 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de modelos de flujo (DiT de ~1,3B) para estructura, forma y material, más decodificadores de estructura (Conv3D 16l8), forma y textura; generación de objetos 3D en GLB a partir de imagen |
| Parametros totales | 474.231.463 (metadatos del Hub, suma de los ficheros del modo 512) |
| Parametros activos | no disponible (no es un MoE) |
| Longitud de contexto | no disponible (modelo image-to-3D, no de texto) |
| Tipos de cuantizacion | BF16 en los modelos de flujo, F16 en los decodificadores, F32 en tensores pequeños; no hay cuantización por debajo de 16 bits |
| Idiomas soportados | no disponible (la tarea no implica idioma) |
| Licencia | MIT |
| Formato de pesos | GGUF (6 ficheros), con nombres y layouts específicos de katana |

Ficheros incluidos (modo 512):

| Fichero | Funcion | Origen |
|---|---|---|
| `ss_flow_img_dit_1_3B_64_bf16.gguf` | Flujo de estructura (transformer) | `microsoft/TRELLIS.2-4B` |
| `ss_dec_conv3d_16l8_fp16.gguf` | Decodificador de estructura | `microsoft/TRELLIS-image-large` |
| `slat_flow_img2shape_dit_1_3B_512_bf16.gguf` | Flujo imagen→forma, 512 | `microsoft/TRELLIS.2-4B` |
| `shape_dec_next_dc_f16c32_fp16.gguf` | Decodificador de forma | `microsoft/TRELLIS.2-4B` |
| `slat_flow_imgshape2tex_dit_1_3B_512_bf16.gguf` | Flujo imagen+forma→material, 512 | `microsoft/TRELLIS.2-4B` |
| `tex_dec_next_dc_f16c32_fp16.gguf` | Decodificador de material | `microsoft/TRELLIS.2-4B` |

## Arquitectura y entrenamiento

La cadena se organiza en tres etapas de difusión/flujo con transformers DiT de aproximadamente 1,3B de parámetros cada uno (`_1_3B_` en los nombres), más una etapa de decodificación por rama: estructura (decodificador conv3D de 16 niveles), forma y textura (decodificadores `next_dc` a F16 con acumulación F32). El trabajo original de TRELLIS.2 introduce latentes estructurados y compactos para generación 3D ("Native and Compact Structured Latents for 3D Generation", arXiv 2512.14692); el decodificador de estructura procede de TRELLIS-image-large (arXiv 2412.01506).

Estos ficheros son **únicamente conversiones de formato**: no se ha reentrenado ni hecho fine-tuning, y no hay información en la model card sobre datos de entrenamiento, número de tokens o procesos de RLHF/DPO del modelo original. El encoder de imagen vive en un modelo separado con su propia licencia, `alesimoes/katana-dinov3`. La conversión se verificó generando objetos y revisándolos visualmente, no comparando tensor a tensor contra la implementación original.

## Capacidades

- Generación de objetos 3D texturizados (GLB) a partir de una fotografía en una sola ejecución (`katana trellis generate`).
- Pipeline completo en modo 512: estructura, forma y material/textura.
- Entrada de imagen con transparencia o fondo plano (requisito explícito de la model card).
- Extracción de características de imagen mediante el modelo auxiliar katana-dinov3.
- Ejecución en un runtime en C (katana) sin PyTorch ni dependencias Python.
- Verificación de integridad: katana comprueba tamaño y sha256 de cada fichero contra su catálogo interno.
- No soporta tool calling, agentes ni razonamiento multi-paso: no es un modelo de lenguaje.
- Modo 1024 no disponible en este repo (solo estan los dos modelos de flujo del modo 512); los encoders del repositorio original tampoco están incluidos.

## Casos de uso

- Generación de assets 3D para prototipado de videojuegos: a partir de una foto de referencia de un objeto (un barril, una silla, una pieza mecánica) se obtiene un GLB texturizado que se importa directamente en Unity, Unreal o Blender, evitando modelado manual para bloques preliminares.
- Catálogos de comercio electrónico en 3D: fotografiar productos sobre fondo plano y generar vistas 3D para visores web, usando el modo 512 para mantener tamaño de asset manejable.
- Pipelines de diseño de producto e impresión 3D: obtener una malla inicial a partir de una foto para iterar sobre escalado y acabado antes de pasar a CAD o laminado.
- Prototipado rápido de escenas en realidad aumentada: generar modelos ligeros (512) para anclar visualizaciones en apps AR sin depender de servicios en la nube, gracias a que la inferencia corre local en C.
- Automatización de digitalización de patrimonio o muestras físicas: fotografiar piezas pequeñas con transparencia o fondo neutro y producir un GLB de referencia como documentación.
- Evaluación y benchmarking de motores de inferencia: el repo sirve para medir rendimiento de katana frente a implementaciones PyTorch del pipeline original de TRELLIS.2, ya que los ficheros están pensados para ese runtime y su catalogación incluye verificación por hash.
- Integración embebida en herramientas de escritorio: al ser un motor en C con ficheros GGUF de tamaños definidos, es viable distribuir la generación 3D dentro de una aplicación nativa sin stack Python.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card solo indica que la conversión se validó generando objetos y revisándolos visualmente. No hay datos de latencia, throughput, PSNR, Chamfer distance ni comparativas numéricas con la implementación original.

## Requisitos de hardware

- Tamaño del repo: 9,8 GB en disco para los seis ficheros GGUF del modo 512 (más el modelo auxiliar katana-dinov3, que se descarga aparte).
- Parámetros totales declarados: 474.231.463, en BF16/F16/F32; el modelo base se denomina TRELLIS.2-4B, por lo que la huella en VRAM del pipeline completo debe presupuestarse por encima de los 9,8 GB de ficheros si se cargan todos los pesos a la vez.
- VRAM estimada para inferencia: no disponible como cifra oficial; con pesos a 16 bits habría que contar al menos ~1 GB por DiT de 1,3B más los decodificadores y activaciones, y el conjunto completo de ficheros ronda 9,8 GB en disco.
- GPU recomendadas: no disponibles en la información proporcionada; el autor no publica requisitos de GPU ni lista de hardware validado.
- Cabe en GPU de consumo: no disponible (no se especifica); el autor no confirma compatibilidad con modelos concretos como RTX 4090.
- Opciones de despliegue: **exclusivamente katana** (motor en C del mismo autor, [github.com/alesimoes/katana](https://github.com/alesimoes/katana)); los ficheros son GGUF pero con nombres y layouts propios de katana, por lo que no se espera que carguen en llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput estimados: no disponibles.
- Flujo de uso documentado: `katana pull trellis2`, `katana pull dinov3` y `katana trellis generate photo.png out/object --mode 512`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alesimoes/katana-trellis2 (modo 512) | 474.231.463 (metadatos Hub) | no aplica (image-to-3D) | sin benchmarks publicados | MIT | GGUF solo para katana |
| microsoft/TRELLIS.2-4B | ~4B en el nombre del modelo; desglose no disponible | no aplica (image-to-3D) | sin datos en la informacion disponible | MIT | pesos originales, requiere stack Python |
| microsoft/TRELLIS-image-large | no disponible | no aplica (image-to-3D) | sin datos en la informacion disponible | MIT | pesos originales |
| alesimoes/katana-dinov3 | no disponible | no aplica (encoder de imagen) | sin datos en la informacion disponible | licencia propia del repo | GGUF para katana |

La diferencia relevante frente a los originales de Microsoft no es de calidad sino de formato y runtime: katana-trellis2 empaqueta en GGUF los pesos del modo 512 con tensores remapeados para un motor en C, mientras que TRELLIS.2-4B y TRELLIS-image-large se distribuyen para su implementación de referencia. No hay datos comparativos de calidad de generación entre ambas rutas.

## Limitaciones y advertencias

- **No portabilidad del formato**: los ficheros son GGUF, pero los nombres y layouts de tensores siguen a katana; no deben esperarse cargables en otras herramientas. Esto limita el uso compartido y el mantenimiento comunitario.
- **Conversión verificada solo visualmente**: la model card reconoce que la validación consistió en generar objetos y mirarlos, no en comparar numéricamente tensor a tensor contra la implementación original. Puede haber discrepancias menores de calidad frente a los pesos de Microsoft.
- **Cobertura incompleta del pipeline**: solo está el modo 512; faltan los dos modelos de flujo del modo 1024 y los encoders del repositorio original. No hay encoders propios: la extracción de imagen depende de katana-dinov3, con licencia separada.
- **Restricción de entrada**: la foto debe tener transparencia o un fondo plano; las imágenes con fondos complejos no están contempladas en la documentación.
- **Sin datos de benchmarking**: no hay cifras de calidad geométrica ni textural, latencia ni requisitos de GPU; cualquier decisión de producción basada en rendimiento es a ciegas.
- **Licencia del upstream distinta del base_model declarado**: aunque el campo `base_model` cita `microsoft/TRELLIS-image-large`, el README aclara que de ese modelo solo se usa el decodificador de estructura; conviene revisar el `LICENSE` incluido en el repo para el término y la atribución exactos.
- **Andamiaje mínimo**: 0 descargas y 0 likes, fecha de publicación 29-12-2026 (creado y actualizado el mismo día), sin pruebas comunitarias independientes.
- **Sesgos**: no hay información sobre sesgos en los modelos upstream en la documentación proporcionada; al ser un modelo image-to-3D, el riesgo de sesgo se traslada a la reconstrucción de objetos (escalas y categorías frecuentes en los datos de entrenamiento originales, no disponibles aquí).
- **Alucinación geométrica**: en la etapa de flujo, el modelo puede producir geometría plausible pero incorrecta respecto de la foto; no hay métricas publicadas para cuantificarlo.

## Enlaces

- Repo de modelos en Hugging Face: https://huggingface.co/alesimoes/katana-trellis2
- Modelo auxiliar (encoder de imagen): https://huggingface.co/alesimoes/katana-dinov3
- Motor de inferencia katana: https://github.com/alesimoes/katana
- Modelo base upstream: https://huggingface.co/microsoft/TRELLIS.2-4B
- Paper TRELLIS.2 (Native and Compact Structured Latents for 3D Generation): https://arxiv.org/abs/2512.14692
- Paper TRELLIS (arXiv 2412.01506): https://arxiv.org/abs/2412.01506
- Repo base de TRELLIS-image-large: https://huggingface.co/microsoft/TRELLIS-image-large
