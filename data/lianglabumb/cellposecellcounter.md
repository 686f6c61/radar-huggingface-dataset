# LiangLabUMB/cellposecellcounter

## Resumen

CellposeCellCounter es un conjunto de pesos de segmentación de células publicado por LiangLabUMB (Universidad de Maryland, Baltimore County) para su aplicación en Hugging Face Spaces del mismo nombre. No es un modelo de lenguaje, sino un modelo de visión por computador especializado: recibe una fotografía de cámara de móvil de un hemocitómetro y produce máscaras de células que la aplicación usa para contar células y estimar la viabilidad. El modelo principal, `hemocytometer_retrained_20260825.npy`, es un ajuste fino de Cellpose-SAM (Cellpose 4.1.1) sobre imágenes reales de un adaptador de móvil.

El interés técnico está en el dominio tan estrecho y en la documentación honesta del proceso: solo 13 imágenes y 1.069 máscaras corregidas a mano bastan para pasar de un F1 de 0,319 con Cellpose-SAM de fábrica a 0,933 con el modelo ajustado, reduciendo los falsos positivos de 260 a 36 en el conjunto de evaluación. Es un ejemplo de cómo un modelo base generalista de segmentación falla en un dominio concreto (células de ~7 px, fondo con detritos) y cómo el ajuste fino con anotación asistida por humano lo corrige.

El repositorio pesa 4,3 GB y contiene tres ficheros de pesos en formato `.npy` (pesos nativos de Cellpose), no safetensors ni GGUF. La licencia es MIT para el conjunto del repositorio, aunque dos de los ficheros provienen de un repositorio de terceros bajo Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cellpose-SAM (Cellpose 4.1.1), red de segmentación de instancias basada en SAM adaptada a microscopía |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen con lado máximo 1024 px en la app) |
| Tipos de cuantizacion | no disponible; pesos en precisión nativa de Cellpose (`.npy`) |
| Idiomas soportados | no aplica (no es un modelo de lenguaje) |
| Licencia | MIT (repositorio); `generalmodel.npy` y `hemocytometer_v1_baseline.npy` son copias de `myang4218/cellposemodel`, Apache-2.0 |
| Formato de pesos | `.npy` (formato nativo de Cellpose) |

## Arquitectura y entrenamiento

El modelo se basa en Cellpose-SAM, la variante de Cellpose 4.x que incorpora el codificador de imagen de SAM al pipeline de segmentación de instancias de Cellpose. El ajuste fino se realizó con el comando de entrenamiento de Cellpose (`python -m cellpose --train`) sobre 13 imágenes capturadas con un adaptador de móvil sobre hemocitómetro, recortadas a un único bloque de conteo 4×4 y reescaladas al tamaño de trabajo de la aplicación (lado máximo 1024 px) antes de la anotación, de modo que entrenamiento e inferencia ven exactamente la misma geometría. El conjunto de anotación contiene 1.069 máscaras celulares corregidas a mano.

Los hiperparámetros documentados son `learning_rate=1e-5`, `weight_decay=0.1`, `n_epochs=60` y `train_batch_size=1`, con GPU. La anotación fue human-in-the-loop: se corrigió la salida del modelo anterior en lugar de dibujar desde cero; en las primeras ocho imágenes esto supuso 336 borrados y 79 adiciones, lo que indica que el error de partida era sobresegmentación de detritos y no células no detectadas. No se documenta uso de RLHF, DPO ni datos sintéticos; el volumen de datos es deliberadamente mínimo y específico del dominio.

## Capacidades

- Segmentación de instancias celulares en imágenes de campo claro (brightfield) de hemocitómetro capturadas con adaptador de móvil.
- Conteo de células por campo a partir de las máscaras generadas.
- Soporte de la pestaña de confluencia mediante `generalmodel.npy`, un modelo Cellpose de propósito general no reentrenado ni evaluado en este montaje.
- Estimación de viabilidad celular en la aplicación, aunque no la produce el modelo: se calcula con un umbral de contraste local descrito en el README del Space.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo generativo de texto.
- No dispone de modo thinking, visión general, audio ni otras capacidades fuera de la segmentación microscópica.

## Casos de uso

- Conteo de células de rutina en laboratorio: el modelo sustituye el conteo manual en cámara de Neubauer a partir de una foto de móvil, con un error de conteo de −1,1 % en el conjunto de evaluación, lo que lo hace adecuado para protocolos de cultivo celular donde se requiere una estimación rápida y repetible.
- Docencia y prácticas de biología celular: al funcionar con una foto de móvil y un adaptador impreso, permite que estudiantes cuenten células sin microscopio de investigación ni software de pago, con la ventaja de que la app devuelve máscaras visualizables para discutir errores de segmentación.
- Control de calidad en cultivos: la pestaña de confluencia, apoyada en `generalmodel.npy`, sirve como indicador orientativo del estado del cultivo antes de subcultivar, asumiendo que sus resultados son indicativos y no validados en este montaje.
- Monitorización de viabilidad tras tratamiento: combinado con el umbral de contraste local de la app, permite estimar la proporción de células viables en un ensayo de citotoxicidad, con la salvedad de que el modelo solo aporta el conteo y las máscaras, no la clasificación de viabilidad.
- Automatización de pipelines de imagen en investigación: los ficheros `.npy` pueden cargarse con la API de Cellpose en Python para procesar lotes de imágenes de hemocitómetro en scripts propios, integrándose en flujos de análisis existentes sin depender del Space.
- Reproducción de experimentos y comparación de modelos: el repositorio conserva `hemocytometer_v1_baseline.npy`, lo que permite reproducir la tabla comparativa publicada y evaluar variantes de ajuste fino sobre el mismo conjunto de seis imágenes y 556 células anotadas.
- Desarrollo de herramientas de bajo coste para entornos con recursos limitados: al no requerir microscopio ni GPU de gama alta para inferencia (Cellpose corre en CPU y en GPU de consumo), encaja en laboratorios con equipamiento mínimo.

