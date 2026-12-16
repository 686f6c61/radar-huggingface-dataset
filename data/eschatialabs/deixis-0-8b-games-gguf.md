# eschatialabs/Deixis-0.8B-Games-GGUF

## Resumen
Deixis-0.8B-Games-GGUF es la version cuantizada en formato GGUF de Deixis-0.8B-Games, un modelo multimodal de ~752 millones de parametros desarrollado por Eschatia Labs, especializado en "grounding" visual: localizar elementos concretos sobre imagenes de interfaz (GUI) y tableros de juegos, devolviendo coordenadas o cajas delimitadoras en JSON. El modelo es la variante "Games" de la familia Deixis, que anade a las capacidades de apuntado sobre pantallas la localizacion de celdas, fichas, columnas y casillas en tableros de juegos.

Su relevancia practica radica en que permite ejecutar agentes de interfaz grafica (GUI agents) y agentes de juegos de forma totalmente local y en dispositivos de borde, sin depender de APIs en la nube: el modelo pesa menos de un giga de parametros y se distribuye en cuantizaciones desde Q2_K hasta F16, con proyectores de vision F16 y Q8_0. Soporta seis idiomas (ingles, turco, aleman, japones, coreano y chino simplificado) y se integra con llama.cpp, Ollama, LM Studio y Docker Hub.

