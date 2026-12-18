# fastforks/sea-raft-m-kitti-fp16

## Resumen

sea-raft-m-kitti-fp16 es una conversión cuantizada en FP16 del checkpoint SEA-RAFT (Tartan-C-T-TSKH-kitti432x960-M), un modelo de estimación de flujo óptico desarrollado por Wang et al. en el Princeton Vision & Learning Lab. El modelo original se ha reempaquetado para el runtime FastForks, plegando 58 capas BatchNorm y manteniendo determinados vectores en FP32 para preservar la precisión numérica.

La conversión reduce el tamaño del archivo de 78,78 MB a 40,43 MB sin reentrenamiento alguno, y está pensada para inferencia en GPU CUDA en FP16. No es un modelo de lenguaje: es un modelo de visión por computador especializado en flujo óptico sobre el conjunto de datos KITTI, con resolución de entrada 432x960.

Su relevancia es acotada: se trata de un artefacto de inferencia derivado, útil para quienes despliegan SEA-RAFT en pipelines de visión con el loader de FastForks y necesitan un checkpoint más ligero que reproduzca bit a bit los resultados del original en FP16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional para estimación de flujo óptico (SEA-RAFT, variante Tartan-C-T-TSKH) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 432x960 píxeles) |
| Tipos de cuantizacion | FP16 (con vectores y capas seleccionadas retenidas en FP32) |
| Idiomas soportados | no aplica (modelo de visión, sin capacidades lingüísticas) |
| Licencia | BSD-3-Clause |
| Formato de pesos | safetensors (40,43 MB; original 78,78 MB) |

## Arquitectura y entrenamiento

El modelo subyacente es SEA-RAFT (Wang et al., Princeton Vision & Learning Lab), una arquitectura de estimación de flujo óptico basada en redes convolucionales con refinamiento iterativo. La variante convertida corresponde al checkpoint Tartan-C-T-TSKH-kitti432x960-M, entrenado sobre KITTI a resolución 432x960. No se dispone de detalles sobre el número de parámetros, la composición del dataset de entrenamiento ni el número de tokens o iteraciones.

La conversión realizada por FastForks no implica reentrenamiento: pliega 58 capas BatchNorm en las convoluciones adyacentes y mantiene en FP32 los vectores, la primera convolución de flujo, los filtros depthwise y las dos proyecciones combinadas por el runner de kernels. El resultado son 162 tensores en modo portable (1 llamada de referencia) y 156 tensores en modo kernels (2 llamadas de referencia). La validación en una RTX 5060 Ti confirma que cada modo CUDA coincide bit a bit con su ejecución original en FP16, incluidos tensores materializados y salidas de referencia.

## Capacidades

