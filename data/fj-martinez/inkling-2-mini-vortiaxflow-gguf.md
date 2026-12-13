# FJ-Martinez/Inkling-2-Mini-VortiaxFlow-GGUF

## Resumen

Inkling 2 Mini Vortiax Flow GGUF es un empaquetado optimizado del modelo Inkling 2 Mini de Thinking Machines, un transformer de mezcla de expertos (MoE) de 26.369.574.096 parámetros totales y 3.400 millones activos por token (5.400 millones efectivos debido a un bucle de capas). Lo publica FJ-Martinez como una variante preparada para Vortiax Flow, un fork de llama.cpp que permite transmitir los expertos MoE desde el SSD del dispositivo, lo que posibilita ejecutar el modelo en un iPhone con 12 GB de RAM a velocidades de 17-20 tokens por segundo completamente offline.

La relevancia de esta ficha radica en que demuestra una técnica de despliegue en el borde (edge) poco habitual: en lugar de comprimir agresivamente el modelo para que quepa en memoria, mantiene la cuantización UD-Q2_K_XL de Unsloth sin recuantizar y resuelve el problema del tamaño mediante streaming de expertos desde almacenamiento, apoyado en un predictor aprendido que anticipa qué expertos se necesitarán en la siguiente capa. El resultado es un MoE de 26B ejecutándose en hardware móvil de consumo.

El modelo base está orientado a generación de texto conversacional en inglés y español, con licencia Apache 2.0, y este empaquetado añade una cabeza de salida podada a 123.462 tokens de escritura latina, un predictor de expertos de 14 MB embebido en el GGUF y un reordenamiento de tensores que separa los pesos residentes de los expertos enrutados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle de capas centrales (capas 6-17 aplicadas tres veces por token) |
| Parametros totales | 26.369.574.096 |
| Parametros activos | 3.4B por token (5.4B efectivos con el bucle de capas) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-Q2_K_XL (Unsloth Dynamic, sin recuantizar); referencia Q8_K_XL para evaluacion |
| Idiomas soportados | en, es (la cabeza podada cubre escritura latina: ingles, espanol, frances, aleman, portugues, italiano) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero `Inkling-2-Mini-UD-Q2_K_XL-VortiaxFlow.gguf`, 9.25 GB, SHA-256 `24fa60aeae0c4df3f339c031f7364d5b9e192cd93a6fd44131e116cada551378`) |
| Tamano del repositorio | 9.3 GB |
| Motor de inferencia | Vortiax Flow (fork de llama.cpp con streaming de expertos desde SSD) |
| Predictor de expertos | `vx.pred.n1`, 14 MB, ridge por transicion de capa, q8_0, 48 slots, D=2304, E=128 |
| Cabeza de salida | Podada a 123.462 tokens de 200.058 (variable `LLAMA_VOCAB_FULL_HEAD=1` para la completa) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 24 capas fisicas, de las cuales las capas centrales 6-17 se aplican tres veces por token, resultando en 48 aplicaciones de capa por token. Esta estructura de bucle de capas es la que eleva los parametros activos efectivos de 3.4B a 5.4B. El checkpoint original almacena los pesos del router y del control del bucle en bf16; el repacker de esta variante los conserva en bf16 con valores identicos y verifica que ningun peso cambia respecto al fichero de Unsloth.

