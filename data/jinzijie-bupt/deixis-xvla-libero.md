# jinzijie-bupt/deixis-xvla-libero

## Resumen

Deixis X-VLA Libero es una política visión-lenguaje-acción (VLA) de robótica desarrollada por jinzijie-bupt, afinada a partir de 2toINF/X-VLA-Libero. Resuelve un problema concreto: seguir instrucciones de manipulación que dependen de un objeto señalado ("pick up the object and place it in the basket") en lugar de depender de la instrucción de texto completa. Para ello se apoya en un "pointer" externo que marca puntos en la imagen de cámara y condiciona la política sobre esas coordenadas.

El modelo tiene 879.738.545 parámetros (~0,9B) en formato safetensors y se distribuye bajo licencia Apache-2.0. Su salida es una secuencia de comandos del efector final y acciones de la pinza, orientada al benchmark LIBERO (entornos simulados de manipulación robótica). Es relevante ahora porque propone un esquema de condicionamiento por puntos (point-conditioning) que reduce la dependencia del modelo respecto a la instrucción en lenguaje natural y evalúa escenarios contrafactuales (CF-Spatial, CF-Object, negación).

La ficha se centra en el modelo de política; el pipeline completo requiere además el pointer (`deixis-pointer-base` o `deixis-pointer-negation`) y las dependencias de X-VLA y LIBERO del repositorio del proyecto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Visión-lenguaje-acción (X-VLA) con condicionamiento por puntos; no disponible el detalle de bloques |
| Parámetros totales | 879.738.545 (~0,9B) |
| Parámetros activos | No disponible (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (el entrenamiento usa bf16 con pesos maestros en fp32) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 3,5 GB, librería pytorch, `custom_code`) |

## Arquitectura y entrenamiento

El modelo es una política X-VLA afinada completamente (full fine-tuning) desde 2toINF/X-VLA-Libero. Recibe imágenes RGB de cámara frontal y de muñeca, junto con el estado del robot, y produce comandos del efector final y acciones de pinza. La innovación clave es el condicionamiento por puntos: antes de cada "chunk" de acciones se consulta un punto de recogida hasta el cierre de la pinza y después un punto de colocación; la imagen frontal se centra en ese punto sobre un lienzo gris del doble de ancho, y mediante calibración y profundidad local se expresan el estado horizontal y las coordenadas de acción de forma relativa al punto (la altura permanece absoluta). La cabecera de la política recibe características adicionales del centro de la imagen y de su contenido visual. El prompt es fijo: `pick up the object and place it in the basket`.

El entrenamiento parte de 2toINF/X-VLA-Libero y usa LIBERO-Spatial, LIBERO-Object, un subconjunto de LIBERO-90 y escenas relacionales de cuencos de LIBERO-90, con pesos de muestreo 0,32, 0,24, 0,15 y 0,12 respectivamente. Se usan predicciones de pointer en caché; la mitad de los acercamientos se deforman hasta 12 cm y el entrenador enmascara la vista de muñeca para desplazamientos de al menos 2 cm. El ajuste actualiza 0,9B de parámetros durante 3.000 pasos con AdamW (β = (0,9; 0,95)), recorte de gradiente en 1,0 y tamaño de lote efectivo 32. Tras 300 pasos de calentamiento, la tasa de aprendizaje decae de 1e-4 al 10% de ese valor con un calendario coseno; se acumulan dos lotes de 16, la columna vertebral visión-lenguaje usa 0,1 veces la tasa pico y el cálculo se hace en bf16 con pesos maestros en fp32.

## Capacidades

- Generación de comandos de manipulación (efector final y pinza) condicionada por puntos marcados en la imagen.
- Seguimiento de instrucciones contrafactuales: las pruebas CF-Spatial y CF-Object sustituyen el objeto objetivo.
- Manejo de negación mediante el pointer de negación (`deixis-pointer-negation`).
- Integración con las cámaras frontal y de muñeca y con el estado del robot.
- Transformación a coordenadas relativas al punto (calibración + profundidad local) y restauración a coordenadas del mundo.
- Prompt en inglés fijo; no se documentan capacidades multilingües.
- No se documentan tool calling, function calling, agentes ni modo de razonamiento explícito.

## Casos de uso

- Evaluación comparativa en LIBERO-Spatial, LIBERO-Object y LIBERO-CF: permite medir la degradación ante instrucciones contrafactuales (56,0% en CF-Spatial y 32,0% en CF-Object para policy seed 0) y comparar políticas bajo el mismo protocolo.
- Pruebas de negación con el pointer de negación: evalúa si la política responde correctamente cuando el objeto indicado es el no deseado (94,4% con policy seed 0, 83,1% agrupado).
- Recogida y colocación en simulación robótica: el modelo genera chunks de comandos del efector final y de pinza a partir de dos puntos consultados en secuencia (recogida hasta el cierre de la pinza y colocación después).
- Integración en pipelines de evaluación reproducibles: los scripts `scripts/eval_libero_cf.py` y la librería `deixis.xvla` centran la vista y restauran las acciones a coordenadas del mundo.
- Investigación en condicionamiento por puntos: permite estudiar el efecto de la calibración, del enmascarado de la vista de muñeca y de perturbaciones de hasta 12 cm en el acercamiento.
- Reentrenamiento o adaptación a dominios propios: al ser Apache-2.0 y safetensors, se puede afinar a partir de este checkpoint para tareas de manipulación con objetivos señalados.
- Despliegue como pasos de política en bucle cerrado: consulta de puntos antes de cada chunk hasta el cierre de pinza, lo que permite control reentrante en un entorno de simulación.

