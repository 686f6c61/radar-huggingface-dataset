# anonymoussubmission257/CropCode

## Resumen

CropCode es una familia de seis modelos de reconstruccion 3D y fenotipado de plantas desarrollada por un autor anonimo (identificador `anonymoussubmission257`) en el marco de un paper sobre agricultura de precision. El modelo resuelve un problema concreto: a partir de una fotografia, una imagen de profundidad o una nube de puntos de una planta (basta con una de las tres modalidades), reconstruye la nube de puntos completa de la planta y estima sus parametros procedurales (altura, numero de hojas y un registro por hoja).

La familia cubre dos especies (sorgo y maiz) y tres escenarios de complejidad creciente: plantas aisladas (`-generalist`), hileras de cultivo con plantas vecinas en el encuadre (`-row`) y filas de campo con plantas reales (`-field`). Todos los modelos comparten la misma arquitectura ViT-Base de 114 M de parametros, con pesos en fp32 safetensors de 457 MB cada uno, y se distribuyen bajo licencia Apache 2.0.

La relevancia actual reside en su enfoque multimodal con tolerancia a la ausencia de modalidades (entrenado con enmascaramiento, de ahi el tag `masked-autoencoder`) y en la distincion explicita entre escenarios controlados y campo real, algo poco habitual en modelos de fenotipado vegetal. El repositorio incluye muestras de entrada, un script de inferencia y resultados de referencia por muestra, lo que facilita la evaluacion rapida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-Base (Vision Transformer), multimodal con masked autoencoder |
| Parametros totales | 114 M por modelo (6 modelos en la familia) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa imagenes de 224x224 y nubes de puntos) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en fp32) |
| Idiomas soportados | no aplica (modelo de vision 3D, sin capacidades linguisticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32), 457 MB por modelo |

## Arquitectura y entrenamiento

Cada modelo es un ViT-Base de 114 M de parametros que procesa tres flujos de entrada posibles: imagen RGB de 224x224 normalizada con ImageNet y fondo negro, imagen de profundidad codificada de 1x224x224 (0 para fondo) y nube de puntos centrada y escalada a la esfera unidad. La arquitectura es multimodal y se entrena con un esquema de masked autoencoder: el modelo aprende a reconstruir la nube de puntos objetivo y a predecir parametros procedurales a partir de entradas parcialmente enmascaradas, de modo que en inferencia puede operar con una sola modalidad (`rgb`, `depth` o `pc`) o con las tres a la relacion de enmascaramiento del entrenamiento (`all`).

El entrenamiento se organiza en tres etapas: una etapa generalista destilada para plantas aisladas (epoch 100), un fine-tune sobre hileras simuladas con vecinos en el encuadre (epoch 100) y un fine-tune final sobre filas de campo reales (epoch 26). El numero de tokens de entrenamiento y la composicion exacta del dataset no estan disponibles en la informacion proporcionada; el codigo de entrenamiento y evaluacion se publica en un repositorio anonimo enlazado desde la model card. Los parametros procedurales nunca se pasan como entrada: en inferencia se rellenan con ceros.

## Capacidades

