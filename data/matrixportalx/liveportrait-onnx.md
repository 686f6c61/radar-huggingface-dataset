# matrixportalx/LivePortrait-onnx

## Resumen

LivePortrait-onnx es un espejo de los pesos ONNX del sistema LivePortrait, un modelo de animacion facial desarrollado originalmente por Kuaishou (KlingTeam) bajo licencia MIT. El repositorio, publicado por el usuario matrixportalx, empaqueta los cuatro componentes necesarios para la transferencia de expresiones faciales: extractor de caracteristicas de apariencia, extractor de movimiento, red de costura (stitching) y generador warping+SPADE. No se trata de un modelo de lenguaje, sino de un pipeline de vision por computador para edicion y animacion de rostros a partir de una imagen de referencia y una senal de movimiento.

La conversion a ONNX proviene de warmshao/FasterLivePortrait (tambien MIT) y esta pensada para ejecutarse en CPU mediante ONNX Runtime, con el objetivo declarado de alimentar la funcion de edicion de expresiones faciales de las aplicaciones moviles Rüya y Esin. El repositorio actua como espejo de respaldo para que esas aplicaciones sigan accediendo a los ficheros aunque los repositorios de origen desaparezcan o se privaticen.

El interes actual del artefacto es practico: ofrece un conjunto de pesos ONNX listos para desplegar en inferencia local (incluido movil y Snapdragon, segun las etiquetas), sin dependencia de frameworks de entrenamiento. El tamano del repositorio es de 1,6 GB y todos los ficheros se mantienen sin modificaciones respecto a la fuente citada, salvo la variante de warping_spade.onnx que usa GridSample estandar en lugar de la version que requiere un plugin de TensorRT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de redes neuronales para animacion facial (extractor de apariencia, extractor de movimiento, red de stitching y generador warping+SPADE) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos ONNX; las etiquetas mencionan GGUF, pero no se detalla esquema de cuantizacion) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | ONNX (ficheros .onnx); etiquetas del repo incluyen gguf y stable-diffusion.cpp |

## Arquitectura y entrenamiento

El pipeline sigue el diseno de LivePortrait: un extractor de caracteristicas de apariencia codifica la identidad de la imagen fuente, un extractor de movimiento estima parametros de expresion y pose a partir de un video o imagen de conduccion, una red de stitching fusiona la informacion de apariencia y movimiento, y un generador warping+SPADE deforma y sintetiza la imagen final con la expresion transferida. La variante distribuida en este repositorio usa GridSample estandar en warping_spade.onnx, lo que evita depender de plugins especificos de TensorRT y facilita la ejecucion en ONNX Runtime sobre CPU.

No se dispone de informacion sobre el numero de tokens, la composicion del dataset de entrenamiento ni sobre si hubo etapas de RLHF o DPO; estos datos corresponden al modelo original de Kuaishou y no se detallan en la model card del espejo. La model card indica que los ficheros no fueron modificados respecto a la conversion de warmshao/FasterLivePortrait, por lo que las innovaciones tecnicas son las del LivePortrait original y la conversion a ONNX, no las de este repositorio.

## Capacidades

- Transferencia de expresiones faciales desde una imagen o video de conduccion a una imagen fuente.
- Animacion de retratos: generacion de movimientos faciales a partir de senales de movimiento estimadas.
- Extraccion de caracteristicas de apariencia para preservar la identidad del rostro fuente.
- Extraccion de parametros de movimiento (expresion y pose) para conduccion.
- Fusion de apariencia y movimiento mediante red de stitching.
- Sintesis de imagen final con warping y SPADE.
- Ejecucion en CPU mediante ONNX Runtime, segun la model card.
- Orientado a despliegue movil (etiqueta snapdragon).
- Soporte de tool calling / function calling: no disponible (no es un modelo de lenguaje).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no aplica.
- Modo thinking, vision general o audio: no disponible; la vision se limita a rostros.

## Casos de uso

