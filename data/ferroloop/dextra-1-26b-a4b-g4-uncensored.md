# FerroLoop/Dextra-1-26B-A4B-G4-Uncensored

## Resumen

Dextra-1-26B-A4B-G4-Uncensored es un fine-tune multimodal de tipo image-text-to-text, publicado por FerroLoop y derivado de la familia Gemma 4 de Google. Se presenta como un modelo Mixture of Experts (MoE) orientado a visión pura, GUI grounding, computer use y generación de trayectorias de cursor, con una variante "uncensored" (abliterated) que elimina las capas de rechazo del modelo base.

El modelo parte de `google/gemma-4-26B-A4B-it` y pasa por una cadena de fine-tunes intermedios (`trohrbaugh/gemma-4-26B-A4B-it-heretic-ara-v2`), por lo que hereda la arquitectura MoE y las capacidades conversacionales del original, pero las redirige hacia tareas de interacción con interfaces gráficas. Su relevancia ahora radica en la creciente demanda de agentes capaces de controlar ordenadores a través de visión, sin depender de APIs propietarias.

Aunque el identificador del modelo indica 26B de parámetros totales y A4B (aproximadamente 4B activos), Hugging Face advierte explícitamente que el recuento de parámetros no está verificado. El repositorio ocupa 52,7 GB y el acceso está restringido (gated): requiere aceptar condiciones en la plataforma antes de descargarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), vision-language model; etiquetado como `gemma4` |
| Parametros totales | 26B segun el identificador (no verificado por Hugging Face) |
| Parametros activos | A4B, aproximadamente 4B segun el identificador (no verificado) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 (acceso gated, requiere aceptar condiciones) |
| Formato de pesos | Safetensors; libreria `transformers` |

## Arquitectura y entrenamiento

El modelo es un vision-language model multimodal con backbone MoE de la familia Gemma 4, diseñado para procesar imagen y texto de entrada y generar texto de salida (pipeline `image-text-to-text`). La variante A4B indica activación dispersa: solo una fracción del total de parámetros se activa por token, lo que permite un coste de inferencia más cercano al de un modelo de ~4B que al de un dense de 26B. La capa de visión admite modos "pure-vision" y está especialmente orientada a tareas de grounding de interfaz gráfica.

El entrenamiento consta de varias etapas: parte de `google/gemma-4-26B-A4B-it`, se somete a un proceso "heretic-ara-v2" (abliteration para retirar comportamiento de rechazo) y se ajusta con conjuntos etiquetados como `gui-grounding`, `computer-use` y `cursor-trajectory`, es decir, datos que emparejan capturas de pantalla con acciones concretas sobre el cursor y la interfaz. No se ha publicado informacion sobre el numero de tokens, composicion exacta del dataset ni uso de RLHF/DPO en la informacion disponible. Tampoco se detallan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto conversacional en ingles.
- Procesamiento de imagen y texto combinados (image-text-to-text) con modo de visión pura.
- GUI grounding: localizacion de elementos en capturas de pantalla a partir de una instruccion.
- Computer use y seguimiento de trayectorias de cursor, con salida orientada a acciones de raton.
- Soporte de razonamiento multi-paso y agentes segun el ajuste de trayectorias; no detallado en la informacion proporcionada.
- Comportamiento "uncensored" (abliterated): ausencia del filtro de rechazo estandar del modelo base.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Idiomas adicionales al ingles: no disponibles.

## Casos de uso

- Automatizacion de agentes de computer use: el modelo puede recibir capturas de pantalla y emitir coordenadas y trayectorias de cursor para operar interfaces de escritorio, gracias a su ajuste sobre datos `gui-grounding` y `cursor-trajectory`.
- RPA (automatizacion robótica de procesos) con vision: en lugar de selectores DOM o scripts de coordenadas fijas, el modelo interpreta el estado visual de la aplicacion y decide la siguiente accion, lo que aporta robustez ante cambios de layout.
- Asistentes de ayuda al usuario para software: un asistente puede recibir una captura del problema y generar instrucciones paso a paso o resaltar el control concreto que hay que pulsar.
- Testing de interfaces graficas asistido por IA: para generar o revisar flujos de prueba visuales comparando la captura esperada con la observada y proponiendo acciones correctivas.
- Generacion de datos sinteticos de interaccion: se pueden crear datasets de trayectorias cursoricas y clics etiquetados para entrenar otros modelos de agentes.
- Prototipado interno de capacidades de vision: util como banco de pruebas para evaluar enfoques de grounding en interfaces antes de invertir en modelos comerciales.
- Escenarios que requieren respuestas sin rechazo: al ser una version abliterated, puede usarse en contextos de investigacion donde el modelo base bloquea contenido, siempre que se cumpla la licencia y el acceso gated.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con datos verificados; el recuento de parametros 26B/A4B proviene del identificador y no esta confirmado por Hugging Face, por lo que no se debe inferir VRAM a partir de el segun la propia plataforma.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no determinable sin cuantizaciones publicadas; el repositorio no lista tipos de cuantizacion.
- Opciones de despliegue: `transformers` es la libreria oficial; no se informan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.
- Tamanio en disco: 52,7 GB en safetensors, lo que implica al menos ese espacio en disco y VRAM/CPU segun precision.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| FerroLoop/Dextra-1-26B-A4B-G4-Uncensored | 26B totales / 4B activos (no verificado) | No disponible | Apache 2.0 | Gated | Fine-tune uncensored de Gemma 4, orientado a GUI grounding |
| google/gemma-4-26B-A4B-it (modelo base) | 26B totales / 4B activos (segun identificador) | No disponible | Terminos de Gemma (no Apache) | Publico | Modelo base instruct multimodal; sin ajuste de computer use |
| trohrbaugh/gemma-4-26B-A4B-it-heretic-ara-v2 | 26B totales / 4B activos (segun identificador) | No disponible | No disponible | No disponible | Fine-tune intermedio abliterated del que deriva Dextra |

No se dispone de benchmarks para establecer comparativas cuantitativas en la informacion proporcionada.

## Limitaciones y advertencias

- El recuento de parametros del identificador no esta verificado por Hugging Face; no debe usarse para dimensionar hardware.
- Solo idioma ingles (`en`); el rendimiento multilingue no esta garantizado.
- Longitud de contexto desconocida, lo que impide planificar despliegues con conversaciones largas o imagenes de alta resolucion sin pruebas.
- La abliteration ("uncensored") elimina los mecanismos de rechazo, con mayor riesgo de contenido sesgado, inapropiado o inseguro en produccion.
- Riesgo de alucinacion en coordenadas de grounding y trayectorias de cursor: conviene validar con un entorno de ejecucion seguro antes de permitir acciones reales.
- Es un fine-tune de apenas 47 descargas y 0 likes: poca validacion comunitaria.
- Acceso restringido (gated) y licencia Apache 2.0 sobre un modelo derivado de Gemma: revisar las condiciones de uso del modelo base original, que pueden prevalecer en algunos casos.
- Tamanio en disco de 52,7 GB; no se publican cuantizaciones que reduzcan los requisitos.

## Enlaces

- Hugging Face: https://huggingface.co/FerroLoop/Dextra-1-26B-A4B-G4-Uncensored
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Fine-tune intermedio: https://huggingface.co/trohrbaugh/gemma-4-26B-A4B-it-heretic-ara-v2
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
