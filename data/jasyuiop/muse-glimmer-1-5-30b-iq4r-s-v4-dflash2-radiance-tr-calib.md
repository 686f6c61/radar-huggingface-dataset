# jasyuiop/Muse-Glimmer-1.5-30B-IQ4R-S-V4-DFlash2-Radiance-TR-Calib

## Resumen

Muse Glimmer 1.5 30B IQ4R-S-V4 DFlash2 Radiance TR-Calib es una cuantizacion comunitaria del modelo multimodal Muse Glimmer 1.5 30B de Meta, publicada por el usuario jasyuiop en formato Radiance (`.rad`) para tarjetas AMD de 16 GB. Mantiene el esquema de bits del build IQ4R-S-V4 i8head de dannybastos (attention en 4 bits con codigos trellis rotados, MLP en 3 bits, `lm_head` y torre de vision en int8) y re-cuantiza el tronco de texto completo desde los pesos BF16 originales aplicando calibracion GPTQ sobre una mezcla 50/50 de activaciones en turco y en ingles/codigo.

El objetivo del autor es mejorar el comportamiento en turco sin perder capacidades generales, y los resultados publicados lo confirman solo parcialmente: la perplejidad en texto turco crudo baja a un ratio de 0,968 frente al build padre (mejor en 77 de 83 documentos) y en HumanEval como codigo crudo baja a 0,855, pero empeora de forma clara en salidas de herramientas (ratio 1,489) y en definiciones de sistema y herramientas (1,530). En una prueba ciega A/B con cuatro jueces LLM sobre 51 pares, gana en trabajo con prompts en turco (23-12) y pierde en correo en ingles (1-7).

Es relevante porque demuestra que es viable ejecutar un modelo multimodal de 30B con contexto de 232.448 tokens en una GPU de consumo AMD de 16 GB (RX 9070 XT, gfx1201) mediante cuantizacion agresiva mas decodificacion especulativa con un drafter DFlash2. Es un build independiente de la comunidad, no una publicacion de Meta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (pipeline image-text-to-text) con drafter especulativo DFlash2; no disponible el detalle interno de la arquitectura base |
| Parametros totales | 30B (segun denominacion del modelo base) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | 232.448 tokens (configuracion probada con ranura LoRA rank-32 cargada) |
| Tipos de cuantizacion | Attention: 4 bits, codigos trellis rotados; MLP: 3 bits, codigos trellis rotados; `lm_head`: int8; torre de vision: int8; drafter DFlash2: lineales en 3 bits y cabeza de draft en 2 bits; KV cache: i8; calibracion GPTQ |
| Idiomas soportados | Turco (tr) e ingles (en); el README no documenta otros |
| Licencia | Apache 2.0 (con politica de uso de Meta incluida en `USAGE_POLICY.md`) |
| Formato de pesos | Contenedor Radiance (`.rad`), 17.835.544.576 bytes (16,61 GiB); SHA256 `8919a2df90069a053c1fb6aeb795ac73a06482489b927003676f8101af459044` |

## Arquitectura y entrenamiento

El contenedor incluye el modelo de texto, la torre de vision en int8, el drafter DFlash2, el tokenizer y la plantilla de chat. Se re-cuantizaron 364 de los 1.261 pesos (siete proyecciones en cada una de las 52 capas); el resto se heredo del contenedor padre. El build padre no empleaba calibracion, mientras que este aplica GPTQ con observaciones recogidas en Radiance 2.13.0 sobre el propio contenedor padre.

El conjunto de calibracion en turco consta de 1.246 documentos (1.177.258 tokens), con esta composicion por caracteres: dialogos de tool calling de `cisimcik/turkish-chat-max-25k` (35%), respuestas en turco generadas por el propio build padre con razonamiento (27%), noticias y blogs de `turkish-nlp-suite/OzenliDerlem` (11%), tareas de codigo de `zonay/turkish-code-tasks` (8%), foros de `turkish-nlp-suite/ForumSohbetleri` (8%), instrucciones de `sayhan/aya_dataset_tur` (7%) y Wikipedia en turco de `wikimedia/wikipedia` (4%). El lado ingles/codigo reutiliza los Grams de activacion publicados por gostar77 (`gostar77/muse-glimmer-1.5-30b-iq6r-v4-calibration`, 3.035.097 filas), normalizados por su traza y promediados con el mismo peso. No se incluye texto de calibracion en el repositorio.

En inferencia se usa decodificacion especulativa con 15 tokens especulativos y ventana adaptativa. No se documenta el proceso de entrenamiento del modelo base (numero de tokens, dataset, RLHF/DPO) en la informacion disponible.

