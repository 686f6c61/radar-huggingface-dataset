# fiolek/LIA

## Resumen

LIA es un modelo multimodal any-to-any publicado por el usuario fiolek bajo el paraguas de la coleccion "FIBI Multimodal Model Collection", distribuido en formato `.litertlm` y ejecutado mediante el runtime LiteRT-LM de Google. El modelo esta disenado para inferencia local en dispositivos (on-device / edge), procesando texto, imagen, audio y video sin depender de un API externo, con soporte de tool calling y baja latencia. Su objetivo es alimentar la aplicacion FIBI en entornos Android, iOS, C++, WebGPU y Python.

La relevancia actual reside en que LIA ejemplifica la tendencia de modelos multimodales empaquetados para ejecucion local con aceleracion heterogenea (CPU via XNNPack, GPU via ML Drift / WebGPU y NPU segun el dispositivo), lo que permite escenarios offline con privacidad de datos. El repositorio ocupa 16.7 GB y el pipeline declarado es `any-to-any`, con soporte de polaco e ingles.

No se dispone de informacion publica sobre la arquitectura interna, el numero de parametros ni la longitud de contexto; la model card se centra en el formato de empaquetado, el runtime y las instrucciones de despliegue, no en detalles de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | cuantizacion aplicada segun la model card, sin detalle de esquemas (no disponible) |
| Idiomas soportados | polaco (pl), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo (no se indica si es transformer denso, MoE, hibrido o SSM), ni el numero de tokens de entrenamiento, ni si se aplicaron tecnicas de RLHF o DPO. Lo unico documentado es que los modelos del repositorio han sido cuantizados y ajustados finamente (fine-tuning) para las tareas especificas de la aplicacion FIBI.

El empaquetado `.litertlm` incluye en un unico archivo los pesos, el tokenizador, los encoders de vision y audio y la plantilla de conversacion, lo que simplifica el despliegue en aplicaciones nativas. El runtime LiteRT-LM (version 0.20.1 o superior) orquesta la ejecucion y selecciona automaticamente la aceleracion disponible: CPU con XNNPack, GPU con ML Drift o WebGPU, y NPU cuando el dispositivo lo permite.

## Capacidades

- Procesamiento multimodal any-to-any: texto, imagen, audio y video en un mismo modelo.
- Generacion de texto y comprension de imagenes y audio.
- Soporte de tool calling / function calling, segun la model card.
- Ejecucion local on-device con soporte offline y preservacion de privacidad.
- Multilingue limitado a polaco e ingles.
- Integracion nativa en Android (Kotlin), iOS (Swift), C++, WebGPU y Python.
- Aceleracion automatica en CPU, GPU y NPU segun el dispositivo destino.

## Casos de uso

- Asistentes de voz offline en movil: LIA puede procesar audio y texto en el propio dispositivo, lo que permite dictado, transcripcion y respuesta conversacional sin conexion a red, adecuado para aplicaciones con requisitos de privacidad.
- Analisis de imagenes en el borde: el encoder de vision integrado permite clasificar, describir o extraer informacion de fotos capturadas por la camara del dispositivo en tiempo real, con latencia baja al no requerir subida a servidor.
- Atencion al cliente en aplicaciones moviles: con soporte de tool calling, el modelo puede invocar funciones locales (consultar estado de pedido, abrir pantallas) dentro de la app FIBI sin exponer datos del usuario a un API externo.
- Procesamiento de video en dispositivos edge: el soporte de video permite analizar fotogramas en camaras o grabaciones locales para deteccion de eventos, moderacion o resumen, ejecutandose con aceleracion NPU/GPU.
- Asistentes de accesibilidad: descripcion de escenas para usuarios con discapacidad visual a partir de imagen y audio, con inferencia local que garantiza funcionamiento sin conectividad.
- Pipelines de automatizacion en escritorio con Python: carga del archivo `.litertlm` via LiteRT-LM CLI o API Python para tareas de extraccion de informacion multimodal en entornos sin acceso a la nube.
- Prototipado de agentes locales: el soporte de tool calling y multi-modalidad permite construir agentes que combinen lectura de imagen, audio y llamadas a funciones dentro de una aplicacion de escritorio o web (WebGPU).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: no disponible. El tamano del repositorio (16.7 GB) incluye varios modelos de la coleccion, no un unico checkpoint, por lo que no permite inferir el consumo de un modelo concreto.
- GPU recomendadas: no disponible. La model card indica aceleracion generica en CPU (XNNPack), GPU (ML Drift / WebGPU) y NPU, sin listar modelos concretos.
- Compatibilidad con GPU de consumo: no disponible; el diseno es on-device, orientado a dispositivos moviles y edge con NPU/GPU integradas.
- Opciones de despliegue: LiteRT-LM (v0.20.1 o superior), CLI `litert-lm run`, y carga nativa en Android/Kotlin, iOS/Swift, C++, WebGPU y Python.
- Latencia y throughput: no disponibles; la model card menciona baja latencia como objetivo de diseno, sin cifras.

## Comparativa con modelos similares

No se dispone de informacion suficiente para establecer una comparativa con alternativas concretas: la model card no publica arquitectura, parametros, contexto ni benchmarks. Como referencia cualitativa, otros modelos multimodales on-device del ecosistema (por ejemplo, familias como Gemma 3n o Qwen2-VL en variantes cuantizadas para edge) comparten el objetivo de ejecucion local multimodal, pero no hay datos verificables en la informacion proporcionada para comparar parametros, contexto, rendimiento ni licencia.

## Limitaciones y advertencias

- La model card advierte explicitamente de que los modelos han sido cuantizados y ajustados finamente para las tareas de la aplicacion FIBI; fuera de ese dominio, la calidad puede ser inferior a la de modelos de servidor de mayor tamano.
- No hay informacion sobre sesgos conocidos, tasas de alucinacion ni evaluaciones de robustez.
- El soporte multilingue se limita a polaco e ingles; no se documenta cobertura de otros idiomas, incluido el espanol.
- La licencia Apache 2.0 permite uso comercial, modificacion y distribucion con atribucion y conservacion de la licencia.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.
- El repositorio agrupa varios modelos de la coleccion FIBI; no queda claro en la informacion disponible cual corresponde exactamente al identificador `fiolek/LIA`.
- La dependencia del runtime LiteRT-LM (v0.20.1+) y del formato propietario `.litertlm` limita la portabilidad frente a formatos como GGUF o safetensors.
- No se documentan requisitos minimos de memoria ni de version de sistema operativo para los despliegues moviles.

## Enlaces

- Hugging Face: https://huggingface.co/fiolek/LIA
- LiteRT-LM (referencia enlazada en la model card): https://google.dev