La ficha describe la build GGUF publicada en el Hub (ID eschatialabs/Deixis-0.8B-Games-GGUF), no el modelo base sin cuantizar, y se basa exclusivamente en la informacion disponible en la model card y los metadatos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo multimodal image-text-to-text (transformer con proyector de vision; detalles internos no disponibles) |
| Parametros totales | 752.393.024 (~0,75B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, Q2_K; proyectores de vision F16 y Q8_0 |
| Idiomas soportados | Ingles (en), turco (tr), aleman (de), japones (ja), coreano (ko), chino simplificado (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); proyectores mmproj-*.gguf |

## Arquitectura y entrenamiento
La model card no detalla la arquitectura interna del modelo base (numero de capas, dimensiones, mecanismo de atencion ni tamano del encoder de vision). Lo que si se documenta es que se trata de un modelo multimodal image-text-to-text con un proyector de vision separado en formato mmproj (F16 y Q8_0), necesario para todas las builds de texto. El pipeline declarado en el Hub es `image-text-to-text`, y la libreria asociada es `gguf`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card menciona que el modelo pertenece a la familia Deixis, usada en el proyecto localdive (alternativa local y open source a OpenAI Skydive), y que la variante Games conserva las habilidades de apuntado sobre pantalla de Deixis-0.8B y anade el apuntado sobre tableros de juegos. Tampoco se han publicado resultados de benchmarks de cuantizacion para estas builds Games.

## Capacidades
- Localizacion de elementos sobre imagenes GUI ("gui-grounding"): devuelve coordenadas (x, y) o cajas delimitadoras de botones, campos, pestanas y otros controles.
- Localizacion sobre tableros de juegos: apunta a celdas, fichas, columnas y casillas.
- Acciones de interfaz: apuntar (point), encuadrar (box), arrastrar (drag) y rechazar (devuelve `not_found` cuando el objetivo no esta visible).
- Salida estructurada en JSON con esquema estricto (`x`/`y` o `not_found`), adecuada para pipelines automatizados.
- Capacidades multilingues en ingles, turco, aleman, japones, coreano y chino simplificado.
- Soporte de conversacion multi-turno (etiqueta `conversational`).
- Modo de razonamiento desactivable: la model card muestra `"think": False` en la llamada a Ollama, lo que indica la existencia de etiquetas think en el modelo.
- Integracion con `llama-mtmd-cli`, `llama-server`, Ollama, LM Studio y Docker Hub; endpoint OpenAI-compatible `/v1/chat/completions`.
- No se documentan capacidades de generacion de codigo, matematicas avanzadas ni tool calling generico fuera del esquema JSON de grounding.

## Casos de uso
- Agentes de automatizacion de GUI en local: el modelo recibe una captura de pantalla y una instruccion ("el boton Save") y devuelve coordenadas para que un script de automatizacion ejecute el clic. Es adecuado porque su tamano (~0,75B) permite ejecucion en CPU o GPU de borde sin salida a la nube.
- Agentes de juegos de tablero automatizados: localiza celdas, fichas y columnas para que un bot de juegos (por ejemplo, Fourfall, mostrado en la card) planifique y ejecute jugadas sobre la imagen del tablero.
- Automatizacion de hojas de calculo: la card muestra ejemplos de encuadrar un valor en una hoja en ingles y arrastrar la pestana Budget sobre Income, casos utiles para RPA de escritorio.
- Deteccion de ausencia de elementos: el modelo devuelve `not_found` cuando el objetivo no aparece en pantalla, lo que permite validar estados de interfaz (por ejemplo, confirmar que un boton no esta disponible) sin falsos positivos.
- RPA multilingue en entornos corporativos: al soportar seis idiomas, puede operar sobre interfaces localizadas en turco, aleman, japones, coreano o chino simplificado sin reentrenamiento.
- Asistente de accesibilidad sobre escritorio: integrado en un bucle que captura pantalla y traduce instrucciones en lenguaje natural a coordenadas, puede ayudar a usuarios con movilidad reducida a operar aplicaciones.
- Evaluacion y benchmarking de agentes GUI: la familia dispone de DeixisBench, un dataset publico de grounding que permite medir el rendimiento de pipelines propios frente a la referencia.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se ha ejecutado ningun benchmark de cuantizacion para estas builds Games y que las puntuaciones por cuantizacion no estan disponibles. Existe un dataset de evaluacion publico (DeixisBench), pero los resultados numericos no aparecen en la informacion proporcionada.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma oficial. Por el tamano de pesos (~752M parametros), los pesos en Q4_K_M rondan los 0,5 GB y en F16 alrededor de 1,5 GB, a lo que hay que sumar el proyector de vision (mmproj F16 o Q8_0) y el overhead de contexto; las cifras exactas no estan publicadas.
- GPU recomendadas: no se especifican. Por tamano, el modelo cabe en GPUs consumer de gama media y baja (por ejemplo, RTX 3060, RTX 4060 o superiores) y en aceleradores de borde; no requiere A100 ni H100.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con al menos 2-4 GB de VRAM libre segun cuantizacion, aunque el dato no esta confirmado en la card.
- Opciones de despliegue: llama.cpp (`llama-mtmd-cli` y `llama-server`), Ollama (`ollama pull mertkayacs/deixis-0.8b-games`), LM Studio, Docker Hub y ModelScope; endpoint OpenAI-compatible `/v1/chat/completions`.
- Latencia y throughput estimados: no disponibles.
- Nota de uso importante: en Ollama, la imagen debe enviarse en su propio mensaje antes del prompt, porque `/api/chat` coloca el texto antes de la imagen dentro de un mismo mensaje y eso degrada el grounding. En `/v1/chat/completions`, la parte `image_url` debe preceder a la parte de texto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Deixis-0.8B-Games-GGUF | ~752M | No disponible | Grounding GUI y juegos, multimodal | Apache-2.0 | HF, Ollama, LM Studio, Docker Hub, ModelScope |
| Deixis-0.8B | No disponible | No disponible | Grounding de pantalla (base de la familia) | Apache-2.0 (segun familia) | HF |
| Deixis-4B | ~4B (segun nombre) | No disponible | Grounding de pantalla, modelo de vision mayor | No disponible en la informacion | HF |

La comparativa se limita a los modelos de la propia familia Deixis mencionados en la model card. No se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas externas en la informacion proporcionada, por lo que no se incluyen comparaciones con modelos de otros autores.

## Limitaciones y advertencias
- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: el modelo puede devolver coordenadas para elementos inexistentes; la card incluye el mecanismo `not_found` precisamente para mitigarlo, pero no hay datos publicados sobre su tasa de falsos positivos.
- Limitaciones de contexto e idioma: la longitud de contexto no esta documentada; los idiomas soportados son solo seis (en, tr, de, ja, ko, zh) y no se garantiza el rendimiento en otros.
- Restricciones de licencia: el modelo de texto se publica bajo Apache-2.0, lo que permite uso comercial; la card no detalla la licencia del proyector de vision ni de los assets asociados.
- Caveats de produccion: no hay benchmarks de cuantizacion para estas builds, por lo que la perdida de precision de Q4/Q3/Q2 frente a F16 no esta cuantificada. El orden de imagen y texto en la peticion afecta al rendimiento del grounding (especialmente en Ollama). El modelo esta disenado para grounding y no como asistente general: no se documentan capacidades de generacion de codigo, matematicas o tool calling generico.
- El modelo base es `eschatialabs/Deixis-0.8B-Games`; esta ficha describe unicamente la build GGUF y sus proyectores.

## Enlaces
- Repositorio GGUF: https://huggingface.co/eschatialabs/Deixis-0.8B-Games-GGUF
- Modelo base: https://huggingface.co/eschatialabs/Deixis-0.8B-Games
- Deixis-0.8B (familia): https://huggingface.co/eschatialabs/Deixis-0.8B
- Coleccion Deixis: https://huggingface.co/collections/eschatialabs/deixis-6b179a00cb06ec3bde1181fc
- Dataset de evaluacion DeixisBench: https://huggingface.co/datasets/eschatialabs/DeixisBench
- Codigo: https://github.com/EschatiaLabs/Deixis
- Proyecto localdive: https://github.com/EschatiaLabs/localdive
- Sitio de localdive: https://localdive.mertkayacs.com
- Sitio de Deixis: https://deixisai.com
- Ollama: https://ollama.com/mertkayacs/deixis-0.8b-games
- LM Studio: https://lmstudio.ai/mertkayaai/deixis-0.8b-games
- Docker Hub: https://hub.docker.com/r/mertkayacs/deixis-0.8b-games
- ModelScope: https://www.modelscope.ai/models/mertkayaai/Deixis-0.8B-Games-GGUF
- Contacto de patrocinio: founders@eschatialabs.com