## Capacidades

- Generacion de texto y trabajo asistencial en turco e ingles, con modo de razonamiento (reasoning effort configurable, en las pruebas se uso `high`).
- Entrada de imagen y texto (pipeline image-text-to-text) con torre de vision en int8.
- Tool calling y function calling, presentes en el conjunto de calibracion y en el benchmark privado.
- Tareas de codigo, incluido el evaluado con HumanEval como codigo crudo.
- Redaccion y manejo de correo, Markdown y administracion de sistemas, segun las categorias del benchmark privado del autor.
- Contexto muy largo: la configuracion probada soporta 232.448 tokens, lo que permite agentes de largo alcance y documentos extensos.
- Decodificacion especulativa integrada (drafter DFlash2) para acelerar la generacion.
- No se documentan capacidades de audio ni de video; el autor indica que la calidad de imagen y video no fue evaluada.

## Casos de uso

- Atencion al cliente en turco: conversaciones multi-turno con historial extenso y llamadas a herramientas, aprovechando la ventana de 232.448 tokens y la calibracion sobre dialogos de tool calling en turco, que redujo la perplejidad en texto turco crudo a ratio 0,968.
- Asistente de correo electronico en ingles: generacion y respuesta de correos; conviene validar la regresion observada en correo en ingles frente al build padre, aunque la muestra fue pequena.
- Agente de codigo en pipelines de desarrollo: el modelo maneja tool calling y codigo, y obtiene un ratio de perplejidad de 0,855 en HumanEval como codigo crudo; requiere pruebas de regresion por la tarea de formateo que retrocedio de forma consistente.
- Despliegue local en una GPU AMD de 16 GB: configuracion verificada en RX 9070 XT (gfx1201) sin pantalla conectada, util para laboratorios y workstations que no pueden usar CUDA.
- Procesamiento de documentos largos con imagen y texto: la combinacion de vision en int8 y contexto de 232.448 tokens permite analizar documentos escaneados o paginas con texto, si bien el autor no publico pruebas de calidad de imagen.
- Tareas de administracion de sistemas asistidas: el benchmark privado del autor cubre administracion de sistemas, y la ventana larga facilita el analisis de logs extensos.
- Generacion de contenido en turco (resumen de noticias, notas de foros, articulos): se apoya en la calibracion con OzenliDerlem, foros y Wikipedia, aunque la escritura libre larga sigue presentando frases extranas segun el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible en el sentido de comparativa contra el modelo BF16 ni contra otros modelos de la categoria. El autor publica las siguientes medidas frente al build padre sin calibrar, sobre texto retenido:

| Texto | Tokens | Ratio de perplejidad (95% IC) |
|---|---:|---:|
| Texto turco crudo (foro, noticias, Wikipedia) | 49.560 | 0,968 (0,964-0,972), mejor en 77 de 83 documentos |
| Respuestas del asistente en turco en formato chat | 15.882 | 1,002 (0,992-1,011), sin cambio |
| Llamadas a herramientas | 2.341 | 1,000 (0,998-1,003), sin cambio |
| Wikipedia en ingles | 13.524 | 0,983 (0,976-0,989) |
| HumanEval como codigo crudo, sin formato chat | 12.767 | 0,855 (0,822-0,887) |
| Salidas de herramientas (lectura) | 2.734 | 1,489 (1,351-1,670), peor |
| Prompt de sistema y definiciones de herramientas (lectura) | 45.127 | 1,530 (1,478-1,597), peor |

Un ratio menor que 1 indica mejor perplejidad. En los primeros 32 tokens de cada documento crudo no se cuentan; con todos los tokens, plantillas incluidas, los totales son 1,154 en turco (impulsado casi enteramente por el prompt de sistema fijo en ingles) y 0,883 en ingles/codigo.

Benchmark privado de 82 tareas, tres ejecuciones cada una (correo, Markdown, codigo, administracion de sistemas, trabajo de asistente, mayoritariamente en turco):

| Metrica | Build padre | Este build |
|---|---:|---:|
| Puntuacion de asistente | 98,5 | 98,2 |
| Puntuacion de codigo | 98,9 | 96,8 |

El autor indica que ambas diferencias estan dentro del ruido. En la prueba ciega A/B con cuatro jueces LLM sobre 51 pares: en trabajo con prompt en turco (42 pares) gana este build 23-12 con 7 empates; en correo en ingles (9 pares) pierde 1-7 con 1 empate. En el total de 51 pares el resultado es 24-19 con 8 empates.

## Requisitos de hardware

