# jinzijie-bupt/deixis-pi05-vlabench

## Resumen

Deixis-pi05-vlabench es una política visión-lenguaje-acción (VLA) especializada en robótica, publicada por jinzijie-bupt. Se trata de un ajuste fino de π0.5 sobre el punto de partida VLABench/pi05-primitive-10task, entrenado con 5.000 demostraciones oficiales de VLABench y predicciones cacheadas del puntero Deixis. El modelo ejecuta instrucciones de tarea expresadas en un prompt fijo y sigue puntos (deícticos) detectados en la vista de cámara, en lugar de depender solo del texto: el puntero lee la instrucción y la política sigue los puntos proyectados en la imagen.

El problema que resuelve es la manipulación robótica guiada por referencias deícticas: identificar el objeto y el destino dentro de la escena visual y producir comandos de efector final más acciones de pinza. Es relevante porque aborda instrucciones contrafactuales en las que el texto y la escena no coinciden por completo, un escenario donde, según el propio artículo, otras políticas VLA pierden éxito.

Arquitectura y contexto concretos no están detallados en la información disponible; los metadatos del Hub indican 3.616.757.520 parámetros totales y un repositorio de 7,2 GB en formato safetensors/PyTorch. El ajuste fino actualiza 3,35B parámetros durante 6.000 pasos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política visión-lenguaje-acción (VLA) derivada de π0.5 / PaliGemma; detalles internos no disponibles |
| Parametros totales | 3.616.757.520 (3,35B actualizados en el fine-tuning) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Gemma (Gemma Terms of Use) |
| Formato de pesos | PyTorch / safetensors (tamaño del repo: 7,2 GB) |

## Arquitectura y entrenamiento

El modelo parte de VLABench/pi05-primitive-10task y aplica fine-tuning completo sobre 5.000 demostraciones oficiales de VLABench. El entrenamiento utiliza predicciones cacheadas del puntero Deixis (modelo jinzijie-bupt/deixis-pointer-vlabench) y mantiene visible la segunda cámara. Se actualizan 3,35B parámetros durante 6.000 pasos con AdamW (β = 0,9 / 0,95), recorte de gradiente de 1,0, tamaño de lote efectivo 32, microbatch de 4 y precisión bf16; tras 300 pasos de calentamiento, el learning rate decae de 2,5e-5 al 10 % con una planificación coseno.

La política consume tres cámaras (frontal, segunda y de muñeca) y el estado del robot, produce una secuencia de 10 comandos de efector final y acciones de pinza, y ejecuta los 5 primeros antes de solicitar un nuevo trozo. El prompt fija la categoría de objeto y el destino para cada primitiva; las tareas de condimento y selección de bebida usan solo el punto de recogida. La vista frontal se enmascara alrededor de los puntos y de la pinza, la segunda imagen se conserva real y la imagen de muñeca se muestra en gris hasta que el disco de la pinza solapa el disco del objetivo activo.

## Capacidades

- Generación de comandos robóticos de efector final y acciones de pinza a partir de instrucciones de tarea.
- Condicionamiento por puntos (point-conditioning) sobre la vista de cámara frontal, guiado por el puntero Deixis.
- Manipulación de primitivas en VLABench: recogida, colocación, condimento, selección de bebida y tareas relacionales (cinco primitivas simuladas).
- Consumo de múltiples vistas de cámara (frontal, segunda, muñeca) junto con el estado del robot en marco robot (posición, ángulos de Euler y estado de pinza).
- Seguimiento de instrucciones contrafactuales mediante puntos proyectados.
- No se informa de tool calling, agentes, visión general, audio ni modo de razonamiento adicional.

## Casos de uso

