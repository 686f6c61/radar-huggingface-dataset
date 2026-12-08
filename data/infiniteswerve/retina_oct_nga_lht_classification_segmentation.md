# InfiniteSwerve/retina_oct_nga_lht_classification_segmentation

## Resumen

Retina OCT nGA/LHyperT es un conjunto de modelos de vision transformer (ViT-L) ajustados para clasificacion binaria y localizacion de lesiones en tomografias de coherencia optica (OCT) de retina. Lo desarrolla InfiniteSwerve, a partir del modelo base OCTCube de Zixuan Liu et al., y esta empaquetado como bundle de MONAI. El modelo detecta dos biomarcadores asociados a la degeneracion macular asociada a la edad (DMAE): atrofia geografica naciente (nGA) y gran hipertransmision (LHyperT).

La relevancia del modelo radica en su enfoque multitarea: combina una cabeza de clasificacion lineal (dos logits binarios independientes) con un decodificador de segmentacion lineal sobre los tokens de parche, lo que permite no solo indicar la presencia de la lesion sino tambien localizarla horizontalmente en el volumen. Se distribuyen cinco checkpoints por variante (validacion cruzada de 5 pliegues) que se combinan por voto mayoritario para clasificacion y promediando los logits de segmentacion de los pliegues que votan afirmativamente.

El repositorio incluye dos variantes: model_250 (principal, preprocesado bilineal por corte y etiquetas LHT filtradas a >=250 um) y model_125 (secundaria, preprocesado trilineal de volumen completo y etiquetas LHT filtradas a >=125 um). El modelo esta pensado exclusivamente para investigacion; no es un dispositivo medico ni ha sido aprobado por ninguna agencia reguladora.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | OCTCube ViT-L (depth 24, dim 1024, heads 16, patch 16, t_patch 3) + cabeza de clasificacion lineal + decodificador de segmentacion lineal |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de 48 cortes de 256x256) |
| Tipos de cuantizacion | no disponible (checkpoints .pth en precision original) |
| Idiomas soportados | no disponible (modelo de imagen, sin capacidades linguisticas) |
| Licencia | Apache 2.0 (modelo base OCTCube bajo BSD-2-Clause) |
| Formato de pesos | .pth (checkpoints PyTorch con diccionario de modelo, epoch y args de entrenamiento) |

## Arquitectura y entrenamiento

El modelo parte del encoder OCTCube ViT-L, un vision transformer con profundidad 24, dimension 1024, 16 cabezas de atencion, tamano de parche 16 y tamano de parche temporal 3. Sobre el encoder se anaden dos cabezas: una cabeza de clasificacion lineal que produce dos logits binarios independientes (uno por clase, con sigmoid por clase) y un decodificador de segmentacion lineal sobre los tokens de parche con dos canales (nga y lht) y upsampling trilineal.

Durante el ajuste fino se congelaron los bloques 0-15 del encoder, mientras que los bloques 16-23, los embeddings y la cabeza de clasificacion se entrenaron. Los checkpoints contienen el state dict del modelo, la epoca y los argumentos de entrenamiento saneados (rutas de origen redactadas, estado del optimizador eliminado). Se entrenaron cinco pliegues por variante, combinados en inferencia mediante voto mayoritario (>=3/5 pliegues con sigmoid > 0.5) para clasificacion y promediando los logits de segmentacion de los pliegues que votan afirmativamente para la localizacion. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset (mas alla de la cohorte privada NascentGA) ni si se empleo RLHF o DPO (no aplicable en un modelo de vision).

## Capacidades

- Clasificacion binaria de dos biomarcadores OCT: atrofia geografica naciente (nGA) y gran hipertransmision (LHyperT).
- Localizacion de lesiones mediante mapas de segmentacion por clase (dos canales: nga, lht) que indican presencia y extension horizontal, no delineacion precisa por pixel.
- Procesamiento de volumenes OCT de 48 cortes con redimensionado a 256x256 (bilineal por corte en model_250, trilineal de volumen completo en model_125).
- Ensemble de 5 pliegues con voto mayoritario para clasificacion y promedio de logits para segmentacion.
- Dos variantes de umbral de etiquetado LHT (>=250 um y >=125 um) para distintos criterios de sensibilidad.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un modelo puramente visual).

## Casos de uso

