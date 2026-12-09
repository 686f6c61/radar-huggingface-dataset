# clickup/migan-onnx

## Resumen

MI-GAN (ONNX pipeline) es una exportación a ONNX del generador de inpainting MI-GAN, desarrollado originalmente por Picsart AI Research y publicado en el paper "MI-GAN: A Simple Baseline for Image Inpainting on Mobile Devices" (ICCV 2023). El repositorio `clickup/migan-onnx` es una copia byte a byte de los ficheros `migan_pipeline_v2.onnx` y `LICENSE` del repositorio original `andraniksargsyan/migan`, mantenida por ClickUp para que la funcionalidad Erase de su Creative Studio no dependa de un repositorio de terceros.

El modelo resuelve la tarea de inpainting de imágenes: recibe una imagen y una máscara que indica las zonas a rellenar, y devuelve la imagen con los huecos completados. La exportación incluye en un único grafo ONNX tanto el recorte alrededor del hueco como la mezcla posterior, de modo que el consumidor solo tiene que pasar la imagen y la máscara. Está pensado para ejecución en dispositivo (on-device), lo que lo hace adecuado para aplicaciones móviles y de escritorio con recursos limitados.

La relevancia de esta ficha es acotada: no es un modelo nuevo ni un fine-tuning, sino un artefacto de distribución de un modelo existente. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamaño de 0.0 GB reportado por la plataforma, aunque el fichero ONNX declarado ocupa 28.079.181 bytes (unos 26,8 MiB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GAN para inpainting (generador MI-GAN), exportado como grafo ONNX único con recorte y mezcla integrados |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible (el fichero distribuido es un ONNX de precisión nativa; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | MIT |
| Formato de pesos | ONNX (`migan_pipeline_v2.onnx`, 28.079.181 bytes, SHA-256 `6f1f3530a1a2324b19752018ce756088b07973cda8d7d890034ace5c8a48c40b`) |

## Arquitectura y entrenamiento

MI-GAN es un generador adversario (GAN) diseñado específicamente para inpainting en dispositivos móviles, con resolución de trabajo de 512 px según la model card. La innovación principal del trabajo original es conseguir calidad de inpainting competitiva con un coste computacional muy reducido, lo que permite ejecución en tiempo real en hardware móvil. El grafo ONNX exportado encapsula el pipeline completo: recibe la imagen (`uint8`, forma 1 × 3 × H × W) y la máscara (`uint8`, forma 1 × 1 × H × W, con 255 en píxeles conservados y 0 en píxeles a rellenar), y devuelve la imagen rellenada al tamaño original de entrada.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens o imágenes, ni sobre si se aplicaron técnicas de refinamiento posteriores (RLHF, DPO u otras), ya que la model card de este repositorio es únicamente una nota de redistribución y no incluye detalles del entrenamiento. El repositorio no modifica los ficheros originales: cualquier nueva exportación se publicaría como una revisión nueva. El exportador y el modelo original son obra de A. Sargsyan, S. Navasardyan, X. Xu y H. Shi.

## Capacidades

- Inpainting de imágenes a 512 px: rellena regiones enmascaradas de una imagen con contenido sintetizado coherente con el contexto.
- Pipeline autocontenido: el grafo ONNX incluye el recorte alrededor del hueco y la mezcla de vuelta, por lo que no requiere preprocesado ni postprocesado externos.
- Entrada y salida en `uint8`: la imagen de salida se devuelve al mismo tamaño que la de entrada.
- Ejecución on-device: diseñado para inferencia en dispositivo (móvil o escritorio) sin dependencia de servidor.
- No soporta tool calling, agentes, razonamiento multi-step ni capacidades multilingües: es un modelo puramente visual de una sola pasada.
- No incluye modo thinking, visión general, audio ni generación de texto.

## Casos de uso

- Función "borrar" en editores creativos: es exactamente el uso para el que ClickUp mantiene este repositorio; el usuario pinta una máscara sobre el objeto a eliminar y el modelo rellena el hueco en el dispositivo, sin enviar la imagen a un servidor.
- Retoque fotográfico en aplicaciones móviles: eliminar objetos no deseados (personas de fondo, cables, marcas) en fotografías de hasta 512 px de resolución de trabajo, con latencia baja gracias al diseño para hardware móvil.
- Limpieza de imágenes de producto para e-commerce: quitar fondos no deseados o elementos accesorios antes de publicar fichas de catálogo, ejecutando el modelo en el propio dispositivo del operador.
- Preprocesado en pipelines de visión por computador: rellenar oclusiones en imágenes antes de pasarlas a un detector o clasificador, usando la máscara para indicar las zonas dañadas.
- Restauración de imágenes escaneadas: eliminar manchas, sellos o artefactos de digitalizaciones marcándolos como máscara, manteniendo el resto de la imagen intacto.
- Edición offline en aplicaciones de escritorio: al ser un ONNX de ~27 MiB, puede empaquetarse dentro de una app de escritorio y ejecutarse con ONNX Runtime sin conexión a internet.
- Prototipado rápido de funciones de inpainting: servir como baseline ligero en investigación o demos antes de invertir en modelos de difusión de mayor coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de este repositorio no incluye métricas (PSNR, FID, SSIM ni latencias) y los resultados de búsqueda web obtenidos no aportan datos del paper original.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con un fichero ONNX de ~27 MiB, el peso del modelo es reducido y el consumo dominante será el de las activaciones a 512 px, que en la práctica cabe en GPUs de gama baja y en hardware móvil.
- GPU recomendadas: no documentadas por el autor; por el diseño on-device del trabajo original, se espera funcionamiento en GPUs integradas, móviles (Adreno, Mali) y GPUs de escritorio modestas.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU consumer con soporte ONNX Runtime (por ejemplo, GTX 1650 o superiores); no hay cifras oficiales de VRAM.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, DirectML, CoreML, NNAPI), y cualquier runtime compatible con ONNX.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Resolución | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MI-GAN (este repositorio) | GAN de inpainting | 512 px | MIT | ONNX en HF | Ligero (~27 MiB), on-device |
| LaMa | GAN de inpainting | Alta resolución | Apache 2.0 (según su repo original) | Pesos en repos públicos | Mayor coste computacional, pensado para servidor |
| Stable Diffusion Inpainting | Modelo de difusión | 512/768 px | CreativeML Open RAIL-M | Pesos en HF | Mucho más pesado, calidad superior en escenas complejas |

No se dispone de datos de benchmarks comparativos en la información proporcionada; la tabla recoge únicamente características generales conocidas de alternativas de la misma categoría.

## Limitaciones y advertencias

- No es un modelo nuevo: es una copia sin modificar de los ficheros de `andraniksargsyan/migan`; los méritos y defectos son los del modelo original.
- Resolución de trabajo limitada a 512 px según la model card; imágenes de mayor tamaño requerirán redimensionado o parcheado externo.
- Riesgo de resultados poco realistas en huecos grandes o en regiones con estructura compleja (texto, caras, patrones repetitivos), habitual en modelos GAN de inpainting.
- No hay información sobre sesgos del dataset de entrenamiento ni sobre su composición demográfica; pueden aparecer sesgos en la síntesis de contenido.
- Licencia MIT: permite uso comercial y modificación, pero se debe conservar el aviso de copyright y atribuir a los autores originales (Sargsyan, Navasardyan, Xu y Shi, ICCV 2023).
- El repositorio declara que los ficheros no cambian; cualquier corrección o nueva exportación se publicará como revisión nueva, lo que exige fijar la revisión en producción.
- El tamaño de repo reportado por la plataforma (0.0 GB) no coincide con el tamaño real del fichero ONNX (~27 MiB); conviene verificar la integridad con el SHA-256 indicado en la model card.
- No apto para tareas de texto, razonamiento ni agentes: cualquier uso en esos dominios está fuera de su ámbito.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/clickup/migan-onnx
- Repositorio original del que se copian los ficheros: https://huggingface.co/andraniksargsyan/migan/tree/406830d0fa60666da0071c342ad2fbc8f30c5c64
- Código original de MI-GAN (Picsart AI Research): https://github.com/Picsart-AI-Research/MI-GAN
- Paper: A. Sargsyan, S. Navasardyan, X. Xu, H. Shi, "MI-GAN: A Simple Baseline for Image Inpainting on Mobile Devices", ICCV 2023 (referenciado en la model card; no se ha localizado URL directa en la búsqueda web).
