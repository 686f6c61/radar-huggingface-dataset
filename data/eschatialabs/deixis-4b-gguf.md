# eschatialabs/Deixis-4B-GGUF

## Resumen

Deixis-4B-GGUF es la version cuantizada en formato GGUF del modelo Deixis-4B, desarrollado por Eschatia Labs. Se trata de un modelo multimodal de tipo image-text-to-text especializado en GUI grounding: recibe una captura de pantalla y una instruccion en lenguaje natural, y devuelve la posicion de clic, la caja delimitadora (bounding box), una accion de arrastre o una respuesta de "not_found" cuando el objetivo no esta visible. El modelo tiene 4.205.751.296 parametros y esta disenado para ejecutarse en local, incluso en dispositivos de borde (edge), gracias a las cuantizaciones de llama.cpp.

La relevancia actual del modelo radica en su enfoque en agentes de automatizacion de interfaz grafica (GUI agents, computer-use, web agents) con un tamano pequeno que permite inferencia on-device. Soporta seis idiomas: ingles, turco, aleman, japones, coreano y chino simplificado. La licencia del modelo de texto es Apache-2.0, lo que facilita su uso comercial y su integracion en herramientas de automatizacion locales como localdive, una alternativa local a servicios propietarios de computer-use.

El repositorio incluye multiples cuantizaciones (F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M y Q2_K, esta ultima descartada por degradacion severa) junto con un proyector de vision obligatorio (`mmproj-*.gguf`) para cada cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal image-text-to-text; arquitectura base no detallada en la informacion proporcionada) |
| Parametros totales | 4.205.751.296 (aproximadamente 4,2 mil millones) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, Q2_K (descartada) |
| Idiomas soportados | ingles, turco, aleman, japones, coreano, chino simplificado |
| Licencia | Apache-2.0 (modelo de texto) |
| Formato de pesos | GGUF (llama.cpp), con proyector de vision separado en GGUF (F16 y Q8_0) |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna del modelo base Deixis-4B (tipo de transformer, mecanismo de atencion, datos de entrenamiento, numero de tokens, uso de RLHF/DPO, etc.). Lo que si se especifica es que se trata de un modelo multimodal image-text-to-text que procesa una imagen (captura de pantalla) junto con una instruccion textual y genera una salida estructurada en JSON: una posicion de clic (`{"x": ..., "y": ...}`), una caja delimitadora, una accion de arrastre o `{"not_found": true}`.

El modelo base se distribuye en formato Transformers (bf16) y esta version GGUF se ha construido para llama.cpp. El proyector de vision (`mmproj`) es un componente separado obligatorio: cada cuantizacion del modelo de texto necesita su archivo `mmproj-*.gguf`. Las mediciones publicadas usan el proyector F16; existe tambien un proyector Q8_0 mas pequeno que no fue evaluado de forma independiente. No se dispone de informacion sobre la composicion del dataset de entrenamiento ni sobre tecnicas de alineacion.

## Capacidades

- GUI grounding: localiza elementos en capturas de pantalla y devuelve coordenadas de clic, cajas delimitadoras o acciones de arrastre.
- Deteccion de objetivo ausente: devuelve `{"not_found": true}` cuando el elemento solicitado no esta visible en la pantalla.
- Soporte multilingue de instrucciones en ingles, turco, aleman, japones, coreano y chino simplificado.
- Salida estructurada en JSON con formatos validables (click, box, drag, not_found).
- Capacidad de computer-use y automatizacion de interfaz grafica (GUI agents, web agents).
- Modo de pensamiento: la API de Ollama permite desactivar el modo think (`"think": False`), lo que sugiere soporte de etiquetas think en el modelo base.
- Integracion con llama.cpp (llama-mtmd-cli, llama-server), Ollama, LM Studio, Docker Hub y ModelScope.
- No se mencionan capacidades de generacion de codigo, matematicas avanzadas, tool calling generico ni razonamiento multi-paso fuera del ambito de grounding de GUI.

## Casos de uso

