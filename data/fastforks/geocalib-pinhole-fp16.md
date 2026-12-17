# fastforks/geocalib-pinhole-fp16

## Resumen

`geocalib-pinhole-fp16` es una conversión a FP16 del modelo GeoCalib (variante pinhole) desarrollada originalmente por Veicht et al. en ETH Zurich. GeoCalib es un modelo de visión por computador orientado a la calibración geométrica de cámaras: estima parámetros intrínsecos (distancia focal, punto principal, distorsión) a partir de una o varias imágenes, resolviendo un problema clásico de visión por computador sin necesidad de patrones de calibración.

La ficha corresponde a un checkpoint derivado, no a un modelo entrenado desde cero: FastForks convirtió matrices seleccionadas del checkpoint original a FP16 el 17 de diciembre de 2026 sin reentrenamiento, manteniendo vectores y estadísticas de normalización en precisión completa. El resultado reduce el tamaño de descarga de 116,07 MB a 58,38 MB.

Su relevancia es práctica: permite desplegar GeoCalib en GPUs con soporte CUDA FP16 (validado en una RTX 5060 Ti con salidas bit-idénticas respecto al original), lo que facilita integrar calibración de cámaras en pipelines de fotogrametría, robótica o visión 3D con menor huella de memoria. No es un modelo de lenguaje ni un modelo generativo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de visión para calibración de cámara (variante pinhole de GeoCalib); arquitectura interna detallada no disponible en la información proporcionada |
| Parametros totales | No disponible (el checkpoint ocupa 58,38 MB en FP16; el original 116,07 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | FP16 (matrices seleccionadas); vectores y estadísticas de normalización en precisión completa |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (`geocalib-pinhole-fp16.safetensors`) |

## Arquitectura y entrenamiento

GeoCalib es un modelo de visión por computador diseñado para la calibración geométrica de cámaras, publicado por Veicht et al. (ETH Zurich, 2024). La variante `pinhole` está orientada a cámaras con modelo de proyección pinhole. La información disponible no detalla la arquitectura interna (backbone, cabezas de predicción, mecanismo de optimización), el número de parámetros ni el volumen o composición del dataset de entrenamiento.

El checkpoint aquí descrito no ha sido reentrenado: FastForks aplicó una conversión a FP16 sobre matrices seleccionadas del checkpoint original, conservando tensores del modelo y omitiendo la configuración de entrenamiento. La validación reportada compara ambos ficheros en CUDA FP16 sobre una RTX 5060 Ti, con tensores y salidas de referencia bit-idénticos en dos modos: `portable` (891 tensores, 1 llamada de referencia) y `kernels` (1059 tensores, 2 llamadas de referencia). El SHA-256 esperado del fichero convertido es `0982901a490b82994a36aafdfd550f47dc40aef41a09629bf5acf2c7d3e99a9e`.

## Capacidades

- Calibración geométrica de cámaras con modelo de proyección pinhole a partir de imágenes.
- Estimación de parámetros intrínsecos de cámara (el detalle exacto de parámetros predichos no está disponible en la información proporcionada).
- Inferencia en CUDA FP16 con resultados bit-idénticos al checkpoint original en precisión completa.
- Ejecución mediante la librería `fastforks`, con selección del checkpoint en descargas CUDA FP16.
- No dispone de capacidades de generación de texto, razonamiento lingüístico, código, tool calling, agentes ni multilingüismo, al no ser un modelo de lenguaje.
- No se documentan modos especiales (thinking, visión general, audio) más allá de su función específica de calibración.

## Casos de uso

- Fotogrametría y reconstrucción 3D: estimar los intrínsecos de la cámara antes de ejecutar un pipeline de estructura a partir del movimiento (SfM), evitando el uso de patrones de calibración físicos y reduciendo errores de reproyección.
- Robótica móvil y vehículos autónomos: calibrar cámaras embarcadas en campo a partir de imágenes de escena, con un modelo de 58,38 MB en FP16 que cabe en GPUs de consumo y se integra en pipelines CUDA existentes.
- Procesado de vídeo y fotografía computacional: obtener parámetros de cámara para corrección de distorsión, estabilización o composición multi-vista en herramientas de edición.
- Sistemas de inspección industrial: calibrar cámaras fijas en líneas de producción cuando no es viable colocar una carta de calibración en el campo de visión.
- Investigación en visión por computador: disponer de un checkpoint FP16 ligero para experimentos de calibración con menor consumo de memoria y descarga más rápida que el original.
- Despliegue en dispositivos con GPU de gama media: la validación en RTX 5060 Ti y la reducción de tamaño facilitan ejecutar calibración en estaciones de trabajo modestas o en entornos con ancho de banda limitado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única validación reportada es la equivalencia bit-idéntica entre el checkpoint FP16 y el original en CUDA FP16 sobre una RTX 5060 Ti, en los modos `portable` (891 tensores, 1 llamada de referencia) y `kernels` (1059 tensores, 2 llamadas de referencia).

## Requisitos de hardware

- VRAM estimada: el checkpoint pesa 58,38 MB en FP16; la huella de inferencia completa (activaciones y buffers de ejecución) no está disponible en la información proporcionada.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA FP16; la validación se realizó en una RTX 5060 Ti.
- Cabe en GPU de consumo: sí, dado el tamaño reducido del checkpoint (58,38 MB), aunque el consumo real de memoria depende de la resolución de entrada y del runtime.
- Opciones de despliegue: librería `fastforks` (con selección del checkpoint en descargas CUDA FP16); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a un modelo de visión de este tipo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|
| geocalib-pinhole-fp16 (este) | Calibración de cámara pinhole, FP16 | 58,38 MB | CC-BY-4.0 | Hugging Face (fastforks) |
| geocalib-pinhole (original) | Calibración de cámara pinhole, precisión completa | 116,07 MB | CC-BY-4.0 | GitHub (cvg/GeoCalib, release v1.0) |
| Otras variantes de GeoCalib | Calibración de cámara (otras proyecciones) | No disponible | CC-BY-4.0 | GitHub (cvg/GeoCalib) |

No se dispone de datos de rendimiento ni de especificaciones detalladas de alternativas externas a la familia GeoCalib en la información proporcionada.

## Limitaciones y advertencias

- Modelo específico de calibración de cámara con proyección pinhole; no es válido para modelos de proyección distintos (p. ej., ojo de pez) sin usar la variante correspondiente.
- La conversión a FP16 se aplicó solo a matrices seleccionadas; vectores y estadísticas de normalización permanecen en precisión completa, por lo que no es un FP16 puro y el comportamiento puede depender del runtime.
- La equivalencia bit-idéntica se validó únicamente en CUDA FP16 sobre una RTX 5060 Ti; no hay garantía documentada en otras GPU, precisiones o backends.
- El checkpoint omite la configuración de entrenamiento; para reproducir el entrenamiento o inspeccionar hiperparámetros hay que acudir al repositorio original.
- Licencia CC-BY-4.0: permite uso comercial con atribución obligatoria a Veicht et al. (ETH Zurich) y a la conversión de FastForks; las herramientas de conversión se distribuyen bajo Apache-2.0.
- No se documentan sesgos, tasas de alucinación ni limitaciones de idioma porque no es un modelo de lenguaje; las limitaciones relevantes son las propias de la calibración geométrica (condiciones de imagen, textura de escena, número de vistas).
- Riesgo de error en la estimación de intrínsecos en escenas sin estructura o con movimiento degenerado; no se proporcionan métricas de error en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/geocalib-pinhole-fp16
- Repositorio original GeoCalib (GitHub): https://github.com/cvg/GeoCalib
- Pesos originales (release v1.0): https://github.com/cvg/GeoCalib/releases/download/v1.0/geocalib-pinhole.tar
- README del publicador original: https://github.com/cvg/GeoCalib/blob/1dedb29f94fc11b896c5f572005978aeebccd67f/README.md
- Herramientas de conversión FastForks: https://github.com/kleinicke/fastforks/tree/6cb690499c064d364eb69d770a6292524fb94952/tools
