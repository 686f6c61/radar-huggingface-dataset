# eschatialabs/Deixis-4B-Games-GGUF

## Resumen

Deixis-4B-Games-GGUF es la version cuantizada en formato GGUF del modelo multimodal Deixis-4B-Games, desarrollado por Eschatia Labs. Es un modelo de vision-lenguaje especializado en "grounding" de interfaz grafica (GUI grounding) y tableros de juegos: recibe una captura de pantalla y una instruccion en lenguaje natural y devuelve coordenadas de clic, cajas delimitadoras, acciones de arrastre o una respuesta explicita de "not_found" cuando el elemento solicitado no esta visible.

El modelo tiene 4.205.751.296 parametros (aproximadamente 4,2B) y esta pensado para ejecutarse en local y en dispositivos de borde ("edge") mediante llama.cpp, Ollama, LM Studio o Docker. Soporta seis idiomas: ingles, turco, aleman, japones, coreano y chino simplificado. Su relevancia actual radica en que habilita agentes de interfaz y automatizacion web/juegos completamente locales, sin depender de APIs en la nube.

Esta publicacion concreta contiene unicamente los pesos cuantizados (GGUF) y los proyectores de vision (`mmproj-*.gguf`) derivados del modelo base `eschatialabs/Deixis-4B-Games`, bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal de tipo vision-lenguaje; no se detalla la arquitectura interna en la informacion disponible) |
| Parametros totales | 4.205.751.296 (aproximadamente 4,2B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, Q2_K; proyectores de vision en F16 y Q8_0 |
| Idiomas soportados | ingles, turco, aleman, japones, coreano, chino simplificado |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (para llama.cpp); ficheros `mmproj-*.gguf` para el proyector de vision |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo (no se especifica si es un transformer estandar con adaptador de vision, un hibrido u otra variante). Lo que si se documenta es su naturaleza multimodal `image-text-to-text`: el modelo combina un componente de texto con un proyector de vision (`mmproj`) que procesa la captura de pantalla. En los builds GGUF es obligatorio cargar un fichero `mmproj-*.gguf` junto al modelo principal para que la entrada de imagen funcione.

No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas como RLHF o DPO. El modelo pertenece a la familia Deixis de Eschatia Labs, usada en el proyecto localdive (alternativa local y de codigo abierto a OpenAI Skydive). Deixis-4B-Games hereda las capacidades de "screen-pointing" de Deixis-4B y Deixis-0.8B y anade el apuntado sobre tableros de juegos. Existe un benchmark propio, DeixisBench, asociado a la familia, aunque la model card indica explicitamente que no se ha ejecutado ningun benchmark de cuantizacion para estos builds GGUF de Games y que las puntuaciones por cuantizacion no estan disponibles todavia.

## Capacidades

- Localizacion de elementos en capturas de pantalla: devuelve coordenadas de clic (`{"x": ..., "y": ...}`) o una caja delimitadora para un objetivo descrito en lenguaje natural.
- Acciones de arrastre ("drag") entre elementos de la interfaz, como pestanas o controles.
- Deteccion de ausencia: devuelve `{"not_found": true}` cuando el objetivo solicitado no aparece en la pantalla.
- Grounding en tableros de juegos: apunta a celdas, fichas, columnas y casillas de tableros.
- Soporte multilingue en seis idiomas: ingles, turco, aleman, japones, coreano y chino simplificado.
- Salida estructurada en JSON con esquema valido (coordenadas o `not_found`).
- Orientado a agentes GUI, automatizacion de escritorio, agentes web y agentes de juegos.
- Modo conversacional (`conversational` en metadatos) con soporte de parametro `think` en Ollama.
- No se documentan capacidades de generacion de texto libre extensa, codigo, matematicas ni audio en la informacion disponible.

## Casos de uso

- Agentes de automatizacion de escritorio: el modelo recibe una captura de pantalla y una instruccion ("pulsa el boton Guardar") y devuelve las coordenadas exactas del clic, lo que permite construir agentes GUI locales que controlan aplicaciones sin enviar capturas a la nube.
- Automatizacion de hojas de calculo: la model card muestra ejemplos reales de localizacion de valores en celdas y de arrastre de pestanas (por ejemplo, arrastrar la pestana "Budget" sobre "Income"), util para flujos de trabajo ofimaticos automatizados.
- Agentes de juegos de tablero: el modelo apunta a celdas, fichas, columnas y casillas, lo que lo hace adecuado para bots que juegan o analizan partidas a partir de una captura del tablero (el ejemplo de la model card muestra a Deixis-0.8B jugando turnos de Fourfall).
- Agentes web con vision: al devolver `not_found` cuando un elemento no esta visible, el modelo puede alimentar bucles de decision multi-paso en los que el agente decide si hace scroll, navega o aborta.
- Asistentes de accesibilidad y automatizacion personal: al ejecutarse en local y en dispositivos de borde, permite automatizar tareas repetitivas de interfaz en equipos sin GPU dedicada y sin exponer datos sensibles de pantalla.
- Integracion en pipelines de agentes con tool calling a nivel de sistema: la salida JSON estricta (coordenadas o `not_found`) se puede consumir directamente como accion de un orquestador que ejecute clics y arrastres mediante librerias de automatizacion.
- Despliegue multilingue en mercados no anglosajones: el soporte de turco, aleman, japones, coreano y chino simplificado permite instrucciones de interfaz en el idioma del usuario final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se ha ejecutado ningun benchmark de cuantizacion para estos builds GGUF de Games y que las puntuaciones por cuantizacion no estan disponibles todavia. Existe un dataset de evaluacion asociado a la familia (DeixisBench), pero no se proporcionan cifras en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no se proporcionan cifras oficiales. Como referencia orientativa por tamano (4,2B parametros), los pesos en Q4_K_M ocuparian del orden de 2,5-3 GB y en F16 del orden de 8-9 GB, a lo que hay que sumar el proyector de vision y el contexto; estas cifras son estimaciones generales, no datos publicados por el autor.
- GPU recomendadas: no disponible en la informacion proporcionada. El modelo esta etiquetado como `on-device` y `edge`, lo que sugiere ejecucion en equipos de consumo, pero no se listan GPU concretas.
- Cabe en GPU de consumo: el etiquetado `small-model`, `on-device` y `edge` apunta a que si, pero no se especifican modelos de GPU concretos.
- Opciones de despliegue: llama.cpp (`llama-mtmd-cli` y `llama-server`), Ollama (`ollama pull mertkayacs/deixis-4b-games`), LM Studio, Docker Hub (`mertkayacs/deixis-4b-games`) y ModelScope.
- Latencia y throughput estimados: no disponible.
- Nota de despliegue: es obligatorio cargar un fichero `mmproj-*.gguf` (F16 o Q8_0) junto al modelo principal. En Ollama, la imagen debe enviarse en un mensaje previo al texto para no degradar el grounding; en el endpoint OpenAI-compatible, la parte `image_url` debe ir antes que la de texto.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. Como referencia cualitativa dentro de la propia familia:

| Modelo | Parametros | Enfoque | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Deixis-4B-Games (GGUF) | ~4,2B | GUI grounding + tableros de juegos | 6 idiomas | Apache-2.0 | Hugging Face, Ollama, LM Studio, Docker Hub, ModelScope |
| Deixis-4B | no disponible | GUI grounding en pantalla | no disponible | no disponible | Hugging Face |
| Deixis-0.8B | ~0,8B | Clics, cajas, arrastres y `not_found` en capturas | 6 idiomas | no disponible | Hugging Face |

## Limitaciones y advertencias

- No hay benchmarks de cuantizacion publicados para estos builds GGUF: el rendimiento de las versiones Q2_K, Q3_K_M o IQ4_XS frente a F16 no esta medido y puede degradar notablemente el grounding.
- El modelo esta especializado en localizacion de elementos en pantalla y tableros; no debe esperarse de el generacion de texto libre extensa, razonamiento general ni codigo.
- Riesgo de alucinacion de coordenadas: al devolver posiciones numericas, puede apuntar a elementos incorrectos si la interfaz es ambigua o si el objetivo no esta bien descrito; el mecanismo `not_found` mitiga pero no elimina este riesgo.
- Dependencia critica del orden de entrada: en Ollama y en el endpoint OpenAI-compatible, colocar el texto antes de la imagen degrada el grounding; es un caveat importante para produccion.
- Longitud de contexto no documentada: no se puede garantizar el manejo de conversaciones multi-turno largas ni de capturas de muy alta resolucion.
- Cobertura linguistica limitada a seis idiomas; no se documenta soporte de espanol.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda verificar los terminos del modelo base y de los proyectores de vision.
- La model card incluye una solicitud de patrocinio y acepta patrocinios de GPU; no afecta al uso tecnico pero conviene tenerlo en cuenta en contextos corporativos.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la informacion disponible.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/eschatialabs/Deixis-4B-Games-GGUF
- Modelo base: https://huggingface.co/eschatialabs/Deixis-4B-Games
- Deixis-4B: https://huggingface.co/eschatialabs/Deixis-4B
- Coleccion de modelos Deixis: https://huggingface.co/collections/eschatialabs/deixis-6b179a00cb06ec3bde1181fc
- Benchmark DeixisBench: https://huggingface.co/datasets/eschatialabs/DeixisBench
- Codigo (GitHub): https://github.com/EschatiaLabs/Deixis
- Proyecto localdive (GitHub): https://github.com/EschatiaLabs/localdive
- Sitio de localdive: https://localdive.info
- Sitio de Deixis: https://deixisai.com
- Ollama: https://ollama.com/mertkayacs/deixis-4b-games
- LM Studio: https://lmstudio.ai/mertkayaai/deixis-4b-games
- Docker Hub: https://hub.docker.com/r/mertkayacs/deixis-4b-games
- ModelScope: https://www.modelscope.ai/models/mertkayaai/Deixis-4B-Games-GGUF
- Contacto de patrocinio: founders@eschatialabs.com
