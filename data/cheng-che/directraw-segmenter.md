# CHENG-CHE/directraw-segmenter

## Resumen

`CHENG-CHE/directraw-segmenter` es un paquete Core ML derivado de `apple/coreml-sam2.1-tiny`, la conversion a Core ML que Apple publico del modelo SAM 2.1 Tiny de Meta FAIR. SAM 2.1 es un modelo de segmentacion de imagenes y video basado en el Segment Anything Model 2, disenado para producir mascaras de segmentacion a partir de prompts (puntos, cajas o mascaras previas). En este caso, el autor ha cuantizado los pesos a 8 bits y ha compilado y empaquetado los tres submodelos (encoder, decoder y prompt encoder, tipicamente) en un unico archivo.

El pipeline declarado en Hugging Face es `mask-generation`, y la libreria es `coreml`, lo que indica que el artefacto esta pensado para ejecutarse en el ecosistema de Apple (macOS, iOS, iPadOS) mediante Core ML. No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling. Su relevancia practica reside en ofrecer una version compacta y cuantizada de SAM 2.1 Tiny lista para desplegar en dispositivos Apple con requisitos de memoria reducidos.

El repositorio figura con 0 descargas, 0 likes y un tamano de 0.0 GB en el momento de la consulta, lo que sugiere que es un artefacto recien creado o de uso privado. La informacion disponible es muy escasa: no hay model card detallada, ni datos de entrenamiento, ni benchmarks, ni ejemplos de uso mas alla de la breve descripcion citada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SAM 2.1 Tiny (encoder de imagen tipo Hiera + prompt encoder + mask decoder), convertido a Core ML |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | 8 bits (pesos cuantizados a 8 bits) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (paquete compilado, libreria `coreml`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de SAM 2.1 Tiny de Meta FAIR: un encoder de imagen basado en Hiera, un prompt encoder que codifica puntos, cajas o mascaras de entrada, y un mask decoder que genera las mascaras de segmentacion. Apple realizo la conversion a Core ML del modelo original, y el autor de este repositorio ha aplicado cuantizacion a 8 bits sobre los pesos y ha empaquetado los tres submodelos en un unico archivo compilado.

No se dispone de informacion sobre el dataset de entrenamiento original de SAM 2.1 Tiny, el numero de tokens o imagenes, ni sobre procesos de ajuste fino (RLHF, DPO u otros). Tampoco se documenta si la cuantizacion a 8 bits introduce una perdida de calidad medible respecto al modelo original de Apple, ni que tecnica de cuantizacion concreta se ha empleado (por ejemplo, cuantizacion simetrica por canal o por tensor).

## Capacidades

- Segmentacion de imagenes a partir de prompts: puntos, cajas delimitadoras o mascaras previas.
- Segmentacion de video (SAM 2.1 esta disenado para propagar mascaras a lo largo de fotogramas, aunque no se detalla en la model card si esta capacidad se conserva en el paquete Core ML).
- Generacion de mascaras de segmentacion como salida del pipeline `mask-generation`.
- Ejecucion en dispositivos Apple mediante Core ML (macOS, iOS, iPadOS).
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades multilingues.
- No se documenta soporte de modo pensamiento, vision multimodal generativa ni audio.

## Casos de uso

- Segmentacion interactiva en apps de edicion fotografica para macOS e iOS: el modelo recibe un punto o una caja del usuario y devuelve una mascara del objeto seleccionado, con la ventaja de ejecutarse localmente en el dispositivo mediante Core ML.
- Recorte automatico de sujetos en flujos de postprocesado de imagen: integrado en un pipeline de edicion por lotes que genera mascaras para aplicar fondos, desenfoques o reemplazos de fondo sin enviar imagenes a la nube.
- Anotacion asistida de datasets de vision por computador: el modelo acelera el etiquetado de mascaras en herramientas internas, reduciendo el trabajo manual de delineado de objetos.
- Segmentacion en aplicaciones de realidad aumentada en iOS: al ejecutarse en Core ML, permite separar objetos del entorno en tiempo real en el dispositivo, con requisitos de memoria reducidos gracias a la cuantizacion a 8 bits.
- Procesado de video con propagacion de mascaras: en caso de conservarse la capacidad de video de SAM 2.1, se podria usar para seguir objetos a lo largo de fotogramas en apps de edicion de video para Apple.
- Prototipado rapido de funciones de segmentacion en entornos Apple sin dependencia de servidores: util para equipos que quieren validar una funcionalidad de segmentacion antes de invertir en infraestructura de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Al tratarse de un modelo Core ML cuantizado a 8 bits y de tamano reducido (SAM 2.1 Tiny), se espera que quepa en memoria unificada de dispositivos Apple, pero no se proporcionan cifras concretas.
- GPU recomendadas: no disponible. El modelo esta orientado a hardware Apple (chips M-series y A-series con Neural Engine), no a GPU NVIDIA.
- Cabe en consumer GPU: no aplica directamente; el formato Core ML esta pensado para Apple Silicon y dispositivos iOS/iPadOS.
- Opciones de despliegue: Core ML (libreria `coreml`), ejecucion nativa en macOS/iOS/iPadOS. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CHENG-CHE/directraw-segmenter | no disponible (SAM 2.1 Tiny, 8 bits) | no aplica | no disponible | Apache 2.0 | Hugging Face (Core ML) |
| apple/coreml-sam2.1-tiny | no disponible (SAM 2.1 Tiny) | no aplica | no disponible | Apache 2.0 | Hugging Face (Core ML) |
| facebook/sam2.1-hiera-tiny | no disponible (SAM 2.1 Tiny) | no aplica | no disponible | Apache 2.0 | Hugging Face (PyTorch) |
| apple/coreml-sam2.1-large | no disponible (SAM 2.1 Large) | no aplica | no disponible | Apache 2.0 | Hugging Face (Core ML) |

La diferencia principal frente a `apple/coreml-sam2.1-tiny` es la cuantizacion a 8 bits y el empaquetado de los tres submodelos en un unico archivo. Frente a `facebook/sam2.1-hiera-tiny`, el formato cambia (Core ML frente a PyTorch) y se anade la cuantizacion. No se dispone de datos de rendimiento comparativos.

## Limitaciones y advertencias

- No hay informacion sobre la perdida de calidad introducida por la cuantizacion a 8 bits respecto al modelo original de Apple.
- No se documenta si la capacidad de segmentacion de video de SAM 2.1 se conserva en este paquete Core ML.
- El repositorio tiene 0 descargas y 0 likes, y un tamano de 0.0 GB, lo que sugiere que el artefacto puede estar incompleto, ser de uso privado o no haber sido validado publicamente.
- No se proporcionan ejemplos de uso, ni instrucciones de carga, ni versiones de Core ML o de sistema operativo compatibles.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar el archivo `LICENSE` del repositorio y las condiciones del modelo base de Apple y de Meta.
- Al ser un modelo de vision, no es adecuado para tareas de texto, razonamiento o agentes; no debe evaluarse con benchmarks de lenguaje.
- No se dispone de informacion sobre sesgos, riesgos de alucinacion (no aplica en el sentido habitual, pero si posibles mascaras erroneas) ni limitaciones de idioma.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/CHENG-CHE/directraw-segmenter
- Modelo base en Hugging Face (Apple): https://huggingface.co/apple/coreml-sam2.1-tiny
- Modelo original SAM 2.1 Tiny (Meta FAIR): https://huggingface.co/facebook/sam2.1-hiera-tiny
