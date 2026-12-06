# latentdivergence/realesrgan-x4plus-onnx

## Resumen

Real-ESRGAN x4plus es una red neuronal de superresolucion de imagenes que multiplica por cuatro la resolucion de una entrada, reconstruyendo detalle fino a partir de una imagen de baja calidad. El modelo original fue desarrollado por Xintao Wang, Liangbin Xie, Chao Dong e Ying Shan en Tencent ARC Lab, y se ha convertido en una referencia de facto para tareas de upscaling en fotografia, videojuegos, restauracion de material antiguo y pipelines de imagen generativa.

Este repositorio concreto no es el modelo original ni una conversion propia: es una copia byte a byte del export ONNX publicado por el usuario bukuroo (repositorio `bukuroo/RealESRGAN-ONNX`, revision `a1f365e2ef85ca5d4c66325e76bc7e26374c9642`), rehospedada por Latent Divergence para que las descargas de su aplicacion Latent Studio no dependan de la disponibilidad de una cuenta de terceros. El unico artefacto es `real-esrgan-x4plus-128.onnx`, de 67.160.311 bytes, pensado para procesar teselas de 128 x 128 pixeles en CPU mediante ONNX Runtime.

La relevancia de esta ficha es acotada pero practica: documenta un artefacto de despliegue (no un modelo entrenado desde cero) que permite incorporar superresolucion 4x en entornos sin GPU o sin builds especificos de NPU, con licencia BSD 3-Clause que autoriza uso comercial y redistribucion manteniendo el aviso de copyright.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red generativa adversarial (GAN) para superresolucion; arquitectura interna concreta no detallada en la model card (Real-ESRGAN emplea una red generadora RRDB) |
| Parametros totales | no disponible (el peso ONNX ocupa 67.160.311 bytes, aproximadamente 67 MB) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible; se distribuye un unico artefacto ONNX sin variantes cuantizadas |
| Idiomas soportados | no aplica (procesamiento de imagen) |
| Licencia | BSD 3-Clause |
| Formato de pesos | ONNX (`real-esrgan-x4plus-128.onnx`) |

## Arquitectura y entrenamiento

El modelo subyacente es Real-ESRGAN en su variante `RealESRGAN_x4plus`, una red generativa adversarial disenada para superresolucion realista de imagenes degradadas. La model card del rehost no detalla la arquitectura interna ni el proceso de entrenamiento; unicamente identifica el modelo original de Tencent ARC y la conversion a ONNX realizada por bukuroo mediante la herramienta EZONNX. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de refinamiento posteriores.

La innovacion practica de este artefacto no esta en el entrenamiento sino en el empaquetado: el export ONNX esta configurado para inferencia por teselas de 128 x 128 pixeles, lo que permite procesar imagenes de mayor tamano troceandolas y limitando el consumo de memoria. El fichero incluye checksums SHA-256 publicados (`6a6f4a3d58553d40fdd443d9e5f4b2deb9b52bef1ec2947700fc2167ac876c7d`) y un fichero `checksums.sha256` verificable con `sha256sum -c`.

## Capacidades

- Superresolucion de imagenes con factor de escala 4x.
- Procesamiento por teselas de 128 x 128 pixeles, adecuado para imagenes de gran tamano con memoria limitada.
- Inferencia en CPU mediante ONNX Runtime, sin necesidad de GPU ni de builds especificos de NPU.
- Generacion de detalle plausible en texturas, bordes y patrones repetitivos.
- Integracion en pipelines de procesamiento de imagen por lotes.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente visual y de una sola pasada.

## Casos de uso

- Upscaling en dispositivos moviles sin aceleracion NPU: Latent Studio lo emplea en telefonos que carecen del build NPU de Real-ESRGAN, ejecutando el ONNX en CPU con procesamiento por teselas.
- Restauracion de fotografias de baja resolucion: el modelo reconstruye detalle en imagenes antiguas o comprimidas, aunque con el caveat de que el detalle anadido es generado, no recuperado.
- Mejora de miniaturas y assets web: permite generar versiones 4x de imagenes pequenas para pantallas de alta densidad sin depender de servicios en la nube.
- Preparacion de material para impresion: al ampliar por cuatro, un recorte de 512 x 512 pasa a 2048 x 2048, suficiente para usos de impresion de baja/media resolucion.
- Pipelines de imagen generativa: se puede encadenar tras modelos de difusion para ampliar salidas de baja resolucion antes de un refinado posterior.
- Procesamiento por lotes en servidores sin GPU: al ser ONNX y ejecutable en CPU, encaja en entornos contenerizados donde no hay aceleradores disponibles.
- Rehospedaje y auditoria de artefactos: el repositorio sirve como copia verificable con checksums para pipelines que requieren dependencias estables y auditables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el caso de uso documentado, que es inferencia en CPU mediante ONNX Runtime.
- GPU recomendadas: no especificadas; el artefacto esta pensado para CPU. Podria ejecutarse en GPU con ONNX Runtime GPU, pero no hay datos de rendimiento publicados para esa configuracion.
- Cabe en GPU de consumo: el fichero de 67 MB es manejable en cualquier GPU moderna, pero no se documentan requisitos de VRAM ni latencias.
- Opciones de despliegue: ONNX Runtime (CPU, modo teselado); compatible con cualquier runtime que acepte ONNX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Escala | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Real-ESRGAN x4plus (este rehost ONNX) | no disponible (peso de 67 MB) | 4x | ONNX | BSD 3-Clause | Inferencia CPU, teselas de 128 px |
| Real-ESRGAN x4plus original (Tencent ARC) | no disponible | 4x | PyTorch | BSD 3-Clause | Requiere PyTorch y GPU para uso comodo |
| bukuroo/RealESRGAN-ONNX | identico (mismo artefacto) | 4x | ONNX | BSD 3-Clause | Repositorio de origen de esta copia |

No se dispone de datos de benchmarks para comparar rendimiento numerico entre estas variantes.

## Limitaciones y advertencias

- Upscaler generativo: anade detalle plausible que no estaba en la fuente (textura alucinada), por lo que no debe tratarse como una recuperacion fiel de la imagen original.
- No es un modelo de texto ni multimodal: no procesa lenguaje, no soporta tool calling ni agentes.
- La model card no documenta sesgos especificos, pero al ser un modelo generativo de imagen puede amplificar patrones y artefactos presentes en la entrada.
- Licencia BSD 3-Clause: permite uso comercial y redistribucion siempre que se conserve el aviso de copyright.
- El repositorio es un rehost, no un desarrollo propio; cualquier problema de calidad o comportamiento debe atribuirse al modelo original y a la conversion de bukuroo.
- El artefacto esta fijado a una revision concreta del repositorio de origen; cambios futuros en el modelo original no se reflejaran aqui.
- No se documentan limitaciones de contexto ni de idioma porque no aplican a un modelo de vision.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/latentdivergence/realesrgan-x4plus-onnx
- Repositorio de origen de la conversion ONNX: https://huggingface.co/bukuroo/RealESRGAN-ONNX
- Modelo original Real-ESRGAN (Tencent ARC): https://github.com/xinntao/Real-ESRGAN
- Herramienta de conversion EZONNX: https://github.com/ikeboo/ezonnx
