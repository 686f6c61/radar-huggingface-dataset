# janiharman/nnunet-bts

## Resumen

nnunet-bts es un modelo de segmentación de tumores cerebrales en imágenes de resonancia magnética (MRI), publicado en Hugging Face por el usuario janiharman. No se trata de un modelo de lenguaje: es un modelo de segmentación de imágenes médicas construido sobre el framework nnU-Net v2, un pipeline de segmentación automática ampliamente utilizado en la comunidad de imagen médica. El modelo segmenta tres regiones tumorales (núcleo necrótico, edema peritumoral y tumor realzado) a partir de cuatro secuencias de MRI co-registradas.

El modelo se entrenó sobre el dataset BraTS (identificado como `Dataset501_BraTSGen`) con configuración `3d_fullres` y validación cruzada de 5 folds. Su innovación principal es un trainer personalizado, `nnUNetTrainer_BrainMask`, que modifica únicamente la función de pérdida para penalizar explícitamente las predicciones de tumor fuera de la máscara cerebral, sin cambiar arquitectura, optimizador ni aumentación de datos.

Es relevante para investigadores en neuroimagen y oncología radioterápica que necesiten un baseline reproducible de segmentación tumoral, aunque su licencia GPL y su carácter de "solo investigación" limitan su uso en producción clínica. El repositorio ocupa 3,8 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nnU-Net v2, configuración `3d_fullres` con planes `nnUNetResEncUNetMPlans` (U-Net 3D con bloques residuales) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en punto flotante, checkpoint `.pth`) |
| Idiomas soportados | no aplica (no es un modelo de lenguaje) |
| Licencia | GPL |
| Formato de pesos | checkpoint PyTorch (`checkpoint_final.pth`) dentro de `Dataset501_BraTSGen.zip` |

## Arquitectura y entrenamiento

La arquitectura es la generada automáticamente por nnU-Net v2 para la configuración `3d_fullres` con los planes `nnUNetResEncUNetMPlans`, es decir, una U-Net 3D con bloques residuales que opera sobre volúmenes completos de MRI. La entrada son cuatro canales correspondientes a las secuencias T1n, T1c, T2w y T2-FLAIR, co-registradas y con el cráneo eliminado (skull-stripped), en formato NIfTI. La salida es un mapa de etiquetas con cuatro clases: fondo (0), núcleo necrótico NCR (1), edema peritumoral ED (2) y tumor realzado ET (3).

El entrenamiento utiliza el modo basado en regiones de nnU-Net con tres regiones solapadas (whole tumor, tumor core y enhancing tumor), cada una con salida sigmoide, y validación cruzada de 5 folds (0-4). La modificación clave es el trainer `nnUNetTrainer_BrainMask`: los vóxeles fuera de la máscara cerebral reciben la etiqueta de ignorar (4), de modo que la pérdida Dice + BCE solo se calcula dentro del cerebro, y se añade un término extra de BCE con peso 2,0 (`OUTSIDE_WEIGHT = 2.0`) que empuja la probabilidad de tumor a cero en todos los vóxeles y regiones fuera del cerebro. Ambos términos se aplican en cada nivel de supervisión profunda. En inferencia no se necesita máscara cerebral: basta con las cuatro secuencias de MRI. No se especifican en la información disponible el número de tokens, la composición del dataset ni si hubo RLHF/DPO (no aplica en este dominio).

## Capacidades

