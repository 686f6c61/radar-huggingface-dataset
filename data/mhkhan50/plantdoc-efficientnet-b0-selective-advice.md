# MHkhan50/plantdoc-efficientnet-b0-selective-advice

## Resumen

PlantDoc EfficientNet-B0 Selective Advice es un clasificador de imagenes para deteccion de enfermedades en hojas de cultivos, desarrollado por Muzammal Hussain (MHkhan50). El modelo no es un LLM sino una CNN EfficientNet-B0 preentrenada en ImageNet y ajustada sobre fotografias de campo del dataset PlantDoc, con 28 clases de cultivo-enfermedad. Su particularidad es que incorpora un mecanismo de prediccion selectiva: umbrales de confianza calibrados que deciden cuando responder con una clase y cuando abstenerse y derivar la foto a un agronomo.

El paquete incluye tres modelos EfficientNet-B0 entrenados con semillas 0, 1 y 2 cuyas probabilidades softmax se promedian para reducir varianza. Sobre las 220 fotos limpias de test de PlantDoc, el promedio de las tres semillas alcanza un 0.686 de exactitud en enfermedad exacta respondiendo a todas las fotos, y un 0.892 cuando solo responde al 50.5% de mayor confianza (umbral 0.597). Es relevante para desarrolladores que quieran integrar clasificacion fitosanitaria con gestion explicita de incertidumbre en lugar de forzar una prediccion siempre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientNet-B0 (CNN, preentrenada en ImageNet, libreria timm) |
| Parametros totales | no disponible (EfficientNet-B0 estandar, ~5.3M, no confirmado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificacion de imagen) |
| Tipos de cuantizacion | no disponible (pesos en precision completa, safetensors) |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (tres ficheros: efficientnet_b0_seed0/1/2.safetensors) |

## Arquitectura y entrenamiento

Se trata de un ensemble de tres EfficientNet-B0 independientes, cada uno con cabeza de clasificacion de 28 clases, preentrenados en ImageNet y ajustados sobre PlantDoc (Singh et al., 2020, CODS-COMAD). El pipeline de inferencia redimensiona a 288 px, aplica recorte central a 256 px y normalizacion estandar de ImageNet. Las probabilidades softmax de los tres modelos se promedian para obtener la prediccion final.

El autor realizo una auditoria de fuga de datos: detecto que 16 fotos del test oficial de PlantDoc eran copias de fotos de entrenamiento (11 con etiqueta distinta) y las elimino antes de evaluar, quedando 220 fotos limpias. Los umbrales de abstencion se calibraron sobre fotos de entrenamiento reservadas (held-out), no sobre test. Los pesos publicados se reentrenaron en un Mac con MPS en precision completa, con el mismo split, semillas y schedule que un estudio previo en GPU (Kaggle) que obtuvo 0.714 con el mismo metodo; el autor senala que la diferencia de seis fotos cae dentro del intervalo de confianza.

## Capacidades

- Clasificacion de imagen en 28 clases de cultivo-enfermedad (enfermedad exacta).
- Prediccion selectiva con dos umbrales calibrados: uno orientado a ~80% de precision (umbral 0.320, responde al 75.9% de las fotos, 0.802 de exactitud) y otro a ~90% (umbral 0.597, responde al 50.5%, 0.892 de exactitud).
- Mecanismo de abstencion: cuando la confianza no supera el umbral, el sistema deriva la foto a un agronomo en lugar de emitir una etiqueta.
- Ensemble de tres semillas con promediado de softmax para reducir varianza.
- Inferencia por lotes con PyTorch/timm y carga de pesos via safetensors y huggingface_hub.
- No soporta tool calling, agentes, texto ni capacidades multilingues: es exclusivamente un clasificador de imagenes.

## Casos de uso

- Aplicacion movil de campo para agricultores: el modelo clasifica una foto de hoja y, si la confianza no alcanza el umbral de 90%, muestra un mensaje pidiendo reenvio o consulta con agronomo, evitando diagnosticos erroneos en campo.
- Triaje en servicio de asesoria agronomica: un sistema recibe fotos de clientes, responde automaticamente las de alta confianza (50.5% del volumen con 0.892 de exactitud) y encola las dudosas para revision humana, reduciendo carga de trabajo sin sacrificar precision.
- Monitorizacion de cultivos con drones o robots: integracion del clasificador en un pipeline que procesa imagenes capturadas en parcela y marca las zonas con posible enfermedad para inspeccion presencial.
- Filtro previo en datasets agricolas: uso del umbral de abstencion para descartar imagenes ambiguas antes de etiquetado manual, acelerando la curacion de datos.
- Prototipo de investigacion en prediccion selectiva: el paquete sirve como ejemplo reproducible de calibracion de umbrales y auditoria de fuga de datos sobre PlantDoc.
- Sistema de alerta temprana en invernadero: clasificacion periodica de hojas con registro de confianza para decidir si se activa una revision agronomica o se continua monitorizando.
- Demo educativa de despliegue de modelos timm con safetensors y huggingface_hub, sin infraestructura de GPU dedicada.

