# ForeverBlue/ECG

## Resumen

PhysioWave-T-ECG es un codificador de electrocardiograma (ECG) preentrenado mediante aprendizaje autosupervisado, desarrollado por el autor de Hugging Face ForeverBlue dentro de la familia PhysioWave-T de modelos fundacionales para señales biomédicas. El modelo resuelve el problema de obtener representaciones genéricas y transferibles de ECG sin depender de etiquetas, de modo que sirva como base para tareas posteriores de clasificación, detección de arritmias o extracción de características. Es relevante porque aplica un preentrenamiento de autoencoder enmascarado con doble reconstrucción (dominio wavelet y forma de onda cruda) sobre un único transformer compartido que atiende tanto ECG de 12 derivaciones como de una sola derivación.

La arquitectura es un transformer compartido de 28,38 M de parámetros (el 94,3 % del total de 30,08 M) al que se anteponen dos frontends wavelet específicos de ruta, uno por configuración de derivaciones. La identidad de la derivación entra como embedding aprendido del nombre de la derivación, no de su índice. El modelo se entrenó durante 57 épocas efectivas (57.000 actualizaciones del optimizador) sobre una mezcla de corpus públicos de ECG, en 16 GPUs.

El checkpoint publicado se orienta a extracción de características y ajuste fino posterior, no a generación de texto ni a tareas de lenguaje. No es un modelo conversacional ni multilingüe: su dominio es exclusivamente la señal fisiológica. La licencia Apache 2.0 permite uso comercial con atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer compartido con frontends wavelet específicos de ruta (autoencoder enmascarado) |
| Parametros totales | 30,08 M (transformer compartido: 28,38 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de señal, no de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pth) |

## Arquitectura y entrenamiento

El modelo es un transformer compartido que recibe parches de señal procesados por dos frontends wavelet distintos, uno para ECG de 12 derivaciones y otro para ECG de una sola derivación. La derivación se codifica mediante un embedding aprendido de su nombre, lo que permite generalizar entre configuraciones de montaje. El preentrenamiento es un autoencoder enmascarado con doble reconstrucción: dos cabezas de igual peso, una que predice parches wavelet plegados y otra que predice la forma de onda preprocesada de los mismos parches enmascarados. La función de pérdida combina 0,5 de pérdida espectral, 0,5 de pérdida cruda y 0,001 de una divergencia KL plegada. El enmascaramiento se aplica antes del frontend wavelet con una ratio de 0,7, y el objetivo espectral se normaliza por parche.

El entrenamiento se realizó sobre una mezcla de siete corpus públicos de ECG, con 60 épocas configuradas (60.000 actualizaciones) y 57 épocas efectivas. Se publican varios checkpoints, cada uno mínimo de una métrica de validación distinta: total (época 33), espectral (época 19), cruda (época 37) y macro por ruta (época 28). En el checkpoint publicado como principal (época 33), la pérdida total de validación es 0,1827, con un MSE espectral de 0,2562 (NMSE 0,256, correlación de Pearson 0,851) y un SmoothL1 crudo de 0,1092 (NMSE 0,255, correlación 0,845). La pérdida macro por ruta es 0,2041. No se documenta uso de RLHF ni DPO, dado que no es un modelo generativo de lenguaje.

## Capacidades

