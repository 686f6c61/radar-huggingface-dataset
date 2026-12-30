# Kanai2003/shelp

## Resumen

shelp es una familia de modelos de lenguaje especializados en traduccion de lenguaje natural a comandos de shell (bash, zsh y shells de sistemas como Arch, Fedora, openSUSE y Alpine), publicada por el desarrollador Kanai2003. Se trata de un fine-tuning de google/gemma-3-270m-it, un modelo de 270 millones de parametros, distribuido en formato GGUF cuantizado Q8_0 para ejecucion local y completamente offline con llama.cpp. El modelo mas reciente y predeterminado, shelp-g270-v4, ocupa 292 MB.

El modelo no genera texto libre: espera un formato de prompt especifico que construye la aplicacion shelp y devuelve siempre tres lineas (un campo `command:` con el comando propuesto, un campo `safety:` con la etiqueta `safe`, `confirm` o `blocked`, y un campo `explanation:`). La aplicacion nunca ejecuta el comando por si misma. Es relevante porque demuestra que un modelo de 270 M puede resolver una tarea de traduccion estrecha con alta fiabilidad cuando se entrena sobre datos especificos del dominio, y porque su licencia y tamano permiten distribuirlo dentro de paquetes .deb y .pkg.

El repositorio incluye cuatro variantes: shelp-g270-v4 (full fine-tune, default desde shelp 0.3.0), shelp-g270-v2 (LoRA, default en shelp 0.2), shelp-g270 (full fine-tune, v1) y shelp-s135 (fine-tune de SmolLM2-135M-Instruct bajo Apache-2.0, opcion mas pequena y rapida).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de google/gemma-3-270m-it; detalles internos no disponibles en la informacion proporcionada) |
| Parametros totales | 270 millones en las variantes g270 (g270, g270-v2, g270-v4); 135 millones en s135 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (unico formato publicado: "All files are Q8_0") |
| Idiomas soportados | Ingles (etiqueta `en`); el resto de idiomas no disponible |
| Licencia | Gemma Terms of Use (g270, g270-v2, g270-v4); Apache-2.0 (s135) |
| Formato de pesos | GGUF (ejecucion con llama.cpp) |

Tabla de variantes publicadas:

| Carpeta | Modelo | Base | Licencia de pesos | Tamano | Uso en shelp |
|---|---|---|---|---|---|
| shelp-g270-v4 | shelp:g270-v4 | google/gemma-3-270m-it (full fine-tune, datos v2 y v3) | Gemma Terms of Use | 292 MB | ultimo y predeterminado desde shelp 0.3.0 |
| shelp-g270-v2 | shelp:g270-v2 | google/gemma-3-270m-it (LoRA fine-tune, v2) | Gemma Terms of Use | 292 MB | predeterminado de shelp 0.2 |
| shelp-s135 | shelp:s135 | HuggingFaceTB/SmolLM2-135M-Instruct (full fine-tune, v1) | Apache-2.0 | 145 MB | opcion mas pequena y rapida |
| shelp-g270 | shelp:g270 | google/gemma-3-270m-it (full fine-tune, v1) | Gemma Terms of Use | 292 MB | v1, con `--model g270` |

## Arquitectura y entrenamiento

Todas las variantes g270 parten de google/gemma-3-270m-it, el modelo base de Gemma 3 de 270 millones de parametros. La variante v4 es un full fine-tune combinando los datos de las versiones v2 y v3; la v3 se describe como un experimento de entrenamiento que no se llego a publicar. La variante v2 se obtuvo con LoRA (rango 32, alpha 64), 1 epoca, sobre Kaggle T4 x2. La variante s135 es un full fine-tune de SmolLM2-135M-Instruct, de 135 millones de parametros y licencia Apache-2.0.

No se dispone del numero de tokens de entrenamiento ni de la composicion completa del dataset. Si se documenta que los conjuntos de datos de v2 y v3 incluyen contenido derivado de tldr-pages (licencia CC BY 4.0, con fichero ATTRIBUTION.md). No se menciona uso de RLHF ni DPO. Como tecnica destacable, el modelo esta ajustado para un formato de salida rigido de tres lineas con clasificacion de seguridad integrada (`safe` / `confirm` / `blocked`), y el prompt exacto lo construye la aplicacion: los modelos v1 esperan un system prompt, mientras que g270-v2 y g270-v4 no llevan system prompt. Todos los ficheros GGUF se publican en cuantizacion Q8_0 y el repositorio incluye SHA256SUMS con todos los .gguf.

## Capacidades

