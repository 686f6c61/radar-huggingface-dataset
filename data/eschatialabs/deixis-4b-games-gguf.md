# eschatialabs/Deixis-4B-Games-GGUF

## Resumen

Deixis-4B-Games-GGUF es la distribucion en formato GGUF para llama.cpp del modelo multimodal Deixis-4B-Games, desarrollado por Eschatia Labs. Es un modelo de vision-lenguaje de aproximadamente 4.205 millones de parametros disenado especificamente para tareas de GUI grounding y computer use: localizar elementos en capturas de pantalla (botones, celdas, pestanas, casillas) y devolver coordenadas de clic, cajas delimitadoras, acciones de arrastre o una respuesta explicita de "no encontrado".

Su relevancia radica en que resuelve un problema concreto de automatizacion de escritorio y agentes de interfaz grafica con un modelo pequeno que puede ejecutarse en local (on-device/edge), sin depender de APIs en la nube. Ademas de apuntar en pantallas de aplicaciones, esta variante "Games" anade la capacidad de senalar celdas, palos, columnas y casillas en tableros de juegos. Soporta seis idiomas (ingles, turco, aleman, japones, coreano y chino simplificado) y se distribuye bajo licencia Apache-2.0.

La ficha se centra en los artefactos GGUF publicados (cuantizaciones de F16 a Q2_K mas proyectores multimodales mmproj), que permiten desplegar el modelo con llama-mtmd-cli, llama-server, Ollama, LM Studio o Docker Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal image-text-to-text; requiere proyector de vision mmproj) |
| Parametros totales | 4.205.751.296 (segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, Q2_K; proyectores mmproj en F16 y Q8_0 |
| Idiomas soportados | ingles (en), turco (tr), aleman (de), japones (ja), coreano (ko), chino simplificado (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna mas alla de que se trata de un modelo multimodal de tipo image-text-to-text con un proyector de vision separado (archivos `mmproj-*.gguf`), lo que indica un encoder visual acoplado a un modelo de lenguaje. El pipeline declarado en el Hub es `image-text-to-text` y la libreria es `gguf`. No se especifican el numero de capas, la dimension de atencion, el mecanismo de atencion ni si emplea tecnicas como atencion lineal o decodificacion especulativa.

Tampoco se detallan el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO. La model card menciona unicamente que el modelo deriva de la familia Deixis usada en localdive (alternativa local y open source a OpenAI Skydive) y que esta variante conserva las habilidades de senalado en pantalla de Deixis-4B y anade senalado sobre tableros de juegos. Los artefactos GGUF se construyeron a partir del modelo base `eschatialabs/Deixis-4B-Games`. El autor advierte explicitamente de que no se ha ejecutado ningun benchmark de cuantizacion para estas builds GGUF, por lo que no hay puntuaciones por cuantizacion.

## Capacidades

- GUI grounding: localizar un elemento descrito en lenguaje natural sobre una captura de pantalla y devolver una posicion de clic en JSON (`{"x": ..., "y": ...}`).
- Cajas delimitadoras: devolver bounding boxes sobre elementos de interfaz (por ejemplo, resaltar el valor solicitado en una hoja de calculo).
- Acciones de arrastre: ejecutar instrucciones de tipo drag, como arrastrar una pestana sobre otra.
- Deteccion de ausencia: devolver `{"not_found": true}` cuando el objetivo no esta visible en la pantalla.
- GUI grounding sobre tableros de juegos: senalar celdas, palos, columnas y casillas.
- Computer use y automatizacion de interfaz: orientado a agentes de GUI y agentes web.
- Multilingue: instrucciones y objetivos en ingles, turco, aleman, japones, coreano y chino simplificado.
- Salida estructurada: el prompt de ejemplo exige JSON valido con esquema `anyOf` (coordenadas o `not_found`).
- Modo conversacional: el modelo esta marcado como `conversational` y la API de Ollama admite el parametro `think: False`.
- Ejecucion en dispositivo: disenado para entornos on-device y edge gracias a su tamano reducido y a las cuantizaciones disponibles.

## Casos de uso

- Agentes de escritorio locales: un agente recibe una captura de pantalla y una instruccion ("pulsa el boton Guardar") y el modelo devuelve las coordenadas exactas para que el automatizador ejecute el clic, sin enviar imagenes a servicios externos.
- Automatizacion de hojas de calculo: el modelo puede localizar y boxear un valor concreto en una cuadricula o arrastrar pestanas entre hojas, lo que permite construir flujos de oficina automatizados sobre aplicaciones de escritorio.
- RPA (automatizacion robotica de procesos) con modelos pequenos: al caber en GPU de consumo, puede desplegarse en la estacion de trabajo del usuario para tareas repetitivas de rellenado de formularios y navegacion de menus.
- Agentes web y navegacion automatizada: integrado en un bucle de agente que captura la pantalla del navegador, el modelo localiza enlaces, campos y botones en seis idiomas, util para pruebas end-to-end o scraping guiado por interfaz.
- Bots de juegos de tablero: la variante Games permite que un agente interprete el estado de un tablero y senale la celda o ficha objetivo para ejecutar movimientos automatizados (la model card muestra a Deixis-0.8B jugando turnos de Fourfall).
- Asistentes de accesibilidad: localizar controles en pantalla a partir de una descripcion en lenguaje natural para guiar a usuarios con dificultades motoras o visuales, con la ventaja de funcionar en local y en varios idiomas.
- Verificacion de interfaz en CI: comprobar de forma automatica que un elemento esperado aparece en una captura y, si no, devolver `not_found`, integrable en pipelines de pruebas visuales.
- Despliegue en edge sin conectividad: al distribuirse en GGUF con cuantizaciones hasta Q2_K, puede ejecutarse en equipos con recursos limitados o sin acceso a red, algo critico en entornos industriales o de privacidad estricta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se ha ejecutado ningun benchmark de cuantizacion para estas builds GGUF y que no hay puntuaciones por cuantizacion. El autor referencia un dataset de evaluacion propio (DeixisBench) y un repositorio de benchmark, pero no se incluyen cifras en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa basada en el tamano de pesos (4.205 millones de parametros), las cuantizaciones de 4 bits ocuparian del orden de 2,5-3 GB de pesos mas la sobrecarga del proyector de vision y del contexto, y las de 8 bits del orden de 5 GB; estas cifras son estimaciones, no datos publicados.
- GPU recomendadas: no disponibles en la informacion proporcionada. El modelo esta etiquetado como `on-device` y `edge`, lo que sugiere que el autor lo orienta a hardware de consumo, pero no se listan modelos concretos (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: previsiblemente si, dado el tamano y las cuantizaciones disponibles (hasta Q2_K), aunque no se publican requisitos oficiales.
- Opciones de despliegue: llama.cpp mediante `llama-mtmd-cli` y `llama-server`, Ollama (`ollama pull mertkayacs/deixis-4b-games`), LM Studio, Docker Hub (`mertkayacs/deixis-4b-games`) y ModelScope. La API compatible con OpenAI (`/v1/chat/completions`) funciona si la parte `image_url` precede a la de texto.
- Latencia y throughput estimados: no disponibles.
- Nota de integracion: cada build de texto requiere un archivo proyector de vision (`mmproj-*.gguf`, en F16 o Q8_0). En Ollama, la imagen debe enviarse en su propio mensaje antes del prompt, porque `/api/chat` coloca el texto antes de la imagen dentro de un mismo mensaje y eso degrada el grounding.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de Deixis-4B-Games que permitan una comparacion cuantitativa con alternativas. La tabla siguiente recoge solo lo que la informacion proporcionada permite afirmar sobre el propio modelo y deja las alternativas como no disponibles.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Deixis-4B-Games-GGUF | 4.205.751.296 | no disponible | sin benchmarks publicados en la informacion disponible | Apache-2.0 | Hugging Face, Ollama, LM Studio, Docker Hub, ModelScope |
| Deixis-4B (modelo base de la familia) | no disponible | no disponible | no disponible | Apache-2.0 (segun la familia) | Hugging Face |
| Deixis-0.8B | no disponible | no disponible | no disponible | no disponible | Hugging Face, usado en localdive |
| Alternativas de GUI grounding de otros autores | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada.
- Riesgo de alucinacion: el modelo puede devolver coordenadas aunque el objetivo no exista; la model card mitiga esto con la salida `not_found`, pero no se cuantifica la tasa de falsos positivos.
- Limitaciones de contexto e idioma: la longitud de contexto no esta publicada. Los idiomas soportados son solo ingles, turco, aleman, japones, coreano y chino simplificado; no se declara soporte para espanol.
- Restricciones de licencia: el modelo de texto se publica bajo Apache-2.0, lo que permite uso comercial con atribucion; no obstante, no se detallan las condiciones de los componentes de vision ni de los datasets de entrenamiento.
- Caveat de cuantizacion: no hay benchmarks por cuantizacion, por lo que el impacto de Q2_K, Q3_K_M o IQ4_XS en la precision del grounding es desconocido.
- Caveat de integracion: el orden imagen-texto es critico. En Ollama, enviar imagen y texto en el mismo mensaje degrada el grounding; en la API compatible con OpenAI, `image_url` debe ir antes que el texto.
- Dependencia del proyector: sin el archivo `mmproj-*.gguf` correspondiente, las builds de texto no pueden procesar imagenes.
- Ambito acotado: el modelo esta especializado en senalado y localizacion sobre pantallas y tableros; no se documentan capacidades generales de generacion de texto, codigo o matematicas.
- Fecha de creacion del repositorio: los metadatos indican 2026-12-13, lo que conviene verificar antes de citar el modelo en produccion.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/eschatialabs/Deixis-4B-Games-GGUF
- Modelo base: https://huggingface.co/eschatialabs/Deixis-4B-Games
- Deixis-4B: https://huggingface.co/eschatialabs/Deixis-4B
- Ollama: https://ollama.com/mertkayacs/deixis-4b-games
- LM Studio: https://lmstudio.ai/mertkayaai/deixis-4b-games
- Docker Hub: https://hub.docker.com/r/mertkayacs/deixis-4b-games
- ModelScope: https://www.modelscope.ai/models/mertkayaai/Deixis-4B-Games-GGUF
- Codigo: https://github.com/EschatiaLabs/Deixis
- localdive: https://github.com/EschatiaLabs/localdive
- Sitio de localdive: https://localdive.mertkayacs.com
- Sitio del proyecto: https://deixisai.com
- Benchmark DeixisBench: https://huggingface.co/datasets/eschatialabs/DeixisBench
- Coleccion de modelos Deixis: https://huggingface.co/collections/eschatialabs/deixis-6b179a00cb06ec3bde1181fc
- Contacto de patrocinio: founders@eschatialabs.com
