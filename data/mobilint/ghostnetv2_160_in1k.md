# mobilint/ghostnetv2_160_in1k

## Resumen

`mobilint/ghostnetv2_160_in1k` es un paquete de despliegue del clasificador de imagenes GhostNetV2 en su variante de 160 canales de ancho, derivado del checkpoint `timm/ghostnetv2_160.in1k` de la libreria PyTorch Image Models (timm). Lo publica Mobilint, fabricante de aceleradores NPU (familia ARIES), como artefacto compilado en formato MXQv7 junto con los pesos ONNX, pensado para ejecutarse sobre su toolchain y hardware propio en lugar de en PyTorch estandar.

El modelo resuelve clasificacion de imagenes sobre las 1000 clases de ImageNet-1k con un coste computacional muy bajo: GhostNetV2 es una CNN ligera basada en modulos Ghost y un mecanismo de atencion espacial DFC (Decoupled Fully Connected) que aproxima atencion de largo alcance con operaciones baratas. En la verificacion de release 1.5.1 publicada por Mobilint alcanza un 77,462 % de top-1 sobre las 50.000 imagenes de validacion de ImageNet, con una retencion del 99,54 % respecto al modelo de referencia.

Su relevancia es acotada pero practica: no es un modelo de proposito general, sino un artefacto de inferencia empaquetado para un runtime concreto (libreria `mobilint`, modos `single`, `multi`, `global4` y `global8`). Resulta util para quien integre clasificacion de imagenes de bajo coste en dispositivos con NPU ARIES, y como referencia reproducible de un pipeline de compilacion y evaluacion de modelos de vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN GhostNetV2 (modulos Ghost + atencion DFC), variante de 160 canales |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, clasificacion de imagen) |
| Tipos de cuantizacion | no disponible (artefacto MXQv7 precompilado; no se detalla el esquema de cuantizacion) |
| Idiomas soportados | no aplica (entrada de imagen, salida de 1000 clases de ImageNet-1k) |
| Licencia | Apache-2.0 (codigo timm Apache-2.0; la model card del checkpoint declara apache-2.0) |
| Formato de pesos | MXQv7 (artefacto principal, 20.217.404 bytes) y ONNX; origen en timm/PyTorch |

## Arquitectura y entrenamiento

GhostNetV2 es una red convolucional para clasificacion de imagenes. Su bloque Ghost genera mapas de caracteristicas "fantasma" mediante convoluciones baratas a partir de un numero reducido de convoluciones completas, lo que reduce FLOPs y parametros frente a una CNN convencional de capacidad similar. La version V2 anade el modulo DFC (Decoupled Fully Connected attention), que descompone la atencion espacial en dos operaciones lineales separadas (horizontal y vertical) para capturar dependencias de largo alcance con coste casi lineal respecto al numero de pixeles. La variante `160` hace referencia al ancho de canales de la red.

El entrenamiento del checkpoint original se realizo sobre ImageNet-1k, segun indica la model card de timm. No se dispone de informacion sobre el numero exacto de tokens o imagenes vistas, recetas de aumento de datos, optimizador, ni sobre tecnicas de destilacion o ajuste fino. El artefacto publicado por Mobilint no reentrena el modelo: lo compila y lo evalua. La verificacion de release 1.5.1 (run `20261206T043833Z-0a064c2b`, toolchain `2ce0bc8a4676`) reporta un top-1 de 0,77462 sobre 50.000 muestras de ImageNet, con una retencion de precision del 99,5374 % respecto al modelo de referencia, y un SHA-256 de `1702570a8fbb10794f4b47afb67f6e1ba487e4547794ccf46fad92f541961ed0`.

## Capacidades

- Clasificacion de imagenes en las 1000 clases de ImageNet-1k, con salida de probabilidades por clase.
- Inferencia de bajo coste computacional, adecuada para dispositivos con recursos limitados.
- Ejecucion en los modos declarados `single`, `multi`, `global4` y `global8` del runtime de Mobilint.
- Empaquetado en formato MXQv7 para su uso con la libreria `mobilint` y el toolchain ARIES.
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes, capacidades multilingues, vision generativa, audio ni modo de razonamiento.

## Casos de uso

