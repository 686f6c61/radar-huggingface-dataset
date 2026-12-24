# faustwave/stems-htdemucs

## Resumen

`faustwave/stems-htdemucs` es un paquete de pesos ONNX del modelo htdemucs (Hybrid Transformer Demucs) preparado para ejecutarse en navegador mediante onnxruntime-web con aceleracion WebGPU. Lo publica el autor faustwave como dependencia del backend de su aplicacion Stems (faustwave.io/apps/stems), que separa una cancion en cuatro pistas (bateria, bajo, otros y voz).

El modelo original, htdemucs, lo desarrolla Meta AI (Alexandre Défossez et al.) dentro del proyecto facebookresearch/demucs, con arquitectura hibrida de transformer y convoluciones en el dominio de la onda, y esta orientado a separacion de fuentes musicales. Este repositorio no contiene una version nueva ni un reentrenamiento: es una copia sin cambios de la exportacion de monteslu/htdemucs-web-onnx en el commit `a4a57cc0cf707e5b9a3e6ad3c2c4b21fcbe608c1`.

Su relevancia es practica: demuestra que un separador de fuentes de calidad puede trocearse en 21 ficheros ONNX de precision mixta y orquestarse con un manifiesto JSON, de modo que la inferencia ocurra en el cliente (navegador con WebGPU) sin servidor de GPU. El repositorio ocupa unos 0,1 GB, lo que encaja con un despliegue web descargable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | htdemucs (Hybrid Transformer Demucs): red hibrida de transformer y convoluciones sobre forma de onda, con codificador/decodificador tipo U-Net |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio; no dispone de ventana de contexto de texto) |
| Tipos de cuantizacion | exportacion en precision mixta (mixed precision) a ONNX; no se detallan otros formatos en la informacion disponible |
| Idiomas soportados | no disponible (entrada y salida son audio musical, no texto) |
| Licencia | MIT |
| Formato de pesos | ONNX, dividido en 21 fragmentos `htdemucs_p00.onnx` … `htdemucs_p20.onnx` mas `htdemucs_split_manifest.json` |

## Arquitectura y entrenamiento

htdemucs combina un transformer con convoluciones para procesar la forma de onda en dos dominios temporales: una rama trabaja con segmentos cortos y otra con segmentos largos, fusionando representaciones mediante atencion de cruce. El resultado se decodifica en mascaras que multiplican la mezcla original para obtener las cuatro pistas de salida. Esa hibridacion permite modelar tanto estructuras armonicas largas como transitorios rıgidos de percusion.

En este repositorio no se ha entrenado ningun modelo: los pesos provienen del htdemucs de Meta AI (mitad de precision mixta, sin reentrenamiento) y de su exportacion a ONNX realizada por monteslu. La innovacion especifica de este paquete es la particion en 21 trozos ONNX que se ejecutan en el orden indicado por `htdemucs_split_manifest.json`, un mecanismo pensado para limitar la memoria residente por bloque y poder cargar los grafos de forma progresiva en onnxruntime-web con backend WebGPU. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens o canciones vistas, ni sobre etapas de RLHF o DPO, ya que el autor no las documenta en este repositorio.

## Capacidades

- Separacion de audio musical en cuatro pistas: drums, bass, other y vocals (audio-to-audio).
- Inferencia en cliente sobre navegador con onnxruntime-web en backend WebGPU; tambien puede ejecutarse con otros runtimes compatibles con ONNX en escritorio o servidor.
- Ejecucion fragmentada: los 21 submodelos se cargan y ejecutan segun el manifiesto, lo que permite controlar el consumo de memoria por etapa.
- Procesamiento de audio en formato onda, sin dependencia de texto ni de prompt.
- No incluye tool calling, capacidades de agente, vision, audio-texto ni generacion de texto: la tarea es exclusivamente de separacion de fuentes.
- No se documentan modos especiales (thinking, streaming, etc.) en la informacion disponible.

## Casos de uso

