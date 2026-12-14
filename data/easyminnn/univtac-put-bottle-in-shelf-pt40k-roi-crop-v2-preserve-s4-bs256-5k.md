# easyminnn/univtac-put-bottle-in-shelf-pt40k-roi-crop-v2-preserve-s4-bs256-5k

## Resumen

Univtac-put-bottle-in-shelf-pt40k-roi-crop-v2-preserve-s4-bs256-5k es un checkpoint de política robótica entrenado dentro del framework Cosmos (repositorio `cosmos-framework`, rama `alin-dev`), publicado por el usuario `easyminnn` en Hugging Face. No se trata de un modelo de lenguaje generalista, sino de un modelo de control visuotáctil orientado a una tarea concreta de manipulación: introducir una botella en una estantería. El nombre codifica la configuración del entrenamiento: dataset `put-bottle-in-shelf` con 40 000 pasos previos (`pt40k`), recorte de región de interés (`roi-crop-v2`), preservación de ciertas modalidades (`preserve`), tamaño de lote 256 y 5000 iteraciones de ajuste.

El artefacto publicado contiene únicamente los pesos finales de la política en formato EMA (media móvil exponencial), en bf16 y serializados con el formato Distributed Checkpoint (DCP) de PyTorch. No incluye estado del optimizador ni el código de entrenamiento, que debe obtenerse del repositorio de GitHub referenciado en la model card. El repositorio ocupa 32 GB, un tamaño desproporcionado para un checkpoint de política, lo que sugiere que puede contener múltiples ficheros o réplicas de pesos.

Su relevancia es acotada: es un artefacto de investigación reproducible para la comunidad de robótica con aprendizaje por imitación y percepción táctil, no un modelo de propósito general. La ausencia de licencia explícita y de documentación sobre el conjunto de datos limita seriamente su uso fuera del entorno de investigación del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política de control robótico dentro del framework Cosmos; probablemente transformer visuotáctil, sin confirmar) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | PyTorch Distributed Checkpoint (DCP), bf16, pesos EMA finales |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna. El checkpoint se generó mediante el componente `FinalEMAWeights` del framework Cosmos, que exporta únicamente los pesos de la política con media móvil exponencial tras 5000 iteraciones de entrenamiento. El nombre del experimento indica una etapa previa de preentrenamiento o ajuste de 40 000 pasos sobre el dataset `put-bottle-in-shelf`, seguida de un ajuste fino con lote de 256, recorte de región de interés en las observaciones visuales y una configuración `preserve` que presumiblemente mantiene ciertas modalidades o capas congeladas.

No se especifican el número de tokens, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO (poco probables en robótica de manipulación, donde lo habitual es aprendizaje por imitación). Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal. La referencia al framework Cosmos y a la rama `alin-dev` sugiere un entorno de investigación activo, sin garantías de estabilidad.

## Capacidades

- Control de manipulación robótica para la tarea específica de colocar una botella en una estantería.
- Procesamiento de observaciones visuales con recorte de región de interés (`roi-crop-v2`), lo que implica entrada de imagen.
- Percepción táctil, dado el prefijo `univtac` (unified tactile) y la naturaleza visuotáctil del modelo.
- Generación de acciones de política para control continuo, presumiblemente en un espacio de acción de robot manipulador.
- No se documenta soporte de tool calling, function calling, agentes multi-paso ni capacidades multilingües.
- No se documenta modo de razonamiento explícito ni etiquetas think.

## Casos de uso

- Investigación en manipulación visuotáctil: reproducir el experimento de inserción de botella en estantería con el mismo dataset y framework para comparar variantes de política.
- Evaluación de recorte de ROI en percepción: usar `roi-crop-v2` como referencia para medir el impacto del preprocesado visual en la tasa de éxito de la tarea.
- Ajuste fino sobre nuevas tareas de inserción: partir de estos pesos EMA como inicialización para tareas análogas de colocación de objetos en recipientes o estantes.
- Benchmark interno de políticas robóticas: comparar la tasa de éxito de esta política con otras variantes del mismo framework Cosmos en un entorno simulado o real controlado.
- Estudio de estabilidad del entrenamiento: analizar los pesos EMA frente a los pesos crudos para evaluar la varianza de la política en las últimas iteraciones.
- Reproducción de pipelines de exportación DCP: servir como ejemplo práctico de cómo el componente `FinalEMAWeights` serializa políticas en bf16 para su despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio de 32 GB sugiere que los pesos completos pueden requerir del orden de decenas de GB, aunque el tamaño real de la política es desconocido.
- GPU recomendadas: no disponible. Por el formato bf16 y el contexto de investigación, se presume compatibilidad con GPU de datacenter (A100, H100) y posiblemente con GPU consumer de gama alta (RTX 4090) si la política es de tamaño moderado.
- Cabe en GPU consumer: no confirmado.
- Opciones de despliegue: carga mediante PyTorch con soporte de Distributed Checkpoint (DCP); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no aplican a políticas robóticas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| univtac-put-bottle-in-shelf-pt40k-roi-crop-v2-preserve-s4-bs256-5k | no disponible | no disponible | Manipulación visuotáctil (botella en estantería) | no disponible | Hugging Face, 0 descargas |
| Otras variantes univtac del mismo autor | no disponible | no disponible | Manipulación visuotáctil | no disponible | no confirmado |
| Políticas de imitación tipo Diffusion Policy / ACT | no disponible | no disponible | Manipulación robótica general | habitualmente MIT/Apache | repositorios públicos |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Licencia no especificada: no se puede asumir permiso para uso comercial ni para redistribución.
- Modelo altamente especializado: entrenado para una única tarea (`put-bottle-in-shelf`); su generalización a otras tareas no está documentada.
- Sin model card detallada: no hay información sobre el dataset, la arquitectura, el número de parámetros ni las métricas de evaluación.
- Checkpoint EMA únicamente: no incluye estado del optimizador, por lo que no es directamente reanudable para entrenamiento sin pasos adicionales.
- Dependencia de un repositorio y una rama concretos (`alin-dev`, commit `b903e790...`): la reproducibilidad depende de que ese código siga disponible.
- Riesgo de sobreajuste al entorno de entrenamiento: sin datos de validación publicados, no se puede evaluar la robustez ante cambios de iluminación, posición de la botella o del estante.
- Sin descargas ni likes: no hay evidencia de uso o validación por parte de la comunidad.
- Formato DCP poco habitual: requiere herramientas específicas de PyTorch para su carga, lo que complica la integración con pipelines estándar.

## Enlaces

- Hugging Face: https://huggingface.co/easyminnn/univtac-put-bottle-in-shelf-pt40k-roi-crop-v2-preserve-s4-bs256-5k
- Repositorio de código: https://github.com/jiminlx/cosmos-framework (rama `alin-dev`, commit `b903e790b5e76ecc11e06003b60994137860e930`)
- No se han encontrado papers, blogs, demos ni otros enlaces en la información disponible.
