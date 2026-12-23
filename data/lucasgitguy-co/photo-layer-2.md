# Lucasgitguy-co/Photo-Layer-2

## Resumen

Photo-Layer-2 es un modelo de segmentación de imágenes orientado a *matting* y descomposición en capas editables, desarrollado por el usuario Lucasgitguy-co. Su función es separar una imagen RGB en capas de primer plano (PNG con canal alfa), una capa de fondo y un documento OpenRaster, de modo que el resultado pueda editarse en herramientas como Krita o GIMP. Se construye sobre el checkpoint de fotografía entrenado con COCO del proyecto original (derivado de `depth-anything/DA3-SMALL`) y añade una rama ligera que estima la transparencia de rótulos, line art y formas sobre fondos casi uniformes.

La relevancia del modelo radica en su enfoque híbrido: reutiliza un modelo de profundidad/segmentación de 224 píxeles para detectar sujetos y completar el fondo, y añade una red de refinado en espacio de imagen entrenada con composiciones RGB de 8 bits y objetivos de alfa recto. El repositorio ocupa 0,1 GB e incluye pesos en safetensors y ONNX, lo que facilita su ejecución en CPU. La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de segmentación/matting derivada de `depth-anything/DA3-SMALL` con rama adicional de refinado en espacio de imagen (generador RGBA antialiasado de Layars-1) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de 224 píxeles para la ruta de fotografía) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos safetensors y ONNX; el modelo auxiliar LaMa se usa en `lama_fp32.onnx`) |
| Idiomas soportados | no disponible (modelo de imagen, sin capacidades lingüísticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento

El modelo combina dos componentes. Por un lado, el checkpoint de fotografía original entrenado con COCO, de 224 píxeles, que aporta la detección de sujetos y la compleción del fondo. Por otro, una rama añadida que emplea el generador RGBA antialiasado de Layars-1 y aprende a partir de composiciones RGB aplanadas de 8 bits con objetivos de alfa recto conocidos. La pérdida mide el error de alfa, el error de alfa ponderado en los bordes y el error de color visible sobre fondo negro y blanco. A diferencia de Layars-1, la proyección del decodificador Ming dependía de características latentes de Ming; Photo-Layer-2 usa el generador y la formulación de pérdida con su propia red de refinado en espacio de imagen.

El entrenamiento local documentado en la model card utilizó 400 pasos de optimizador, seis gráficos nuevos por paso y 20 gráficos de validación separados para seleccionar el checkpoint (se eligió el paso 360). Existe además un flujo de entrenamiento en Modal con una GPU L4 durante hasta una hora, 800 pasos a 168 píxeles, con reanudación mediante volumen persistente y verificación SHA-256 del checkpoint devuelto.

## Capacidades

- Separación de una imagen RGB en capas de primer plano (PNG con alfa), fondo y documento OpenRaster editable.
- *Matting* de sujetos múltiples: la ruta de fotografía basada en COCO puede "pelar" varios sujetos.
- Extracción de una capa combinada de ilustración cuando el perímetro y el fondo son suficientemente uniformes, estimando el color de fondo a partir del borde.
- Cálculo del *matte* gráfico por teselas a la resolución original de la imagen.
- Estimación de transparencia para rótulos, line art y formas sobre fondos casi uniformes.
- Relleno opcional del hueco dejado al levantar un sujeto: por defecto con la estimación de fondo a 224 píxeles, o con LaMa (`--fill lama`) que repinta un recorte de 512 × 512 alrededor del hueco.
- Exportación a Krita/GIMP mediante `layers.ora`.
- No dispone de capacidades de generación de texto, código, matemáticas, tool calling, agentes ni multilingües.

## Casos de uso

- Edición fotográfica no destructiva: separar un sujeto del fondo para recolorear, sustituir o desenfocar el fondo en Krita o GIMP, aprovechando la exportación directa a OpenRaster con capas independientes.
- Diseño gráfico con rótulos y line art: extraer logotipos, tipografías o formas vectoriales rasterizadas sobre fondos planos, donde la rama de refinado reduce el error de alfa en los bordes (MAE de alfa de 0,00928 frente a 0,03377 del checkpoint original).
- Creación de *stickers* y recortes para redes sociales: generar PNG con transparencia limpia a partir de fotos o ilustraciones, con la opción de rellenar el hueco con LaMa para obtener un fondo plausible.
- Preparación de activos para composición: obtener capas separadas de primer plano y fondo que luego se recomponen en pipelines de vídeo o motion graphics.
- Limpieza de fondos en catálogos de producto: cuando el fondo es uniforme, el exportador estima el color de fondo desde el borde y extrae una capa de producto combinada.
- Prototipado de herramientas de edición por capas: el repositorio incluye scripts (`separate.py`, `fill_eval.py`, `check_exports.py`) y evaluación reproducible, útil para integrar la separación en un flujo propio.
- Evaluación de calidad de *matting*: `fill_eval.py` pega un recorte elíptico de otra foto sobre 12 imágenes de COCO val2017 con fondo conocido y puntúa la capa de fondo, sirviendo como banco de pruebas para comparar métodos de relleno.

## Benchmarks y rendimiento

Evaluación de la rama de refinado sobre 64 gráficos adicionales de 224 píxeles (menor es mejor):

| Error | Checkpoint COCO original | Photo-Layer-2 |
|---|---:|---:|
| MAE de alfa | 0,03377 | 0,00928 |
| MAE de alfa ponderado en bordes | 0,27684 | 0,06284 |
| MAE de composición sobre blanco y negro | 0,01709 | 0,00464 |

Comprobación separada a través del exportador con 32 gráficos nuevos y cuatro fotos de darktable de la evaluación del proyecto original:

| Métrica | Original | Photo-Layer-2 |
|---|---:|---:|
| Exportaciones de primer plano (sobre 32 gráficos) | 29 | 32 |
| MAE de alfa exportado | 0,03211 | 0,00672 |
| IoU medio de máscara en las cuatro fotos | 0,53380 | 0,53380 |

Evaluación del relleno del hueco (`fill_eval.py`, 12 fotos de COCO val2017, tiempos en CPU de un MacBook Air M4):

| Hueco | Relleno | MAE | PSNR (dB) | Tiempo por foto |
|---|---|---:|---:|---:|
| Detectado por el modelo (IoU 0,54) | modelo | 0,230 | 11,1 | 0,03 s |
| Detectado por el modelo (IoU 0,54) | LaMa | 0,201 | 12,2 | 1,4 s |
| Contorno real | modelo | 0,228 | 11,2 | no disponible |
| Contorno real | LaMa | 0,155 | 13,9 | no disponible |

Con el contorno real, LaMa fue mejor en las 12 fotos; con el *matte* detectado, en 9 de 12. Los resultados están en `runs/fill/metrics.json`, `runs/local/` y `runs/modal/` del repositorio.

## Requisitos de hardware

- Inferencia en CPU viable: el repositorio documenta ejecución en CPU (MacBook Air M4) y un entrenamiento local en CPU de 400 pasos.
- VRAM estimada para inferencia: no disponible en la información proporcionada; el tamaño del repositorio (0,1 GB) sugiere un modelo pequeño, aunque no se publican cifras de memoria.
- GPU recomendadas: no disponible. El flujo de entrenamiento en Modal usa una GPU L4 durante hasta una hora, 800 pasos a 168 píxeles.
- Cabe en GPU de consumo: no hay datos explícitos, pero el tamaño del repositorio y la ejecución en CPU indican que es viable en hardware modesto.
- Opciones de despliegue: script CLI `separate.py` con pesos locales o descargados de Modal; pesos en safetensors y ONNX; el relleno opcional usa `lama_fp32.onnx` (208 MB) de `Carve/LaMa-ONNX`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión de este tipo).
- Latencia y throughput: 0,03 s por foto con el relleno por defecto y 1,4 s por foto con LaMa, medidos en CPU de un MacBook Air M4 sobre fotos de unos 640 píxeles de ancho.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto/entrada | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Photo-Layer-2 | Segmentación/matting con capas | 224 píxeles (ruta de foto); *matte* gráfico por teselas a resolución original | MAE de alfa 0,00928 en 64 gráficos; IoU 0,53380 en cuatro fotos | Apache-2.0 | Hugging Face, 41 descargas |
| Checkpoint COCO original (proyecto base) | Segmentación de sujetos y compleción de fondo | 224 píxeles | MAE de alfa 0,03377; IoU 0,53380 | no disponible | Referenciado como base del proyecto original |
| LaMa (`Carve/LaMa-ONNX`) | Inpainting (relleno de huecos) | 512 × 512 | MAE 0,201 y PSNR 12,2 dB con *matte* detectado | Apache-2.0 | Hugging Face, usado como complemento opcional |
| `depth-anything/DA3-SMALL` | Modelo de profundidad (base declarada) | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Un gráfico incrustado en una foto con fondo complejo puede agruparse junto con otros sujetos.
- Colores de primer plano y fondo parecidos pueden producir estimaciones de alfa ambiguas.
- El relleno por defecto del hueco se calcula a partir de la estimación de fondo de 224 píxeles, por lo que el hueco se ve borroso a tamaño completo.
- LaMa trabaja siempre a 512 píxeles: un sujeto grande sobre una foto grande (por ejemplo, 1500 píxeles o más de ancho) vuelve más suave que el resto de la imagen.
- Los píxeles del recorte que el *matte* no captura permanecen en ambos rellenos, lo que explica los niveles de error elevados de la evaluación de relleno.
- El banco de pruebas de gráficos usa fondos uniformes y la misma familia de generador que el entrenamiento, por lo que los resultados pueden no generalizar a gráficos con fondos no uniformes.
- Los resultados de relleno se obtuvieron en fotos de unos 640 píxeles de ancho; no hay datos para resoluciones mayores.
- Existe una versión más nueva anunciada en la model card: `Lucasgitguy-co/Photo-Layer-3-TileRefine`.
- No se documentan sesgos, riesgos de alucinación ni restricciones de licencia adicionales más allá de Apache-2.0; la licencia Apache-2.0 permite uso comercial con atribución y aviso de cambios.
- El repositorio tiene muy poca tracción (41 descargas, 0 likes), por lo que el soporte de la comunidad es limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/Photo-Layer-2
- Repositorio GitHub: https://github.com/Gitguy268/photo-layer-2
- Modelo base declarado: https://huggingface.co/depth-anything/DA3-SMALL
- LaMa ONNX (relleno opcional): https://huggingface.co/Carve/LaMa-ONNX
- LaMa (repositorio original): https://github.com/advimman/lama
