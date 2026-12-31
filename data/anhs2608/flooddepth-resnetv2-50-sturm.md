# anhs2608/flooddepth-resnetv2-50-sturm

## Resumen

El modelo `anhs2608/flooddepth-resnetv2-50-sturm` es un clasificador de imagen basado en ResNet-v2-50, afinado por el usuario anhs2608 sobre el conjunto de datos STURM-FloodDepth Flooded Cars. Su tarea es predecir uno de cinco niveles de inundacion (de 0, no inundado, a 4, el mas profundo) a partir de un recorte RGB de 224 x 224 pixeles de un vehiculo. No es un modelo de lenguaje: es un modelo de vision por computador para clasificacion de imagenes, empaquetado en formato `tf-keras` y distribuido con licencia Apache 2.0.

El modelo se presenta como una replicacion de un estudio previo sobre estimacion de profundidad de inundaciones a partir de coches, y resulta relevante porque publica de forma transparente sus resultados, incluida la advertencia de que no alcanza el macro-F1 de 0,73 reportado en el estudio original y de que parte del conjunto de test comparte imagen fuente con el de entrenamiento, lo que puede inflar las metricas. Es, por tanto, un modelo de investigacion con utilidad acotada y documentacion honesta sobre sus limitaciones.

El backbone es ResNet-v2-50 preentrenado en ImageNet (TF Hub, version 4) con todas las capas reentrenadas. El entrenamiento se realizo sobre 2.692 recortes del split oficial de entrenamiento, con Adam, learning rate 0,000184, dropout 0,327896, batch size 8, 76 epocas, label smoothing 0,1 y regularizacion L2 de 0,0001.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-v2-50 (CNN, backbone TF Hub ImageNet v4, todas las capas afinadas) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada 224 x 224 RGB) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | TensorFlow/Keras (`tf_keras`, directorio `model_E0_finetune`) |

## Arquitectura y entrenamiento

Se trata de una red neuronal convolucional ResNet-v2-50 preentrenada en ImageNet (TF Hub, version 4) y afinada por completo (todas las capas) para clasificacion de cinco clases. La entrada es un recorte RGB de 224 x 224 con valores 0 a 255; el escalado se realiza dentro del propio modelo. La salida son cinco probabilidades correspondientes a los niveles 0 a 4 de inundacion.

El entrenamiento utilizo el split oficial de entrenamiento de STURM-FloodDepth Flooded Cars (2.692 recortes) con Adam, learning rate 0,000184, dropout 0,327896, batch size 8, 76 epocas, label smoothing 0,1 y L2 0,0001. No se documenta en la informacion disponible el uso de tecnicas adicionales como aumento de datos, decodificacion especulativa ni atencion lineal, al no tratarse de un modelo generativo.

## Capacidades

- Clasificacion de imagen en cinco clases: nivel 0 (no inundado) a nivel 4 (mas profundo).
- Entrada especifica: recorte RGB de un coche a 224 x 224, valores 0 a 255.
- Salida de cinco probabilidades (softmax) por recorte.
- Sin soporte de tool calling ni function calling.
- Sin soporte de agentes ni razonamiento multi-paso.
- Sin capacidades multilingues (no procesa texto).
- Sin modo de razonamiento, vision general, audio ni otras modalidades: solo clasificacion de recortes de coches.

## Casos de uso

- Estimacion de profundidad de inundacion a partir de imagenes de trafico: el modelo clasifica recortes de coches en cinco niveles, lo que permite asignar una profundidad aproximada al agua en funcion de cuanto cubre al vehiculo.
- Analisis de imagenes de vigilancia o camaras de trafico en episodios de inundacion: se pueden recortar los coches detectados y pasar cada recorte al clasificador para obtener un mapa de niveles de inundacion por zona.
- Investigacion academica en vision por computador aplicada a desastres: sirve como linea base reproducible (codigo y pesos publicos) para comparar con modelos propios sobre STURM-FloodDepth.
- Etiquetado asistido de datasets de inundaciones: las predicciones pueden priorizar revision humana de recortes, aunque con las cautelas de fiabilidad descritas mas abajo.
- Prototipos de sistemas de alerta temprana: integrado en un pipeline que detecte coches y clasifique su nivel de sumersion, puede aportar una senal complementaria, nunca la decision final sobre seguridad vial.
- Evaluacion de robustez y generalizacion: el modelo permite estudiar el dominio de aplicacion (coches, condiciones de iluminacion, camaras) y medir la brecha entre el split oficial y datos externos como el piloto de Hanoi.

