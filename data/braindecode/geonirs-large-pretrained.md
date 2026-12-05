# braindecode/geonirs-large-pretrained

## Resumen

GeoNIRS-Large es un codificador (*encoder*) preentrenado para señales de espectroscopía funcional del infrarrojo cercano (fNIRS), publicado por el grupo de investigación de Quanying Liu (Li et al., 2026) y redistribuido en Hugging Face por el proyecto braindecode. Se trata de un modelo fundacional específico de modalidad: no procesa texto ni imágenes, sino series temporales de concentración de hemoglobina oxigenada (HbO) y desoxigenada (HbR) medidas en el cuero cabelludo. Resuelve el problema de la escasez de datos etiquetados en neuroimagen funcional, ofreciendo una representación preentrenada que se puede afinar o sondear linealmente para tareas downstream como decodificación de estados cognitivos o clasificación de patologías.

La arquitectura es un transformer con compresor de canales y condicionamiento geométrico: incorpora la posición física de cada par fuente-detector mediante un MLP sobre coordenadas 3D, lo que permite manejar montajes heterogéneos entre estudios. El modelo tiene 24.394.304 parámetros (aproximadamente 24,4 M), una dimensión de embedding de 384, 6 capas y 12 cabezas de atención. Se preentrenó sobre 22 conjuntos de datos públicos que suman 827,04 horas de registro.