## Benchmarks y rendimiento

Evaluación sobre seis imágenes no vistas, 556 células anotadas a mano, emparejamiento uno a uno por IoU a 0,5. Estas imágenes no se usaron ni para entrenamiento ni para selección de parámetros.

| Modelo | Error de conteo | Precisión | Recall | F1 |
|---|---|---|---|---|
| retrained (`hemocytometer_retrained_20260825.npy`) | −1,1 % | 0,940 | 0,926 | 0,933 |
| v1 baseline (`hemocytometer_v1_baseline.npy`) | +40,6 % | 0,656 | 0,932 | 0,768 |
| Cellpose-SAM de fábrica | −63,7 % | 0,741 | 0,238 | 0,319 |

Los falsos positivos cayeron de 260 a 36 sin pérdida de recall. El modelo de fábrica no es utilizable en estas imágenes: en un campo devolvió un solo objeto de 74 presentes. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) porque no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; el repositorio ocupa 4,3 GB, pero ese tamaño incluye tres ficheros de pesos y no equivale al consumo en inferencia.
- GPU recomendadas: no se especifican. Cellpose admite ejecución en GPU y en CPU; el entrenamiento documentado usó `--use_gpu` sin detallar el modelo de tarjeta.
- GPU de consumo: Cellpose funciona en GPU de consumo (gama RTX) y en CPU para inferencia, aunque no hay cifras publicadas de latencia ni throughput para este ajuste concreto.
- Opciones de despliegue: API de Python de Cellpose (carga de los `.npy`), línea de comandos `python -m cellpose`, y el Space de Hugging Face del autor. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Datos de ajuste | F1 en el conjunto de evaluación | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CellposeCellCounter (retrained) | Cellpose-SAM 4.1.1 | 13 imágenes, 1.069 máscaras | 0,933 | MIT | Hugging Face (LiangLabUMB) |
| CellposeCellCounter v1 baseline | Cellpose (versión previa) | no documentado | 0,768 | MIT / Apache-2.0 en origen | Hugging Face (LiangLabUMB, `myang4218/cellposemodel`) |
| Cellpose-SAM de fábrica | SAM + Cellpose 4.1.1 | ninguno en este dominio | 0,319 | según distribución de Cellpose | Paquete Cellpose |
| `generalmodel.npy` (Cellpose general) | Cellpose generalista | no reentrenado | no evaluado en este montaje | Apache-2.0 en origen | Hugging Face (LiangLabUMB, `myang4218/cellposemodel`) |

No se dispone de comparación con otras herramientas de conteo en hemocitómetro (ImageJ, contadores comerciales) en la información proporcionada.

## Limitaciones y advertencias

- Dominio de uso muy restringido: solo imágenes de campo claro de hemocitómetro con adaptador de móvil, recortadas a un único bloque de conteo. En fotogramas completos sin recortar el rendimiento empeora mucho: las células caen a ~7 px y las poblaciones dejan de ser separables.
- Entrenado con una sola línea celular, un adaptador y dos teléfonos. La generalización a otras líneas, adaptadores o dispositivos no está probada.
- `generalmodel.npy` no se ha reentrenado ni evaluado en este montaje; los resultados de confluencia deben tratarse como indicativos.
- La viabilidad no la produce el modelo, sino un umbral de contraste local de la aplicación; no debe interpretarse como una clasificación validada de células vivas frente a muertas.
- El conjunto de evaluación es pequeño (seis imágenes, 556 células), por lo que las cifras de F1 y error de conteo tienen intervalos de confianza amplios no reportados.
- Riesgo de sobresegmentación de detritos en muestras con mucha suciedad, que fue precisamente el error dominante del modelo base antes del ajuste.
- Licencia: el repositorio es MIT, pero dos ficheros derivan de `myang4218/cellposemodel` bajo Apache-2.0; conviene conservar la atribución correspondiente al redistribuirlos.
- No es un modelo de lenguaje: no admite prompts de texto, razonamiento, generación de código ni tool calling. Cualquier uso en esos ámbitos es inaplicable.
- Sin métricas publicadas de latencia, throughput ni consumo de VRAM, lo que dificulta dimensionar un despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LiangLabUMB/cellposecellcounter
- Aplicación (Space): https://huggingface.co/spaces/LiangLabUMB/cellposecellcounter
- Repositorio de origen de los pesos generales y baseline: https://huggingface.co/myang4218/cellposemodel
- Cellpose (repositorio y documentación): https://github.com/MouseLand/cellpose
- Paper de Cellpose-SAM: no disponible en la información proporcionada
- Paper original de Cellpose: no disponible en la información proporcionada