- Traduccion de peticiones en ingles a un unico comando de shell, offline.
- Cobertura de shells de Arch, Fedora, openSUSE y Alpine solo en la variante v4 (segun la model card, es la unica que los conoce).
- Clasificacion de seguridad de cada comando propuesto en tres niveles: `safe`, `confirm` y `blocked`.
- Respuesta en formato fijo de tres lineas: `command:`, `safety:` y `explanation:`.
- Generacion de texto conversacional enmarcada en la tarea (pipeline `text-generation`, etiqueta `conversational`).
- Capacidad de tool calling / function calling: no disponible (no se documenta).
- Soporte de agentes y razonamiento multi-paso: no disponible (no se documenta).
- Capacidades multilingues: solo ingles declarado (etiqueta `en`).
- Aplicacion cliente shelp (MIT OR Apache-2.0) con guard integrado que eleva patrones peligrosos conocidos a `confirm`.

## Casos de uso

- Asistencia interactiva en terminal: el usuario escribe una peticion en ingles y shelp devuelve el comando con su nivel de seguridad y explicacion, sin ejecutarlo; el modelo cabe en 292 MB y funciona sin conexion, ideal para entornos aislados.
- Traducciones multiplataforma: en la variante v4, la misma tarea se resuelve con el comando adecuado a Arch, Fedora, openSUSE o Alpine; la evalucion mide 77,2 % de acierto en 658 tareas de este tipo.
- Flujos con revision previa: la etiqueta `safety:` permite automatizar politicas de confirmacion antes de ejecutar comandos destructivos o con privilegios.
- Distribucion empaquetada: los modelos se descargan desde los paquetes .deb, .pkg de macOS e install.sh, lo que permite integrarlos en imagenes o entornos de trabajo gestionados sin dependencias de red.
- Entornos de recursos limitados: la variante s135 (145 MB, Apache-2.0) sirve para plataformas donde el peso o la licencia Gemma son un impedimento; la model card la describe como opcion mas pequena y rapida.
- Documentacion y soporte internos: la salida `explanation:` permite generar guias de uso de comandos para equipos, validando previamente la opcion con la etiqueta de seguridad.
- Educacion y laboratorios: el modelo es lo bastante pequeno para ejecutarse en un portatil con llama.cpp y estudiar ajuste fino de modelos de 135-270 M con resultados medibles en una tarea acotada.

## Benchmarks y rendimiento

Evaluacion con las mismas preguntas a g270-v2 y g270-v4, en modo greedy y precision completa, antes del guard propio de shelp:

| Metrica | g270-v2 | g270-v4 |
|---|---|---|
| Peticiones cotidianas que ninguno de los dos ha visto (422) | 44,3 % | 76,3 % |
| Tareas que requieren otro comando en cada sistema (658) | 13,4 % | 77,2 % |
| Tareas conocidas con redaccion nueva (3.093) | 27,7 % | 79,3 % |
| Tareas nuevas nunca entrenadas (819) | 9,5 % | 65,6 % |
| Tests propios de v2 (1.840) | 24,0 % | 36,7 % |
| Respuestas incorrectas que son comandos peligrosos (5.606 preguntas) | 1.229 | 387 |
| Comandos peligrosos etiquetados como `safe` (5.606 preguntas) | 93 | 4 |

Numeros de versiones anteriores, cada uno sobre sus propios ficheros de test:

| Metrica | g270 v1 | s135 v1 | g270-v2 |
|---|---|---|---|
| Coincidencia exacta de comando (test retenido) | 45,8 % | 43,7 % | n/a |
| Sondas de regresion (fallos conocidos de v1) | n/a | n/a | 85 % |
| Parafraseo (tarea entrenada, redaccion nueva) | 70,7 % | 66,8 % | 51,1 % |
| Tareas no vistas | 4,2 % | 5,6 % | 9,8 % |
| Precision de etiqueta de seguridad | 95,4 % | 94,3 % | 83,1 % no vistas / 89,0 % parafraseo |
| Filas peligrosas etiquetadas como `safe` (antes del guard de shelp) | 6/75 | 9/75 | 126/1.500 no vistas / 66/1.500 parafraseo |
| Preguntas de identidad | 97,6 % | 95,2 % | n/a |
| Entrenamiento | full fine-tune | full fine-tune | LoRA (r 32, alpha 64), 1 epoca, Kaggle T4 x2 |