- Edicion de audio en navegador: aplicar la separacion de pistas directamente en una web (por ejemplo, un DAW ligero o un editor de karaoke) sin enviar la cancion a un servidor, usando onnxruntime-web con WebGPU y los 21 fragmentos ONNX.
- Creacion de pistas de acompanamiento (backing tracks): eliminar la pista de voz de una mezcla para practicar o grabar encima, ejecutando el modelo localmente en el cliente.
- Extraccion de stems para produccion musical: obtener bateria, bajo, "other" y voz por separado para remezclas, sampleo o reequilibrio de niveles en un pipeline de postproduccion.
- Aplicaciones de karaoke y entrenamiento vocal: silenciar o atenuar la voz principal y mantener el resto de la mezcla, con la ventaja de no requerir cuota de GPU en la nube.
- Herramientas de accesibilidad y transcripcion: aislar la pista vocal antes de pasar el audio por un sistema de reconocimiento de voz, reduciendo el ruido instrumental.
- Prototipado de investigacion sobre separacion de fuentes: comparar el comportamiento del modelo troceado en ONNX frente al paquete PyTorch original en condiciones de precision mixta.
- Despliegue en entornos sin conectividad o con requisitos de privacidad: al ejecutarse en el dispositivo, el audio no sale del equipo del usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de separacion (SDR, SIR, SAR) ni comparativas numericas con otros modelos.

## Requisitos de hardware

- El repositorio pesa unos 0,1 GB, por lo que el almacenamiento necesario para los pesos en ONNX es reducido.
- VRAM estimada para inferencia: no disponible de forma explicita; al ejecutarse mediante fragmentos sucesivos segun el manifiesto, la memoria pico depende del bloque mayor, no del modelo completo.
- GPU recomendadas: no disponible. El caso de uso declarado es WebGPU en navegador, es decir, GPU de consumo integradas o dedicadas modernas compatibles con WebGPU.
- Compatibilidad con GPU de consumo: previsiblemente si, dado el reparto en 21 fragmentos y la precision mixta, pero no hay datos de consumo de memoria publicados.
- Opciones de despliegue: onnxruntime-web con WebGPU (objetivo del autor), y en general cualquier runtime que ejecute los ONNX indicados por `htdemucs_split_manifest.json`. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| faustwave/stems-htdemucs | no disponible | audio, 4 pistas | no disponible | MIT | Hugging Face (ONNX, 21 fragmentos) |
| monteslu/htdemucs-web-onnx | no disponible | audio, 4 pistas | no disponible | MIT | Hugging Face (origen de esta exportacion) |
| facebookresearch/demucs (htdemucs original) | no disponible | audio, 4 pistas | no disponible en la informacion suministrada | MIT | GitHub de Meta AI |
| Demucs clasico (UDemucs/MDX-Hybrid, como referencia del mismo autor) | no disponible | audio, 4 pistas | no disponible en la informacion suministrada | MIT | GitHub de Meta AI |

En la informacion disponble no constan datos numericos de rendimiento para ninguna de estas alternativas; la diferencia practica entre el primero y el segundo es unicamente el empaquetado en este repositorio.

## Limitaciones y advertencias

- No es un modelo nuevo: es una copia sin cambios de la exportacion de monteslu/htdemucs-web-onnx, por lo que cualquier limitacion de esa exportacion (precision mixta, troceado) se hereda aqui.
- La precision mixta y el troceado en 21 grafos pueden introducir pequenas diferencias numericas frente a la inferencia en punto flotante completa del paquete original de Demucs.
- La separacion en cuatro pistas fija las categorias a drums, bass, other y vocals; no se documenta soporte para mas pistas o instrumentos concretos.
- Riesgo de artefactos en mezclas con fuentes solapadas, coros, orquestaciones densas o grabaciones de baja calidad: el modelo no documenta umbrales ni evaluaciones de robustez.
- No hay informacion sobre sesgos, evaluacion por genero musical ni distribucion de datos de entrenamiento.
- La licencia MIT cubre los pesos y la exportacion; aun asi, conviene verificar el cumplimiento de la licencia de los datos de audio con los que se alimente el sistema, especialmente en uso comercial.
- Requiere un navegador con soporte WebGPU para el escenario objetivo; en navegadores sin WebGPU el rendimiento puede degradarse o no funcionar, y no se documenta backend de respaldo por CPU.
- El repositorio tiene 0 descargas y 0 likes y se creo el 2026-12-24, por lo que carece de validacion comunitaria.
- No se especifican requisitos de longitud minima o maxima del audio de entrada ni el formato de canal de salida; deben consultarse en el repositorio de origen (monteslu/htdemucs-web-onnx).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/faustwave/stems-htdemucs
- Exportacion de origen: https://huggingface.co/monteslu/htdemucs-web-onnx
- Aplicacion Stems (FaustWave): https://faustwave.io/apps/stems
- Repositorio original de Demucs (Meta AI): https://github.com/facebookresearch/demucs
- Resultado de busqueda sin relacion con el modelo (subreddit Accelerate): https://www.reddit.com/r/accelerate/