La relevancia actual reside en que es uno de los primeros modelos fundacionales de fNIRS con pesos abiertos y una integración limpia en una librería consolidada (braindecode), lo que baja la barrera para reutilizar representaciones en lugar de entrenar desde cero con cohortes pequeñas. La release incluye solo el codificador: la cabeza de clasificación debe construirse y ajustarse para cada tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con compresor de canales y condicionamiento geometrico (MLP sobre posiciones fuente-detector) |
| Parametros totales | 24.394.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventanas de hasta 150 muestras a 5 Hz (30 s); 15 filas de embedding posicional temporal |
| Tipos de cuantizacion | no disponible (pesos en float32 safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (no aplica; modalidad de senal fNIRS) |
| Licencia | other (sin fichero de licencia en el repositorio original; pesos propiedad de los autores de GeoNIRS) |
| Formato de pesos | safetensors (mas config.json y convert.py) |

## Arquitectura y entrenamiento

El modelo sigue un diseno de transformer encoder con dos componentes distintivos. Primero, un compresor de canales que reduce la dimensionalidad de las senales multicanal mediante un bloque feed-forward con LayerNorm (`ffn_norm`) y proyecciones lineales, de modo que el modelo tolera montajes con distinto numero de canales. Segundo, un modulo de geometria que codifica la posicion 3D de cada par fuente-detector (almacenada en `loc[3:9]` de `chs_info` en MNE) a traves de un MLP con ratio 2.0 y una escala geometrica de 25,46 mm (`geometry_scale = 0.02546058255683924`). Las proyecciones de cromoforo recorren las dimensiones `(384, 192, 96, 128)`, con `feature_dim=128`.

El preentrenamiento se realizo sobre 22 conjuntos de datos (827,04 horas en total) con un objetivo de reconstruccion cruzada entre cromoforos: el checkpoint original incluye dos decodificadores (`hbo_to_hbr_decoder` y `hbr_to_hbo_decoder`) que se eliminan en esta release, dejando 259 tensores en el encoder. La entrada esperada son HbO y HbR en µmol/L remuestreadas a 5 Hz, con z-score por registro sobre canales y tiempos validos, en ventanas de como maximo 150 muestras; los valores NaN marcan muestras ausentes. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa, algo esperable en un modelo de senal y no de lenguaje.

## Capacidades

- Extraccion de caracteristicas (`return_features=True`) de ventanas de fNIRS para usarlas como representacion en tareas downstream.
- Clasificacion con cabeza configurable (`n_outputs`) tras fine-tuning o linear probing.
- Manejo de montajes heterogeneos mediante `chs_info` y el modulo de geometria.
- Tolerancia a canales ausentes o muestras corruptas mediante `ch_mask` y valores NaN.
- Agregacion temporal configurable (por ejemplo, `pool="mean_std"`).
- Procesamiento por lotes de ventanas de hasta 30 s a 5 Hz.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: no es un modelo de lenguaje.
- No tiene capacidades multilingues, de vision ni de audio.

## Casos de uso

- Decodificacion de carga cognitiva: usar las features del encoder como entrada a un clasificador lineal para distinguir niveles de esfuerzo mental en tareas de memoria de trabajo, aprovechando que el modelo ya ha visto 827 horas de registros diversos.
- Deteccion de estados hemodinamicos en neurorehabilitacion: afinar la cabeza sobre datos de pacientes para clasificar activacion cortical durante tareas motoras, con la ventaja de que el encoder maneja montajes distintos sin reentrenar desde cero.
- Investigacion clinica en trastornos neurologicos: linear probing sobre las representaciones para discriminar sujetos sanos frente a patologicos en cohortes pequenas, donde entrenar un transformer desde cero seria inviable.
- Armonizacion entre estudios: explotar el condicionamiento geometrico para transferir un modelo entrenado en un montaje a otro con distinta disposicion de optodos, reduciendo el coste de recalibracion.
- Preprocesado y control de calidad: usar la reconstruccion cruzada HbO/HbR o las features para detectar segmentos con artefactos o canales degradados antes del analisis estadistico.
- Prototipado rapido en interfaces cerebro-computador (BCI) basadas en fNIRS: sustituir el entrenamiento ad hoc por un fine-tuning corto del encoder, acelerando la puesta en marcha de clasificadores de intencion motora o cognitiva.
- Docencia y reproducibilidad: servir como referencia abierta para comparar metodos de representacion en fNIRS dentro de pipelines braindecode/MNE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta verificaciones de equivalencia numerica tras la conversion (60 de 60 comparaciones bit a bit identicas, diferencia absoluta maxima 0.0) frente al checkpoint original, no metricas de tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float32 para los 24,4 M de parametros; el cuello de botella es el tamano de lote y la longitud de ventana, no el modelo.
- GPU recomendadas: cualquier GPU con al menos 2 GB, incluidas GTX 1650, RTX 3050 o superiores; para entrenamiento, RTX 4090 o A100 aceleran el barrido de hiperparametros.
- Cabe holgadamente en GPU de consumo e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: PyTorch nativo y braindecode (`GeoNIRS.from_pretrained`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a esta modalidad.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GeoNIRS-Large (este) | 24,4 M | 150 muestras (30 s a 5 Hz) | fNIRS (HbO/HbR) | other | Hugging Face via braindecode |
| Alternativas fNIRS fundacionales | no disponible | no disponible | fNIRS | no disponible | no disponible |
| Modelos EEG fundacionales (p. ej. braindecode) | no disponible | no disponible | EEG | no disponible | no disponible |

No se dispone en la informacion proporcionada de modelos comparables con especificaciones verificables de la misma categoria; la comparativa queda pendiente de datos publicos.

## Limitaciones y advertencias

- Solo se distribuye el encoder: la cabeza de clasificacion (`final_layer`) no esta incluida y debe construirse y entrenarse; usar el modelo sin fine-tuning o linear probing no produce predicciones utiles.
- La licencia es "other" y el repositorio original no contiene fichero de licencia, por lo que el uso comercial requiere contactar con los autores de GeoNIRS.
- El modelo esta disenado exclusivamente para fNIRS; no procesa texto, imagen ni audio, y no debe evaluarse con benchmarks de lenguaje.
- La ventana de entrada esta limitada a 150 muestras (30 s a 5 Hz); secuencias mas largas requieren troceado y agregacion externa.
- La sensibilidad a la geometria depende de que `chs_info` contenga posiciones fuente-detector correctas; montajes mal documentados degradaran las representaciones.
- Riesgo de sesgo por la composicion de los 22 datasets de preentrenamiento (poblaciones, paradigmas y equipos concretos); no se documenta analisis de sesgo ni de equidad.
- Riesgo de sobreajuste en cohortes pequenas al afinar todas las capas; se recomienda linear probing o fine-tuning parcial como primera opcion.
- No hay resultados de benchmarks publicados en la informacion disponible, por lo que el rendimiento real en tareas downstream debe validarse empiricamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/braindecode/geonirs-large-pretrained
- Repositorio original GeoNIRS: https://github.com/GeoNIRS/GeoNIRS/tree/81f8995e5c3aa6b70e55812b194fc04e4e7ea5b7/checkpoint
- Documentacion de `braindecode.models.GeoNIRS`: https://braindecode.org/stable/generated/braindecode.models.GeoNIRS.html
- Paper (arXiv): https://arxiv.org/abs/2610.17845
