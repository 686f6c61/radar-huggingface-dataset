# fastforks/sea-raft-s-fp16

## Resumen

`fastforks/sea-raft-s-fp16` es un checkpoint de inferencia en FP16 del modelo SEA-RAFT (Small) para estimación de flujo óptico, publicado por el usuario fastforks a partir del checkpoint original `MemorySlices/Tartan-C-T-TSKH432x960-S`, que a su vez deriva del trabajo SEA-RAFT de Wang et al. en el Princeton Vision & Learning Lab. No es un modelo de lenguaje: es una red neuronal convolucional especializada en calcular el campo de movimiento aparente entre dos fotogramas consecutivos de vídeo.

El aporte de esta versión no es arquitectónico sino de empaquetado: se han plegado 30 capas BatchNorm en las convoluciones adyacentes y se ha convertido el checkpoint a FP16, manteniendo en FP32 los vectores y determinadas capas sensibles (la primera convolución de flujo, los filtros depthwise y las dos proyecciones combinadas por el runner de kernels). El resultado reduce el peso de 35,60 MB a 18,87 MB sin reentrenamiento.

Su relevancia es práctica: permite ejecutar un estimador de flujo óptico moderno en GPU de consumo con un peso inferior a 20 MB, y el autor documenta una validación bit a bit frente a la ejecución FP16 original en una RTX 5060 Ti. Está pensado para el ecosistema FastForks, no para uso genérico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional para estimación de flujo óptico (SEA-RAFT, variante Small); sin transformer ni MoE |
| Parametros totales | No disponible de forma explícita; el checkpoint pesa 18,87 MB en FP16 (35,60 MB el original) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | FP16 (checkpoint publicado); el original en precisión completa se distribuye por separado |
| Idiomas soportados | No aplica (entrada de imágenes, salida de campo de flujo) |
| Licencia | BSD-3-Clause (script de conversión aparte bajo Apache-2.0) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

SEA-RAFT es una arquitectura de estimación de flujo óptico basada en correlación iterativa con refinamiento, en la línea de RAFT, pero con un diseño orientado a robustez y eficiencia. La variante Small aquí publicada corresponde al checkpoint `Tartan-C-T-TSKH432x960-S`, entrenado sobre el dataset sintético TartanAir (de ahí el prefijo "Tartan-C") con resolución de trabajo 432x960. El modelo recibe un par de imágenes y produce un campo de flujo denso mediante iteraciones de refinamiento.

No hubo reentrenamiento en esta conversión. Las únicas transformaciones son el plegado de 30 capas BatchNorm en las convoluciones precedentes y la conversión a FP16 con preservación selectiva de precisión: se mantienen en FP32 los vectores, la primera convolución de flujo (`update_block.encoder.convf1`), los filtros depthwise y las proyecciones finales de cada bloque de refinamiento (`dwconv`, `final`, `pwconv2`). El `config.json` registra el hash del plegado y los prefijos FP32 exactos. No se incluyen datos de entrenamiento en el repositorio.

## Capacidades

- Estimación densa de flujo óptico entre dos imágenes o fotogramas consecutivos.
- Salida de campo de flujo de alta resolución (hasta 432x960 según el checkpoint base).
- Ejecución en dos modos CUDA documentados: `portable` (106 tensores, 1 llamada de referencia) y `kernels` (100 tensores, 2 llamadas de referencia).
- Inferencia en FP16 con precisión equivalente bit a bit a la ejecución FP16 original según la validación del autor.
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo "thinking", visión generalista ni audio; su única modalidad es visión de bajo nivel (movimiento).

## Casos de uso

- Estimación de movimiento en pipelines de vídeo: dado un par de fotogramas, el modelo devuelve el flujo denso que alimenta tareas posteriores como estabilización, interpolación o seguimiento. Su peso de 18,87 MB lo hace viable en tiempo real en GPU de consumo.
- Estabilización y desentrelazado de vídeo: el campo de flujo permite compensar el movimiento de cámara entre fotogramas; la reducción a FP16 acelera el paso de inferencia sin pérdida de precisión documentada.
- Interpolación de fotogramas (frame interpolation): el flujo entre dos fotogramas consecutivos es la entrada habitual de algoritmos de interpolación; el modelo actúa como estimador previo.
- Odometría visual y robótica ligera: el flujo óptico denso sirve para estimar el movimiento relativo de cámara en drones o robots con GPUs integradas, donde un checkpoint de menos de 20 MB es determinante.
- Análisis de movimiento en vídeo de vigilancia o deporte: cuantificar desplazamientos y trayectorias a partir del flujo, ejecutando el modelo sobre pares de fotogramas en lotes.
- Investigación en visión por computador: como baseline reproducible de SEA-RAFT en FP16, con hashes SHA-256 documentados para verificar la conversión en experimentos comparativos.
- Compresión de modelos de visión: caso de estudio de plegado de BatchNorm y conversión FP16 con preservación selectiva de capas sensibles, replicable con las herramientas de FastForks.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única validación reportada es de equivalencia numérica, no de calidad de flujo:

