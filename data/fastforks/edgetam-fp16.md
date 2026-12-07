# fastforks/edgetam-fp16

## Resumen

edgetam-fp16 es una conversión a float16 del checkpoint EdgeTAM de Meta (Facebook Research), un modelo de segmentación de imágenes con prompts (promptable segmentation) derivado de la familia Segment Anything (SAM). El modelo original se distribuye como un pickle de PyTorch en float32 de 56,1 MB; esta versión lo reempaqueta como un fichero safetensors plano de 46,6 MB en float16, sin reentrenamiento ni cambios en los nombres de las claves, las formas de los tensores ni los tensores enteros.

La relevancia de esta ficha es acotada: no se trata de un modelo nuevo ni de un LLM, sino de una conversión de pesos cuyo único valor añadido es el formato (safetensors en lugar de pickle) y la precisión (float16 en lugar de float32), lo que reduce el tamaño del fichero un 17 % y elimina la necesidad de ejecutar código al cargar los pesos. EdgeTAM, el modelo base, está orientado a la segmentación interactiva de imágenes en entornos con recursos limitados (edge), con una arquitectura basada en un codificador de imagen y un decodificador de máscaras con prompts.

La ficha se centra en lo que la información disponible permite afirmar con rigor: procedencia, proceso de conversión, verificación numérica y licencia. Cualquier dato sobre arquitectura interna, entrenamiento o benchmarks del modelo base no está incluido en la model card y se marca como no disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de segmentación con prompts, familia SAM/EdgeTAM; detalles internos no incluidos en la model card) |
| Parámetros totales | no disponible (el checkpoint ocupa 46,6 MB en float16; no se indica el recuento de parámetros) |
| Parámetros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (no es un modelo de texto; no aplica ventana de contexto de tokens) |
| Tipos de cuantización | float16 (conversión desde float32); 40 de 876 tensores flotantes en float16, el resto se mantiene en float32 |
| Idiomas soportados | no disponible (modelo de visión; no se declaran idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (fichero plano `edgetam-fp16.safetensors`, 46.593.752 bytes, SHA-256 `a194ca2c2d0c561accce5a293b825bb3d71f995ae5eff63b727fb4e28a47dbfd`) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de EdgeTAM ni su proceso de entrenamiento. Lo que sí documenta con detalle es el pipeline de conversión de pesos, que resulta informativo sobre la estructura del checkpoint. El original es un pickle de PyTorch en float32 que se lee con `torch.load(weights_only=True)` (solo tensores y contenedores simples, sin ejecución de código) y se escribe como safetensors plano en float32 mediante `flatten_checkpoint.py`. Posteriormente, `convert_fp16.py` convierte a float16 de forma determinista.

La conversión no es indiscriminada: de los 876 tensores flotantes, solo 40 se convierten a float16. Se mantienen en float32 las estadísticas de normalización, los embeddings de posición y de tokens, los tensores de dimensión 0 y 1, cualquier matriz que float16 alteraría de forma notable (valores absolutos superiores a 65504 o error relativo mayor que 1e-3) y los tensores bajo los prefijos `image_encoder.neck.convs.1.`, `image_encoder.neck.convs.2.`, `image_encoder.neck.convs.3.`, `image_encoder.trunk.`, `mask_downsample.`, `no_mem_embed`, `no_mem_pos_enc`, `no_obj_ptr`, `sam_mask_decoder.`, `sam_prompt_encoder.` y `spatial_perceiver.layers.`, que el runner de fastforks computa en float32 (plegando en una convolución y reempaquetando para un kernel). Los nombres de claves, las formas y los tensores enteros no cambian.

No hay información en la model card sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si el modelo base usó RLHF, DPO u otras técnicas de alineación. Tampoco se documentan innovaciones técnicas del modelo base más allá de su pertenencia a la familia EdgeTAM.

## Capacidades

- Segmentación de imágenes con prompts (promptable segmentation), según la etiqueta `promptable_segmentation` de la model card.
- Carga como safetensors plano con los nombres de claves originales del autor; `load_state_dict` convierte los tensores float16 al dtype del modelo.
- Uso directo dentro de fastforks cuando el modelo se ejecuta en float16 sobre CUDA (entrada `fp16` de la tarjeta).
- Verificación de equivalencia numérica frente al original: los tensores que el runner mantiene (parámetros, buffers, copias de kernel plegadas y reempaquetadas) son idénticos byte a byte en modo portable y en modo kernels.
- No se documentan en la model card capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes, multilingüismo, visión general, audio ni modo de razonamiento.

## Casos de uso

- Segmentación interactiva en el navegador o en dispositivos con recursos limitados: el fichero de 46,6 MB en float16 reduce el peso de descarga y memoria frente al original de 56,1 MB, lo que facilita su inclusión en aplicaciones de edición de imagen que segmentan objetos a partir de puntos o cajas proporcionados por el usuario.
- Integración en pipelines de fastforks sobre CUDA: el modelo se carga directamente en float16 sin pasos de conversión adicionales, lo que simplifica el despliegue en entornos que ya usan este runner.
- Distribución de pesos en formato seguro: al ser safetensors y no un pickle, se puede cargar sin ejecutar código arbitrario, lo que encaja en flujos de aprovisionamiento con requisitos de seguridad estrictos.
- Reproducción de resultados de referencia: la model card documenta que la golden del modelo pasa con este fichero y que la salida es idéntica a la del original, por lo que sirve para validar implementaciones o entornos de ejecución.
- Prototipado de herramientas de anotación de imágenes: la segmentación con prompts permite generar máscaras iniciales que un anotador humano revisa, con un coste de almacenamiento bajo gracias al tamaño reducido del checkpoint.
- Comparación de precisión en producción: al conservar los tensores sensibles en float32 y convertir solo 40 tensores, el modelo permite evaluar el impacto de float16 en la salida de segmentación con un error medio y máximo documentado (`pred_masks`: 0,005384 / 0,01801 en modo portable; 0,005185 / 0,01907 en modo kernels) frente a los límites de 0,03 / 0,15.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye la verificación de equivalencia numérica frente al checkpoint original, que se reproduce a continuación.

| Modo | Este fichero: error medio / máximo | Original: error medio / máximo | Salida de este fichero frente al original | Resultado |
|---|---|---|---|---|
| portable | pred_masks: 0,005384 / 0,01801 (límite 0,03 / 0,15) | pred_masks: 0,005384 / 0,01801 (límite 0,03 / 0,15) | idéntica | PASS |
| kernels | pred_masks: 0,005185 / 0,01907 (límite 0,03 / 0,15) | pred_masks: 0,005185 / 0,01907 (límite 0,03 / 0,15) | idéntica | PASS |

La verificación se realizó el 2026-12-07 en una NVIDIA GeForce RTX 5060 Ti con torch 2.14.1+cu130.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el fichero de pesos ocupa 46,6 MB, por lo que el modelo cabe holgadamente en cualquier GPU con al menos unos pocos cientos de MB libres, pero la model card no detalla el pico de memoria de activaciones.
- GPU recomendadas: la verificación se ejecutó en una NVIDIA GeForce RTX 5060 Ti; no se documentan otras GPU probadas.
- Cabe en GPU de consumo: sí, según la verificación en RTX 5060 Ti; no se especifican otros modelos de consumo.
- Opciones de despliegue: fastforks (modo portable y modo kernels) sobre CUDA en float16; como safetensors plano también se puede cargar con `load_state_dict` en cualquier framework que acepte los nombres de claves del autor.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento, parámetros ni contexto de modelos comparables de la misma categoría, por lo que no es posible establecer una comparativa rigurosa.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base ni del proceso de conversión.
- No se documenta el riesgo de alucinación; en un modelo de segmentación, el equivalente sería la generación de máscaras incorrectas, pero no hay datos al respecto.
- Limitaciones de contexto o idioma: no aplica ventana de contexto de texto; no se declaran idiomas soportados.
- Restricciones de licencia: Apache-2.0, según la declaración del publicador del modelo base ("The EdgeTAM model checkpoints and code are licensed under Apache 2.0"). El texto de `LICENSE` del repositorio es el de la licencia upstream y `NOTICE` describe el cambio. Los derechos de autor permanecen en los autores originales; la conversión a float16 es de los mantenedores de fastforks.
- fastforks no está afiliado a los autores del modelo base.
- La conversión no ha sido reentrenada; cualquier limitación del checkpoint original se hereda.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamaño de repo de 0,0 GB según la API, lo que sugiere que la metadata de tamaño puede no reflejar el fichero real.
- El modelo no está pensado para tareas de texto, razonamiento ni generación; su uso fuera de la segmentación con prompts no está respaldado por la documentación.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/edgetam-fp16
- Checkpoint original (EdgeTAM): https://github.com/facebookresearch/EdgeTAM/raw/7711e012a30a2402c4eaab637bdb00a521302c91/checkpoints/edgetam.pt
- Repositorio EdgeTAM: https://github.com/facebookresearch/EdgeTAM
- Licencia upstream: https://github.com/facebookresearch/EdgeTAM/blob/HEAD/LICENSE
- Repositorio fastforks: https://github.com/kleinicke/fastforks
