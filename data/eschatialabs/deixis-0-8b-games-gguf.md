# eschatialabs/Deixis-0.8B-Games-GGUF

## Resumen

Deixis-0.8B-Games-GGUF es la version cuantizada en formato GGUF de Deixis-0.8B-Games, un modelo multimodal pequeno (752 millones de parametros) desarrollado por Eschatia Labs para tareas de grounding visual: localizar elementos en pantallas (GUI grounding) y en tableros de juegos mediante coordenadas o cajas delimitadoras. El modelo recibe una captura de pantalla y una instruccion en lenguaje natural y devuelve una posicion de clic, un arrastre o una caja en formato JSON, o bien una respuesta de "no encontrado".

Forma parte de la familia Deixis, utilizada en localdive, una alternativa local y de codigo abierto a herramientas comerciales de vision de pantalla. Con solo 752 millones de parametros, esta disenado para ejecutarse en dispositivos de borde (edge) y equipos de consumo mediante llama.cpp, Ollama o LM Studio, lo que lo hace adecuado para agentes GUI y automatizacion de escritorio sin depender de la nube.

La relevancia actual radica en su combinacion de tamano reducido, soporte multilingue (ingles, turco, aleman, japones, coreano y chino simplificado) y licencia Apache-2.0, que permite uso comercial sin restricciones significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal image-text-to-text; vision projector separado en formato mmproj) |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, Q2_K; proyectores mmproj en F16 y Q8_0 |
| Idiomas soportados | ingles, turco, aleman, japones, coreano, chino simplificado |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con fichero mmproj separado para la parte visual |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base (tipo de transformer, mecanismo de atencion ni detalles del vision encoder). Se trata de un modelo multimodal image-text-to-text que requiere un fichero proyector de vision (`mmproj-*.gguf`) junto al modelo de texto para funcionar en llama.cpp. El repositorio ofrece proyectores en F16 y Q8_0.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La model card indica que el modelo base es `eschatialabs/Deixis-0.8B-Games` y que estos ficheros GGUF fueron construidos a partir de el mediante cuantizacion. No se han ejecutado benchmarks de cuantizacion para estas builds, por lo que no hay puntuaciones por nivel de cuantizacion.

## Capacidades

- Grounding visual en pantallas: localiza elementos de interfaz (botones, campos, pestanas) y devuelve coordenadas de clic o cajas delimitadoras en JSON.
- Grounding en tableros de juegos: senala celdas, fichas, columnas y casillas en tableros.
- Acciones de interfaz: soporta clic, arrastre (drag) y respuesta de rechazo (`not_found`) cuando el objetivo no esta visible.
- Multilingue: instrucciones en ingles, turco, aleman, japones, coreano y chino simplificado.
- Salida estructurada: responde en JSON con formato `{"x": int, "y": int}` o `{"not_found": true}`.
- Uso en agentes GUI: pensado para pipelines de automatizacion de escritorio y agentes web.
- Ejecucion local en dispositivo: disenado para edge y equipos de consumo via llama.cpp, Ollama y LM Studio.
- Compatible con endpoints OpenAI (`/v1/chat/completions`) en llama-server y Ollama.

## Casos de uso