El empaquetado introduce tres modificaciones sobre el GGUF original de Unsloth. Primero, reordena los tensores para colocar los residentes primero y los expertos enrutados (`*_exps`) al final, de modo que el dispositivo mapea aproximadamente 1 GB de pesos residentes y lee bajo demanda los expertos que cada token necesita hacia una cache por capa en memoria compartida con la GPU. Segundo, poda la cabeza de salida a los 123.462 tokens de escritura latina, ahorrando unos 100 MB de memoria. Tercero, embebe un predictor aprendido de expertos (`vx.pred.n1`), un modelo ridge por transicion de capa entrenado sobre 164 conversaciones (100 de texto, 64 de codigo; ingles y espanol) trazadas sobre este mismo modelo, con una tasa de acierto top-8 del 72,6 % en conversaciones reservadas frente al 58,6 % de reutilizar el router. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles y espanol, con soporte de conversaciones multi-turno.
- Razonamiento y generacion de codigo, evidenciado por el entrenamiento del predictor sobre conversaciones de codigo.
- Ejecucion completamente offline en dispositivo movil, sin dependencia de red.
- Inferencia con streaming de expertos desde SSD, permitiendo ejecutar un modelo de 26B en hardware con memoria insuficiente.
- Prediccion anticipada de expertos para precarga desde almacenamiento, con acierto top-8 del 72,6 %.
- Salida determinista verificada: las optimizaciones del motor producen el mismo texto, token por token, que la ruta de streaming simple.
- Capacidad multilingue limitada a escritura latina por la cabeza podada (la cabeza completa permite otras escrituras si se activa `LLAMA_VOCAB_FULL_HEAD=1`).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional offline en iPhone: el modelo se ejecuta integramente en el dispositivo con 1 GB de pesos residentes y una cache de 4 GB de expertos, gestionando conversaciones multi-turno sin conexion y sin enviar datos a la nube. Es adecuado por su velocidad de 17-20 tok/s y su naturaleza conversacional.
- Generacion de codigo en movil para desarrolladores: con prompts de hasta 2.318 tokens procesados a 124 tok/s de prefill, permite consultar y generar fragmentos de codigo desde el telefono en entornos sin conectividad, como despliegues en campo o auditorias.
- Procesamiento de documentacion tecnica en espanol: la evaluacion de calidad se realizo sobre unos 15.000 tokens de texto tecnico en espanol con KLD medio de 0,093 frente a Q8, lo que lo hace util para resumir y responder preguntas sobre manuales y especificaciones en castellano.
- Prototipado de agentes en el borde: al ejecutarse con Vortiax Flow sobre llama.cpp, puede integrarse en pipelines de experimentacion con modelos MoE en dispositivos sin GPU dedicada, sirviendo como banco de pruebas para tecnicas de streaming de expertos.
- Escenarios de privacidad estricta: al no requerir red ni servidores, es apto para aplicaciones que procesan datos sensibles en el propio dispositivo, como notas medicas o correspondencia personal, manteniendo los pesos y las conversaciones localmente.
- Demostracion e investigacion de inferencia MoE en hardware movil: el predictor publicado por separado en `predictors/` permite estudiar, reutilizar o reentrenar el mecanismo de anticipacion de expertos sin parsear el GGUF, lo que lo convierte en material didactico para investigacion sobre despliegue en el borde.
- Traduccion y redaccion multilingue dentro del alfabeto latino: la cabeza podada conserva tokens de ingles, espanol, frances, aleman, portugues e italiano, habilitando tareas de traduccion y redaccion entre estos idiomas en el dispositivo.

## Benchmarks y rendimiento

Rendimiento medido en iPhone 18 Pro Max (12 GB, A20 Pro) el 2026-12-10 con decodificacion greedy, generacion medida sobre los tokens 10-149 de la respuesta:

| Prompt | Prefill | Time to first token | Generacion posterior |
|---|---|---|---|
| 82 tokens | 47 tok/s | 1.8 s | 19.1 tok/s |
| 762 tokens | 107 tok/s | 7.1 s | 17.8 tok/s |
| 2.318 tokens | 124 tok/s | 18.8 s | 17.7 tok/s |

Mejor generacion con prompt corto y telefono frio: 19,9 tok/s.

Calidad medida con `llama-perplexity --kl-divergence` frente a UD-Q8_K_XL (2026-12-02, ~15.000 tokens de texto tecnico en espanol):