## Benchmarks y rendimiento

Resultados sobre las 220 fotos limpias de test de PlantDoc (tras eliminar 16 con fuga):

| Configuracion | Exactitud enfermedad | Intervalo / notas |
|---|---|---|
| Semilla individual 0 | 0.668 | - |
| Semilla individual 1 | 0.673 | - |
| Semilla individual 2 | 0.659 | - |
| Media de 3 semillas, todas respondidas | 0.686 | [0.627, 0.745] |
| Umbral 80% (0.320), 75.9% respondidas | 0.802 | sobre fotos respondidas |
| Umbral 90% (0.597), 50.5% respondidas | 0.892 | sobre fotos respondidas |

El estudio previo en GPU (Kaggle) reporto 0.714 con el mismo metodo, exactitud de cultivo 0.87, sano vs enfermo 0.93 y un 2.3% de hojas enfermas clasificadas como sanas. El autor indica que esas cifras no se recalcularon para los pesos publicados.

## Requisitos de hardware

- VRAM estimada: muy baja, inferior a 1 GB para inferencia en precision completa con EfficientNet-B0 y lotes pequenos; el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con soporte PyTorch, incluidas RTX 3060/4060 o inferiores; tambien funciona en CPU y en Apple Silicon via MPS (el autor reentreno en Mac con MPS).
- Cabe en GPU consumer: si, en practicamente todas, y en CPU para inferencia puntual.
- Opciones de despliegue: PyTorch + timm (recomendado por el autor), exportacion a ONNX o TorchScript no documentada en la informacion disponible; vLLM, llama.cpp, Ollama y TGI no aplican (no es un LLM).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Clases | Contexto / entrada | Licencia | Notas |
|---|---|---|---|---|---|
| PlantDoc EfficientNet-B0 Selective Advice | EfficientNet-B0 x3 ensemble | 28 | imagen 288 -> crop 256 | CC BY 4.0 | Prediccion selectiva con umbrales calibrados |
| EfficientNet-B0 PlantDoc (sin ensemble) | EfficientNet-B0 | 28 | imagen | depende del autor | Referencia base; este modelo anade ensemble y abstencion |
| Otros clasificadores PlantDoc publicados | CNN variadas (ResNet, etc.) | 27-28 | imagen | variable | no disponible en la informacion proporcionada |

No se dispone de datos de benchmarks comparativos con otros modelos publicados en la informacion disponible.

## Limitaciones y advertencias

- Un unico dataset (PlantDoc) y un unico split; varias clases tienen menos de cinco fotos de test, por lo que las metricas por clase son poco fiables.
- Las etiquetas no fueron revisadas por un agronomo; puede haber errores de etiquetado en el dataset original.
- Riesgo de alucinacion controlado solo parcialmente: el 2.3% de hojas enfermas se clasificaron como sanas en el estudio previo, un falso negativo con impacto agronomico.
- Umbrales calibrados sobre fotos de entrenamiento reservadas, no sobre test; su transferencia a condiciones reales de campo (iluminacion, camara, especie) no esta validada.
- Es un prototipo de investigacion, no un servicio agronomico; el autor lo advierte explicitamente.
- Licencia CC BY 4.0: permite uso comercial con atribucion, pero el dataset PlantDoc no se incluye y debe obtenerse por separado bajo su propia licencia.
- No es un LLM: no genera texto, no soporta tool calling ni agentes; la salida es una distribucion de probabilidad sobre 28 clases.
- Los pesos se reentrenaron en MPS con diferencias menores respecto al estudio en GPU; las cifras de cultivo, sano/enfermo y falsos negativos no se recalcularon para estos pesos.

## Enlaces

- Hugging Face: https://huggingface.co/MHkhan50/plantdoc-efficientnet-b0-selective-advice
- Repositorio de codigo, auditoria de fuga y resultados: https://github.com/MHKhan50/smart-farming-advisory-agents
- Perfil del autor: https://masmatixinnovations.co.uk/muzammal-hussain.html
- ORCID: https://orcid.org/0009-0001-2570-5686
- Dataset PlantDoc (Singh et al., 2020, CODS-COMAD, CC BY 4.0): no se incluye en el repositorio; consultar la publicacion original para su descarga.