- Automatizacion de escritorio local: un agente como localdive usa Deixis-4B para ver la pantalla y, cuando el arbol de accesibilidad no proporciona un objetivo, el modelo senala o hace clic en el control indicado por la instruccion, todo en la maquina del usuario sin enviar capturas a la nube.
- Agentes web para tareas repetitivas: el modelo recibe capturas de una pagina web y localiza botones, campos o enlaces a partir de instrucciones en lenguaje natural, integrándose en flujos de automatizacion de navegador.
- Pruebas de interfaz automatizadas (UI testing): generar acciones de clic y arrastre sobre capturas para validar que los controles estan presentes y en la posicion esperada, con deteccion de objetivos ausentes para pruebas negativas.
- Asistentes de accesibilidad: interpretar la pantalla y guiar a usuarios con dificultades motoras indicando donde pulsar o realizando la accion de arrastre solicitada.
- Automatizacion de aplicaciones de escritorio en entornos con requisitos de privacidad: al ejecutarse en local con cuantizaciones Q4_K_M (2,74 GB) o Q3_K_M (2,30 GB), puede desplegarse en equipos sin GPU dedicada o en dispositivos de borde.
- Soporte multilingue en automatizacion: instrucciones en turco, aleman, japones, coreano o chino simplificado para operar interfaces en esos idiomas, util en equipos internacionales.
- Grounding en juegos y pantallas de aplicaciones: la familia incluye Deixis-0.8B-Games para tableros de juegos y pantallas de apps, lo que sugiere uso en automatizacion de juegos y demos interactivas.

## Benchmarks y rendimiento

Resultados medidos sobre el subconjunto fijo de 280 elementos de DeixisBench (100 clic, 100 box, 40 objetivo ausente, 40 arrastre), con prompt de rechazo. Valores en porcentaje salvo el tamano de archivo.

| Cuantizacion | Tamano modelo texto | Parse | Click | Box IoU50 | Drag | Ausente rechazado | Falsos rechazos | Decision |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| F16 | 8,42 GB | 100,0 | 64,0 | 52,0 | 37,5 | 75,0 | 7,0 | Keep |
| Q8_0 | 4,48 GB | 100,0 | 64,0 | 51,0 | 40,0 | 75,0 | 8,0 | Keep |
| Q6_K | 3,46 GB | 100,0 | 62,0 | 52,0 | 37,5 | 75,0 | 8,0 | Keep |
| Q5_K_M | 3,09 GB | 100,0 | 64,0 | 51,0 | 40,0 | 80,0 | 7,0 | Keep |
| Q4_K_M | 2,74 GB | 100,0 | 62,0 | 49,0 | 32,5 | 77,5 | 9,0 | Keep |
| IQ4_XS | 2,57 GB | 100,0 | 61,0 | 49,0 | 37,5 | 77,5 | 10,0 | Keep |
| Q3_K_M | 2,30 GB | 100,0 | 58,0 | 48,0 | 27,5 | 67,5 | 5,0 | Keep |
| Q2_K | 1,97 GB | 2,5 | 0,0 | 0,0 | 0,0 | 0,0 | 0,0 | Dropped |

Referencia Transformers bf16: parse 100,0; click 65,0; box IoU50 52,0; drag 37,5; ausente rechazado 75,0; falsos rechazos 6,0. El resultado F16 en llama.cpp esta dentro de 1 punto del bf16 en todas las metricas.

En Ollama (0.40.22, endpoints `/api/chat` y `/v1/chat/completions`), el subconjunto de 280 elementos da click 61,0; box 52,0; drag 35,0; ausente rechazado 77,5, dentro de 3 puntos de la fila Q4_K_M de llama.cpp.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantizacion. El modelo de texto va de 1,97 GB (Q2_K, descartada) a 8,42 GB (F16). Las cuantizaciones recomendadas (Q4_K_M a Q8_0) ocupan entre 2,74 GB y 4,48 GB, a lo que hay que sumar el proyector de vision (`mmproj`, F16 o Q8_0) y el overhead de contexto.
- GPU recomendadas: no se especifican modelos concretos en la informacion proporcionada. Por tamano, las cuantizaciones Q4_K_M y Q5_K_M caben en GPU de consumo con 8 GB de VRAM o mas; F16 y Q8_0 requieren 12-16 GB o mas.
- Cabe en GPU de consumo: si, en cuantizaciones Q3_K_M a Q8_0 (2,30 GB a 4,48 GB de pesos de texto mas proyector). No se indica un modelo concreto de GPU de consumo validado.
- Opciones de despliegue: llama.cpp (`llama-mtmd-cli`, `llama-server`), Ollama (`mertkayacs/deixis-4b`, Q4_K_M), LM Studio (`mertkayaai/deixis-4b`), Docker Hub (`mertkayacs/deixis-4b`) y ModelScope (`mertkayaai/Deixis-4B-GGUF`).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Deixis-4B-GGUF | 4,2 mil millones | no disponible | GUI grounding multimodal (6 idiomas) | Apache-2.0 | Hugging Face, Ollama, LM Studio, Docker Hub, ModelScope |
| Deixis-0.8B | no disponible (familia 0.8B) | no disponible | GUI grounding multimodal (6 idiomas) | no disponible en la informacion | Hugging Face, ModelScope, Ollama |
| Deixis-0.8B-Games | no disponible (familia 0.8B) | no disponible | Grounding de tableros de juegos y pantallas de apps | no disponible en la informacion | Hugging Face, ModelScope, Ollama |

