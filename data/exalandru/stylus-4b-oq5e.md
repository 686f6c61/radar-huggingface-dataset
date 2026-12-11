# exalandru/Stylus-4B-oQ5e

## Resumen

Stylus 4B oQ5e es una cuantizacion de 5 bits (nivel oQ5e) del modelo Stylus 4B, desarrollado por el usuario exalandru y publicado en Hugging Face. Stylus es un reescritor de prompts especializado: recibe una idea escrita en cualquier idioma junto con el nombre de un modelo generativo objetivo (imagen, video, musica o cancion) y devuelve unicamente el prompt final en el formato exacto que ese modelo espera. No es un modelo conversacional generalista, sino una herramienta de un solo turno orientada a la generacion de prompts.

El modelo base declara 4B de parametros, aunque el recuento real de pesos en safetensors de esta version cuantizada asciende a 7.463.013.418 parametros, dato que conviene tratar con cautela (posiblemente incluye embeddings o el conteo refleja el modelo sin comprimir). La etiqueta `gemma4` sugiere una arquitectura derivada de la familia Gemma, si bien la model card no detalla la arquitectura concreta. Esta version esta empaquetada en formato MLX (pesos safetensors cuantizados) y esta pensada para ejecutarse en Apple Silicon, lo que la hace apta para portatiles con chip de Apple.