## Benchmarks y rendimiento

Resultados LIBERO publicados en la model card:

| Test | Policy seed 0 | Pooled |
|---|---:|---:|
| Original spatial | 141/150 (94,0%) | 426/450 (94,7%) |
| CF-Spatial | 84/150 (56,0%) | 715/1.350 (53,0%) |
| CF-Object | 48/150 (32,0%) | 315/1.350 (23,3%) |
| Negation, third set | 102/108 (94,4%) | 808/972 (83,1%) |

Las cifras son episodios resueltos sobre el total de cada test. La columna seed 0 empareja policy seed 0 con pointer seed 0; la columna pooled combina tres semillas de policy y, en CF-Spatial, CF-Object y negación, promedia también tres semillas de pointer. Las instrucciones originales usan el primer pointer. No se publican resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks de lenguaje en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con ~0,9B parámetros y pesos safetensors de 3,5 GB en el repo, el checkpoint completo ocupa aproximadamente 3,5 GB en disco, lo que en bf16 suele situar la inferencia en un rango de pocos GB.
- GPU recomendadas: no disponibles; el entrenamiento usa bf16 con master weights fp32 y lote efectivo 32, lo que implica GPU con soporte bf16.
- Encaje en GPU de consumo: no confirmado en la información disponible; el tamaño de ~0,9B es compatible con tarjetas de consumo, pero no hay cifras de VRAM verificadas.
- Opciones de despliegue: interfaz X-VLA LIBERO con el repositorio de Deixis; descarga con `hf download jinzijie-bupt/deixis-xvla-libero --local-dir checkpoints/deixis-xvla-libero`; también requiere descargar `deixis-pointer-base` en `checkpoints/base` y el pointer de negación para la prueba correspondiente. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Condicionamiento | Licencia | Disponibilidad |
|---|---|---|---|---|
| Deixis X-VLA Libero | ~0,9B | Puntos (point conditioning) | Apache-2.0 | Hugging Face |
| 2toINF/X-VLA-Libero | No disponible | Instrucción de texto | No disponible en la información proporcionada | Hugging Face (modelo base) |
| `deixis-pointer-base` | No disponible | Puntero base | No disponible en la información proporcionada | Hugging Face |
| `deixis-pointer-negation` | No disponible | Puntero de negación | No disponible en la información proporcionada | Hugging Face |

No se han proporcionado datos de otros modelos comparables de la misma categoría; las alternativas listadas son el modelo base y los punteros que forman parte del mismo pipeline.

## Limitaciones y advertencias

- El simulador varía el objeto objetivo, pero el destino permanece fijo dentro de cada conjunto de test.
- Si el pointer marca el objeto equivocado, la política no tiene acceso independiente a la instrucción: depende completamente del punto recibido.
- Requiere una cámara frontal calibrada y datos de profundidad.
- El prompt es fijo (`pick up the object and place it in the basket`) y solo se soporta inglés; no hay evidencia de generalización a otras instrucciones o idiomas.
- La vista de muñeca se enmascara para desplazamientos de 2 cm o más, lo que condiciona el uso del modelo a configuraciones compatibles con ese entrenamiento.
- La calibración y las transformaciones de coordenadas son parte del flujo; errores en la restauración a coordenadas del mundo o en la profundidad local degradan las acciones.
- Riesgo de alucinación y sesgos: no se documentan análisis específicos de sesgo en la información disponible; en política de manipulación, el riesgo principal es la selección errónea del objeto indicado.
- Licencia Apache-2.0 para el modelo; el dataset Deixis contiene registros de evaluación y metadatos de entrenamiento, mientras que los activos del simulador y las demostraciones robóticas originales se distribuyen por separado, con sus propias condiciones.
- El modelo está afinado para LIBERO; su rendimiento fuera de esos escenarios no está acreditado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jinzijie-bupt/deixis-xvla-libero
- Modelo base: https://huggingface.co/2toINF/X-VLA-Libero
- Pointer base: https://huggingface.co/jinzijie-bupt/deixis-pointer-base
- Pointer de negación: https://huggingface.co/jinzijie-bupt/deixis-pointer-negation
- Dataset Deixis: https://huggingface.co/datasets/jinzijie-bupt/Deixis
- Repositorio de código y dependencias: https://github.com/jinzijie-bupt/Deixis
- Cita: Jin, Zijie; Zhao, Shuai; Huang, Chaomin; Tao, Haoran; Xu, Tianchi; Shi, Changyue; Zhang, Yufeng; Qiu, Jianguo (2026). "Deixis: Following Counterfactual Robot Instructions through Two Points". arXiv preprint.