- VRAM estimada: 16 GB comprobados en la practica; el contenedor ocupa 16,61 GiB en disco. Con `embedding-placement: ram` y `vision-tower-placement: ram`, los embeddings y la torre de vision residen en RAM del sistema, lo que reduce la presion sobre la VRAM.
- GPU recomendadas: una RX 9070 XT (16 GB, gfx1201) sin pantalla conectada, segun la prueba del autor. Es un build orientado a tarjetas AMD.
- Cabe en GPU de consumo: si, al menos en la RX 9070 XT de 16 GB con la configuracion indicada; el autor advierte de reducir `max-model-len` si la tarjeta tambien maneja pantalla.
- Opciones de despliegue: Radiance 2.13.0 con el formato `.rad` nativo. No se mencionan soporte en vLLM, llama.cpp, Ollama ni TGI; la libreria declarada es `radiance`.
- Latencia y throughput estimados: no disponibles numericamente. Si se detalla la configuracion de rendimiento usada (`tp: 1`, `max-num-seqs: 1`, `max-num-batched-tokens: 512`, `kv-cache-dtype: i8`, `num-speculative-tokens: 15`, `draft-window: adaptive`) y el muestreo de las pruebas (temperatura 1,0, top-p 0,95, top-k 64, min-p 0).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este build (jasyuiop, TR-Calib) | 30B | 232.448 | IQ4R-S-V4, GPTQ calibrado en turco/ingles, int8 en vision y `lm_head` | Apache 2.0 | Solo Radiance (`.rad`) |
| Build padre (dannybastos IQ4R-S-V4 i8head) | 30B | no disponible | IQ4R-S-V4, sin calibracion | Apache 2.0 | Radiance (`.rad`) |
| Modelo base (meta-models/Muse-Glimmer-1.5-30B) | 30B | no disponible | BF16 | Apache 2.0 | Pesos completos en Hugging Face |

Frente al build padre, este reduce la perplejidad en texto turco crudo (0,968) y en HumanEval crudo (0,855), pero empeora en salidas de herramientas (1,489) y en prompt de sistema/definiciones (1,530), y pierde en correo en ingles en la prueba ciega. Frente al modelo base en BF16 no hay comparacion publicada: el autor no midio divergencia KL ni evaluaciones directas.

## Limitaciones y advertencias

- Correo en ingles: en la prueba ciega A/B este build rindio peor que el padre (1 a 7), aunque la muestra es pequena.
- Regresion consistente en una tarea de codigo: al pedir corregir una cantidad que se imprimia como `1e+06`, el build cambio a `%d` y perdio decimales en 9 de 11 intentos; el padre no lo hizo nunca.
- Turco libre y extenso: siguen apareciendo frases extranas o inventadas; la calibracion no lo corrigio.
- Perplejidad mucho peor cuando el modelo lee salidas de herramientas y definiciones de herramientas (ratios 1,489 y 1,530), lo que afecta a agentes con tool calling denso.
- Divergencia KL frente a BF16 no medida; calidad de imagen y video no evaluada.
- Las evaluaciones publicadas por Meta, incluidas las de seguridad, no aplican automaticamente a este build.
- Licencia Apache 2.0 sobre los pesos, pero se incluye la politica de uso de Meta (`USAGE_POLICY.md`), que debe revisarse antes de uso comercial; el autor recuerda que es una conversion comunitaria independiente y no una publicacion de Meta.
- Dependencia del formato y la libreria Radiance (probado en Radiance 2.13.0) y del soporte especifico para gfx1201; el repositorio tiene 0 descargas y 0 likes, sin validacion externa conocida.
- Requiere reducir `max-model-len` si la GPU tambien debe mostrar escritorio.

## Enlaces

- Hugging Face: https://huggingface.co/jasyuiop/Muse-Glimmer-1.5-30B-IQ4R-S-V4-DFlash2-Radiance-TR-Calib
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Contenedor padre (dannybastos): https://huggingface.co/dannybastos/Muse-Glimmer-1.5-30B-IQ4R-S-V4-DFlash2-Radiance
- Grams de calibracion en ingles/codigo (gostar77): https://huggingface.co/datasets/gostar77/muse-glimmer-1.5-30b-iq6r-v4-calibration
- Fuente de calibracion turca: `cisimcik/turkish-chat-max-25k`
- Fuente de calibracion turca: `turkish-nlp-suite/OzenliDerlem`
- Fuente de calibracion turca: `zonay/turkish-code-tasks`
- Fuente de calibracion turca: `turkish-nlp-suite/ForumSohbetleri`
- Fuente de calibracion turca: `sayhan/aya_dataset_tur`
- Fuente de calibracion turca: `wikimedia/wikipedia`
