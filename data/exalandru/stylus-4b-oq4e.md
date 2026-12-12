# exalandru/Stylus-4B-oQ4e

## Resumen

Stylus 4B es un modelo de lenguaje especializado en la reescritura de prompts para modelos generativos. Lo desarrolla el autor independiente exalandru y su funcion es transformar una idea expresada en lenguaje natural, en cualquier idioma, en el prompt final con el formato exacto que espera un modelo destino de imagen, video, cancion o musica. El modelo conoce 34 destinos distintos, cada uno con sus propias reglas de formato: parrafo descriptivo, lista de etiquetas, caption estructurado o JSON.

La relevancia de este modelo radica en su especializacion y su tamano reducido. Con 4B parametros nominales puede ejecutarse en un portatil, lo que lo convierte en una pieza local para pipelines de generacion que no quieren depender de servicios en la nube para la fase de construccion del prompt. Esta ficha describe la variante cuantizada oQ4e, distribuida en formato MLX para Apple Silicon, que ocupa 4,48 GB en disco y emplea 4,801 bits por peso.

La arquitectura declarada en las etiquetas es gemma4, aunque la model card no aporta detalles sobre la composicion del dataset de entrenamiento ni sobre el proceso de alineamiento. El modelo esta publicado bajo licencia Apache 2.0 y se integra de forma nativa en las aplicaciones Quantum Image Studio y Quantum Music Composer como reescritor de prompts.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | gemma4 (segun etiquetas del repositorio); detalles no disponibles |
| Parametros totales | 7.463.013.418 (pesos reales en safetensors); nominal 4B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ4e (4,801 bits por peso); existen variantes oQ5e y oQ6e |
| Idiomas soportados | no disponible (la model card afirma soporte de entrada en cualquier idioma) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

La model card identifica el modelo base como exalandru/Stylus-4B y esta variante como una cuantizacion del mismo mediante el esquema oQ (oQ4e), orientado a Apple Silicon y a la libreria MLX. No se especifica en la informacion disponible la arquitectura interna mas alla de la etiqueta gemma4, ni el numero de tokens de entrenamiento, ni la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otro tipo de alineamiento.

El unico detalle tecnico relevante documentado es el control del modo de razonamiento: el chat template desactiva el modo thinking, de modo que activarlo desde un cliente no tiene efecto. El modelo esta disenado para una unica interaccion de chat por peticion, con un system prompt fijo y un mensaje de usuario que declara el destino y la idea a reescribir. La configuracion de muestreo recomendada es temperatura 0,2, top_p 0,95 y top_k 64, ya establecida por defecto en generation_config.json.

## Capacidades

- Reescritura de prompts para 34 modelos destino de imagen, video, cancion y musica, cada uno con su formato especifico.
- Generacion de parrafos descriptivos detallados, listas de etiquetas, captions estructurados y salidas JSON.
- Aceptacion de la idea de entrada en cualquier idioma, con salida en el formato que espera el modelo destino.
- Salida limpia: solo el prompt, sin preambulo, explicacion ni advertencias.
- Respuesta a preguntas sobre si mismo y sobre la suite Quantum cuando la peticion no incluye linea Target.
- Soporte de conversacion de un solo turno por peticion.
- No dispone de modo thinking activo (deshabilitado en el chat template).
- No se documentan capacidades de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Generacion de imagenes asistida: el usuario escribe una idea escueta y Stylus la convierte en el prompt descriptivo que espera el modelo de imagen destino, con composicion, iluminacion, paleta y profundidad de campo, evitando que el usuario tenga que conocer la sintaxis de cada modelo.
- Generacion de video: con destinos como ltx, Stylus produce prompts de hasta 1.100 tokens adaptados a la duracion indicada, adecuados para pipelines de video generativo que requieren descripciones temporales coherentes.
- Composicion musical y de canciones: reescribe ideas en prompts de hasta 1.400 tokens para modelos de musica, con el formato que cada destino espera.
- Integracion en aplicaciones de escritorio: las apps Quantum Image Studio y Quantum Music Composer lo usan como reescritor integrado, descargandolo desde la hoja de modelos sin configuracion adicional.
- Flujos locales sin conexion: al ejecutarse en Apple Silicon con MLX y ocupar 4,48 GB, permite construir prompts en un portatil sin enviar las ideas del usuario a servicios externos.
- Estandarizacion de prompts en equipos: con temperatura 0 se obtiene el mismo prompt para la misma entrada, lo que facilita pruebas reproducibles y control de versiones de prompts en produccion.
- Traduccion de ideas entre idiomas y formatos: un usuario que escribe en frances, castellano o cualquier otro idioma obtiene la salida en el formato y el idioma que requiere el modelo destino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 4,48 GB en disco; la inferencia requiere al menos esa cantidad de memoria unificada o VRAM, con margen adicional para el contexto y la cache KV.
- Plataforma objetivo: Apple Silicon mediante MLX; el modelo esta empaquetado especificamente para esta libreria.
- GPU recomendadas: no se documentan; por formato, el hardware natural son los chips de Apple con memoria unificada suficiente (M-series).
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada; no se documenta soporte para GPU NVIDIA o AMD en esta variante.
- Opciones de despliegue: mlx-lm directamente, o cualquier servidor con API compatible con OpenAI (la model card menciona oMLX como ejemplo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| Stylus 4B oQ4e | 7,46 mil millones (pesos reales) | no disponible | MLX safetensors | apache-2.0 | Reescritura de prompts para 34 destinos |
| Stylus 4B oQ5e | no disponible | no disponible | MLX safetensors | apache-2.0 | Misma funcion, 5,701 bits por peso, 5,32 GB |
| Stylus 4B oQ6e | no disponible | no disponible | MLX safetensors | apache-2.0 | Misma funcion, mayor precision de cuantizacion |

No se dispone de informacion sobre modelos alternativos de reescritura de prompts con los que comparar parametros, contexto o rendimiento.

## Limitaciones y advertencias

- El modelo esta especializado en reescritura de prompts; fuera de ese dominio su utilidad es limitada y solo responde preguntas sobre si mismo y la suite Quantum.
- La model card advierte que con temperatura 1 el modelo empieza a inventar detalles; se recomienda 0,2 o 0 para reproducibilidad.
- El modo thinking esta deshabilitado en el chat template y no puede activarse desde el cliente.
- Stylus no escribe parametros de generacion como relacion de aspecto, duracion o semilla en el prompt; deben pasarse directamente al modelo destino.
- Para el destino anima se requiere una penalizacion de repeticion de 1,1 sobre los ultimos 64 tokens.
- No se documentan sesgos conocidos, riesgos de alucinacion especificos ni limitaciones de contexto o idioma mas alla de lo indicado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y su proceso de entrenamiento no estan documentados, lo que dificulta evaluar su procedencia de datos.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion muy baja y ausencia de validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/exalandru/Stylus-4B-oQ4e
- Modelo base: https://huggingface.co/exalandru/Stylus-4B
- Variante oQ5e: https://huggingface.co/exalandru/Stylus-4B-oQ5e
- Pagina de producto: https://exalandru.com/stylus-4b