- Estimación de flujo óptico denso entre pares de imágenes a resolución 432x960.
- Inferencia en GPU CUDA en precisión FP16 con plegado de BatchNorm.
- Compatibilidad con el runtime FastForks (modos portable y kernels).
- Reproducción determinista bit a bit respecto al checkpoint original en FP16.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni capacidades multilingües.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Estimación de flujo óptico en secuencias de vídeo de conducción: el modelo procesa pares de fotogramas a 432x960 y devuelve el campo de flujo denso, adecuado para análisis de movimiento en escenas de tráfico tipo KITTI.
- Integración en pipelines de odometría visual: el flujo óptico alimenta estimadores de movimiento ego y reconstrucción de trayectoria en vehículos autónomos.
- Seguimiento de objetos en vídeo: el campo de flujo permite propagar puntos de interés o cajas entre fotogramas consecutivos.
- Despliegue en sistemas embebidos con GPU: el checkpoint de 40,43 MB en FP16 reduce el espacio en disco y el ancho de banda de memoria frente al original de 78,78 MB.
- Validación de reproducibilidad en investigación: sirve como referencia bit a bit para comparar implementaciones de SEA-RAFT en FP16.
- Benchmarking de runtimes de inferencia: los modos portable y kernels de FastForks permiten medir el impacto del plegado de BatchNorm y del runner de kernels en latencia y memoria.
- Prototipado de estimación de movimiento en robótica: entrada de bajo coste computacional para tareas de navegación y evitación de obstáculos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La única validación reportada es de equivalencia numérica: en una RTX 5060 Ti, cada modo CUDA coincide bit a bit con su ejecución original en FP16. No se proporcionan métricas de precisión de flujo óptico (EPE, F1-all) ni de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el archivo de pesos ocupa 40,43 MB en FP16, por lo que la huella de memoria es reducida y depende de la resolución de entrada (432x960) y de los tensores intermedios.
- GPU recomendadas: no se especifican; la validación se realizó en una RTX 5060 Ti.
- Compatibilidad con GPU de consumo: sí, cabe holgadamente en cualquier GPU CUDA moderna de consumo, dado el tamaño del checkpoint.
- Opciones de despliegue: runtime FastForks (modos portable y kernels) con PyTorch 2.14.1+cu130 y kernels CUDA. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.
- Requisito adicional: el archivo requiere un loader de FastForks que lea los metadatos de plegado; para precisión completa debe usarse el archivo original.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sea-raft-m-kitti-fp16 (este) | no disponible | 432x960 píxeles | Equivalencia bit a bit con el original en FP16; sin métricas de flujo publicadas | BSD-3-Clause | Hugging Face (16 descargas) |
| MemorySlices/Tartan-C-T-TSKH-kitti432x960-M (original) | no disponible | 432x960 píxeles | Checkpoint de referencia en precisión completa | no disponible en la información | Hugging Face |
| Otras variantes SEA-RAFT | no disponible | no disponible | no disponible | BSD-3-Clause (proyecto SEA-RAFT) | Repositorio princeton-vl/SEA-RAFT |

No se dispone de datos suficientes para comparar con alternativas de flujo óptico como RAFT, FlowFormer o GMFlow más allá de la referencia al proyecto original.

## Limitaciones y advertencias

- Es un artefacto de inferencia derivado, no un modelo entrenado: no incluye datos de entrenamiento ni permite reentrenamiento directo.
- Requiere un loader de FastForks que interprete los metadatos de plegado; otros runtimes no podrán cargarlo correctamente.
- Para precisión completa es necesario usar el checkpoint original; esta versión está orientada a FP16.
- La equivalencia bit a bit solo se ha validado en una RTX 5060 Ti; el comportamiento en otras GPU o versiones de CUDA no está garantizado.
- No dispone de capacidades de lenguaje, razonamiento ni tool calling; no debe emplearse fuera de tareas de visión.
- No se han publicado métricas de precisión de flujo óptico ni de latencia, por lo que no puede evaluarse su rendimiento frente a otras implementaciones sin pruebas propias.
- La licencia BSD-3-Clause permite uso comercial con atribución, pero el aviso del publicador original debe respetarse.
- El modelo está especializado en el dominio KITTI (conducción); su generalización a otros dominios no está documentada.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/sea-raft-m-kitti-fp16
- Modelo base: https://huggingface.co/MemorySlices/Tartan-C-T-TSKH-kitti432x960-M
- Checkpoint original (safetensors): https://huggingface.co/MemorySlices/Tartan-C-T-TSKH-kitti432x960-M/resolve/695dd3938858641b87d85b87d2e478004b4bdbbc/model.safetensors
- README del modelo base: https://huggingface.co/MemorySlices/Tartan-C-T-TSKH-kitti432x960-M/blob/695dd3938858641b87d85b87d2e478004b4bdbbc/README.md
- Aviso de licencia del publicador: https://raw.githubusercontent.com/princeton-vl/SEA-RAFT/9137517ba24e628442aec097d3afe71d03503b75/LICENSE
- Herramientas FastForks (commit fijado): https://github.com/kleinicke/fastforks/tree/e7538f3379311b7e96cddcad3e310a16eee72d00/tools
- Repositorio FastForks: https://github.com/kleinicke/fastforks
- Repositorio SEA-RAFT: https://github.com/princeton-vl/SEA-RAFT
