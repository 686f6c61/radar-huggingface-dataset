# adamdelman/visions-analysis-onnx

## Resumen

`adamdelman/visions-analysis-onnx` es un repositorio de 0,3 GB publicado por el usuario adamdelman que agrupa dos redes neuronales de análisis de audio convertidas al formato ONNX. Concretamente contiene `beat-this-small0.onnx`, una exportación del modelo Beat This! `small0` del Institute of Computational Perception de la Universidad Johannes Kepler de Linz (JKU), orientado a la detección de pulso y tempo en música, y `panns-cnn14.onnx`, una exportación del modelo PANNs CNN14 (Cnn14_mAP=0.431) de Qiuqiang Kong et al., diseñado para reconocimiento de patrones de audio.

El objetivo declarado por el autor es permitir el análisis musical en máquinas sin PyTorch, es decir, ofrecer inferencia mediante el runtime de ONNX como única dependencia. No se trata de un modelo generativo ni de lenguaje: son dos modelos discriminativos de audio que producen salidas especializadas (estimación de beats y embeddings de audio, respectivamente). El repositorio no aporta información sobre parámetros, contexto, idiomas ni benchmarks propios.

La relevancia de esta ficha es limitada: se trata de un repositorio con 0 descargas y 0 likes, creado y actualizado el 2026-12-26, y las modificaciones respecto a los modelos originales son únicamente conversiones de formato. Quien necesite los modelos de referencia probablemente prefiera los checkpoints y repositorios originales de los autores, que sí documentan entrenamiento y evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes neuronales de audio exportadas a ONNX (Beat This! `small0` y PANNs CNN14); no se detalla la arquitectura interna en la model card |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; modelos de audio sin contexto textual) |
| Tipos de cuantizacion | no disponible (solo se indica que los ficheros son ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no aplica; modelos de audio) |
| Licencia | `mit-and-cc-by-4.0` (MIT para Beat This!; CC BY 4.0 para PANNs CNN14); el campo de licencia del repo figura como `other` con las dos licencias en LICENSE.txt |
| Formato de pesos | ONNX (un grafo por modelo; `panns-cnn14.onnx` recibe el espectrograma de potencia y devuelve solo el embedding) |

## Arquitectura y entrenamiento

La model card describe dos redes independientes exportadas a ONNX. `beat-this-small0.onnx` corresponde a Beat This! `small0`, desarrollado por el Institute of Computational Perception (JKU Linz, Austria) y con licencia MIT; el cambio realizado por el autor del repositorio es la conversión del checkpoint publicado a ONNX. `panns-cnn14.onnx` corresponde a PANNs CNN14 (`Cnn14_mAP=0.431`) de Qiuqiang Kong, Yin Cao, Turab Iqbal, Yuxuan Wang, Wenwu Wang y Mark D. Plumbley, publicado bajo CC BY 4.0; en este caso la conversión a ONNX también modifica la interfaz del grafo, que recibe el espectrograma de potencia (la STFT la debe calcular quien invoca el modelo) y devuelve únicamente el embedding.

No se proporcionan datos sobre número de capas, dimensiones internas, número de parámetros, volumen ni composición del dataset de entrenamiento, tokens procesados, ni sobre si los modelos originales emplearon técnicas de ajuste como RLHF o DPO (lo cual es poco relevante en modelos discriminativos de audio de este tipo). Tampoco se documenta ninguna innovación técnica adicional ni detalles sobre la decodificación de beats.

## Capacidades

- Detección de beats y estimación de tempo en música mediante `beat-this-small0.onnx` (modelo Beat This! `small0`).
- Extracción de embeddings de audio mediante `panns-cnn14.onnx`, entrenado para reconocimiento de patrones de audio (tagging de eventos sonoros, según el trabajo original).
- Inferencia mediante runtime ONNX sin necesidad de PyTorch.
- Requiere preprocesamiento externo en el caso de PANNs CNN14: el caller debe calcular la STFT y entregar el espectrograma de potencia al grafo.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Detección de tempo y beats para herramientas de DJ y producción musical: el modelo Beat This! exportado a ONNX puede integrarse en aplicaciones de alineación de pistas sin cargar PyTorch, reduciendo el tamaño de la dependencia.
- Segmentación rítmica en pipelines de análisis musical por lotes: al ejecutarse en runtime ONNX, encaja en entornos de servidor con restricciones de memoria o sin GPU donde no conviene desplegar el stack completo de PyTorch.
- Tagging de audio y clasificación de eventos sonoros: PANNs CNN14 es el modelo de referencia para etiquetado de audio y puede usarse como extractor de embeddings en un clasificador propio.
- Construcción de índices de similitud musical: los embeddings de PANNs CNN14 permiten agrupar o buscar pistas por similitud acústica en un motor de búsqueda vectorial.
- Investigación en procesamiento de audio en entornos ligeros (por ejemplo, navegador o dispositivos embebidos) gracias a ONNX Runtime.
- Integración en aplicaciones de escritorio o móviles mediante ONNX Runtime, evitando la huella de PyTorch en el paquete final.
- Evaluación comparativa de embeddings de audio en tareas de recuperación o clustering.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Únicamente la model card menciona `Cnn14_mAP=0.431` en la denominación del modelo PANNs CNN14, que corresponde al mAP reportado por los autores originales; no se aportan cifras de evaluación propias del repositorio.

