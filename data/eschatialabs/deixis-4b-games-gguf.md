# eschatialabs/Deixis-4B-Games-GGUF

## Resumen

Deixis-4B-Games GGUF es la distribucion cuantizada en formato GGUF del modelo multimodal Deixis-4B-Games, desarrollado por Eschatia Labs (eschatialabs). Se trata de un modelo de "gui grounding" especializado: recibe una captura de pantalla y una instruccion en lenguaje natural, y devuelve coordenadas de clic, cajas delimitadoras (bounding boxes) o acciones de arrastre sobre elementos de la interfaz, o bien la respuesta estructurada `not_found` cuando el objetivo no esta presente en pantalla. Ademas de interfaces de aplicaciones, esta variante "Games" esta entrenada para senalar casillas, fichas, columnas y cuadrados en tableros de juegos.

El modelo cuenta con 4.205.751.296 parametros (aproximadamente 4,2 mil millones) y pertenece a la categoria de modelos pequenos orientados a ejecucion en dispositivo (on-device y edge). Soporta seis idiomas: ingles, turco, aleman, japones, coreano y chino simplificado. La licencia del modelo de texto es Apache-2.0, lo que facilita su integracion en productos comerciales.

Esta publicacion concreta ofrece los pesos en formato GGUF para su uso con llama.cpp, con cuantizaciones que van desde F16 hasta Q2_K, junto con los proyectores de vision (mmproj) necesarios en F16 y Q8_0. Es relevante porque permite desplegar un agente de interfaz grafica capaz de interpretar pantallas en hardware de consumo, sin depender de APIs en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal image-text-to-text (transformer con proyector de vision), no se detalla mas en la informacion disponible |
| Parametros totales | 4.205.751.296 (aprox. 4,2 B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, Q2_K (texto); proyectores mmproj en F16 y Q8_0 |
| Idiomas soportados | en, tr, de, ja, ko, zh (chino simplificado) |
| Licencia | apache-2.0 (modelo de texto) |
| Formato de pesos | GGUF (para llama.cpp); modelo base en safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de su naturaleza multimodal image-text-to-text: un modelo de lenguaje que procesa imagenes mediante un proyector de vision separado (mmproj), tal como exige su uso en llama.cpp con `llama-mtmd-cli` o `llama-server`. El modelo base es `eschatialabs/Deixis-4B-Games`, del que esta publicacion es una cuantizacion.

No se especifican en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. La model card indica que el modelo esta entrenado para tareas de localizacion de elementos en pantalla (clic, caja, arrastre, rechazo con `not_found`) en seis idiomas y para el senalizamiento de elementos en tableros de juegos. Tampoco se documenta ninguna innovacion tecnica de atencion o decodificacion. La model card advierte explicitamente que no se ha ejecutado ningun benchmark de cuantizacion para estas builds GGUF, por lo que no hay puntuaciones por cuantizacion.

## Capacidades

- Localizacion de elementos en capturas de pantalla: devuelve coordenadas de clic en formato JSON (`{"x": ..., "y": ...}`).
- Dibujo de cajas delimitadoras (bounding boxes) sobre elementos de interfaz.
- Acciones de arrastre (drag) sobre controles como deslizadores.
- Deteccion de objetivo ausente: devuelve `{"not_found": true}` cuando el elemento solicitado no esta en pantalla.
- Grounding en tableros de juegos: senala casillas, fichas, columnas y cuadrados.
- Soporte multilingue de instrucciones en ingles, turco, aleman, japones, coreano y chino simplificado.
- Salida estructurada en JSON compatible con esquemas de validacion (anyOf con objetos x/y o not_found).
- Capacidad de agente de interfaz grafica (gui-agent, computer-use, web-agent) en flujos de automatizacion.
- No se documenta soporte de tool calling generico, razonamiento multi-paso, audio ni modo "thinking"; la model card menciona el parametro `think: False` en la llamada a Ollama, pero no describe un modo de razonamiento extendido.

## Casos de uso

- Automatizacion de pruebas de interfaz: el modelo puede localizar botones, campos y controles a partir de una captura y una descripcion textual, lo que permite generar scripts de clic robustos frente a cambios de layout sin depender de selectores DOM.
- Agentes de escritorio locales: integrado en un bucle de captura-accion, permite operar aplicaciones nativas en el propio dispositivo, adecuado por su tamano de 4B y su formato GGUF para equipos sin GPU de datacenter.
- Asistencia de accesibilidad: traducir instrucciones en lenguaje natural a coordenadas de clic para usuarios con dificultades motoras, en cualquiera de los seis idiomas soportados.
- Automatizacion web multi-idioma: rellenar formularios o pulsar elementos en paginas en japones, coreano o chino simplificado, donde los selectores basados en texto son fragiles.
- Agentes para juegos: senalar casillas o fichas en tableros a partir de una captura, util para asistentes de juego, tutores o bots de analisis de partidas.
- Enrutado con rechazo: usar la salida `not_found` para decidir cuando un elemento no esta visible y activar un flujo alternativo (scroll, cambio de pestana) en pipelines de automatizacion.
- Despliegue en el borde (edge): ejecucion en portatiles o mini-PC mediante llama.cpp u Ollama, sin enviar capturas de pantalla a servicios externos, lo que reduce riesgos de privacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se ha ejecutado ningun benchmark de cuantizacion para estas builds GGUF y que las puntuaciones por cuantizacion no estan disponibles. Existe un conjunto de evaluacion denominado DeixisBench, enlazado desde la model card, pero no se incluyen cifras en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio completo ocupa 9,1 GB; una build Q4_K_M de un modelo de 4,2B suele situarse en torno a 2,5-3 GB, y F16 alrededor de 8-9 GB, aunque no se proporcionan cifras oficiales por cuantizacion.
- GPU recomendadas: no se especifican en la informacion disponible; por tamano, el modelo es apto para GPU de consumo y para ejecucion en CPU.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas con 8 GB o mas de VRAM usando cuantizaciones Q4 o inferiores, aunque no se confirma oficialmente.
- Opciones de despliegue: llama.cpp (`llama-mtmd-cli`, `llama-server`), Ollama (`mertkayacs/deixis-4b-games`), LM Studio, Docker Hub, ModelScope. Requiere siempre un archivo mmproj de vision.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Deixis-4B-Games GGUF | 4,2 B | no disponible | en, tr, de, ja, ko, zh | apache-2.0 | GGUF |
| Deixis-0.8B-Games | 0,8 B (aprox.) | no disponible | en, tr, de, ja, ko, zh | no disponible en la informacion | safetensors / Ollama |
| Deixis-4B-Games (base) | 4,2 B | no disponible | en, tr, de, ja, ko, zh | apache-2.0 | safetensors |
| Tholos-2B | 2 B (aprox.) | no disponible | no disponible | no disponible | safetensors / Ollama |

La comparativa se limita a los modelos de la propia familia Deixis y a Tholos-2B, ambos de Eschatia Labs, segun la informacion disponible. No se dispone de datos de rendimiento comparativo entre ellos.

## Limitaciones y advertencias

- No se han publicado benchmarks de cuantizacion: el rendimiento de las builds Q4, Q3 y Q2 no esta verificado y puede degradarse respecto a F16.
- Riesgo de alucinacion en coordenadas: el modelo puede devolver una posicion plausible para un elemento que no existe; la salida `not_found` mitiga pero no elimina este riesgo.
- Dependencia del orden de entrada: en Ollama, enviar texto e imagen en el mismo mensaje degrada el grounding; la imagen debe ir en su propio mensaje antes del prompt.
- Requiere un archivo mmproj separado; sin el, el modelo no procesa imagenes.
- Cobertura limitada a seis idiomas; no se garantiza comportamiento en otros.
- No se documentan sesgos conocidos ni evaluaciones de robustez frente a capturas de baja calidad, resoluciones extremas o interfaces muy densas.
- La licencia Apache-2.0 se indica para el modelo de texto; no se detalla si el proyector de vision tiene la misma licencia.
- No se documenta longitud de contexto, lo que dificulta planificar conversaciones multi-turno largas o pantallas de alta resolucion.
- Uso previsto acotado a grounding de interfaces y juegos; no es un modelo de proposito general.

## Enlaces

- Hugging Face (esta publicacion): https://huggingface.co/eschatialabs/Deixis-4B-Games-GGUF
- Modelo base: https://huggingface.co/eschatialabs/Deixis-4B-Games
- Ollama: https://ollama.com/mertkayacs/deixis-4b-games
- LM Studio: https://lmstudio.ai/mertkayaai/deixis-4b-games
- Docker Hub: https://hub.docker.com/r/mertkayacs/deixis-4b-games
- ModelScope: https://www.modelscope.ai/models/mertkayaai/Deixis-4B-Games-GGUF
- Sitio web: https://deixisai.com
- Codigo: https://github.com/EschatiaLabs/Deixis
- Benchmark DeixisBench: https://huggingface.co/datasets/eschatialabs/DeixisBench
- Coleccion de modelos: https://huggingface.co/collections/eschatialabs/deixis-6b179a00cb06ec3bde1181fc
- Deixis-0.8B: https://huggingface.co/eschatialabs/Deixis-0.8B
- Deixis-0.8B-Games: https://huggingface.co/eschatialabs/Deixis-0.8B-Games
- Tholos-2B: https://huggingface.co/eschatialabs/Tholos-2B
- Deem-4B: https://huggingface.co/eschatialabs/Deem-4B