- Edicion de expresiones faciales en aplicaciones moviles: la model card indica que la funcion "Yüz Ifadesi" de la app Rüya ejecuta estos pesos en CPU del telefono con ONNX Runtime, lo que permite retocar la expresion de un retrato sin enviar la imagen a un servidor.
- Animacion de avatares en tiempo real en dispositivos de gama media: al usar GridSample estandar y ONNX Runtime, el pipeline puede correr en CPU sin GPU dedicada, adecuado para apps de mensajeria con avatares animados.
- Transferencia de movimiento facial para doblaje o reenactment: a partir de un video de conduccion se pueden trasladar gestos y expresiones a un retrato fijo, util en produccion de video divulgativo o corporativo.
- Prototipado rapido de efectos de retoque fotografico: los cuatro modelos ONNX permiten montar un pipeline de prueba en Python con onnxruntime sin necesidad de entrenar ni convertir pesos.
- Despliegue en entornos sin acceso a GPU: al estar en ONNX y disenado para CPU, encaja en servidores modestos o en el propio dispositivo del usuario, reduciendo costes de inferencia.
- Respaldo de dependencias en produccion: al ser un espejo de los ficheros de warmshao/FasterLivePortrait, sirve como fuente estable para pipelines que necesitan los pesos aunque el repositorio original cambie o se retire.
- Investigacion en animacion facial: permite reproducir el pipeline LivePortrait en entornos ONNX para experimentar con variantes de stitching o warping.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el pipeline esta pensado para ejecucion en CPU con ONNX Runtime, por lo que no requiere VRAM dedicada en el escenario declarado.
- GPU recomendadas: no disponible; la model card no cita GPU concretas. Al ser ONNX, podria acelerarse con CUDA o TensorRT, pero no se documenta.
- Compatibilidad con GPU de consumo: no confirmada; el enfasis esta en CPU y en dispositivos moviles con Snapdragon.
- Opciones de despliegue: ONNX Runtime (CPU y potencialmente GPU), con soporte declarado para movil; las etiquetas mencionan stable-diffusion.cpp y GGUF, aunque la model card no detalla ese flujo.
- Latencia y throughput: no disponible.
- Espacio en disco: el repositorio ocupa 1,6 GB, lo que da una cota superior del espacio necesario para los pesos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LivePortrait-onnx (este repo) | no disponible | no aplica | Animacion facial ONNX para CPU | MIT | Hugging Face (espejo) |
| LivePortrait original (Kuaishou/KlingTeam) | no disponible | no aplica | Animacion facial en PyTorch | MIT | Repositorio oficial |
| warmshao/FasterLivePortrait | no disponible | no aplica | Conversion ONNX de LivePortrait | MIT | Hugging Face |
| Otros modelos de reenactment facial | no disponible | no aplica | no disponible | no disponible | no disponible |

La comparativa se limita a variantes del mismo linaje, ya que no se dispone de datos de rendimiento ni de parametros de alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, codigo ni mantiene conversaciones; cualquier uso en ese sentido es invalido.
- La model card no documenta sesgos, tasas de alucinacion ni evaluaciones de calidad; no hay garantias de fidelidad en la transferencia de expresiones.
- El repositorio es un espejo sin modificaciones; los fallos o limitaciones del pipeline original se heredan sin correccion.
- La licencia MIT permite uso comercial, pero conviene verificar la procedencia de los pesos originales de Kuaishou y de la conversion de warmshao antes de desplegar en produccion.
- El uso de imagenes de rostros plantea riesgos de privacidad y consentimiento; no se documentan salvaguardas en la model card.
- La etiqueta GGUF y la referencia a stable-diffusion.cpp no se explican en la model card; no hay confirmacion de que existan pesos en ese formato dentro del repositorio.
- No se especifican requisitos minimos de CPU, memoria RAM ni latencia, por lo que el rendimiento en movil debe medirse empiricamente.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/matrixportalx/LivePortrait-onnx
- Fuente de la conversion: https://huggingface.co/warmshao/FasterLivePortrait
- Perfil del autor del espejo: https://huggingface.co/matrixportalx
