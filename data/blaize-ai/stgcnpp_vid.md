# Blaize-AI/STGCNPP_VID

## Resumen

ST-GCN++ - VID es un modelo de reconocimiento de acciones basado en grafos espacio-temporales (Spatial-Temporal Graph Convolutional Network, ST-GCN) entrenado desde cero para deteccion de violencia a partir de esqueletos humanos. Lo publica Blaize-AI como parte de su catalogo de modelos optimizados para sus aceleradores de inferencia en el borde (edge AI), en concreto la familia Xplorer basada en el procesador GSP (Graph Streaming Processor). No es un modelo de lenguaje: procesa secuencias de keypoints, no texto, por lo que su relevancia es para pipelines de vision por computador en vigilancia y analitica de video.

El modelo toma como entrada dos personas, cada una con 17 keypoints en formato COCO, a lo largo de clips de 64 fotogramas. Fusiona en una etapa temprana las coordenadas de las articulaciones con su movimiento (joint y joint-motion), resultando en una entrada de 6 canales. Se entrena sobre el dataset VID, que contiene clips equilibrados de violencia y no violencia en diversos contextos, en su variante con caras difuminadas.

La publicacion en Hugging Face es un artefacto de despliegue: el repositorio incluye un unico fichero en formato `.bm` (Blaize Model) cuantizado en BF16 con resolucion de entrada 34x64, listo para cargarse con el Blaize Picasso SDK. El modelo original proviene de PyTorch y del framework pyskl, con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Spatial-Temporal Graph Convolutional Network (ST-GCN++, variante de pyskl) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de 64 fotogramas por clip |
| Tipos de cuantizacion | BF16 (variante publicada); el SDK soporta ademas INT8 y AMP |
| Idiomas soportados | no aplica (modelo de vision, no de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.bm` (Blaize Model), optimizado para aceleradores Blaize Xplorer |
| Entrada | 2 personas x 17 keypoints COCO, joint + joint-motion (6 canales), 64 fotogramas |
| Resolucion de entrada | 34 x 64 (variante publicada) |
| Tarea | Clasificacion binaria violencia / no violencia |

## Arquitectura y entrenamiento

ST-GCN++ es una evolucion de las redes de convolucion sobre grafos espacio-temporales para esqueletos. El grafo se construye sobre las articulaciones humanas (17 keypoints COCO) y las aristas conectan articulaciones vecinas en el espacio y en el tiempo. La variante ST-GCN++ de pyskl incorpora mejoras sobre el ST-GCN original, como modulos de atencion y una mejor agregacion de las contribuciones espaciales y temporales. En este caso concreto, la entrada fusiona de forma temprana las coordenadas de las articulaciones con su movimiento (6 canales en total) para dos personas simultaneas a lo largo de 64 fotogramas.

El entrenamiento se realiza desde cero sobre el dataset VID, que contiene clips de video equilibrados de violencia y no violencia en contextos variados, en su variante con caras difuminadas (blurred). El modelo original en PyTorch proviene del repositorio pyskl (version 0.1.0, Copyright 2018-2019 Open-MMLab). Blaize no ha modificado el codigo fuente, pero ha aplicado optimizaciones especificas de hardware para que el modelo se ejecute en sus aceleradores GSP. No se dispone de informacion sobre el numero de tokens, epocas, composicion exacta del dataset ni sobre si se aplicaron tecnicas de RLHF o DPO (no aplicables a un modelo de clasificacion de acciones).

## Capacidades

- Clasificacion binaria de secuencias de esqueletos en violencia / no violencia.
- Procesamiento de dos personas simultaneas por clip (17 keypoints COCO cada una).
- Fusion temprana de posicion articular y movimiento articular (6 canales de entrada).
- Ventana temporal de 64 fotogramas por inferencia.
- Inferencia optimizada para aceleradores Blaize Xplorer mediante el Picasso SDK.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision general, tool calling, agentes ni capacidades multilingues.
- No dispone de modo de razonamiento (thinking mode), audio ni otras capacidades especiales.

## Casos de uso

- Deteccion de violencia en videovigilancia: el modelo clasifica clips de 64 fotogramas de esqueletos de dos personas y permite disparar alertas cuando se detecta violencia, ejecutandose en el borde sobre aceleradores Blaize para reducir latencia y ancho de banda.
- Analitica de seguridad en transporte publico: integrado en camaras con procesamiento local, filtra episodios de violencia sin enviar video crudo a la nube, lo que reduce costes y mejora la privacidad al trabajar solo con keypoints.
- Monitorizacion en entornos sanitarios o residencias: deteccion de agresiones entre personas en tiempo real, con la ventaja de que el modelo consume esqueletos y no imagenes identificables.
- Control de acceso y seguridad perimetral: combinado con un extractor de poses previo, clasifica interacciones entre dos individuos y activa protocolos de aviso.
- Investigacion en reconocimiento de acciones: sirve como referencia reproducible de ST-GCN++ entrenado en VID con licencia Apache-2.0 para comparar arquitecturas de grafos en tareas de deteccion de violencia.
- Despliegue en dispositivos de borde con recursos limitados: al estar optimizado para GSP y cuantizado en BF16, encaja en escenarios donde no hay GPU disponible y se requiere bajo consumo.
- Filtrado previo en pipelines de analitica de video: reduce el volumen de clips que llegan a un revisor humano o a un modelo de segundo nivel, actuando como clasificador de primera etapa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Requiere un acelerador de IA Blaize Xplorer y el Blaize Picasso SDK instalado y configurado.
- El fichero publicado esta en BF16; el SDK soporta ademas INT8 y AMP, lo que reduce el consumo y el tamano del modelo a costa de precision.
- No se especifica VRAM ni memoria on-chip necesaria; depende del acelerador Xplorer concreto.
- No esta pensado para ejecutarse en GPU de consumo (RTX 4090, etc.) ni en CPU con llama.cpp, Ollama, vLLM o TGI; el formato `.bm` es propietario de Blaize.
- Se puede inspeccionar el modelo con `blaize-modeltool info -i hf://Blaize-AI/STGCNPP_VID/STGCNPP_VID_bf16_34_64.bm`.
- No se dispone de datos de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Tarea | Entrada | Formato / despliegue | Licencia |
|---|---|---|---|---|
| ST-GCN++ - VID (este modelo) | Deteccion de violencia binaria | 2 personas x 17 keypoints, 64 frames, 34x64 | `.bm` para Blaize Xplorer | Apache-2.0 |
| ST-GCN++ original (pyskl) | Reconocimiento de acciones general | Esqueletos, configurable | PyTorch (`.pth`) | Apache-2.0 |
| ST-GCN original | Reconocimiento de acciones general | Esqueletos, configurable | PyTorch | MIT |
| Modelos de accion basados en video (p. ej. SlowFast, X3D) | Reconocimiento de acciones desde RGB | Video RGB | PyTorch / ONNX | variable |

La comparativa con alternativas de la misma categoria (deteccion de violencia desde esqueletos) no esta disponible en la informacion proporcionada. Las alternativas de la tabla son referencias genericas de la familia de modelos de reconocimiento de acciones.

## Limitaciones y advertencias

- Modelo de clasificacion binaria: no genera texto ni razona; cualquier uso fuera de deteccion de violencia desde esqueletos no es valido.
- Depende de un extractor de poses previo que produzca 17 keypoints COCO para dos personas; errores en la extraccion degradan la clasificacion.
- Entrenado sobre el dataset VID en su variante con caras difuminadas; puede presentar sesgos respecto a contextos, camaras, iluminacion o demografias no representadas.
- Riesgo de falsos positivos y negativos en escenas con oclusiones, mas de dos personas o movimientos rapidos fuera de la ventana de 64 fotogramas.
- No se han publicado metricas de precision, recall ni F1 en la informacion disponible; no se debe asumir un rendimiento concreto en produccion.
- El formato `.bm` solo es utilizable con hardware Blaize y el Picasso SDK; no es portable a otras plataformas sin reconversion.
- La licencia Apache-2.0 permite uso comercial, pero Blaize declara que el modelo es contenido de terceros y no ofrece garantias ni asume responsabilidad sobre su uso o posibles infracciones de propiedad intelectual.
- El uso en vigilancia conlleva obligaciones legales y eticas (RGPD, consentimiento, supervision humana); el modelo no sustituye la decision de un operador.

## Enlaces

- Hugging Face: https://huggingface.co/Blaize-AI/STGCNPP_VID
- Blaize: https://www.blaize.com
- Modelo original (pyskl): https://github.com/kennymckormick/pyskl
- Dataset VID: https://doi.org/10.7910/DVN/N4LNZD
