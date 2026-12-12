# Mirahror/wasp2-deepfake-detector

## Resumen

WASP-2 (AI Button) v2 es un detector de deepfakes y de imagenes generadas por IA desarrollado por el usuario Mirahror y publicado en Hugging Face bajo licencia Apache 2.0. El modelo aborda un problema concreto: distinguir imagenes reales de imagenes sinteticas o manipuladas, un caso de uso cada vez mas relevante para moderacion de contenido, verificacion periodistica y sistemas antifraude. Su propuesta tecnica se apoya en una arquitectura de dos ramas que combina senales visuales en el dominio espacial con artefactos en el dominio de la frecuencia.

La rama principal emplea ConvNeXt-Tiny (pesos preentrenados de `facebook/convnext-tiny-224`) para extraer caracteristicas RGB, mientras que una segunda rama aplica una transformada rapida de Fourier bidimensional (2D FFT) junto con un filtro paso alto para capturar patrones de alta frecuencia y artefactos de textura tipicos de los generadores de imagenes. La cabeza de clasificacion se ha ajustado finamente durante 6 epocas, alcanzando un 95,05 % de accuracy y un ROC-AUC de 0,9917 en el conjunto de test declarado por el autor.

El repositorio es pequeno (0,1 GB) y no registra descargas en el momento de la consulta. La model card es muy escueta: no documenta el dataset de entrenamiento, el numero de parametros totales, los idiomas ni los formatos de pesos disponibles, por lo que varias especificaciones de esta ficha deben marcarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dual-branch: ConvNeXt-Tiny (RGB) + rama 2D FFT con filtro paso alto |
| Parametros totales | no disponible (el backbone ConvNeXt-Tiny tiene ~28 M, pero el total del modelo dual no se documenta) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica a la tarea de clasificacion de imagen) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (el repositorio ocupa 0,1 GB; no se especifica safetensors, PyTorch binario ni ONNX) |

## Arquitectura y entrenamiento

El modelo sigue un diseno de dos ramas en paralelo. La primera procesa la imagen en RGB mediante un backbone ConvNeXt-Tiny preentrenado en ImageNet, del que se aprovechan las caracteristicas visuales de alto nivel. La segunda aplica una transformada de Fourier 2D seguida de un filtro paso alto, de modo que la red recibe explicitamente informacion sobre las frecuencias altas de la imagen, donde los generadores difusos y GAN suelen dejar huellas reconocibles (patrones de rejilla, ruido espectral anomalo, suavizado de texturas). Las representaciones de ambas ramas se fusionan antes de la cabeza de clasificacion binaria.

El ajuste fino se realizo durante 6 epocas segun la model card. No se especifican el numero de imagenes de entrenamiento, la composicion del dataset, el origen de las muestras reales y sinteticas, ni si se aplicaron tecnicas de aumento de datos o regularizacion. Tampoco se documenta el uso de RLHF, DPO ni tecnicas de destilacion, algo esperable en un clasificador de vision. La innovacion principal es, por tanto, la incorporacion de la rama espectral como complemento a las caracteristicas RGB, un enfoque habitual en la literatura de deteccion de imagenes generadas.

## Capacidades

- Clasificacion binaria de imagenes: real frente a sintetica o manipulada (deepfake).
- Deteccion de artefactos de frecuencia y textura mediante la rama FFT y el filtro paso alto.
- Extraccion de caracteristicas RGB de alta calidad gracias al backbone ConvNeXt-Tiny preentrenado.
- Salida de probabilidad calibrable (el ROC-AUC de 0,9917 sugiere una buena separacion entre clases).
- No soporta generacion de texto, codigo ni razonamiento.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de modo thinking, vision generativa, audio ni otras capacidades multimodales mas alla de la entrada de imagen.

## Casos de uso

- Moderacion de contenido en plataformas: el modelo puede integrarse en un pipeline de subida de imagenes para marcar automaticamente contenido sintetico antes de su publicacion, reduciendo la carga de revision manual.
- Verificacion periodistica: un redactor puede pasar una imagen sospechosa por el clasificador y obtener una probabilidad de manipulacion como primera senal de alarma antes de una verificacion humana.
- Antifraude en verificacion de identidad (KYC): como capa adicional en sistemas de onboarding, el detector puede senalar imagenes de documento o selfies generadas por IA.
- Deteccion de avatares falsos en redes sociales: escaneo periodico de perfiles sospechosos para identificar fotos de perfil sinteticas.
- Investigacion en forense digital: uso como baseline o componente de un ensemble en estudios sobre deteccion de imagenes generadas, gracias a su rama espectral documentada.
- Filtrado en marketplaces y anuncios clasificados: deteccion de fotos de producto generadas o manipuladas para evitar fraude comercial.
- Automatizacion de auditorias de datasets: revision de corpus de imagenes para descartar muestras sinteticas antes de usarlas en entrenamiento de otros modelos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el conjunto de test (antes y despues del ajuste fino):

| Etapa | Accuracy | Precision | Recall | F1-Score | ROC-AUC |
|---|---|---|---|---|---|
| Baseline (cabeza sin entrenar) | 0,5086 | no disponible | no disponible | 0,5969 | 0,6196 |
| Ajuste fino v2 (6 epocas) | 0,9505 | 0,9585 | 0,9244 | 0,9412 | 0,9917 |

No se han publicado resultados comparativos con otros detectores de deepfake en la informacion disponible, ni se detalla la composicion del conjunto de test.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision FP32 para el backbone ConvNeXt-Tiny; el modelo completo dual probablemente se mantiene por debajo de 2 GB, aunque el dato exacto no esta documentado.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4090); tambien es viable en CPU para inferencia por lotes pequenos.
- Cabe en GPU consumer: si, con amplio margen, dado el tamano del repositorio (0,1 GB).
- Opciones de despliegue: al no documentarse el formato de pesos, no se puede confirmar compatibilidad con vLLM, llama.cpp, Ollama o TGI (herramientas orientadas a modelos de lenguaje). El despliegue natural seria via PyTorch o TorchScript/ONNX si el autor los exporta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| WASP-2 v2 (este modelo) | Dual-branch ConvNeXt + FFT | no disponible | no aplica | Accuracy 0,9505; ROC-AUC 0,9917 (test propio) | Apache 2.0 | Hugging Face |
| Alternativas de deteccion de deepfake | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada, por lo que no es posible establecer una comparativa rigurosa con alternativas de la misma categoria.

## Limitaciones y advertencias

- La model card no documenta el dataset de entrenamiento ni el de test, lo que impide evaluar la generalizacion a generadores no vistos.
- El modelo se ha ajustado durante solo 6 epocas; el riesgo de sobreajuste al conjunto de entrenamiento no puede descartarse sin mas informacion.
- No se especifican sesgos conocidos; al ser un clasificador de imagenes, puede heredar sesgos del backbone ConvNeXt preentrenado en ImageNet.
- Riesgo de falsos positivos en imagenes reales con texturas de alta frecuencia (ruido de sensor, patrones textiles, imagenes comprimidas con artefactos).
- Riesgo de falsos negativos frente a generadores muy recientes o tecnicas de posprocesado que eliminen las huellas espectrales.
- No se documentan limitaciones de idioma porque el modelo no procesa texto.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni documentacion sobre el origen de los datos de entrenamiento.
- Para produccion se recomienda validar el modelo en un conjunto propio y representativo antes de desplegarlo, dado que las metricas publicadas provienen de un unico test no descrito.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mirahror/wasp2-deepfake-detector
- Backbone ConvNeXt-Tiny: https://huggingface.co/facebook/convnext-tiny-224