- Reconstruccion 3D de plantas: genera la nube de puntos completa de la planta en metros, centrada como la nube de entrada, y la escribe en `pred_cloud.ply`.
- Estimacion de parametros procedurales: altura de planta, numero de hojas y un registro por hoja, exportados en `recipe.json`.
- Entrada multimodal flexible: acepta fotografia, imagen de profundidad o nube de puntos, y funciona con una sola de ellas o con las tres combinadas.
- Robustez a la ausencia de modalidades mediante enmascaramiento, lo que permite desplegar con sensores parciales (por ejemplo, solo camara RGB).
- Reconstruccion en contexto de hilera: los modelos `-row` reconstruyen la planta central a partir de una vista de toda la fila, con plantas vecinas en el encuadre.
- Adaptacion a campo real: los modelos `-field` estan afinados sobre filas de plantas reales; en sorgo ademas estiman el recuento de hojas.
- Evaluacion integrada: el script calcula distancia de Chamfer, altura y recuento de hojas frente a la verdad cuando la muestra la incluye (`summary.json`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades linguisticas: es un modelo de vision 3D especializado.

## Casos de uso

- Fenotipado de alto rendimiento en invernadero: procesar fotografias de plantas aisladas de sorgo o maiz con `sorghum-generalist` o `maize-generalist` para obtener altura, numero de hojas y nube de puntos sin necesidad de escaneres 3D dedicados, usando solo RGB.
- Monitorizacion de ensayos de mejora genetica: reconstruir la geometria de cada planta de una parcela experimental y comparar parametros procedurales entre lineas para seleccionar genotipos con arquitectura de dosel deseada.
- Agricultura de precision con drones o robots de campo: alimentar los modelos `-field` con imagenes de filas reales capturadas por camaras a bordo para estimar altura y densidad de hojas por planta en recorridos automatizados.
- Digital twin de cultivos: generar nubes de puntos y recetas procedurales que alimenten simuladores de crecimiento o modelos de transferencia radiativa para estimar interceptacion de luz.
- Estimacion de biomasa y vigor: usar la altura y el recuento de hojas predichos como variables proxy en pipelines de analisis de vigor y estrés hidrico.
- Control de calidad en semilleros: inspeccionar lotes de plantulas con una sola modalidad (por ejemplo, profundidad de una camara de bajo coste) y detectar plantas anomalas por desviacion en altura o numero de hojas.
- Investigacion en vision 3D multimodal: servir de base para estudiar tecnicas de masked autoencoder y fusion de modalidades en dominios con datos escasos, reutilizando los pesos Apache 2.0.

## Benchmarks y rendimiento

Los datos disponibles son resultados de referencia sobre muestras individuales (no conjuntos de test completos), con distancia de Chamfer en 1e-4 m^2, altura en metros y recuento de hojas predicho/real:

| Especie | Tipo | Modelo | Entrada | Chamfer | Altura | Hojas |
|---|---|---|---|---|---|---|
| sorgo | planta | `sorghum-generalist` | all | 12,83 | 0,63 / 0,66 | 13 / 13 |
| sorgo | planta | `sorghum-generalist` | rgb | 6,32 | 0,66 / 0,66 | 13 / 13 |
| sorgo | planta | `sorghum-generalist` | depth | 3,22 | 0,65 / 0,66 | 13 / 13 |
| sorgo | planta | `sorghum-generalist` | pc | 7,73 | 0,62 / 0,66 | 12 / 13 |
| sorgo | hilera | `sorghum-row` | all | 27,9 | 0,73 / 0,66 | 15 / 13 |
| sorgo | campo | `sorghum-row` | all | 257,7 | 1,22 / 2,00 | 24 / 14 |
| sorgo | campo | `sorghum-field` | all | 56,69 | 1,89 / 2,00 | 13 / 14 |
| maiz | planta | `maize-generalist` | all | 5,42 | 1,09 / 1,18 | 11 / 11 |
| maiz | planta | `maize-generalist` | rgb | 4,57 | 1,05 / 1,18 | 11 / 11 |
| maiz | planta | `maize-generalist` | depth | 2,89 | no disponible | no disponible |

La tabla completa esta en `samples/reference_results.csv`. El autor advierte que son elementos individuales y no cifras de benchmark; el paper reporta los resultados sobre los conjuntos de test. No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros), que ademas no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: cada modelo tiene 114 M de parametros en fp32 (457 MB de pesos); con activaciones y buffers para imagenes de 224x224 y nubes de puntos, la inferencia cabe holgadamente en menos de 2 GB de VRAM.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; una RTX 3060, RTX 4060 o superior es suficiente. Para procesar lotes grandes, una RTX 4090, A100 o H100 acelera el throughput, aunque el modelo no las requiere.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (GTX 1660, RTX 2060 en adelante) e incluso en CPU, ya que los resultados de referencia se generaron en CPU con seed 0.
- Opciones de despliegue: el repositorio incluye un script `inference.py` basado en PyTorch; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a un modelo de vision 3D). El despliegue natural es PyTorch nativo o exportacion a ONNX/TorchScript por parte del usuario.
- Latencia y throughput: no disponibles en la informacion proporcionada; los resultados de referencia se obtuvieron en CPU y el autor indica que una reejecucion da los mismos numeros salvo diferencias en los ultimos digitos flotantes segun el numero de hilos de CPU.

## Comparativa con modelos similares

No se dispone de modelos comparables directos en la informacion proporcionada. La model card no cita alternativas ni lineas base, y no se han encontrado en la busqueda web modelos publicos de reconstruccion 3D de plantas con la misma combinacion de modalidades y parametros procedurales. Como referencia interna, la propia familia CropCode se compara consigo misma en la tabla de benchmarks: los modelos `-field` superan claramente a los `-row` en campo real (Chamfer 56,69 frente a 257,7 en sorgo), lo que refleja la importancia del fine-tune especifico de dominio.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| CropCode (familia) | 114 M | no aplica | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: el entrenamiento se limita a sorgo y maiz; el rendimiento en otras especies o variedades morfologicamente distintas no esta validado.
- Riesgo de error en campo real: la distancia de Chamfer en la muestra de campo de sorgo con `sorghum-row` es de 257,7 (1e-4 m^2), muy superior a la de plantas aisladas, y la altura estimada (1,22 m frente a 2,00 m reales) muestra un sesgo significativo; se recomienda usar los modelos `-field` en produccion.
- Recuento de hojas: en la muestra de campo de sorgo, `sorghum-row` predice 24 hojas frente a 14 reales; el recuento solo es fiable en los modelos afinados para campo.
- Limitaciones de contexto e idioma: no aplica idioma; el modelo no procesa texto ni mantiene conversaciones. La resolucion de entrada esta fijada en 224x224 y las nubes de puntos deben normalizarse a la esfera unidad con el factor de escala en metros.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor publica bajo identidad anonima (`anonymoussubmission257`) y el codigo de entrenamiento esta en un repositorio anonimo, lo que puede complicar la atribucion y el soporte a largo plazo.
- Caveat para produccion: los resultados publicados son de muestras individuales, no de conjuntos de test; es necesario validar con datos propios antes de desplegar. El modelo no incluye calibracion de incertidumbre ni deteccion de entradas fuera de distribucion.
- Dependencia de la preparacion de datos: la conversion de entradas propias debe replicar exactamente los loaders del repositorio de codigo; pequenas desviaciones en normalizacion o escala degradan la reconstruccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anonymoussubmission257/CropCode
- Codigo de entrenamiento y evaluacion: https://anonymous.4open.science/r/CropCode
- Resultados de referencia completos: `samples/reference_results.csv` dentro del repositorio del modelo
- Paper: no disponible en la informacion proporcionada
