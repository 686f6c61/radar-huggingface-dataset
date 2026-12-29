# Maximilian228/Geode-Gemma-4-E4B

## Resumen

Geode-Gemma-4-E4B es un pack de pesos derivado de Gemma 4 E4B, el modelo multimodal pequeno de Google (familia Gemma 4) que procesa texto, imagen, video y audio. Lo publica Maximilian228 para Geode (https://geode.tifu.xyz), una aplicacion Android de inferencia local que ejecuta el modelo enteramente en el telefono, sin nube ni cuenta de usuario, empleando un motor propio y no LiteRT-LM.

El pack parte de los pesos de Google entrenados con cuantizacion consciente (QAT), en concreto de `google/gemma-4-E4B-it-qat-mobile-transformers` y `google/gemma-4-E4B-it-qat-q4_0-unquantized`, y se distribuye en dos variantes: `Q4/` (4 bits para el modelo de lenguaje, 8 bits para los codificadores de vision y audio, 4.8 GB en disco y unos 2.6 GB en memoria) y `NPU/` (2, 4 y 8 bits, 3.35 GB, ejecutable sobre el Hexagon NPU de Snapdragon 8 Gen 1 o superior). Incluye ademas un drafter de prediccion multi-token (MTP) y un add-on opcional de 81 KB para reducir rechazos mediante una direccion de control sobre las capas 24 a 30.

Es relevante porque demuestra inferencia multimodal completa (texto, imagen, video y audio) en hardware movil de 8 GB de RAM, con ventana de hasta 128K tokens y decodificacion especulativa, todo bajo licencia Apache 2.0. El formato es propio del motor Geode (`geode.json`), no compatible con GGUF ni con otros runtimes, pese a que el autor etiqueta el repositorio con `gguf`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal de la familia Gemma 4 (encoder de lenguaje, encoder de vision, encoder de audio y drafter MTP); la model card no detalla configuracion interna |
| Parametros totales | no disponible (los metadatos del Hub indican 17.920, sin especificar unidad ni si incluyen encoders o embeddings por capa) |
| Parametros activos | no aplica (no se describe como MoE) |
| Longitud de contexto | hasta 128K tokens (probado hasta 64K en el telefono de referencia) |
| Tipos de cuantizacion | Q4 (`Q4/`): QAT Q4_0 a 4 bits con escala buscada por cada 16 valores, encoders de vision y audio a 8 bits, drafter a 8 bits; NPU (`NPU/`): pesos QAT moviles a 2, 4 y 8 bits, encoder de foto y drafter a 8 bits, cabeza del drafter a 4 bits |
| Idiomas soportados | no disponible (no se enumeran; la model card menciona pruebas en ingles y ucraniano) |
| Licencia | Apache 2.0 (enlace a la licencia de Gemma 4 de Google incluido) |
| Formato de pesos | Formato propio de Geode: `geode.json`, `dense.bin`, `ple.bin`, `vision.bin`, `audio.bin`, `drafter.bin` en `Q4/`; `model.v2gm`, `dense.bin`, `small.bin`, `rows.bin`, `draft.bin`, `vision.v2bin` en `NPU/`. No es GGUF: no carga en llama.cpp ni en otros motores |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 E4B en su variante instruida (`google/gemma-4-E4B-it-qat-mobile-transformers` y `google/gemma-4-E4B-it-qat-q4_0-unquantized`), desarrollado por Google, que combina un modelo de lenguaje denso con un encoder de vision (fotos y fotogramas de video a 70 tokens cada uno) y un encoder de audio (hasta 30 segundos de sonido, un token cada 40 ms). El repo incluye tambien el drafter de prediccion multi-token derivado de `google/gemma-4-E4B-it-qat-q4_0-unquantized-assistant`, que en la variante `NPU/` puede ir a 4 bits en su cabeza y a 8 bits en el cuerpo. En el modo `Q4/`, el modelo usa embeddings por capa (`ple.bin`) que se leen desde flash bajo demanda en lugar de residir en memoria.

La cuantizacion se apoya en el entrenamiento QAT de Google: en `Q4/`, Q4_0 a 4 bits con escala ajustada cada 16 valores y activaciones de los encoders multimodales en 8 bits. El add-on opcional `Q4/refusal/` (81 KB, `refusal.gguf` + `refusal.json`) aplica una direccion de control tipo control-vector de 2.560 valores en las capas 24 a 30: tras cada una de esas capas se proyecta el vector del residual stream, `h -= s (h . v) v` con `s = 1.25`. Segun el autor, se construye a partir de la direccion de rechazo obtenida con 320 prompts daninos frente a 320 inofensivos, y el resultado reportado es KL 0.013, coincidencia del top token del 96.1%, rechazo de peticiones daninas retenidas en ingles de 101/104 a 1/104 y en ucraniano de 28/30 a 0/30 con el modo de razonamiento desactivado; con el modo activado la reduccion es parcial (101/104 a 72/104 y 28/30 a 19/30). No se indican volumen de tokens de entrenamiento, composicion del dataset ni detalles de RLHF/DPO en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento opcional (etiquetas think), segun la model card; el add-on de rechazos acorta ligeramente el pensamiento.
- Multimodalidad de entrada: lectura de imagenes (fotos), de fotogramas de video y de audio de hasta 30 segundos (un token cada 40 ms).
- Soporte de llamada a herramientas del agente ("calls the agent's tools").
- Decodificacion especulativa con drafter MTP: cada borrador se verifica antes de aceptarse, por lo que la salida es identica a la del modelo sin drafter.
- Ejecucion local en Android: motor Geode con reparto configurable entre NPU, GPU (Adreno) y CPU.
- API local de Geode que acepta parametros como `"fewer_refusals": true`, ademas de un interruptor *Fewer refusals* en la configuracion del modelo.
- Capacidad multilingue: no detallada; las pruebas reportadas cubren ingles y ucraniano.

## Casos de uso

- Asistentes conversacionales totalmente offline en Android: el pack `Q4/` ocupa 2.6 GB en memoria y lee embeddings por capa desde flash, lo que permite mantener conversaciones multi-turno con contexto configurable hasta 128K tokens en telefonos con 8 GB de RAM.
- Descripcion y analisis de imagenes en el dispositivo: el encoder de vision procesa una foto en unos 0.2 a 0.9 segundos segun la variante, indicado para tareas de accesibilidad (describir fotos al usuario), identificacion de productos y lectura de documentos sin enviar datos a la nube.
- Analisis de video local a partir de fotogramas: 32 fotogramas se codifican en unas 1.3 segundos en el NPU, util para resumen de clips cortos, deteccion de eventos o subtitulado asistido sin salir del telefono.
- Transcripcion y comprension de audio: el encoder de audio admite clips de hasta 30 segundos a un token cada 40 ms (10 segundos de audio en unos 0.3 segundos), adecuado para dictado, notas de voz y clasificacion de sonidos.
- Agentes moviles con llamada a herramientas: el soporte de tool calling permite construir flujos de varios pasos (calendario, notas, busqueda local) dentro de la app, un caso reforzado por la ventana de 128K tokens y la decodificacion especulativa que acelera respuestas largas.
- Asistencia de codigo y redaccion en local: el modelo base instruido puede generar texto tecnico y corregir fragmentos en un telefono, sin conexion, para entornos con requisitos de privacidad o usuarios sin cobertura.
- Despliegue como asistente de bajo coste en minuscomputadoras: el formato es propio de Geode y no carga en llama.cpp, pero puede ejecutarse en el propio movil como servidor de API local (`/v1`-style) si se necesita integrar con otras apps.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo ofrece mediciones de inferencia en un RedMagic 10 Pro (Snapdragon 8 Elite, pantalla apagada, diciembre de 2026):

| Contexto | Lectura del prompt | Escritura sin drafter | Escritura con drafter |
|---|---|---|---|
| Menos de 1K tokens | - | 28-30 tokens/s | 67 tokens/s (8 prompts de 80 tokens) |
| 2K tokens | 3.120 tokens/s | 30 tokens/s | - |
| 16K-17K tokens | 2.210 tokens/s | 24-27 tokens/s | 32 tokens/s (una respuesta de 80 tokens) |
| 32K tokens | 1.660 tokens/s | 24 tokens/s | - |

En la variante `Q4/`, el modo por defecto (NPU + GPU) reporta unos 940 tokens/s de lectura de un prompt de 1.300 tokens en el Hexagon y unos 29-40 tokens/s de generacion en el Adreno con drafter; sin NPU, una GPU Adreno 7xx o superior lee el prompt a unos 200 tokens/s. El autor indica que la calidad KL frente a BF16 / top-1 de `Q4/` "not measured yet" y la de `NPU/` "not measured in this form".

## Requisitos de hardware

- `Q4/`: 4.8 GB en disco (4.43 GiB), aproximadamente 2.6 GB en memoria; cualquier telefono Android de 64 bits con 8 GB de RAM o mas.
- `NPU/`: 3.35 GB en disco, unos 2.3 GB en memoria mas 0.3 GB de contexto a 32K tokens; requiere Snapdragon 8 Gen 1 o superior, 8 GB de RAM y Geode 0.10.43 o posterior (0.10.46 o posterior en Snapdragon 8 Gen 1).
- Aceleracion grafica: Adreno 7xx o superior recibe el prompt (unos 200 tokens/s); Maily y Adreno 6xx tambien ejecutan la variante `Q4/`.
- Aceleracion NPU: Hexagon de Snapdragon 8 Gen 1 o superior, con capas completas, atencion incluida, en matrices del NPU en la variante `NPU/`.
- Opciones de despliegue: solo Geode (aplicacion Android con motor propio). No es compatible con llama.cpp, vLLM, TGI, Ollama ni LiteRT-LM, pese a que el repo lleva la etiqueta `gguf`.
- Latencia y throughput: los valores medidos se detallan en la seccion de rendimiento (entre 24 y 30 tokens/s a 32K sin drafter; 67 tokens/s en respuestas cortas con drafter).
- El add-on `refusal.gguf` no necesita GPU y funciona en CPU en el motor de Geode.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Geode-Gemma-4-E4B (este pack) | no disponible en la model card (metadatos: 17.920) | hasta 128K | texto, imagen, video, audio | Apache 2.0 | Solo motor Geode en Android |
| Gemma 4 E4B (`google/gemma-4-E4B-it`) | no disponible | no disponible | texto, imagen, video, audio | Apache 2.0 | Hugging Face, pesos originales |
| Gemma 4 E2B | no disponible | no disponible | segun el autor, multimodal menor que E4B | Apache 2.0 | Hugging Face y Geode |
| Gemma 4 E4B QAT movil (`google/gemma-4-E4B-it-qat-mobile-transformers`) | no disponible | no disponible | texto, imagen, audio (punto de partida del pack) | Apache 2.0 | Hugging Face |

La comparativa se limita al ecosistema Gemma 4 porque la informacion disponible no ofrece modelos de terceros comparables en formato movil ni datos de rendimiento cuantitativos. La diferencia clave del pack respecto a los pesos originales es el formato propio de Geode, el drafter integrado y el add-on opcional de rechazos.

## Limitaciones y advertencias

- Formato propietario de runtime: los archivos `geode.json`, `*.bin` y `model.v2gm` no funcionan en llama.cpp, vLLM, Ollama ni GGUF a pesar de la etiqueta `gguf` del repo. El uso queda atado a la aplicacion Geode.
- La etiqueta `any-to-any` y la multimodalidad descrita (video y audio) dependen de codificadores incluidos aparte (`vision.bin`, `audio.bin`); el encoder de audio en `NPU/` es "un add-on de su propio" que se descarga separado y solo admite clips de hasta 30 segundos.
- No hay resultados de calidad (KL o benchmarks) publicados para este pack; el autor indica explicitamente "not measured yet" para `Q4/` y "not measured in this form" para `NPU/`.
- El add-on *Fewer refusals* esta desactivado por defecto y altera el comportamiento del modelo (reduccion de rechazos en prompts daninos). Con el modo de pensamiento activado la reduccion es parcial (segun el autor, 101/104 a 72/104 en ingles), no completa; su uso puede no ser apropiado en productos con requisitos de moderacion.
- Riesgo de alucinacion y sesgos: no hay evaluaciones publicadas en la informacion disponible; al ser un modelo de 4 bits QAT hereda los sesgos del modelo base, que no se detallan.
- Idiomas: no se enumeran los idiomas soportados; los datos de la model card solo cubren ingles y ucraniano.
- Licencia: el repo declara Apache 2.0 pero enlaza a la licencia de Gemma 4 de Google; conviene verificar las condiciones de uso comercial que impone la licencia del modelo base.
- Rendimiento dependiente del hardware: las cifras de tokens/s solo se han medido en un Snapdragon 8 Elite; en gamas inferiores, el rendimiento no esta cuantificado en la informacion disponible.
- Privacidad y telemetria: el autor afirma "no cloud, no account", pero no se documentan en la informacion disponible mecanismos de auditoria del motor Geode ni del APK.

## Enlaces

- Repositorio del modelo: https://huggingface.co/Maximilian228/Geode-Gemma-4-E4B
- Aplicacion Geode: https://geode.tifu.xyz
- Modelo base Gemma 4 E4B: https://huggingface.co/google/gemma-4-E4B-it
- Pesos QAT moviles: https://huggingface.co/google/gemma-4-E4B-it-qat-mobile-transformers
- Drafter (asistente QAT): https://huggingface.co/google/gemma-4-E4B-it-qat-q4_0-unquantized-assistant
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Aviso de cambios del pack: `NPU/NOTICE.md` dentro del repositorio
