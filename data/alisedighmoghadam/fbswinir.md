# alisedighmoghadam/FBSwinIR

## Resumen
FBSwinIR es una red de restauracion de imagen a imagen desarrollada por el grupo CISC 867 (Deep Learning) P14 de la Queen's University en el otono de 2026. Su proposito es eliminar artefactos de compresion JPEG en imagenes en escala de grises sin conocer de antemano el factor de calidad (QF) del JPEG, un escenario conocido como "blind JPEG artifact removal". El modelo combina el predictor de calidad y el controlador de FBCNN con un tronco transformer de estilo SwinIR que no aplica downsampling, de modo que cada token corresponde a un pixel y la ventana de atencion puede alinearse con los bloques de 8x8 del JPEG.

Con aproximadamente 1,06 millones de parametros, FBSwinIR es un modelo muy compacto orientado a restauracion, no a generacion. Se publican checkpoints entrenados con ventanas de atencion de 4, 7, 8 y 16 pixeles, con 2-3 semillas por configuracion, lo que permite estudiar el efecto de la alineacion entre la ventana de atencion y la rejilla del JPEG. El modelo recibe un tensor 1x1xHxW en [0, 1] y devuelve la imagen restaurada junto con una estimacion del factor de calidad q = (100 - QF) / 100.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Red de restauracion imagen a imagen con tronco Swin Transformer de resolucion completa (sin downsampling) y acondicionamiento por calidad |
| Parametros totales | Aproximadamente 1,06 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision; entrada de cualquier tamano HxW) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (procesamiento de imagen, no texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoints de PyTorch (repo de 0,5 GB) |

## Arquitectura y entrenamiento
El modelo sigue un diseno hibrido: un predictor de QF y un controlador heredados de FBCNN, y un tronco de 4 grupos residuales Swin con 4 capas Swin cada uno (16 capas en total). La anchura de embedding es 60, con 6 cabezas de atencion de 10 canales cada una y un ratio de MLP de 2. La ventana de atencion w es el unico parametro que cambia entre checkpoints (4, 7, 8 o 16 pixeles). El predictor de QF consta de 4 capas convolucionales con LeakyReLU (64 canales, campo receptivo de 17 pixeles), pooling global promedio, un MLP de dos capas y una sigmoide. La embedding de QF (controlador) es Linear(1->64)-SiLU-Linear(64->64)-SiLU y modula la escala y el desplazamiento de cada LayerNorm de las capas Swin mediante LayerNorm adaptativa.

El flujo completo es: LQ -> conv 3x3 -> 4 grupos residuales Swin -> norm -> conv 3x3 -> suma con la conexion shallow -> conv 3x3 -> suma con la entrada LQ -> imagen restaurada. En paralelo, el predictor de QF produce q, que se inyecta en cada capa Swin. El entrenamiento se realizo con ventanas de 4, 7, 8 y 16 pixeles y 2-3 semillas por configuracion; no se dispone de informacion sobre el numero de tokens, la composicion exacta del dataset ni sobre el uso de RLHF o DPO (no aplica en restauracion de imagen).

## Capacidades
- Eliminacion ciega de artefactos JPEG en imagenes en escala de grises, sin conocer el factor de calidad.
- Estimacion del factor de calidad JPEG (salida q = (100 - QF) / 100) como subproducto del proceso.
- Procesamiento de imagenes de cualquier tamano de entrada (tensor 1x1xHxW en [0, 1]).
- Restauracion a resolucion completa sin downsampling, lo que preserva detalle fino.
- Alineacion de la ventana de atencion con los bloques 8x8 del JPEG (configuracion w = 8).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (no es un modelo de lenguaje).
- No dispone de modo thinking, vision general, audio ni otras modalidades.

## Casos de uso
- Restauracion de archivos historicos digitalizados: digitalizaciones antiguas de periodicos, fotografias o documentos escaneados en escala de grises suelen almacenarse como JPEG con QF bajo; FBSwinIR puede recuperar calidad sin conocer el QF original.
- Limpieza previa en pipelines de OCR: eliminar artefactos de compresion antes de pasar una imagen por un motor de OCR reduce errores de reconocimiento en documentos comprimidos.
- Mejora de imagenes medicas o cientificas comprimidas: imagenes en escala de grises (radiografias, microscopia) almacenadas con JPEG pueden recuperarse antes de analisis cuantitativo, siempre que se valide el impacto en las metricas clinicas.
- Preprocesado para modelos de vision por computador: reducir artefactos de compresion antes de alimentar un detector o segmentador entrenado con imagenes de mayor calidad.
- Archivado y recompresion: restaurar una imagen antes de recomprimirla a mayor calidad evita la acumulacion de artefactos generacionales.
- Investigacion sobre alineacion de ventanas de atencion: los checkpoints con w = 4, 7, 8 y 16 permiten estudiar experimentalmente como la alineacion con la rejilla 8x8 del JPEG afecta a la calidad de restauracion.
- Evaluacion comparativa de metodos de restauracion: el modelo puede servir como baseline compacto (1,06 M de parametros) en estudios de eliminacion de artefactos JPEG.

## Benchmarks y rendimiento
Resultados declarados por el autor para FBSwinIR (w = 8) en tareas de eliminacion de artefactos JPEG. Todos los valores figuran como no verificados en el model-index.

| Dataset | QF | PSNR (dB) | SSIM |
|---|---|---|---|
| Classic5 | 10 | 29,81 | 0,812 |
| Classic5 | 20 | 32,02 | 0,866 |
| Classic5 | 30 | 33,31 | 0,891 |
| Classic5 | 40 | 34,18 | 0,905 |
| LIVE1 (grayscale) | 10 | 29,49 | 0,819 |
| LIVE1 (grayscale) | 20 | 31,88 | 0,884 |
| LIVE1 (grayscale) | 30 | 33,31 | 0,913 |
| LIVE1 (grayscale) | 40 | 34,32 | 0,928 |
| BSD100 (grayscale) | 10 | 28,23 | 0,786 |
| BSD100 (grayscale) | 20 | 30,44 | 0,860 |
| BSD100 (grayscale) | 30 | 31,77 | 0,893 |
| BSD100 (grayscale) | 40 | 32,72 | 0,912 |

No se han publicado en la informacion disponible resultados para las configuraciones w = 4, 7 y 16, ni comparaciones con otros modelos.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; con aproximadamente 1,06 M de parametros el modelo es muy ligero y cabe holgadamente en cualquier GPU consumer, si bien el consumo real depende de la resolucion de la imagen de entrada.
- GPU recomendadas: cualquier GPU con soporte PyTorch; no se requieren A100 ni H100. Una RTX 4090 o incluso GPUs de gama media son suficientes.
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer moderna e incluso en CPU para imagenes de tamano moderado.
- Opciones de despliegue: inferencia directa con PyTorch (el modelo esta definido en `Notebooks/FBSwinIR.ipynb` del repositorio). No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision de este tipo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FBSwinIR | ~1,06 M | Imagen HxW en escala de grises | PSNR 28,23-34,32 dB segun dataset y QF | Apache 2.0 | Hugging Face y GitHub |
| FBCNN | No disponible en la informacion | Imagen en color o gris | No disponible en la informacion | Apache 2.0 (segun la model card de FBSwinIR) | GitHub (jiaxi-jiang/FBCNN) |
| SwinIR | No disponible en la informacion | Imagen | No disponible en la informacion | Apache 2.0 (segun la model card de FBSwinIR) | GitHub (JingyunLiang/SwinIR) |

FBSwinIR se presenta como una variante compacta que sustituye el encoder-decoder convolucional de FBCNN por un tronco Swin sin downsampling, manteniendo el predictor de QF y el controlador. No se dispone de cifras comparativas de FBCNN ni de SwinIR en la informacion proporcionada.

## Limitaciones y advertencias
- El modelo esta disenado exclusivamente para imagenes en escala de grises; no se indica soporte para imagenes en color.
- Los resultados de benchmarks estan declarados por el autor y figuran como no verificados (verified: false).
- No se dispone de informacion sobre sesgos, composicion del dataset de entrenamiento ni posibles artefactos introducidos por la restauracion.
- Riesgo de alucinacion: en restauracion de imagen, el modelo puede generar detalle inexistente al reconstruir texturas; no se han publicado analisis de fidelidad estructural mas alla de PSNR y SSIM.
- No hay informacion sobre el comportamiento con JPEG progresivo, chroma subsampling (no aplica en gris) u otros formatos de compresion.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de cambios.
- El modelo tiene 0 descargas y 0 likes en Hugging Face y procede de un proyecto academico (CISC 867, Queen's University, otono de 2026); no hay evidencia de uso en produccion ni mantenimiento continuado.
- Solo se publican resultados para w = 8; el rendimiento de las demas configuraciones no esta documentado en la informacion disponible.

## Enlaces
- Hugging Face: https://huggingface.co/alisedighmoghadam/FBSwinIR
- Codigo (GitHub): https://github.com/Asal-Hojjati/FBSwinIR
- Release v1.0: https://github.com/Asal-Hojjati/FBSwinIR/tree/v1.0
- FBCNN (modelo base): https://github.com/jiaxi-jiang/FBCNN
- SwinIR (modelo base): https://github.com/JingyunLiang/SwinIR