| Modo | Tensores | Llamadas de referencia | Resultado |
|---|---:|---:|---|
| portable | 106 | 1 | Coincidencia bit a bit con la ejecución FP16 original en RTX 5060 Ti |
| kernels | 100 | 2 | Coincidencia bit a bit con la ejecución FP16 original en RTX 5060 Ti |

No hay métricas de error de flujo (EPE, Fl-all) ni comparativas con otros estimadores en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el peso del checkpoint es de 18,87 MB, por lo que el consumo dominante será el de las activaciones a resolución 432x960, no los parámetros.
- GPU recomendadas: el autor valida en una RTX 5060 Ti (GPU de consumo). No se documentan pruebas en A100, H100 ni otras GPU de centro de datos.
- Cabe en GPU de consumo: sí, con amplio margen en cualquier GPU NVIDIA con soporte CUDA y FP16.
- Opciones de despliegue: el modelo está empaquetado para la librería `fastforks` (campo `library_name: fastforks`) y requiere un loader de FastForks que lea los metadatos de plegado. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. La validación se limita a comprobar igualdad numérica, no a medir rendimiento.
- Dependencias de reproducción: PyTorch 2.14.1+cu130, kernels CUDA y las herramientas fijadas de FastForks (commit `e7538f33`).

## Comparativa con modelos similares

| Modelo | Tipo | Peso | Precisión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fastforks/sea-raft-s-fp16 | SEA-RAFT Small, FP16 plegado | 18,87 MB | FP16 con capas FP32 | BSD-3-Clause | Hugging Face (este repo) |
| MemorySlices/Tartan-C-T-TSKH432x960-S | SEA-RAFT Small original | 35,60 MB | Precisión completa | BSD-3-Clause (según aviso del publicador) | Hugging Face |
| SEA-RAFT original (princeton-vl) | SEA-RAFT, checkpoint de referencia | No disponible | No disponible | BSD-3-Clause | GitHub del Princeton Vision & Learning Lab |

La diferencia principal frente al checkpoint original es el tamaño (casi la mitad) y la precisión reducida con capas sensibles preservadas; frente al repositorio oficial de SEA-RAFT, esta versión está adaptada al runner de FastForks y no es un drop-in para el código original. No se dispone de datos de otros estimadores de flujo óptico (RAFT, FlowFormer, etc.) en la información proporcionada para ampliar la comparativa.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no debe evaluarse ni desplegarse para tareas de texto, razonamiento o generación.
- Requiere un loader de FastForks que interprete los metadatos de plegado; con cargadores genéricos de safetensors el checkpoint puede no cargar correctamente.
- La conversión a FP16 preserva bit a bit el resultado de la ejecución FP16 original, pero no se ha validado frente a la precisión completa del checkpoint original en la información disponible.
- Resolución de trabajo ligada al checkpoint base (432x960); no se documenta comportamiento fuera de ese rango.
- Licencia BSD-3-Clause: permite uso comercial con atribución y sin endoso; el script de conversión incluido usa Apache-2.0, por lo que hay que respetar ambas licencias según el componente.
- El repositorio tiene 0 descargas y 0 likes y fue creado en diciembre de 2026; no hay evidencia de uso en producción ni de mantenimiento continuado.
- No se incluyen datos de entrenamiento ni información sobre sesgos del dataset TartanAir en el repositorio.
- El autor no publica métricas de calidad de flujo (EPE), por lo que la idoneidad para una aplicación concreta debe validarse empíricamente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fastforks/sea-raft-s-fp16
- Checkpoint base: https://huggingface.co/MemorySlices/Tartan-C-T-TSKH432x960-S
- README del checkpoint base: https://huggingface.co/MemorySlices/Tartan-C-T-TSKH432x960-S/blob/de21657a1519e5b14d2a9c10885ec369a8654c05/README.md
- Pesos originales: https://huggingface.co/MemorySlices/Tartan-C-T-TSKH432x960-S/resolve/de21657a1519e5b14d2a9c10885ec369a8654c05/model.safetensors
- Aviso de licencia del publicador: https://raw.githubusercontent.com/princeton-vl/SEA-RAFT/9137517ba24e628442aec097d3afe71d03503b75/LICENSE
- Herramientas de FastForks (commit fijado): https://github.com/kleinicke/fastforks/tree/e7538f3379311b7e96cddcad3e310a16eee72d00/tools
- Repositorio FastForks: https://github.com/kleinicke/fastforks
- Configuración del checkpoint: https://huggingface.co/fastforks/sea-raft-s-fp16/blob/main/config.json