## Benchmarks y rendimiento

| Datos de test | Macro-F1 | Accuracy |
|---|---|---|
| Split oficial de test (340 recortes) | 0,642 (IC 95 %: 0,589-0,693) | 0,644 |
| Piloto de Hanoi (113 recortes, niveles 0-3) | 0,572 (IC 95 %: 0,404-0,684) | 0,655 |

El estudio original reporta un macro-F1 de 0,73 para su modelo afinado; esta replicacion no alcanza ese valor. Ademas, en el split oficial el 65,0 % de los recortes de test comparten imagen fuente con un recorte de entrenamiento, por lo que la primera fila puede ser optimista.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un ResNet-v2-50 (unos 25 millones de parametros en el backbone estandar), la inferencia en precision completa suele requerir del orden de 1-2 GB de VRAM, aunque el dato no esta confirmado en la informacion proporcionada.
- GPU recomendadas: no disponible; cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) deberia ser suficiente para inferencia por lotes pequenos, pero no hay datos oficiales.
- Cabe en GPU consumer: previsiblemente si, dado el tamano del backbone, aunque no hay confirmacion en la informacion disponible.
- Opciones de despliegue: la model card indica carga con `tf_keras.models.load_model("model_E0_finetune", custom_objects={"KerasLayer": hub.KerasLayer})`, lo que requiere TensorFlow, `tf_keras` y `tensorflow_hub`. No se documentan exportaciones a ONNX, TorchScript, vLLM, llama.cpp ni Ollama (no aplica a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| anhs2608/flooddepth-resnetv2-50-sturm | no disponible (ResNet-v2-50) | Imagen 224 x 224 RGB | Macro-F1 0,642 (test oficial) | Apache 2.0 | Hugging Face |
| Modelo del estudio original (STURM-FloodDepth) | no disponible | no disponible | Macro-F1 0,73 reportado | no disponible | no disponible |
| Otros clasificadores ResNet-v2-50 en ImageNet | ~25 M (backbone estandar) | Imagen 224 x 224 RGB | No aplica (tarea distinta) | variable | TF Hub / Hugging Face |

No se dispone de otros modelos comparables especificamente entrenados para niveles de inundacion en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion restringido a recortes de coches; no debe usarse por si solo para decidir si una carretera es segura.
- En el piloto de Hanoi, 10 de 16 recortes de nivel 3 fueron predichos como nivel 2 (mas superficial que la etiqueta), lo que indica una tendencia a subestimar la profundidad en casos graves.
- El 65,0 % de los recortes de test del split oficial comparten imagen fuente con el de entrenamiento, por lo que las metricas de ese split pueden estar sobreestimadas.
- El macro-F1 obtenido (0,642) queda por debajo del 0,73 del estudio original.
- Sesgos conocidos: no documentados de forma explicita, aunque el dominio se limita a coches y a las condiciones de las imagenes de STURM-FloodDepth y del piloto de Hanoi.
- Riesgo de alucinacion: no aplica en el sentido de modelos generativos, pero si existe riesgo de clasificacion erronea con confianza alta en condiciones fuera de distribucion.
- Limitaciones de contexto o idioma: no aplica (modelo de vision sin texto); la limitacion es de dominio visual (recortes de coche a 224 x 224).
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; aun asi, el autor advierte explicitamente contra su uso como unico criterio de seguridad vial.
- Caveat para produccion: pensado como modelo de investigacion; requiere validacion en el dominio de despliegue y, preferiblemente, supervision humana en decisiones criticas.

## Enlaces

- Hugging Face: https://huggingface.co/anhs2608/flooddepth-resnetv2-50-sturm
- Web del proyecto y paper: https://yancytran.github.io/flood-level-replication/
- Codigo: https://github.com/yancytran/flood-level-replication
- Dataset STURM-FloodDepth Flooded Cars: https://doi.org/10.5281/zenodo.14833532