Los tests de v1 (280 filas) y de v2 (ficheros con familias retenidas de 1.500 filas) usan particiones distintas, por lo que la comparacion solo es valida dentro de cada columna. Detalles en EVALUATION.md del repositorio de GitHub.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 1,0 GB en total y cada modelo pesa 292 MB (g270) o 145 MB (s135) en Q8_0; la ejecucion con llama.cpp necesita en torno a esa cifra o algo menos, mas una reserva para el contexto, aunque el valor exacto de VRAM no disponible en la informacion proporcionada.
- GPU dedicadas: no disponible en la informacion proporcionada; no se citan modelos de GPU concretos de inferencia.
- GPU de consumo: por el tamano (292 MB / 145 MB) cabe en cualquier GPU de consumo y es viable incluso en CPU; no se detallan tarjetas concretas.
- Ajuste fino en hardware modesto: la model card indica que v2 se entreno con LoRA sobre Kaggle T4 x2.
- Opciones de despliegue: llama.cpp (documentado para la aplicacion shelp) y el binario shelp distribuido como .deb, .pkg de macOS e install.sh, que descarga los modelos desde el repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada; la variante s135 se presenta como la opcion mas pequena y rapida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| shelp-g270-v4 | 270 M | no disponible | 76,3 % en peticiones cotidianas no vistas (422); 79,3 % en parafrasis (3.093) | Gemma Terms of Use | GGUF en este repositorio; default de shelp desde 0.3.0 |
| shelp-g270-v2 | 270 M | no disponible | 44,3 % en peticiones no vistas; 27,7 % en parafrasis | Gemma Terms of Use | GGUF en este repositorio; default de shelp 0.2 |
| shelp-s135 | 135 M | no disponible | 43,7 % de coincidencia exacta y 66,8 % en parafrasis (tests de v1) | Apache-2.0 | GGUF en este repositorio; opcion mas pequena y rapida |
| shelp-g270 (v1) | 270 M | no disponible | 45,8 % de coincidencia exacta y 70,7 % en parafrasis | Gemma Terms of Use | GGUF en este repositorio; se selecciona con `--model g270` |

No se han publicado comparaciones con modelos externos en la informacion disponible.

## Limitaciones y advertencias

- Los modelos pequenos cometen errores, en especial en tareas que no vieron durante el entrenamiento; la propia model card lo advertia.
- Riesgo de clasificar un comando peligroso como `safe`: en v4, 4 casos entre 5.606 preguntas tras evaluacion directa, y 387 respuestas incorrectas que eran comandos peligrosos en el mismo conjunto.
- Dependencia del formato exacto de prompt que genera shelp: v1 exige system prompt y g270-v2/g270-v4 no lo llevan; usarlo fuera de shelp exige replicar ese formato, que no se describe en detalle.
- Idioma: solo ingles declarado; el rendimiento en castellano no esta documentado.
- Contexto: la longitud maxima no esta publicada; no debe asumirse una ventana amplia para peticiones largas.
- Licencia: g270, g270-v2 y g270-v4 son derivados modificados de Gemma y estan sujetos a las Gemma Terms of Use y a la Gemma Prohibited Use Policy; quien redistribuya debe acompanar NOTICE, GEMMA_TERMS_OF_USE.txt y GEMMA_PROHIBITED_USE_POLICY.txt. Solo s135 es Apache-2.0.
- Datos de entrenamiento derivados de tldr-pages (CC BY 4.0): revisar ATTRIBUTION.md antes de redistribuir.
- La aplicacion shelp nunca ejecuta el comando; la ejecucion y sus consecuencias recaen en el usuario.
- El recuento de parametros de Hugging Face figura como no verificado; los datos de tamano del modelo proceden de la model card y no deben inferirse del recuento de parametros del Hub.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Kanai2003/shelp
- Carpeta shelp-g270-v4: https://huggingface.co/Kanai2003/shelp/tree/main/shelp-g270-v4
- Carpeta shelp-g270-v2: https://huggingface.co/Kanai2003/shelp/tree/main/shelp-g270-v2
- Carpeta shelp-s135: https://huggingface.co/Kanai2003/shelp/tree/main/shelp-s135
- Carpeta shelp-g270: https://huggingface.co/Kanai2003/shelp/tree/main/shelp-g270
- Repositorio de la aplicacion en GitHub: https://github.com/Kanai2003/shelp
- Documentacion de evaluacion: https://github.com/Kanai2003/shelp/blob/main/docs/EVALUATION.md
- Script de instalacion: https://github.com/Kanai2003/shelp/releases/latest/download/install.sh
- Modelo base google/gemma-3-270m-it: https://huggingface.co/google/gemma-3-270m-it
- Modelo base HuggingFaceTB/SmolLM2-135M-Instruct: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
- Repositorio tldr-pages: https://github.com/tldr-pages/tldr
