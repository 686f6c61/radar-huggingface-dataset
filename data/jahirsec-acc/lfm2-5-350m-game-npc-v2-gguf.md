# jahirsec-acc/lfm2.5-350m-game-npc-v2-GGUF

## Resumen

`lfm2.5-350m-game-npc-v2-GGUF` es un ajuste fino (fine-tuning) del modelo LFM2.5 de 350 millones de parametros, orientado a la generacion de dialogos de personajes no jugables (NPC) en videojuegos. Lo publica el usuario `jahirsec-acc` en Hugging Face y lo distribuye unicamente en formato GGUF, listo para su uso con llama.cpp y herramientas compatibles.

El modelo parte de la familia LFM2.5 (arquitectura Liquid Foundation Model, disenada por Liquid AI), de la que este repositorio hereda la nomenclatura pero no la documentacion tecnica. El ajuste se realizo con Unsloth, segun indica la model card, y se convirtio a GGUF para inferencia local. Con 354.483.968 parametros en los metadatos del Hub y un repositorio de 0,2 GB, esta pensado para ejecutarse en hardware muy modesto, incluidos portatiles sin GPU dedicada.

Su relevancia es practica: demuestra el flujo completo de ajuste fino de un modelo pequeno para un caso de uso muy concreto (conversacion de NPC) y su empaquetado en un unico archivo cuantizado Q4_K_M, lo que permite integrarlo en motores de juego o prototipos sin infraestructura de servidor. No obstante, la informacion publicada es muy escasa: no hay datos de licencia, idiomas, contexto, benchmarks ni composicion del dataset de ajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (hereda la base LFM2.5; no se detalla en la model card) |
| Parametros totales | 354.483.968 (segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado: `LFM2.5-350M.Q4_K_M.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (generado con Unsloth; compatible con llama.cpp) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo. El identificador `lfm2.5-350m` remite a la familia LFM2.5 de Liquid AI, pero este repositorio no incluye detalles sobre numero de capas, atencion, tipo de normalizacion ni mecanismos de atencion lineal u otras innovaciones. Tampoco se documenta el dataset de ajuste fino, el numero de tokens de entrenamiento, la composicion de los datos ni si se aplicaron tecnicas de RLHF o DPO.

Lo unico que se indica explicitamente es que el modelo fue ajustado y convertido a GGUF mediante Unsloth, y que el comportamiento del token BOS se ajusto para garantizar la compatibilidad con GGUF. La model card tambien menciona que el entrenamiento fue "2x mas rapido" con Unsloth, aunque no se aportan tiempos absolutos ni detalles del procedimiento. No hay informacion sobre el proceso de cuantizacion mas alla del archivo Q4_K_M publicado.

## Capacidades

- Generacion de texto conversacional, orientada segun el nombre del repositorio a dialogos de NPC en videojuegos.
- Uso mediante `llama-cli` con la opcion `--jinja` para aplicar la plantilla de chat.
- Compatibilidad con el ecosistema llama.cpp y endpoints compatibles (segun los tags del Hub).
- Capacidad multimodal: la model card incluye una instruccion con `llama-mtmd-cli` para modelos multimodales, pero no confirma que este modelo concreto soporte vision; debe tratarse como no verificado.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (no se declaran idiomas).
- Modo de razonamiento o etiquetas think: no disponible.

## Casos de uso

- Dialogos de NPC en videojuegos: el modelo esta ajustado especificamente para este escenario; su tamano de 350M y su cuantizacion Q4_K_M permiten ejecutarlo junto al motor del juego en equipos de gama media, generando respuestas de personajes en tiempo real sin servidor externo.
- Prototipado rapido de sistemas conversacionales: al ser un unico archivo GGUF de 0,2 GB, se puede cargar con `llama-cli` en minutos para validar ideas de diseno de personajes antes de invertir en modelos mayores.
- Integracion en mods y herramientas de juego: la compatibilidad con llama.cpp facilita incrustar el modelo en mods de juegos o herramientas de escritorio que ya usan esa libreria, sin dependencias de Python ni de API en la nube.
- Generacion de respuestas en entornos sin conexion: al ejecutarse localmente, es adecuado para juegos o aplicaciones que deben funcionar offline, como simuladores educativos o experiencias narrativas en dispositivos con recursos limitados.
- Banco de pruebas para evaluar ajustes finos: sirve como referencia para comparar el efecto de distintos datasets de NPC frente a la base LFM2.5-350M, siempre que se disponga de la version original para la comparacion.
- Generacion de variaciones de dialogo para guionizacion: puede usarse como asistente de escritura para producir borradores de lineas de personaje que luego un disenador revisa y edita.
- Despliegue en CPU: al tratarse de un modelo de 350M en Q4_K_M, es viable en portatiles sin GPU dedicada, lo que permite demos en ferias o pruebas en equipos de desarrollo modestos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M ocupa aproximadamente 0,2 GB (tamano del repositorio), por lo que la huella en memoria es del orden de unos cientos de MB, incluyendo la cache KV; no se publican cifras exactas.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU consumer reciente (por ejemplo, RTX 3060 o superior) es mas que suficiente, y el modelo puede ejecutarse integramente en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM libre; tambien en CPU.
- Opciones de despliegue: llama.cpp (`llama-cli -hf jahirsec-acc/lfm2.5-350m-game-npc-v2-GGUF --jinja`), y por extension cualquier runtime compatible con GGUF como Ollama o servidores compatibles con llama.cpp; no se mencionan vLLM ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas (contexto, licencia, idiomas) de este modelo, por lo que no es posible establecer una comparativa cuantitativa fiable con alternativas como LFM2.5-350M base, Qwen2.5-0.5B o SmolLM2-360M. La unica comparacion defendible es cualitativa: frente a esos modelos, este ajuste esta especializado en dialogos de NPC, pero carece de documentacion publica sobre licencia, contexto y rendimiento.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| lfm2.5-350m-game-npc-v2-GGUF | 354M | no disponible | no disponible | GGUF (Q4_K_M) | Ajuste para NPC; sin benchmarks publicados |
| LFM2.5-350M (base) | ~350M | no disponible | no disponible | no disponible | Modelo original de Liquid AI; no verificado en esta busqueda |
| Alternativas de ~350M (Qwen2.5-0.5B, SmolLM2-360M) | 360-500M | no disponible en esta ficha | no disponible en esta ficha | GGUF, safetensors | No se comparan por falta de datos del modelo principal |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no se documenta el dataset de ajuste, por lo que no se pueden evaluar sesgos de genero, idioma o contenido.
- Riesgo de alucinacion: propio de un modelo de 350M; la ausencia de benchmarks impide cuantificarlo. En dialogos de NPC puede producir respuestas incoherentes con la ambientacion si el prompt no esta bien acotado.
- Limitaciones de contexto o idioma: la longitud de contexto no se publica y los idiomas soportados no se declaran; no asumir soporte multilingue ni ventanas largas.
- Restricciones de licencia: la licencia no esta disponible en el Hub ni en la model card. Antes de cualquier uso comercial es imprescindible verificar la licencia del modelo base LFM2.5 y del ajuste con el autor.
- Compatibilidad: la model card advierte de que el comportamiento del token BOS se modifico para GGUF; puede haber diferencias de formato de prompt respecto a la version original.
- Multimodalidad no confirmada: aunque la model card muestra un comando para modelos multimodales, no hay evidencia de que este ajuste soporte vision.
- Madurez del repositorio: 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado; es un artefacto reciente y poco validado por la comunidad.
- Reproducibilidad: no se publican hiperparametros, dataset ni script de entrenamiento, lo que dificulta reproducir o auditar el ajuste.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jahirsec-acc/lfm2.5-350m-game-npc-v2-GGUF
- Unsloth (herramienta de ajuste y conversion): https://github.com/unslothai/unsloth
- llama.cpp (runtime compatible con GGUF): no se enlaza en la model card; referencia general en https://github.com/ggml-org/llama.cpp