- Evaluación de manipulación en VLABench: ejecutar los cinco primitivos simulados con el prompt y los puntos generados por el puntero, para reproducir las métricas de la tabla de test.
- Investigación sobre seguimiento de instrucciones contrafactuales: usar instrucciones originales y contrafactuales con conjuntos de estados separados para medir el cambio de éxito y la tasa de primera recogida correcta.
- Integración en pipelines de evaluación robótica en simulación: cargar el checkpoint desde Hugging Face CLI y lanzar scripts/eval_vlabench.py con los entornos separados de puntero y política.
- Benchmark comparativo de políticas VLA: comparar π0.5 de Deixis frente a X-VLA en tareas relacionales y contrafactuales usando las mismas condiciones de simulador.
- Base para ajuste fino adicional: partir de este checkpoint (3,35B parámetros actualizables) para nuevas tareas con demostraciones propias y normalización conservada del checkpoint.
- Prototipado de control con troceado de acciones: ejecutar los 5 primeros comandos de cada bloque de 10 y solicitar un nuevo trozo a la frecuencia que requiera la tarea.
- Estudio de condicionamiento por puntos: analizar el efecto de enmascarar la vista frontal alrededor de puntos y pinza, y del gating de la vista de muñeca por solapamiento de discos.

## Benchmarks y rendimiento

Tabla de resultados publicada en la model card (éxito por episodios; la primera tasa es de primera recogida correcta):

| Test | Policy seed 0 | Pooled |
|---|---:|---:|
| Original task | 24/100 (24,0 %) | 62/300 (20,7 %) |
| Counterfactual task | 55/300 (18,3 %) | 129/900 (14,3 %) |
| Correct first grasp, counterfactual | 107/300 (35,7 %) | 242/900 (26,9 %) |

Los conteos son episodios exitosos sobre todos los episodios de cada test, salvo la tasa de primera recogida; el artículo agrega tres semillas de política. Las instrucciones originales y contrafactuales usan conjuntos de estados separados y los errores del simulador cuentan como fallos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 3,35B parámetros actualizables y repo de 7,2 GB en bf16, el orden de magnitud es de varios GB de VRAM, pero no se publica cifra oficial.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible; no se indica compatibilidad con RTX 4090 ni modelos similares.
- Opciones de despliegue: descarga con Hugging Face CLI (hf download) y evaluación mediante el repositorio Deixis (scripts/eval_vlabench.py) con entornos Python separados para puntero y política; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| deixis-pi05-vlabench | 3.616.757.520 | no disponible | Original 24/100 (seed 0); contrafactual 55/300 (seed 0) | Gemma | Hugging Face, 26 descargas |
| VLABench/pi05-primitive-10task (base) | no disponible | no disponible | no disponible (es el punto de partida del fine-tuning) | no disponible | Hugging Face |
| X-VLA | no disponible | no disponible | Mencionado en la card: pierde éxito en instrucciones originales con Deixis; ambos completan menos tareas relacionales | no disponible | no disponible |

## Limitaciones y advertencias

- Los tests cubren solo cinco primitivos simulados de VLABench; no hay validación en robot real en la información disponible.
- Una primera recogida correcta no garantiza el éxito final de la tarea.
- Con Deixis, solo π0.5 completa más tareas contrafactuales en conjunto; X-VLA pierde éxito en las instrucciones originales.
- Ambas políticas completan menos tareas en instrucciones relacionales.
- Los errores del simulador se cuentan como fallos, lo que afecta a las tasas reportadas.
- Licencia Gemma sujeta a los Gemma Terms of Use; revise las restricciones de uso comercial antes de producción.
- El modelo está entrenado en inglés; no se informa de soporte multilingüe.
- Sesgos conocidos y tasa de alucinación no disponibles.
- El rendimiento del artículo agrega tres semillas; el checkpoint publicado corresponde a seed 0.
- Los activos del simulador y las demostraciones robóticas originales se distribuyen por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jinzijie-bupt/deixis-pi05-vlabench
- Modelo puntero Deixis: https://huggingface.co/jinzijie-bupt/deixis-pointer-vlabench
- Modelo base: https://huggingface.co/VLABench/pi05-primitive-10task
- Dataset Deixis: https://huggingface.co/datasets/jinzijie-bupt/Deixis
- Repositorio de código: https://github.com/jinzijie-bupt/Deixis
- Artículo: https://arxiv.org/abs/2612.46275
- Términos de Gemma: https://ai.google.dev/gemma/terms
