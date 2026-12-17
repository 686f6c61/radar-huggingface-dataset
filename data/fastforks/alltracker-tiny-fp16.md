# fastforks/alltracker-tiny-fp16

## Resumen

`fastforks/alltracker-tiny-fp16` es una conversión a precisión mixta del checkpoint `aharley/alltracker` (variante tiny) realizada por el proyecto FastForks el 17 de diciembre de 2026. No es un modelo de lenguaje: AllTracker es un modelo de visión por computador orientado al seguimiento de puntos y objetos en vídeo, desarrollado originalmente por Adam W. Harley y publicado bajo licencia MIT.

La conversión no implica reentrenamiento: se transforma el checkpoint original en FP16 manteniendo en FP32 los vectores y determinados tensores sensibles a la precisión (LayerScale, escalas de proyecciones y time embeddings). El resultado reduce el tamaño del fichero de 25,24 MB a 13,42 MB, lo que facilita la descarga y el almacenamiento sin alterar las salidas numéricas del modelo original en inferencia CUDA FP16.

Su relevancia es acotada pero práctica: permite desplegar la variante tiny de AllTracker en entornos con recursos limitados usando FastForks como runtime, con verificación de equivalencia funcional frente al checkpoint original en una RTX 5060 Ti.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de seguimiento visual (tracking) basado en transformer con bloques de refinamiento y LayerScale; detalles completos no disponibles |
| Parametros totales | No disponible (checkpoint de 25,24 MB en el original, 13,42 MB en FP16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica / no disponible |
| Tipos de cuantizacion | FP16 con tensores seleccionados en FP32 (precisión mixta) |
| Idiomas soportados | No aplica (modelo de visión) |
| Licencia | MIT |
| Formato de pesos | safetensors (`alltracker-tiny-fp16.safetensors`) |

## Arquitectura y entrenamiento

AllTracker es un modelo de seguimiento visual que procesa vídeo para estimar correspondencias y trayectorias de puntos. La arquitectura, según los nombres de tensores que aparecen en el script de conversión, incluye un módulo de time embedding (`time_emb`), bloques de refinamiento (`update_block.refine.*`) con capas de atención (`attn.to_q`) y parámetros LayerScale, además de una etapa de upsampling (`upsample_weight`). El checkpoint tiny contiene 131 tensores en modo portable y 119 en modo kernels.

No hubo entrenamiento adicional durante esta conversión: FastForks transformó el checkpoint original `alltracker_tiny.pth` sin reentrenar. La innovación técnica de esta ficha es la propia conversión: se preservan en FP32 los tensores sensibles a la precisión antes del empaquetado, de modo que los resultados coinciden con el modelo original cargado en CUDA FP16. Los vídeos de entrenamiento quedan excluidos del repositorio.

## Capacidades

- Seguimiento de puntos y objetos en secuencias de vídeo (tarea principal de AllTracker).
- Estimación de correspondencias entre fotogramas.
- Inferencia en CUDA FP16 con precisión numéricamente equivalente al checkpoint original en el mismo modo.
- Dos modos de ejecución en FastForks: `portable` (131 tensores) y `kernels` (119 tensores).
- No dispone de generación de texto, razonamiento, código, matemáticas ni capacidades multilingües.
- No soporta tool calling, function calling ni uso como agente.
- No dispone de modo de razonamiento (thinking) ni capacidades de audio.

## Casos de uso

- Seguimiento de puntos en vídeo para investigación en visión por computador: el modelo puede ejecutarse en una GPU de consumo como la RTX 5060 Ti en FP16, lo que permite prototipar experimentos de tracking sin hardware de datacenter.
- Análisis de movimiento en vídeos cortos: al ocupar 13,42 MB en disco, es viable incluirlo en pipelines ligeros de procesamiento de vídeo donde el almacenamiento y la descarga importan.
- Integración en aplicaciones de FastForks: el runtime selecciona automáticamente este fichero en nuevas descargas para inferencia CUDA FP16, simplificando el despliegue.
- Reproducción de resultados de AllTracker: los tensores y salidas golden coinciden con el checkpoint original en cada modo, por lo que sirve para validar pipelines existentes.
- Entornos con VRAM y ancho de banda limitados: la reducción a la mitad del tamaño del checkpoint facilita cargarlo en equipos modestos.
- Base para conversiones posteriores: el script de conversión documentado (flatten + convert_fp16 con lista explícita de tensores a preservar) sirve como referencia para producir otras variantes de precisión del mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única validación reportada es de equivalencia funcional: en una RTX 5060 Ti, el checkpoint original cargado en CUDA FP16 y esta copia produjeron tensores de runner y salidas golden idénticos en ambos modos (portable: 131 tensores, 1 llamada golden; kernels: 119 tensores, 1 llamada golden).

## Requisitos de hardware

- VRAM estimada: no disponible; el checkpoint pesa 13,42 MB, por lo que la huella de pesos es mínima y el consumo dependerá de las activaciones y del tamaño de los vídeos de entrada.
- GPU recomendadas: RTX 5060 Ti (validada por el autor de la conversión); cualquier GPU NVIDIA con soporte CUDA FP16 debería ser suficiente.
- Cabe en GPU de consumo: sí, con margen amplio dado el tamaño del checkpoint.
- Opciones de despliegue: runtime FastForks (requiere la versión con los cambios de empaquetado de AllTracker); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fastforks/alltracker-tiny-fp16 | No disponible (13,42 MB en disco) | No aplica | Equivalente al original en CUDA FP16 | MIT | Hugging Face, runtime FastForks |
| aharley/alltracker (tiny, original) | No disponible (25,24 MB en disco) | No aplica | Referencia de precisión completa | MIT | Hugging Face |
| Otros modelos de tracking visual | No disponible | No aplica | No disponible | No disponible | No disponible |

No se dispone de datos de otros modelos de tracking comparables en la información proporcionada.

## Limitaciones y advertencias

- Es una conversión de precisión, no un modelo nuevo: hereda todas las limitaciones del AllTracker original.
- La equivalencia numérica solo se ha verificado en una RTX 5060 Ti y en los modos portable y kernels; no hay garantía en otras GPU o versiones de CUDA.
- Requiere una versión de FastForks con los cambios de empaquetado de AllTracker; versiones anteriores no podrán cargar el fichero.
- Los tensores preservados en FP32 (LayerScale, escalas de proyecciones, time embeddings y `upsample_weight.2`) son críticos: una conversión manual sin esa lista puede degradar la precisión.
- Licencia MIT: uso comercial permitido, con obligación de incluir el aviso de copyright del editor original, incluido en el fichero LICENSE del repositorio.
- El repositorio no incluye los vídeos de entrenamiento.
- No hay información sobre sesgos, alucinación o cobertura idiomática porque el modelo no procesa texto.
- El repositorio figura con 0 descargas y 0 likes y tamaño de repo 0,0 GB en los metadatos de Hugging Face, lo que puede indicar que los pesos no están realmente alojados o que los metadatos no están actualizados; conviene verificarlo antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/alltracker-tiny-fp16
- Modelo base: https://huggingface.co/aharley/alltracker
- README del modelo base: https://huggingface.co/aharley/alltracker/blob/c8ba31225828cab9ec512d0627f0f826e641a877/README.md
- Checkpoint original: https://huggingface.co/aharley/alltracker/resolve/c8ba31225828cab9ec512d0627f0f826e641a877/alltracker_tiny.pth
- Licencia original: https://raw.githubusercontent.com/aharley/alltracker/e7553135e7b361590dbccd10e2b274b024f41cd6/LICENSE
- Cambios de empaquetado en FastForks: https://github.com/kleinicke/fastforks/tree/778bab609cecdff90cb76087260830800bfa1d4b/src/fastforks/tracking/models/alltracker
- Herramientas de conversión: https://github.com/kleinicke/fastforks/tree/778bab609cecdff90cb76087260830800bfa1d4b/tools
- config.json: https://huggingface.co/fastforks/alltracker-tiny-fp16/blob/main/config.json
