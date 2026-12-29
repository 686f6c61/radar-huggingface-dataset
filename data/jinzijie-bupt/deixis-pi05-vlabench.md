# jinzijie-bupt/deixis-pi05-vlabench

## Resumen

Deixis pi0.5 VLABench es una política robótica de visión-lenguaje-acción (VLA) desarrollada por jinzijie-bupt. Se trata de un ajuste fino a partir de VLABench/pi05-primitive-10task, el modelo pi0.5 de Physical Intelligence adaptado por VLABench, que a su vez deriva de pesos de PaliGemma. El modelo resuelve tareas de manipulación robótica en simulación, condicionadas por instrucciones en lenguaje natural y por puntos de referencia visuales ("deixis") anotados sobre la imagen de cámara.

Topológicamente es un transformer multimodal con unos 3.616 millones de parámetros que consume tres vistas de cámara (frontal, segunda vista y muñeca), el estado del robot y un prompt fijo, y emite comandos de efector final y acciones de pinza. Su relevancia radica en que demuestra que condicionar la política con puntos visuales explícitos permite seguir instrucciones contrafactuales —objetos y destinos alternativos— que un modelo de política estándar tiende a ignorar por sesgo de memoria del dataset.

La ficha corresponde a un experimento de investigación publicado en un repositorio de cero descargas y cero likes, orientado al benchmark VLABench y no a un despliegue genérico de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-lenguaje-accion (pi0.5, derivado de PaliGemma) |
| Parametros totales | 3.616.757.520 (~3,62B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No especificados; el autor indica entrenamiento e inferencia en bf16 |
| Idiomas soportados | Ingles |
| Licencia | Gemma Terms of Use (herencia de PaliGemma) |
| Formato de pesos | safetensors (libreria pytorch) |
| Tamano del repositorio | 7,2 GB |
| Modelo base | VLABench/pi05-primitive-10task |
| Dataset de entrenamiento | jinzijie-bupt/Deixis (5.000 demostraciones oficiales de VLABench) |
| Tarea | robotics |
| Entradas | Camaras frontal, segunda y de muneca; estado del robot; prompt de categoria y destino |
| Salidas | Secuencia de 10 comandos de efector final y acciones de pinza; se ejecutan los 5 primeros por fragmento |

## Arquitectura y entrenamiento

La política es un transformer multimodal de tipo VLA con backbone de PaliGemma, denominado pi0.5. Consume imágenes de tres cámaras junto con el estado del robot expresado en posición, ángulos de Euler y estado de la pinza en el marco del robot. Genera fragmentos ("chunks") de diez comandos de efector final y acciones de pinza; el bucle de control ejecuta los cinco primeros y solicita un fragmento nuevo, técnica habitual para suavizar la ejecución y reducir la frecuencia de inferencia.

El condicionamiento es el núcleo del método. Existe una política auxiliar, deixis-pointer-vlabench, que se consulta una sola vez sobre el primer fotograma de la vista frontal y cuyas predicciones de puntos se mantienen durante todo el episodio. La vista frontal se enmascara alrededor de los puntos y de la pinza; la segunda cámara se mantiene real y la de muñeca se sustituye por una imagen en gris hasta que el disco de la pinza se solapa con el disco del objetivo activo. Las melodías "condiment" y "select drink" utilizan solo el punto de agarre.

El ajuste fino parte de VLABench/pi05-primitive-10task y emplea 5.000 demostraciones oficiales de VLABench con predicciones del puntero cacheadas. Es un ajuste completo de 3,35B parámetros durante 6.000 pasos, con AdamW (β = (0,9; 0,95)), recorte de gradiente a 1,0, tamaño de lote efectivo 32, micro-lote de 4 y precisión bf16. Tras 300 pasos de calentamiento, la tasa de aprendizaje decae desde 2,5e-5 hasta el 10% de ese valor con planificación coseno. No se menciona RLHF ni DPO en la información disponible.

## Capacidades

- Generación de comandos de manipulación robótica (posición del efector final y acciones de pinza) a partir de observaciones visuales y estado del robot.
- Condicionamiento por puntos visuales ("deixis"): la política sigue puntos proyectados en la imagen de cámara en lugar de depender únicamente del prompt.
- Seguimiento de instrucciones contrafactuales, es decir, instrucciones que contradicen la distribución original de demostraciones.
- Fusión multimodal de tres vistas de cámara (frontal, segunda y muñeca) con el estado propioceptivo del robot.
- Emisión de secuencias de acciones por fragmentos de diez comandos con ejecución de los cinco primeros.
- Comprensión de instrucciones en inglés limitadas a cinco primitivas simuladas de VLABench (la model card menciona explícitamente "condiment" y "select drink" como primitivas con agarre de punto único).
- No se documentan capacidades de visión general, audio, tool calling, function calling, razonamiento multi-paso fuera del bucle de control ni diálogo multiturno.

## Casos de uso

- Evaluación de políticas VLA en el benchmark VLABench: el modelo se usa con el script `scripts/eval_vlabench.py` para reproducir las métricas del artículo sobre tareas originales y contrafactuales, comparando con X-VLA y otras políticas.
- Investigación en condicionamiento visual de políticas: permite aislar el efecto de los puntos sobre el rendimiento en instrucciones contrafactuales frente a políticas sin puntos, gracias al par de modelos puntero + política.
- Selección de objetos en entornos simulados de cocina: las primitivas "condiment" y "select drink" se resuelven señalando el punto de agarre y dejando el prompt con la categoría y el destino.
- Desarrollo de controladores con frecuencia reducida de inferencia: el esquema de fragmentos de 10 acciones con ejecución de 5 permite desacoplar la tasa de decisión del bucle de control del robot.
- Reproducción de experimentos de memoria de dataset: al sustituir la vista de muñeca por una imagen en gris hasta el solapamiento, se puede estudiar cuánto depende la política de la señal visual de la muñeca.
- Prototipado de condicionamiento por puntos para otros robots o simuladores: la arquitectura de puntero externo con predicción en el primer fotograma es transferible a tareas de manipulación con instrucciones ambiguas.

## Benchmarks y rendimiento

Resultados de test en VLABench publicados en la model card (episodios exitidos sobre episodios totales):

| Test | Policy seed 0 | Pooled (3 seeds) |
|---|---:|---:|
| Tarea original | 24/100 (24,0%) | 62/300 (20,7%) |
| Tarea contrafactual | 55/300 (18,3%) | 129/900 (14,3%) |
| Primer agarre correcto, contrafactual | 107/300 (35,7%) | 242/900 (26,9%) |

Notas de la model card: los recuentos son episodios exitosos sobre el total de cada test, salvo la tasa de primer agarre; la agregación ("pooled") combina tres semillas de política; las instrucciones originales y contrafactuales usan conjuntos de estados distintos; los errores del simulador se cuentan como fallos. No se publican benchmarks de MMLU, HumanEval, GSM8K ni equivalentes.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Para referencia, 3,62B parámetros en bf16 ocupan alrededor de 7,2 GB de pesos, a los que hay que sumar activaciones y memorias de caché de las tres cámaras; en cuantización de 8 bits el peso bajaría a ~3,6 GB y en 4 bits a ~1,8 GB, pero el autor no documenta cuantizaciones probadas.
- GPU recomendadas: no disponible. No se especifican GPU concretas para este checkpoint.
- Compatibilidad con GPU de consumo: no confirmada. El tamaño de repo (7,2 GB) indica que el checkpoint completo en bf16 puede caber en tarjetas consumer de 16 GB o más, pero no se documenta.
- Opciones de despliegue: descarga con la CLI de Hugging Face (`hf download`) y ejecución mediante `scripts/eval_vlabench.py` del repositorio Deixis, con un entorno Python separado para el puntero y otro para la política. No se listan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento VLABench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Deixis pi0.5 VLABench | ~3,62B | No disponible | 24,0% original / 18,3% contrafactual (seed 0) | Gemma Terms of Use | Hugging Face, repo 7,2 GB |
| VLABench/pi05-primitive-10task | No disponible en la ficha | No disponible | No disponible | Terminos de VLABench | Hugging Face |
| X-VLA | No disponible en la ficha | No disponible | Pierde éxito en instrucciones originales al usar Deixis; no supera a pi0.5 en global contrafactual | No disponible | No disponible en la ficha |

La model card indica que, con el sistema Deixis, solo pi0.5 completa más tareas contrafactuales en conjunto; X-VLA pierde éxito en las instrucciones originales, y ambas políticas completan menos tareas en instrucciones relacionales. No se ofrecen cifras numéricas de X-VLA en la información disponible.

## Limitaciones y advertencias

- El test cubre únicamente cinco primitivas simuladas; no hay validación en robot real ni en tareas fuera de VLABench.
- Un primer agarre correcto no garantiza el éxito final del episodio: la tasa de acierto de agarre (35,7%) es notablemente superior a la de tarea completada (18,3% en contrafactual).
- Los errores del simulador cuentan como fallos, lo que puede infravalorar la robustez real de la política.
- Ambas políticas reducen su rendimiento en instrucciones relacionales; la política necesita puntos de referencia y no resuelve relaciones espaciales complejas.
- Latencia de idioma: solo inglés.
- Fuerte dependencia del puntero: un error en la primera predicción de puntos se arrastra durante todo el episodio, ya que no se vuelve a consultar.
- El modelo deriva de pesos de PaliGemma y está sujeto a Gemma Terms of Use: cualquier uso comercial debe revisar esas condiciones y puede requerir cumplimiento adicional.
- Los activos del simulador y las demostraciones robóticas originales se distribuyen por separado; no están incluidos en este repo.
- Métricas con tres semillas muestran una caída de 24,0% a 20,7% en tarea original y de 18,3% a 14,3% en contrafactual al agregar semillas, lo que indica varianza apreciable.
- Repositorio con 0 descargas y 0 likes y creado y actualizado el mismo día: no hay evidencia de uso comunitario ni de mantenimiento posterior.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jinzijie-bupt/deixis-pi05-vlabench
- Modelo puntero asociado: https://huggingface.co/jinzijie-bupt/deixis-pointer-vlabench
- Modelo base pi0.5: https://huggingface.co/VLABench/pi05-primitive-10task
- Dataset Deixis: https://huggingface.co/datasets/jinzijie-bupt/Deixis
- Repositorio de código Deixis: https://github.com/jinzijie-bupt/Deixis
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Articulo de referencia: Jin et al., "Deixis: Following Counterfactual Robot Instructions through Two Points", arXiv preprint, 2026 (sin DOI ni enlace directo en la información disponible)
