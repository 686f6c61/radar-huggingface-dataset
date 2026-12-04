# marcosmaceo/orb-planner

## Resumen

ORB planner es un modelo de lenguaje de 15,03 millones de parámetros desarrollado por marcosmaceo que transforma descripciones textuales de efectos de sonido en una especificación estructurada (Spec v2) en formato JSON. No genera audio directamente: su salida es un objeto tipado que posteriormente compila el motor ORB, compuesto por seis engines DSP en NumPy puro, ocho salas acústicas y un proceso de masterización broadcast, hasta producir un WAV a 48 kHz. El modelo es, por tanto, la capa de planificación de un pipeline de audio procedural.

Se trata de un transformer decoder-only entrenado desde cero (sin pesos preentrenados), con dimensión oculta 384, 8 capas, 6 cabezas de atención y una ventana de contexto de 1536 tokens. Trabaja sobre un vocabulario congelado de 675 tokens que codifica 147 roles de sonido, 31 lechos de ambiente, salas acústicas, eventos composicionales y rechazos explícitos mediante el token `unknown`. La decodificación está restringida por una máscara gramatical, de modo que toda salida es una Spec válida.

Su relevancia actual reside en el enfoque: en lugar de sintetizar audio con un modelo generativo pesado, separa la planificación semántica (este modelo) de la síntesis determinista (DSP), lo que abarata la inferencia, permite editar el sonido como un fichero de configuración y facilita la integración con agentes mediante un servidor MCP. El repositorio ocupa 0,1 GB y el modelo cabe en 15,1 MB en int8, lo que lo hace desplegable en navegador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (from-scratch) |
| Parametros totales | 15.033.216 (15,03 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1536 tokens |
| Tipos de cuantizacion | fp32 (58,4 MB) e int8 (15,1 MB en navegador); no se detallan otras |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (planner.safetensors) + config.json |

Dimensiones internas: d=384, 8 capas, 6 cabezas de atencion. Vocabulario congelado de 675 tokens (147 roles, 31 beds, 8 salas + distancia, eventos composicionales `act` y rechazos `unknown`).

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 8 capas y 384 dimensiones, entrenado desde cero sin pesos preentrenados ni audio externo. La tarea es de traduccion de caption a Spec: dado un texto libre o un caption estructurado, el modelo emite una secuencia de tokens del vocabulario v11 que se ensambla en un JSON con campos como `duration`, `texture`, `mood`, `events` (con `role`, `t`, `dur`, `gain_db`, `pan`, `seed`), `bed_level`, `space` y semantica.

El entrenamiento se realizo sobre 414.240 filas sinteticas verificadas contra fugas (`build4b`: 240k de v11, 54.240 naturales multiplicadas por 4, 60k de gramatica y 60k legacy) durante 60.000 pasos con batch 64, optimizador AdamW, schedule coseno y EMA en GPU. La innovacion principal no esta en el modelo sino en el contrato de salida: la decodificacion se restringe con una mascara gramatical que garantiza invariantes como `t + dur <= duration`, rangos categoricos validos y un maximo de 8 eventos por Spec, eliminando practicamente los fallos de decodificacion (0 declarados).

## Capacidades

- Conversion de texto libre o captions estructurados a Spec JSON valida para el motor DSP de ORB.
- Razonamiento sobre parametros temporales: tiempos de inicio, duraciones, niveles de ganancia en dB y paneo estereo.
- Seleccion entre 147 roles de efectos de sonido y eventos composicionales `act` (accion/objeto/material/superficie con fuerza, tamano, tono, ritmo y pitch calibrados).
- Eleccion de 31 lechos de ambiente (11 activos por evidencia contra grabaciones reales) o `none`.
- Asignacion de espacio acustico: 8 salas interiores, tunel, cueva, coche, habitacion contigua y espacios exteriores (calle, bosque, campo) con distancia.
- Asignacion de estado de animo entre 10 opciones (calm, warm, playful, hopeful, bright, tense, dark, eerie, neutral, intense).
- Rechazo explicito de categorias no soportadas (voces, habla, walla, llamadas vocales de animales) mediante el token `unknown`.
- Salida en JSON plano legible, editable y diffeable por agentes.
- Integracion con agentes mediante servidor MCP (`orb-mcp`) que expone planificacion y renderizado como herramientas.
- Capacidad multilingue: limitada a ingles.

## Casos de uso

- Diseno de efectos de sonido para videojuegos: un disenador escribe "whoosh a 1 s, duracion 0,9 s, -6 dB, paneado a la izquierda" y obtiene una Spec que el exportador de game-audio de ORB convierte en un WAV listo para importar en Unity o Unreal, sin necesidad de buscar samples.
- Generacion de ambientes para podcasts o audiolibros: el modelo elige lecho de ambiente, sala y estado de animo a partir de una descripcion narrativa ("cocina tranquila de fondo, tono calido"), y el motor renderiza una cama de ambiente continua con la sala acustica coherente.
- Automatizacion de pipelines de postproduccion: al devolver JSON, la Spec se puede versionar, comparar y modificar mediante scripts o CI, integrandose en un pipeline que recompila el audio ante cada cambio de parametros.
- Prototipado rapido en navegador: con 15,1 MB en int8, el planificador puede ejecutarse en el cliente y ofrecer previsualizacion de disenos sonoros sin infraestructura de GPU.
- Agentes conversacionales de audio: el servidor MCP permite que un agente de LLM planifique y renderice sonidos bajo demanda dentro de un flujo multi-paso (por ejemplo, generar la banda sonora de una escena descrita en lenguaje natural).
- Educacion y demostraciones de DSP: al separar planificacion y sintesis, sirve para ensenar como un modelo pequeno puede controlar un motor determinista y como se valida una salida estructurada con gramatica restringida.
- Generacion de assets para prototipos de realidad aumentada o VR: descripciones breves producen efectos espacializados con sala y distancia, utiles para maquetas antes de la produccion final.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y la model card (no verificados de forma independiente):

| Metrica | Resultado |
|---|---|
| `v11_natural_dev` (1.664) exact match | 67,2 % (frente a 4,8 % en v9; CE 0,0303; ppl 1,031) |
| `v11_natural_dev` por campos | roles 91,2 %, `n_events` 94,1 %, texture 99,3 %, `bed_level` 99,8 %, mood 98,9 %, space 99,8 %, semantics 82,8 % |
| `heldout_v8` (500) exact match | 78,6 % (error medio de tiempo 11,0 ms; de duracion 12,9 ms) |
| `freetext_blind` (40), one-shot | 72,5 % pass (90,0 % present, 97,2 % counts) |
| `freetext_blind_v2` (200), one-shot | 50,0 % pass (79,5 % present, 92,5 % counts, 92,3 % duration, 91,7 % typos) |
| `freetext_blind_v3` (649), one-shot | 14,5 % full-row pass (60,4 % present, 84,4 % counts, 94,0 % bed level, 93,1 % mood, 80,2 % space, 74,1 % unknown refusal) |
| Fallos de decodificacion | 0 |

## Requisitos de hardware

- VRAM para inferencia: inferior a 1 GB en fp32 (58,4 MB de pesos) y aproximadamente 15,1 MB en int8; el cuello de botella es el contexto (1536 tokens), no el modelo.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobredimensionada; el modelo puede ejecutarse en CPU con latencia baja.
- Cabe en cualquier GPU consumer e incluso en navegador con la version int8.
- Opciones de despliegue: el paquete oficial `orb-audio` (con extras `train` y `hub`), carga directa con `safetensors` y PyTorch, y servidor MCP `orb-mcp` para agentes. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; el hecho de que la decodificacion sea restringida por gramatica y el modelo sea de 15 M sugiere tiempos de milisegundos en GPU, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ORB planner | 15,03 M | 1536 | Texto a Spec JSON para DSP determinista | Apache-2.0 | Hugging Face + GitHub |
| AudioLDM / AudioGen | cientos de M a miles de M | variable | Texto a audio generativo | varía | Hugging Face |
| Stable Audio Open | ~1,1 B | variable | Texto a audio generativo | licencia comunitaria | Hugging Face |
| Modelos de caption a parametros DSP | no disponible | no disponible | Control de sintesis | no disponible | no disponible |

No se dispone de comparaciones directas publicadas con modelos de la misma categoria (planificacion de parametros DSP); las alternativas generativas producen audio directamente y no son intercambiables con este pipeline.

## Limitaciones y advertencias

- Guiones narrativos de varias frases con orden relativo complejo o paneo entre eventos siguen siendo trabajo futuro: el full-row pass en `freetext_blind_v3` es del 14,5 % pese a que los campos individuales alcanzan el 60-94 %.
- Voces, habla, walla y llamadas vocales de animales estan excluidas y se rechazan mediante `unknown`.
- La musica no esta modelada.
- Idioma limitado al ingles; no se declara soporte multilingue.
- Riesgo de alucinacion: el modelo puede inventar roles o combinaciones no presentes en el vocabulario si el texto de entrada es ambiguo, aunque la mascara gramatical impide Specs invalidas.
- Los benchmarks son declarados por el autor y no estan verificados de forma independiente (`verified: false` en el model-index).
- El modelo no genera audio por si mismo: requiere el repositorio ORB con los engines DSP, las salas y el proceso de masterizacion para obtener un WAV.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar las dependencias del repositorio ORB y los datos de entrenamiento sinteticos.
- El vocabulario esta congelado a 675 tokens: ampliar roles o salas exige reentrenar o adaptar el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/marcosmaceo/orb-planner
- Repositorio de codigo: https://github.com/stdevMac/orb-audio
- Demo en vivo (Space): https://huggingface.co/spaces/marcosmaceo/orb
- Pagina del proyecto: https://stdevmac.github.io/orb-audio/
- Dataset de entrenamiento: https://huggingface.co/datasets/marcosmaceo/orb-planner-data
- Documentacion para agentes (MCP): https://github.com/stdevMac/orb-audio/blob/main/docs/agents.md