- Investigacion en DMAE: el modelo permite clasificar volumenes OCT de cohortes de estudio para identificar casos de nGA y LHyperT, con AUC de 0.987 y 0.948 respectivamente en validacion, lo que lo hace util para cribado en entornos de investigacion.
- Analisis retrospectivo de bases de datos OCT: dado su ensemble de 5 pliegues y su capacidad de procesar volumenes completos, puede aplicarse a la reclasificacion automatizada de series historicas de Heidelberg Spectralis.
- Localizacion de lesiones para revision experta: los mapas de segmentacion por clase permiten al oftalmologo localizar la extension horizontal de la lesion y priorizar la revision de cortes concretos.
- Comparacion de criterios de etiquetado: las variantes model_250 y model_125 permiten estudiar el efecto del umbral de filtrado LHT (250 um frente a 125 um) en la deteccion, util en estudios metodologicos.
- Generacion de etiquetas debiles para entrenamiento: las salidas de clasificacion y localizacion pueden usarse como preetiquetado en pipelines de anotacion de nuevos datasets OCT.
- Control de calidad en pipelines de imagen medica: el modelo puede integrarse en un bundle MONAI para preprocesado y validacion automatizada de volumenes antes de analisis posteriores.
- Docencia y validacion de algoritmos: al reproducir bit a bit los numeros del paper con estos pesos, sirve como referencia reproducible en comparativas de metodos de deteccion de nGA.

## Benchmarks y rendimiento

| Metrica | nGA | LHyperT |
|---|---|---|
| AUC clasificacion (model_250, validacion agrupada 5 pliegues, n=719) | 0.987 | 0.948 |
| AUPRC clasificacion (model_250, validacion agrupada 5 pliegues, n=719) | 0.958 | 0.926 |
| AUC localizacion por corte (cabezas ajustadas, media sobre pliegues) | 0.980 (a) / 0.975 (b) | 0.967 (a) / 0.964 (b) |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible. La model card indica que la clasificacion reproduce bit a bit los numeros reportados en el paper asociado a partir de estos pesos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 12.1 GB, lo que incluye los 10 checkpoints (5 pliegues x 2 variantes). Un ViT-L con depth 24 y dim 1024 requiere del orden de varios GB en FP32 por checkpoint, por lo que la inferencia de un solo pliegue cabe en GPUs de 16-24 GB; el ensemble completo de 5 pliegues requiere cargar varios modelos o ejecutarlos secuencialmente.
- GPU recomendadas: no disponible en la informacion; por tamano del encoder, se recomienda al menos una GPU con 16 GB (RTX 4090, A100, H100) para inferencia comoda de un pliegue.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) para un pliegue; el ensemble de 5 pliegues puede requerir ejecucion secuencial o mayor VRAM.
- Opciones de despliegue: bundle MONAI (configs/inference.json y configs/inference_model_125.json) que gestiona preprocesado, ensemble de 5 pliegues y umbrales de visualizacion (nGA 0.20 / LHT 0.17); carga directa con torch.load de los checkpoints .pth.
- Latencia y throughput: no disponibles en la informacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Retina OCT nGA/LHyperT (este) | no disponible (ViT-L, depth 24, dim 1024) | Volumen OCT de 48 cortes a 256x256 | AUC 0.987 nGA / 0.948 LHyperT | Apache 2.0 | Hugging Face (InfiniteSwerve) |
| OCTCube (base, zucksliu/OCTCubeM) | no disponible | Volumen OCT | no disponible | BSD-2-Clause | Hugging Face (zucksliu) |
| Otros modelos de clasificacion OCT | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos alternativos en la informacion proporcionada para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Solo para investigacion: no es un dispositivo medico, no esta aprobado por FDA ni ninguna agencia reguladora y no debe usarse en decision clinica.
- Entrenado en una unica cohorte privada (NascentGA); no se incluye validacion externa, por lo que la generalizacion a otras poblaciones o escaneres no esta demostrada.
- Los mapas de segmentacion localizan presencia y extension horizontal de la lesion, pero no son delineaciones precisas por pixel.
- No se distribuyen datos de pacientes con el modelo.
- Riesgo de sesgo por la composicion de la cohorte de entrenamiento (no detallada en la informacion disponible).
- Riesgo de alucinacion o falsos positivos/negativos en volumenes fuera de distribucion; los umbrales de visualizacion (nGA 0.20 / LHT 0.17) son especificos del bundle y deben validarse en cada contexto.
- Los checkpoints tienen las rutas de origen redactadas y el estado del optimizador eliminado, lo que limita la reproducibilidad exacta del entrenamiento.
- La licencia Apache 2.0 del modelo convive con la BSD-2-Clause del modelo base OCTCube; conviene revisar ambas para uso comercial, aunque el uso previsto es solo de investigacion.
- No dispone de soporte linguistico ni de capacidades de agente; su uso esta restringido a analisis de imagen OCT.

## Enlaces

- Hugging Face: https://huggingface.co/InfiniteSwerve/retina_oct_nga_lht_classification_segmentation
- Modelo base OCTCube: https://huggingface.co/zucksliu/OCTCubeM
- MONAI model zoo (bundle): retina_oct_nga_lht_classification_segmentation (referenciado en la model card)