- Automatizacion de escritorio (computer use): el modelo recibe capturas de pantalla y devuelve la posicion de clic del elemento solicitado, integrándose en agentes que operan aplicaciones nativas o web sin intervencion humana.
- Agentes de juego: en juegos de tablero digitales, el modelo identifica celdas y fichas para que un agente pueda decidir y ejecutar movimientos, como demuestra el ejemplo de Fourfall en la model card.
- RPA (automatizacion robotica de procesos) ligera: sustituye selectores fragiles por grounding visual, localizando botones y campos por descripcion en lenguaje natural en lugar de por identificadores DOM.
- Asistentes de accesibilidad: interpreta la pantalla y guia al usuario indicando donde pulsar, con soporte en seis idiomas.
- Automatizacion de formularios y hojas de calculo: localiza celdas, pestanas y valores concretos y ejecuta arrastres entre elementos, segun los ejemplos de la model card.
- Pruebas de interfaz automatizadas: verifica la presencia y posicion de elementos en capturas durante pipelines de QA, devolviendo `not_found` cuando un elemento esperado no aparece.
- Despliegue en dispositivos de borde: al requerir solo 752 millones de parametros en GGUF, puede ejecutarse en equipos sin GPU dedicada o con GPU de consumo para tareas de grounding en tiempo real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se ha ejecutado ningun benchmark de cuantizacion para estas builds GGUF y que no hay puntuaciones por cuantizacion. Existe un dataset de benchmark llamado DeixisBench, pero no se proporcionan cifras en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Con 752 millones de parametros, las builds Q4_K_M y Q3_K_M deberian ocupar del orden de 0,5-1 GB, y F16 alrededor de 1,5 GB, mas el proyector mmproj; estas cifras son estimaciones y no datos publicados.
- GPU recomendadas: no disponibles. Por tamano, el modelo es apto para GPU de consumo como RTX 3060, RTX 4060 o superiores, y tambien para ejecucion en CPU.
- Cabe en GPU de consumo: si, por su tamano reducido (752M de parametros), aunque no hay requisitos oficiales publicados.
- Opciones de despliegue: llama.cpp (`llama-mtmd-cli`, `llama-server`), Ollama (`ollama pull mertkayacs/deixis-0.8b-games`), LM Studio, Docker Hub y ModelScope. Requiere siempre un fichero `mmproj-*.gguf` junto al modelo de texto.
- Latencia y throughput: no disponibles.
- Nota de uso: en Ollama, la imagen debe enviarse en su propio mensaje antes del texto; en el endpoint OpenAI, la parte `image_url` debe preceder al texto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Deixis-0.8B-Games-GGUF | 752M | no disponible | Grounding GUI y juegos, 6 idiomas | Apache-2.0 | Hugging Face, Ollama, LM Studio, Docker Hub, ModelScope |
| Deixis-4B | no disponible | no disponible | Grounding de pantalla en 6 idiomas | no disponible | Hugging Face (familia Deixis) |
| Deixis-0.8B | no disponible | no disponible | Grounding de pantalla | no disponible | Hugging Face (familia Deixis) |

No se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos comparables en la informacion proporcionada. El modelo base Deixis-0.8B-Games es el antecesor directo del que derivan estas builds GGUF.

## Limitaciones y advertencias

- No hay benchmarks publicados para estas builds GGUF, por lo que el rendimiento real por nivel de cuantizacion es desconocido.
- La longitud de contexto no esta documentada; no se recomienda asumir ventanas largas.
- El modelo esta especializado en grounding visual (coordenadas y cajas); no es un modelo de proposito general para generacion de texto, razonamiento o codigo.
- El orden de los elementos en la entrada importa: la imagen debe preceder al texto, tanto en Ollama como en el endpoint OpenAI; invertir el orden degrada el grounding.
- Requiere un fichero proyector `mmproj` adicional; olvidarlo impide el funcionamiento multimodal.
- Riesgo de alucinacion en coordenadas: aunque el modelo soporta la salida `not_found`, no hay datos publicados sobre su tasa de falsos positivos.
- Sesgos conocidos: no disponibles.
- Licencia Apache-2.0: permite uso comercial sin restricciones significativas, pero el texto de la model card solo menciona explicitamente la licencia del modelo de texto; conviene verificar la del proyector.
- Los idiomas soportados son seis; no hay informacion sobre el rendimiento fuera de ese conjunto.

## Enlaces

- Hugging Face: https://huggingface.co/eschatialabs/Deixis-0.8B-Games-GGUF
- Modelo base: https://huggingface.co/eschatialabs/Deixis-0.8B-Games
- Deixis-0.8B: https://huggingface.co/eschatialabs/Deixis-0.8B
- Ollama: https://ollama.com/mertkayacs/deixis-0.8b-games
- LM Studio: https://lmstudio.ai/mertkayaai/deixis-0.8b-games
- Docker Hub: https://hub.docker.com/r/mertkayacs/deixis-0.8b-games
- ModelScope: https://www.modelscope.ai/models/mertkayaai/Deixis-0.8B-Games-GGUF
- Codigo: https://github.com/EschatiaLabs/Deixis
- Proyecto localdive: https://github.com/EschatiaLabs/localdive
- Sitio de localdive: https://localdive.info
- Sitio de Deixis: https://deixisai.com
- Benchmark DeixisBench: https://huggingface.co/datasets/eschatialabs/DeixisBench
- Coleccion de modelos: https://huggingface.co/collections/eschatialabs/deixis-6b179a00cb06ec3bde1181fc
