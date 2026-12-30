# eyadmohammed76/truthlens-ai-model

## Resumen

TruthLens AI es un clasificador binario de imagenes desarrollado por el usuario de Hugging Face eyadmohammed76, orientado a distinguir entre imagenes reales y generadas por inteligencia artificial. El modelo se publica como un artefacto de Keras con un fichero de pesos y una model card minima, sin documentacion extendida sobre arquitectura interna, datos de entrenamiento mas alla del dataset citado ni regimen de licencia.

La model card indica que se trata de una red convolucional (CNN) entrenada sobre el dataset Tiny-GenImage (licencia CC BY-NC-SA 4.0) y reporta un Macro F1 y una accuracy de 0,9271 sobre un conjunto de test de 2250 muestras. El pipeline de entrada es una imagen RGB recortada al centro, redimensionada a 224x224 con interpolacion bilineal y normalizada dividiendo por 255, con salida sigmoide que representa la probabilidad de que la imagen sea generada por IA.

Su relevancia actual es limitada pero concreta: cubre una tarea de deteccion de contenido sintetico cada vez mas demandada en moderacion de plataformas, verificacion de medios y control de fraude, aunque el modelo presenta senales claras de ser un prototipo experimental (0 descargas, 0 likes, repositorio de 0.0 GB, sin licencia declarada) que requeriria validacion adicional antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (red convolucional), libreria Keras |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen 224x224 RGB) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | artefacto Keras (repo de 0.0 GB; no se especifica si .keras, .h5 o SavedModel) |

## Arquitectura y entrenamiento

La model card describe el modelo como una CNN para clasificacion binaria (Real frente a AI-Generated). No se detalla el numero de capas, el backbone convolucional empleado, la funcion de perdida, el optimizador, el numero de epocas ni si se aplico data augmentation. Tampoco se especifica el numero de parametros ni el coste computacional de inferencia.

El unico dato de entrenamiento disponible es el dataset utilizado: Tiny-GenImage, publicado por TheKernel01 en Hugging Face bajo licencia CC BY-NC-SA 4.0. El preprocesado de entrada esta documentado con precision: imagen RGB, recorte central (center-crop), redimensionado a 224x224 con interpolacion bilineal y normalizacion /255. La salida es un score sigmoide que indica la probabilidad de que la imagen sea AI-Generated. No se menciona ninguna innovacion tecnica adicional (atencion, decodificacion especulativa, tecnicas de calibracion, etc.).

## Capacidades

- Clasificacion binaria de imagenes: devuelve un score sigmoide que estima la probabilidad de que una imagen haya sido generada por IA.
- Procesamiento de imagenes RGB con preprocesado fijo: center-crop, resize bilineal a 224x224 y normalizacion /255.
- Inferencia mediante Keras, lo que permite cargarlo en TensorFlow/Keras o exportarlo a otros runtimes (TFLite, ONNX) si el autor no lo impide.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision multimodal descriptiva, tool calling, soporte de agentes, capacidades multilingues ni modo de razonamiento.
- No se documentan capacidades adicionales como deteccion de multiples generadores, localizacion de regiones sinteticas ni explicabilidad.

## Casos de uso

- Moderacion de contenido en plataformas: filtrar imagenes subidas por usuarios y marcar como sospechosas aquellas con score alto de AI-Generated antes de revision humana. El modelo es ligero (entrada 224x224) y adecuado para un primer filtro en pipelines de moderacion.
- Verificacion de medios en redaccion: como apoyo a periodistas para senalar imagenes potencialmente sinteticas en piezas informativas, siempre con revision humana posterior dado el riesgo de falsos positivos.
- Control de fraude en marketplaces: detectar imagenes de producto generadas por IA en anuncios, un patron frecuente en estafas de comercio electronico.
- Deteccion de perfiles falsos en redes sociales: analizar avatares y fotos de perfil para identificar cuentas automatizadas o identidades fabricadas.
- Investigacion academica sobre deteccion de deepfakes y contenido sintetico: servir como linea base reproducible (con su Macro F1 de 0,9271 sobre 2250 muestras) para comparar con otros clasificadores.
- Filtrado previo en datasets de entrenamiento: descartar imagenes sinteticas antes de construir corpus de vision por computador para evitar contaminacion de datos.
- Verificacion en flujos de KYC o seguros: como senal auxiliar para detectar documentacion o fotografias manipuladas, integrado en un sistema con multiples comprobaciones.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| Macro F1 | 0,9271 | Test (n=2250) |
| Accuracy | 0,9271 | Test (n=2250) |