No se dispone de datos de benchmarks comparativos con modelos de otras familias en la informacion proporcionada. La comparativa se limita a los modelos de la misma familia Deixis de Eschatia Labs.

## Limitaciones y advertencias

- Riesgo de alucinacion en grounding: la tasa de clic correcto es del 62-64 % y la de caja IoU50 del 49-52 % en el subconjunto evaluado, por lo que no es fiable como unico mecanismo de localizacion en produccion; conviene combinarlo con el arbol de accesibilidad o con verificacion posterior.
- Falsos rechazos: entre el 5 % y el 10 % segun cuantizacion, es decir, el modelo puede devolver `not_found` aunque el objetivo este presente.
- Degradacion severa en Q2_K: parse 2,5 % y metricas de grounding a 0 %, por lo que esa cuantizacion no es utilizable.
- Orden de entrada critico: en Ollama, el endpoint `/api/chat` coloca el texto antes de la imagen dentro de un mismo mensaje y el modelo falla en la mayoria de objetivos (Deixis-0.8B acerto 1 de 40 elementos de clic en ese orden frente a 19 de 40 con la imagen primero). Es obligatorio enviar la imagen en un mensaje separado antes del prompt. En `/v1/chat/completions` la parte `image_url` debe preceder a la parte de texto.
- Dependencia del proyector de vision: cada cuantizacion requiere su archivo `mmproj-*.gguf`; las puntuaciones publicadas usan el proyector F16 y el Q8_0 no fue evaluado de forma independiente.
- Licencia: el modelo de texto es Apache-2.0, pero la informacion no detalla la licencia del proyector de vision ni de los pesos base en Transformers; conviene verificarla antes de uso comercial.
- Idiomas: solo se soportan seis idiomas (ingles, turco, aleman, japones, coreano y chino simplificado); el espanol no figura entre ellos.
- Longitud de contexto no disponible: no se puede garantizar el manejo de capturas de alta resolucion o conversaciones multi-turno largas.
- Arquitectura y datos de entrenamiento no documentados en la informacion proporcionada, lo que dificulta evaluar sesgos y robustez fuera del dominio de capturas de pantalla.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/eschatialabs/Deixis-4B-GGUF
- Modelo base: https://huggingface.co/eschatialabs/Deixis-4B
- Deixis-0.8B: https://huggingface.co/eschatialabs/Deixis-0.8B
- Deixis-0.8B-Games: https://huggingface.co/eschatialabs/Deixis-0.8B-Games
- Coleccion de modelos: https://huggingface.co/collections/eschatialabs/deixis-6b179a00cb06ec3bde1181fc
- Dataset de benchmark (DeixisBench): https://huggingface.co/datasets/eschatialabs/DeixisBench
- Codigo (GitHub): https://github.com/EschatiaLabs/Deixis
- Proyecto localdive (GitHub): https://github.com/EschatiaLabs/localdive
- Sitio de localdive: https://localdive.mertkayacs.com
- Sitio de Deixis: https://deixisai.com
- Ollama: https://ollama.com/mertkayacs/deixis-4b
- LM Studio: https://lmstudio.ai/mertkayaai/deixis-4b
- Docker Hub: https://hub.docker.com/r/mertkayacs/deixis-4b
- ModelScope: https://www.modelscope.ai/models/mertkayaai/Deixis-4B-GGUF
- Contacto de patrocinio: founders@eschatialabs.com