| Modelo | Tamano | KLD medio | KLD mediana | KLD p99 | Mismo top token que Q8 | PPL / PPL(Q8) |
|---|---|---|---|---|---|---|
| UD-Q2_K_XL (este fichero) | 9.14 GB | 0.093 | 0.054 | 0.655 | 86.4 % | 1.069 |
| Ora 2.6 bpw (comparacion) | 8.45 GB | 0.139 | 0.084 | 0.939 | 82.9 % | 1.086 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: en iPhone 18 Pro Max (12 GB) el motor mantiene ~1 GB de pesos residentes y una cache de ~4 GB de expertos; los ~7,9 GB restantes de expertos permanecen en el SSD y se leen bajo demanda.
- GPU recomendadas: A20 Pro (iPhone 18 Pro Max) es el hardware medido; no se dispone de datos para A100, H100 o RTX 4090 en la informacion proporcionada.
- Cabe en GPU de consumo: el modelo completo de 26B en Q2_K_XL ocupa 9,25 GB, por lo que en una RTX 4090 (24 GB) cabria sin streaming; no se han publicado mediciones para ese escenario.
- Opciones de despliegue: Vortiax Flow (fork de llama.cpp con streaming de expertos desde SSD). El GGUF tambien es compatible con llama.cpp estandar, aunque sin la optimizacion de streaming ni el predictor.
- Latencia y throughput: prefill de 47 a 124 tok/s segun longitud del prompt; time to first token de 1,8 a 18,8 s; generacion de 17,7 a 19,9 tok/s en el hardware medido.
- Almacenamiento: requiere el fichero GGUF de 9,25 GB accesible en el SSD del dispositivo para el streaming de expertos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Despliegue |
|---|---|---|---|---|---|
| Inkling 2 Mini Vortiax Flow GGUF | 26.2B totales / 3.4B activos | no disponible | UD-Q2_K_XL | Apache 2.0 | Vortiax Flow, llama.cpp |
| Unsloth Inkling 2 Mini GGUF (base) | 26.2B totales / 3.4B activos | no disponible | UD-Q2_K_XL y otras | Apache 2.0 | llama.cpp |
| Ora 2.6 bpw (referencia de calidad) | no disponible | no disponible | 2.6 bpw | no disponible | no disponible |

La comparacion principal es con el GGUF de Unsloth del que deriva: comparten valores de pesos identicos, pero esta variante anade el reordenamiento de tensores, la cabeza podada y el predictor, y esta disenada para streaming en movil. Frente a la cuantizacion Ora 2.6 bpw, este fichero obtiene mejor KLD medio (0,093 frente a 0,139) y mayor coincidencia de top token (86,4 % frente a 82,9 %) con un tamano ligeramente superior (9,14 GB frente a 8,45 GB). No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- La cabeza de salida podada impide escribir sistemas de escritura no latinos, como chino, japones o cirilico, salvo que se active `LLAMA_VOCAB_FULL_HEAD=1`, lo que incrementa el uso de memoria en unos 100 MB.
- La evaluacion de calidad se realizo unicamente sobre texto tecnico en espanol y contra Q8_K_XL, no contra el BF16 original, por lo que las cifras de KLD pueden no extrapolarse a otros dominios o idiomas.
- Riesgo de alucinacion inherente a los modelos de lenguaje: no se han publicado evaluaciones de factualidad en la informacion disponible.
- Sesgos conocidos: no se han documentado en la informacion proporcionada.
- Limitaciones de contexto: la longitud de contexto no esta disponible; el prefill se degrada con prompts largos (18,8 s de time to first token con 2.318 tokens).
- El rendimiento depende del SSD del dispositivo: cada lote de prefill debe leer los expertos que toca desde almacenamiento, por lo que almacenamiento lento reducira el throughput.
- El predictor de expertos fue entrenado sobre 164 conversaciones en ingles y espanol; su tasa de acierto (72,6 %) puede degradarse en dominios o idiomas no representados.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base (thinkingmachines/Inkling-2-Mini) y de la cuantizacion de Unsloth antes de produccion.
- El modelo esta disenado para Vortiax Flow; otras rutas de inferencia no aprovecharan el predictor ni el streaming y pueden no caber en memoria movil.
- No se dispone de informacion sobre soporte de tool calling, agentes o modo thinking, lo que limita su uso en pipelines agenticos complejos sin validacion previa.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/FJ-Martinez/Inkling-2-Mini-VortiaxFlow-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Cuantizacion de Unsloth: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- README en espanol: https://huggingface.co/FJ-Martinez/Inkling-2-Mini-VortiaxFlow-GGUF/blob/main/README.es.md
- README en chino: https://huggingface.co/FJ-Martinez/Inkling-2-Mini-VortiaxFlow-GGUF/blob/main/README.zh.md
- README en frances: https://huggingface.co/FJ-Martinez/Inkling-2-Mini-VortiaxFlow-GGUF/blob/main/README.fr.md
- README en aleman: https://huggingface.co/FJ-Martinez/Inkling-2-Mini-VortiaxFlow-GGUF/blob/main/README.de.md
- README en portugues: https://huggingface.co/FJ-Martinez/Inkling-2-Mini-VortiaxFlow-GGUF/blob/main/README.pt.md
- README en italiano: https://huggingface.co/FJ-Martinez/Inkling-2-Mini-VortiaxFlow-GGUF/blob/main/README.it.md