## Requisitos de hardware

- Tamaño total del repositorio: 0,3 GB, que incluye los dos grafos ONNX; el modelo individual no se detalla, pero ambos caben holgadamente en GPUs de consumo.
- VRAM: no disponible. Con un repositorio de 0,3 GB en total, la huella de inferencia será previsiblemente de cientos de MB en fp32, aunque no se ha verificado.
- GPU recomendadas: no disponibles; por el tamaño del paquete, cualquier GPU con al menos 1-2 GB de VRAM disponible debería poder ejecutarlos, aunque no se documenta.
- Compatibilidad con GPU de consumo: previsiblemente sí (RTX 3060, RTX 4090, etc.), pero no confirmado en la model card.
- Opciones de despliegue: ONNX Runtime (CPU y GPU según proveedor); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelos de audio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `adamdelman/visions-analysis-onnx` (Beat This! + PANNs CNN14) | Detección de beats y embeddings de audio | no disponible | no aplica | MIT + CC BY 4.0 | Repositorio en HF, 0 descargas |
| Beat This! (CPJKU, original) | Detección de beats | no disponible | no aplica | MIT | GitHub del proyecto |
| PANNs CNN14 (original) | Tagging de audio / embeddings | no disponible | no aplica | CC BY 4.0 | Checkpoints publicados por los autores |
| Modelos comparables adicionales | — | — | — | — | no disponible |

Los modelos comparables directos son los propios modelos originales de los que derivan los grafos ONNX de este repositorio; este paquete ofrece la ventaja de no depender de PyTorch a costa de una documentación mínima y de estar disponible en un único lugar con escasa trazabilidad.

## Limitaciones y advertencias

- Repositorio con 0 descargas y 0 likes, creado y actualizado el mismo día 2026-12-26: no hay evidencia de uso ni de validación de la conversión a ONNX.
- La model card no documenta los parámetros reales de los grafos ONNX (dimensiones, número de parámetros, rendimiento de la conversión) ni las equivalencias numéricas frente a los checkpoints originales.
- El modelo PANNs CNN14 exportado exige que el usuario calcule la STFT y entregue el espectrograma de potencia; cualquier error en este preprocesamiento afecta directamente al resultado. La ventana y normalización esperadas no se documentan en la model card.
- El modelo Beat This! exportado no especifica el formato de salida (probabilidades por frame, activaciones, resolución temporal) ni la configuración recomendada del decodificador de beats.
- Licencias distintas por componente: el uso combinado debe cumplir simultáneamente la MIT (Beat This!) y la CC BY 4.0 (PANNs CNN14), y está obligado a mantenerse la atribución a los autores originales.
- Riesgo de resultados degradados si la conversión a ONNX introduce discrepancias numéricas; no se aportan métricas comparativas contra los originales.
- No hay información sobre idiomas, señales soportadas (frecuencia de muestreo, duración máxima) ni limitaciones conocidas de entrada.
- Para producción, conviene descargar los checkpoints y repositorios oficiales de los autores y, en todo caso, validar el ONNX exportado frente al original antes de utilizarlo.
- El repositorio está alojado bajo la cuenta de un usuario individual (`adamdelman`); no hay evidencia de mantenimiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/adamdelman/visions-analysis-onnx
- Licencias del repositorio: https://huggingface.co/adamdelman/visions-analysis-onnx/blob/main/LICENSE.txt
- Repositorio original de Beat This! (CPJKU, JKU Linz): https://github.com/CPJKU/beat_this
- Paper y checkpoints originales de PANNs: https://doi.org/10.5281/zenodo.3987831
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