- Segmentación 3D de tumores cerebrales en MRI multicanal (T1n, T1c, T2w, T2-FLAIR).
- Predicción de tres regiones tumorales solapadas: whole tumor, tumor core y enhancing tumor.
- Etiquetado voxel a voxel con cuatro clases (fondo, NCR, ED, ET).
- Restricción implícita de predicciones al interior del cerebro gracias a la pérdida personalizada.
- Inferencia con ensembling de los 5 folds para mayor robustez, o con un solo fold para mayor velocidad.
- Ejecución en GPU (recomendada) o CPU (mucho más lenta).
- No soporta tool calling, agentes, razonamiento multi-step ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Investigación en segmentación tumoral: servir como baseline reproducible sobre BraTS para comparar nuevas arquitecturas o funciones de pérdida, gracias a su configuración nnU-Net estándar y sus 5 folds.
- Preprocesado de pipelines de neuroimagen: generar máscaras tumorales automáticas antes de análisis radiómicos o volumétricos en estudios de cohorte.
- Evaluación de la penalización fuera del cerebro: el trainer `nnUNetTrainer_BrainMask` permite estudiar el efecto de restringir predicciones a la máscara cerebral en métricas de falsos positivos.
- Docencia y formación: ejemplo práctico de entrenamiento con nnU-Net v2, trainers personalizados y validación cruzada en imagen médica.
- Segmentación de apoyo en radiocirugía experimental: obtener volúmenes de tumor core y enhancing tumor para planificación preliminar en entornos de investigación, nunca como dispositivo médico.
- Benchmarking de hardware: medir tiempos de inferencia 3D fullres con ensembling de folds en distintas GPU para dimensionar infraestructura de imagen médica.
- Desarrollo de herramientas de anotación asistida: preanotar casos BraTS para que radiólogos revisen y corrijan, reduciendo el tiempo de etiquetado manual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; la configuración `3d_fullres` con U-Net residual 3D sobre volúmenes cerebrales completos requiere típicamente GPU con memoria amplia, pero no se confirma cifra.
- GPU recomendadas: no disponible; el autor solo indica que se recomienda encarecidamente una GPU.
- Compatibilidad con GPU de consumo: no confirmada; el ensembling de 5 folds incrementa los requisitos frente a un solo fold.
- Opciones de despliegue: nnU-Net v2 (`nnUNetv2_predict`), con soporte de CPU mediante `-device cpu`.
- Latencia y throughput: no disponibles; el autor menciona variantes `_pilot` y `_smoke` usadas para pruebas de tiempo, pero no publica cifras.

## Comparativa con modelos similares

| Modelo | Framework | Tarea | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nnunet-bts (este) | nnU-Net v2 | Segmentación BraTS 3D | 4 secuencias MRI | GPL | Hugging Face |
| Otros modelos nnU-Net BraTS | nnU-Net v2 | Segmentación BraTS 3D | 4 secuencias MRI | variable | no disponible en la información |
| Modelos de segmentación médica basados en transformers | no disponible | Segmentación médica | variable | variable | no disponible en la información |

No se dispone de datos comparativos de rendimiento ni de alternativas concretas en la información proporcionada.

## Limitaciones y advertencias

- Uso exclusivamente de investigación: el modelo no es un dispositivo médico y no ha sido validado para toma de decisiones clínicas.
- Licencia GPL: impone obligaciones de copyleft que pueden restringir su integración en productos propietarios; revisar compatibilidad antes de uso comercial.
- Dependencia de un trainer personalizado: es obligatorio copiar `nnUNetTrainer_BrainMask.py` en la instalación de nnU-Net para cargar el checkpoint.
- Requiere entrada muy específica: cuatro secuencias co-registradas, skull-stripped y con el orden de canales exacto de `dataset.json`.
- Riesgo de falsos negativos o positivos en tumores atípicos o fuera de la distribución de BraTS; no se documentan métricas de validación externa.
- Sesgos potenciales derivados de la composición del dataset BraTS, no detallada en la información disponible.
- El ensembling de 5 folds aumenta el coste computacional; el uso de un solo fold reduce la robustez.
- No se especifican parámetros totales, requisitos de VRAM ni tiempos de inferencia, lo que dificulta la planificación de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/janiharman/nnunet-bts
- nnU-Net v2 (repositorio oficial): no disponible en la información proporcionada
- Dataset BraTS: no disponible en la información proporcionada
- Paper de nnU-Net: no disponible en la información proporcionada
- Blog o demo: no disponible en la información proporcionada
