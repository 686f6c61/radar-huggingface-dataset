# GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-Q4_K_M

## Resumen

LFM3-VL-2B-Uncensored-GGUF-Q4_K_M es una cuantizacion GGUF en formato Q4_K_M del modelo vision-lenguaje LiquidAI/LFM3-VL-2B, publicada por el usuario GCSA-AiLab. El modelo base es un modelo de 2B de parametros de Liquid AI orientado a tareas image-text-to-text (entrada de imagen y texto, salida de texto), disenado para despliegue en el borde (edge). Esta variante concreta aplica una modificacion de comportamiento de rechazo (marcada con la etiqueta "abliterix") que reduce las negativas del modelo a peticiones que el modelo original rechazaria.

La relevancia de esta publicacion es practica: ofrece un paquete listo para usar en llama.cpp con el proyector de vision incluido (mmproj en F16), con un peso de descarga de aproximadamente 1,377 GiB, lo que permite ejecutar un modelo multimodal de 2B en hardware de consumo. El repositorio incluye tanto los pesos cuantizados como el proyector visual necesario para el procesamiento de imagenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (modelo base LFM3-VL-2B de Liquid AI; arquitectura concreta no detallada) |
| Parametros totales | 1.728.801.600 (aproximadamente 1,73 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unica variante publicada en este repositorio) |
| Idiomas soportados | en, zh |
| Licencia | lfm1.0 (LFM Open License v1.0) |
| Formato de pesos | GGUF (LFM3-VL-Q4_K_M.gguf) mas proyector de vision mmproj-LFM3-VL-F16.gguf |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna, el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La informacion proporcionada indica unicamente que el modelo base es LiquidAI/LFM3-VL-2B, un modelo multimodal de 2B de parametros de Liquid AI, y que esta variante es una cuantizacion Q4_K_M con modificacion del comportamiento de rechazo (etiqueta "abliterix"). El repositorio separa los pesos del modelo y el proyector de vision en dos ficheros GGUF, siendo el proyector el encargado de codificar las imagenes de entrada en el espacio del modelo de lenguaje.

## Capacidades

- Generacion de texto a partir de entradas de imagen y texto (pipeline image-text-to-text).
- Comprension de imagenes mediante el proyector visual F16 incluido en el repositorio.
- Conversacion multi-turno (etiqueta "conversational").
- Soporte multilingue limitado a ingles y chino.
- Comportamiento de rechazo reducido respecto al modelo base (variante "uncensored"/"abliterix").
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso en la informacion disponible.

## Casos de uso

- Descripcion y etiquetado de imagenes en local: el modelo puede analizar imagenes y generar descripciones textuales en ingles o chino, ejecutandose en un portatil o equipo de escritorio con llama.cpp y el proyector mmproj.
- Asistencia visual en el borde (edge): al ser un modelo de 2B cuantizado a Q4_K_M, es adecuado para dispositivos con recursos limitados donde no cabe un modelo multimodal mayor.
- Prototipado de aplicaciones multimodal: permite validar pipelines de vision-lenguaje con un peso de descarga de 1,377 GiB antes de escalar a modelos mayores.
- Extraccion de informacion de imagenes de documentos o capturas: el modelo puede recibir una imagen y responder preguntas sobre su contenido en ingles o chino.
- Investigacion sobre comportamiento de rechazo: la variante "abliterix" permite estudiar como cambia la tasa de negativas del modelo base frente a peticiones sensibles.
- Integracion en aplicaciones conversacionales con imagen: el soporte multi-turno y la etiqueta "conversational" permiten mantener dialogos con contexto de imagen en aplicaciones de escritorio o servidor local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no se proporciona cifra oficial; el fichero de pesos ocupa aproximadamente 1,377 GiB en disco, a lo que se suma el proyector F16 y la memoria de runtime (la model card indica que el tamano en disco excluye la memoria de ejecucion).
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: si, al tratarse de un modelo de 2B en Q4_K_M, es apto para GPUs de consumo, aunque no se especifican modelos concretos en la informacion.
- Opciones de despliegue: llama.cpp (se requiere una build que soporte LFM3-VL y su proyector F16); la model card menciona oMLX como cliente de descarga. No se confirma compatibilidad con vLLM, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LFM3-VL-2B-Uncensored-GGUF-Q4_K_M | 1,73B | no disponible | lfm1.0 | GGUF Q4_K_M | Variante uncensored con proyector F16 |
| LiquidAI/LFM3-VL-2B (base) | 2B | no disponible | lfm1.0 | pesos originales | Modelo base sin modificacion de rechazo |
| Otros modelos multimodales de 2B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- La modificacion del comportamiento de rechazo ("uncensored"/"abliterix") puede debilitar las salvaguardas del modelo base; la model card advierte de revisar la calidad y seguridad de las salidas para cada tarea.
- Riesgo de alucinacion: no se documenta, pero es inherente a modelos de 2B; no hay evaluaciones publicadas en la informacion disponible.
- Idiomas limitados a ingles y chino; no se garantiza soporte de castellano.
- La licencia lfm1.0 (LFM Open License v1.0) es "other": deben respetarse los terminos upstream y las leyes aplicables; se exige conservar avisos de licencia, copyright y atribucion al redistribuir.
- El repositorio solo contiene la cuantizacion Q4_K_M; no hay otras variantes de cuantizacion publicadas.
- La model card advierte de que una descarga correcta no garantiza que oMLX u otro backend pueda ejecutar el modelo; se necesita una build de llama.cpp con soporte de LFM3-VL.
- El tamano en disco no incluye la memoria de ejecucion; hay que prever VRAM adicional para el proyector y el contexto.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso comunitario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-Q4_K_M
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Licencia (LFM Open License v1.0): https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-Q4_K_M/blob/main/LICENSE
- Documentacion en ingles: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-Q4_K_M/blob/main/docs/en.md
- Documentacion en chino simplificado: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-Q4_K_M/blob/main/docs/zh-CN.md
- Documentacion en chino tradicional: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-Q4_K_M/blob/main/docs/zh-TW.md
- Documentacion en japones: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-Q4_K_M/blob/main/docs/ja.md
- Documentacion en coreano: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-Q4_K_M/blob/main/docs/ko.md
- Documentacion en frances: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-Q4_K_M/blob/main/docs/fr.md
- Documentacion en portugues: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-Q4_K_M/blob/main/docs/pt.md
- Guia original: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF/blob/528aa4253b5483f6373878f7b71dcf73bace8971/README.md
- Ficheros fuente: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF/tree/528aa4253b5483f6373878f7b71dcf73bace8971