- Clasificacion de imagenes en dispositivos edge con NPU ARIES: el artefacto MXQv7 esta compilado para los modos de ejecucion del runtime de Mobilint, de modo que se carga directamente sin conversion adicional y se ejecuta sobre el acelerador con un coste de memoria de unos 20 MB de pesos.
- Filtrado y preetiquetado de imagenes a gran escala: con un top-1 del 77,5 % sobre ImageNet-1k, el modelo sirve para descartar categorias obvias o generar etiquetas preliminares en pipelines de curación de datasets antes de una revision humana o de un modelo mayor.
- Clasificacion de capturas en aplicaciones moviles o de camara: su tamano reducido permite incrustarlo en flujos de captura para organizar fotos por categoria sin salir del dispositivo.
- Moderacion preliminar de contenido por categoria de imagen: como primera etapa de un pipeline en cascada, descarta imagenes que no requieren analisis de un modelo mayor, reduciendo el coste total de inferencia.
- Control de calidad industrial por tipo de pieza o defecto visual: reentrenando la cabeza de clasificacion sobre un dataset propio (fine-tuning sobre el backbone GhostNetV2) se obtiene un clasificador ligero para inspeccion en linea.
- Benchmarking y validacion de toolchains de compilacion: el paquete incluye run de release, hash de toolchain, SHA-256 del artefacto y metricas reproducibles, por lo que es util como caso de prueba para verificar que una version del compilador no degrada la precision.
- Deteccion de imagenes fuera de dominio en preprocesado: usando la confianza de la prediccion sobre las 1000 clases como proxy, se pueden marcar imagenes que no encajan en el dominio esperado antes de pasarlas a etapas posteriores.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Notas |
|---|---|---|---|
| Top-1 accuracy | 0,77462 (77,462 %) | ImageNet val, 50.000 muestras | Release check 1.5.1, run `20261206T043833Z-0a064c2b` |
| Retencion de top-1 | 99,5374 % | ImageNet val | Respecto al modelo de referencia |
| Protocolo | `imagenet/imagenet-top1@1` | `imagenet/val/all-50000` | — |

No se han publicado en la informacion disponible resultados de top-5, latencia ni throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el artefacto MXQv7 ocupa 20.217.404 bytes (aproximadamente 20 MB), por lo que el peso en memoria es muy reducido.
- GPU recomendadas: no se especifican. El artefacto esta orientado a NPU de Mobilint (familia ARIES); para ejecucion en GPU seria necesario usar el checkpoint original de timm en PyTorch u ONNX.
- Cabe en GPU consumer: si, en cualquier GPU consumer actual, dado el tamano del modelo; no hay datos de latencia publicados.
- Opciones de despliegue: runtime y libreria `mobilint` con el toolchain ARIES (modos `single`, `multi`, `global4`, `global8`); para el checkpoint original, timm/PyTorch u ONNX Runtime.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/ghostnetv2_160_in1k | no disponible | imagen 224x224 (estandar timm) | 77,462 % (verificado en este paquete) | Apache-2.0 | Hugging Face, formato MXQv7/ONNX |
| timm/ghostnetv2_160.in1k | no disponible | imagen | no disponible en la informacion | Apache-2.0 | Hugging Face, pesos PyTorch |
| Otras CNN ligeras de timm (p. ej. MobileNetV3, EfficientNet-Lite) | no disponible | imagen | no disponible en la informacion | Apache-2.0 en la mayoria | Hugging Face / timm |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa numerica con alternativas concretas.

## Limitaciones y advertencias

- El artefacto esta compilado para el runtime de Mobilint y los modos `single`, `multi`, `global4` y `global8`; no es un checkpoint PyTorch generico y no se puede cargar directamente con `transformers` ni con timm sin recurrir al modelo original.
- La evaluacion publicada se limita a top-1 sobre ImageNet-1k; no hay datos de top-5, robustez ante corrupciones, sesgo por clase ni comportamiento fuera de dominio.
- Al estar entrenado solo con ImageNet-1k, el modelo cubre 1000 clases fijas y no generaliza a categorias arbitrarias sin reentrenamiento de la cabeza de clasificacion.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existe riesgo de clasificaciones erroneas con alta confianza en imagenes ambiguas o fuera de distribucion.
- Sesgos conocidos: no disponibles en la informacion proporcionada; los sesgos de ImageNet-1k (desequilibrio de clases, sesgos culturales y de representacion) son heredados del dataset de entrenamiento.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion y conservacion de avisos; la model card indica que la licencia upstream sigue siendo aplicable y que la publicacion no concede derechos adicionales. No se registraron terminos especificos del dataset de entrenamiento en el onboarding.
- Caveat de produccion: el paquete se publica como resultado de un release check con run y hash de toolchain concretos; cambios de version del toolchain pueden alterar la precision y conviene revalidar con el protocolo indicado.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, y el tamano de repo reportado es 0.0 GB, lo que sugiere un paquete recien publicado y poco contrastado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/ghostnetv2_160_in1k
- Checkpoint original en timm: https://huggingface.co/timm/ghostnetv2_160.in1k
- Model card upstream (commit): https://huggingface.co/timm/ghostnetv2_160.in1k/blob/2137db49b5a4f7120bfe4d5eb24dd49aa3f5089c/README.md
- Repositorio PyTorch Image Models: https://github.com/huggingface/pytorch-image-models
- Licencia timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del artefacto en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/ghostnetv2_160_in1k