- Extracción de características de ECG de 12 derivaciones y de una sola derivación mediante un codificador compartido.
- Ajuste fino supervisado para tareas posteriores de clasificación y detección sobre señales de ECG.
- Representaciones transferibles del transformer compartido, que constituye el 94,3 % de los parámetros.
- Embedding de nombre de derivación, que permite manejar montajes distintos sin reindexar canales.
- Preentrenamiento autosupervisado que no requiere etiquetas para la fase de representación.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Detección de arritmias: se ajusta el codificador con un clasificador ligero sobre las representaciones extraídas para distinguir ritmos normales de fibrilación auricular u otras arritmias, aprovechando el preentrenamiento autosupervisado sobre corpus públicos.
- Clasificación de ECG de 12 derivaciones en entornos clínicos: el frontend específico de ruta procesa el montaje estándar y el transformer compartido genera representaciones que alimentan un cabezal de clasificación de patologías.
- Monitorización con una sola derivación en dispositivos wearables: la segunda ruta del modelo está diseñada para ECG de una derivación, lo que permite reutilizar el mismo codificador en sensores de muñeca o parches.
- Extracción de características para búsqueda y agrupamiento de registros: las representaciones del codificador sirven para indexar y agrupar ECG similares en bases de datos de investigación.
- Preentrenamiento base para investigación en señales biomédicas: el checkpoint completo permite continuar el preentrenamiento o extraer componentes concretos para experimentos propios.
- Fusión multimodal de señales fisiológicas: el modelo forma parte de la familia PhysioWave-T y se combina con los codificadores de EEG y sEMG mediante el modelo de fusión RALF, útil en estudios que integran varias modalidades.
- Desarrollo de pipelines de investigación reproducibles: la publicación de curvas de entrenamiento, configuración resuelta y varios checkpoints facilita comparar qué criterio de validación transfiere mejor a una tarea posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta métricas de validación del propio preentrenamiento (pérdidas de reconstrucción y correlaciones), no comparaciones con otros modelos en tareas estándar.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 30,08 M de parámetros; en precisión completa (fp32) ocupa aproximadamente 120 MB de pesos, y en fp16 unos 60 MB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente para inferencia; para ajuste fino se recomienda una RTX 3060 o superior.
- Cabe en GPU consumer: sí, en todas las GPU modernas, incluidas las de gama baja.
- Opciones de despliegue: al ser un modelo PyTorch con pesos .pth y código propio en el repositorio GitHub, se despliega cargando los checkpoints con PyTorch; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PhysioWave-T-ECG | 30,08 M | no disponible | Codificador de ECG | Apache 2.0 | Hugging Face |
| PhysioWave-T-EEG | no disponible | no disponible | Codificador de EEG | Apache 2.0 | Hugging Face |
| PhysioWave-T-sEMG | no disponible | no disponible | Codificador de sEMG | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos hermanos en la información proporcionada, por lo que la comparación se limita a la familia PhysioWave-T.

## Limitaciones y advertencias

- Modelo específico de ECG: no procesa texto, audio ni imágenes, y no debe evaluarse con métricas de lenguaje.
- Sesgos potenciales derivados de los siete corpus públicos de entrenamiento; la composición demográfica y clínica de esos corpus no se detalla en la información disponible.
- Riesgo de sobreajuste a los montajes y preprocesamientos presentes en los datos de entrenamiento; el rendimiento en derivaciones o equipos distintos no está validado.
- Las métricas publicadas son de reconstrucción autosupervisada, no de rendimiento clínico; no garantizan precisión diagnóstica en tareas reales.
- La selección del checkpoint principal se basa en la pérdida total de validación, que no es necesariamente la mejor para una tarea posterior concreta; se recomienda comparar los distintos checkpoints publicados.
- Licencia Apache 2.0: permite uso comercial, pero requiere conservar el aviso de licencia y la atribución correspondiente.
- No se documentan limitaciones de contexto ni de idioma porque el modelo no opera sobre texto.
- El modelo no ha sido validado para uso clínico ni para toma de decisiones médicas; cualquier aplicación en ese ámbito requiere validación independiente y cumplimiento normativo.

## Enlaces

- Hugging Face: https://huggingface.co/ForeverBlue/ECG
- Paper PhysioWave-T: https://huggingface.co/papers/2611.08969
- arXiv: https://arxiv.org/abs/2611.08969
- arXiv adicional citado en tags: https://arxiv.org/abs/2506.10351
- Repositorio de código: https://github.com/ForeverBlue816/PhysioWave
- Codificador EEG: https://huggingface.co/ForeverBlue/EEG
- Codificador sEMG: https://huggingface.co/ForeverBlue/EMG
- Modelo de fusión RALF: https://huggingface.co/ForeverBlue/RALF-SeizeIT2