No se han publicado resultados de benchmarks adicionales ni comparativas con otros detectores en la informacion disponible. Tampoco se detalla la composicion del conjunto de test (proporcion real/sintetica, generadores incluidos, resolucion original de las imagenes).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible al no conocerse el numero de parametros; por el tipo de tarea (CNN con entrada 224x224) es previsible que sea inferior a 1 GB en FP32, pero es una estimacion no confirmada por el autor.
- GPU recomendadas: no disponible. Cualquier GPU consumer moderna (RTX 3060 o superior) deberia ser suficiente para una CNN de clasificacion a 224x224, aunque no hay datos del autor.
- Cabe en GPU consumer: previsiblemente si, dado el perfil de la tarea, sin confirmacion oficial.
- Opciones de despliegue: carga nativa en Keras/TensorFlow; exportacion potencial a TFLite, ONNX Runtime o TensorRT si el autor no restringe la conversion. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no aplica a un modelo de vision).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| TruthLens AI (eyadmohammed76) | CNN binaria Real vs AI | no disponible | Imagen 224x224 RGB | Macro F1 0,9271 (n=2250) | no disponible | Hugging Face, 0 descargas |
| Alternativas de deteccion de imagenes IA | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada; la model card no cita baselines ni trabajos relacionados. Se recomienda al lector buscar detectores publicados sobre el mismo dataset Tiny-GenImage para establecer una comparacion justa.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados. Al entrenarse sobre Tiny-GenImage, el modelo puede estar sesgado hacia los generadores y dominios representados en ese dataset y degradarse frente a generadores no vistos.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existe riesgo de falsos positivos y falsos negativos en la clasificacion; el autor no reporta matriz de confusion ni tasa de error por clase.
- Limitaciones de contexto o idioma: no aplica idioma; la entrada esta restringida a imagenes RGB con preprocesado fijo (center-crop, 224x224, bilineal, /255). Imagenes con otra relacion de aspecto o resolucion pueden requerir el mismo pipeline para resultados comparables.
- Restricciones de licencia: el modelo no declara licencia propia en Hugging Face, pero el dataset de entrenamiento (Tiny-GenImage) es CC BY-NC-SA 4.0, lo que implica restricciones de uso no comercial y obligaciones de atribucion y share-alike que pueden extenderse al modelo derivado. Antes de uso comercial es imprescindible aclarar la licencia con el autor.
- Caveats para produccion: repositorio de 0.0 GB y 0 descargas, lo que sugiere que los pesos pueden no estar subidos o el repo esta incompleto; sin versionado, sin model card detallada, sin parametros declarados y sin pruebas de robustez frente a compresion JPEG, reescalado o ataques adversariales. No se recomienda su uso en produccion sin validacion independiente y sin confirmar la disponibilidad real de los pesos.
- La fecha de creacion y actualizacion del repositorio (2026-12-30) es posterior a la fecha actual, lo que anade incertidumbre sobre la trazabilidad del artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/eyadmohammed76/truthlens-ai-model
- Dataset Tiny-GenImage: https://huggingface.co/datasets/TheKernel01/Tiny-GenImage
- No se han encontrado en la informacion disponible papers, blogs, repositorios de codigo ni demos adicionales.