La relevancia actual del modelo radica en su especializacion: cubre 34 modelos objetivo con sus respectivas reglas de formato, admite entrada en cualquier idioma y esta integrado en las aplicaciones Quantum Image Studio y Quantum Music Composer como reescritor de prompts. Su licencia Apache 2.0 facilita el uso comercial y la integracion en productos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (etiqueta `gemma4`; probablemente transformer derivado de Gemma) |
| Parametros totales | 7.463.013.418 (recuento real en safetensors); la model card indica 4B |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | oQ5e, 5.701 bits por peso (5 bits); existen variantes oQ3.5e, oQ4e y oQ6e |
| Idiomas soportados | No disponible (la model card afirma que acepta entrada en cualquier idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors cuantizados para MLX (libreria `mlx`) |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura interna, el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La etiqueta `gemma4` apunta a una base de la familia Gemma, y el pipeline declarado es `text-generation`. El modelo se distribuye como una cuantizacion oQ (optimized quantization) de 5 bits, un esquema de cuantizacion propio orientado a MLX y Apple Silicon, con 5.701 bits por peso y un tamano de repositorio de 5,4 GB.

La innovacion principal no es arquitectonica sino funcional: el modelo esta afinado para una tarea muy concreta de reescritura de prompts, con un system prompt fijo y un formato de entrada `Target: <modelo>` seguido de la idea del usuario. La model card recomienda desactivar el modo de razonamiento (etiquetas think desactivadas) y ofrece parametros de muestreo especificos (temperatura 0.2, top_p 0.95, top_k 64) ya configurados por defecto en `generation_config.json`.

## Capacidades

- Reescritura de prompts para 34 modelos objetivo de imagen, video, cancion y musica, cada uno con sus reglas de formato propias.
- Generacion de prompts en formato de parrafo descriptivo, lista de etiquetas, caption estructurado o JSON, segun lo que requiera el modelo destino.
- Acepta entrada en cualquier idioma y produce el prompt en el formato esperado por el objetivo.
- Salida limpia: solo el prompt, sin preambulo, explicaciones ni advertencias.
- Capacidad de responder preguntas sobre si mismo y sobre la Quantum Suite cuando se le consulta sin linea `Target:`.
- Conversacion de un solo turno por peticion (chat turn unico).
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento activo.

## Casos de uso

- Generacion de prompts para modelos de imagen: el usuario escribe una idea vaga y Stylus la convierte en un parrafo descriptivo detallado (iluminacion, composicion, paleta, encuadre) listo para pegar en el modelo objetivo, como se muestra en el ejemplo del faro y el gato.
- Creacion de prompts para video: con el objetivo `ltx` y una duracion indicada, Stylus produce el prompt de video correspondiente; el presupuesto de tokens recomendado es de 1.100 para objetivos de video.
- Prompts para musica y canciones: con un presupuesto de 1.400 tokens, genera prompts para modelos de musica y canto integrados en Quantum Music Composer.
- Salidas JSON estructuradas: para objetivos que requieren JSON, con un presupuesto de 1.800 tokens, Stylus entrega la estructura exacta sin texto adicional.
- Integracion en aplicaciones de escritorio: las apps Quantum Image Studio y Quantum Music Composer lo usan como reescritor de prompts integrado, descargandolo desde la hoja de Models con un solo clic.
- Uso local en portatil Apple Silicon: al ser una cuantizacion MLX de 5,4 GB, permite reescribir prompts sin conexion y sin depender de servicios en la nube, lo que resulta util para flujos de trabajo con privacidad o sin internet.
- Traduccion de ideas multilingues a prompts tecnicos: un usuario que escribe en frances, castellano o cualquier otro idioma obtiene el prompt en el formato que el modelo generativo espera, sin necesidad de conocer las convenciones de cada objetivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 5,4 GB en pesos de 5 bits; en Apple Silicon se necesita memoria unificada suficiente para cargar el modelo mas el contexto (aproximadamente 6-8 GB en total, estimacion orientativa).
- GPU recomendadas: disenado para Apple Silicon mediante MLX; no se documenta soporte nativo para GPU NVIDIA en esta version.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente; no se confirma compatibilidad con GPU de consumo NVIDIA en este formato.
- Opciones de despliegue: mlx-lm (Python), oMLX u otro servidor con API compatible con OpenAI; la model card incluye ejemplos para ambos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Stylus 4B oQ5e | 7,46B (recuento safetensors); 4B declarados | No disponible | MLX safetensors 5 bits | Apache 2.0 | Hugging Face |
| Stylus 4B oQ3.5e | Mismo modelo base | No disponible | MLX safetensors 4.001 bits | Apache 2.0 | Hugging Face |
| Stylus 4B oQ4e | Mismo modelo base | No disponible | MLX safetensors 4.801 bits | Apache 2.0 | Hugging Face |
| Stylus 4B oQ6e | Mismo modelo base | No disponible | MLX safetensors 6.701 bits | Apache 2.0 | Hugging Face |

No se dispone de informacion sobre modelos de reescritura de prompts comparables de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado: no es un asistente general; su funcion principal es reescribir prompts y responder preguntas sobre si mismo y la Quantum Suite.
- Riesgo de invencion de detalles: la model card advierte que con temperatura 1 (valor habitual en chat) el modelo empieza a inventar detalles; se recomienda temperatura 0.2 o 0.
- No escribe parametros de generacion: relacion de aspecto, duracion, semilla y otros parametros deben pasarse directamente al modelo objetivo; Stylus nunca los incluye en el prompt.
- Presupuestos de tokens ajustados por tipo de objetivo (700 para prosa y etiquetas de imagen, 1.800 para JSON, 1.100 para video, 1.400 para musica); superarlos puede degradar la salida.
- Para el objetivo `anima` se requiere una penalizacion de repeticion de 1.1 sobre los ultimos 64 tokens.
- Dependencia de Apple Silicon y MLX para esta version; no se documenta soporte para otras plataformas en este repositorio.
- No se detallan sesgos conocidos, limitaciones de contexto ni restricciones adicionales de la licencia Apache 2.0 mas alla de las habituales.
- El recuento real de parametros (7,46B) difiere del declarado en la model card (4B), lo que conviene verificar antes de dimensionar el despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/exalandru/Stylus-4B-oQ5e
- Modelo base: https://huggingface.co/exalandru/Stylus-4B
- Variante oQ3.5e: https://huggingface.co/exalandru/Stylus-4B-oQ3.5e
- Variante oQ4e: https://huggingface.co/exalandru/Stylus-4B-oQ4e
- Variante oQ6e: https://huggingface.co/exalandru/Stylus-4B-oQ6e
