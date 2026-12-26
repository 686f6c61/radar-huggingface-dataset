# letri1412/TranceDropMelodyGenerator

## Resumen

TranceDropMelodyGenerator es un generador simbolico de melodias MIDI orientado exclusivamente al segmento drop del genero trance. Lo desarrolla el usuario letri1412 y se distribuye como proyecto pequeno (0.33 M de parametros) entrenado desde cero, con entrenamiento e inferencia posibles en CPU. El modelo no sintetiza audio: dado un conjunto de condiciones musicales explicitas (tonalidad, BPM, progresion de acordes y patron ritmico de semicorcheas), produce un MIDI de 8 o 16 compases con dos capas en una misma pista, melodia principal y pedal de bajo en la fundamental del acorde.

El interes practico esta en su caracter determinista y controlable: la tasa de notas dentro de la escala es del 100 % y la de notas dentro del acorde se calibra automaticamente en la banda del 50-90 %, con el bajo siguiendo estrictamente la raiz de cada acorde. Existen dos variantes, v1 (objetivo de altura absoluta) y v2 (objetivo mixto de altura e intervalo, usada por defecto), con pesos por semilla para decodificacion en conjunto.

El repositorio en Hugging Face figura con 0 descargas y 0 likes, y un tamano de 0.0 GB declarado, en la fecha de consulta (26 de diciembre de 2026). La model card esta redactada en chino y remite a GitHub y ModelScope como canales principales de distribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer pequeno para modelado simbolico de secuencias MIDI (según config.json del repo: d_model, n_layers, n_heads y vocabulario configurable; valores concretos no disponibles) |
| Parametros totales | 0.33 M por modelo (se publican 3 modelos por semilla para decodificacion en conjunto) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (generacion entrenada en ventanas de 8 y 16 compases) |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen como checkpoints PyTorch, no en formato cuantizado) |
| Idiomas soportados | no disponible (el dominio es simbolico musical, no texto) |
| Licencia | Codigo Apache-2.0; pesos OpenRAIL-M con clausula adicional de prohibicion de destilacion competitiva (LICENSE_WEIGHTS.md) |
| Formato de pesos | PyTorch (model.pt, model_interval.pt y directorio runs/ con checkpoints por semilla) |

## Arquitectura y entrenamiento

La arquitectura es un transformer de escala reducida que opera sobre representaciones simbolicas de MIDI, condicionado por tonalidad, progresion de acordes, patron ritmico de semicorcheas, plantilla motivica y ancla de registro. La model card menciona hiperparametros explicitos (d_model, n_layers, n_heads, vocabulario) y ofrece d_model de 96 en el ejemplo de entrenamiento. Existe una variante con objetivo de prediccion de altura absoluta (v1) y otra con prediccion combinada de altura e intervalo (v2), con un parametro de mezcla (--mix, por defecto 0.35) que pondera ambos decodificadores.

El conjunto de evaluacion declarado comprende 11 piezas no vistas y 44 ventanas de 8 compases, con 3 modelos en conjunto y 3 semillas de muestreo. El entrenamiento de referencia son 12 epocas y aproximadamente 70 segundos en CPU, y el repositorio soporta entrenamiento con datos propios (--cache, --target-mode pitch|delta, --no-template, --train-on-all, --keep-last). No se documenta en la informacion disponible el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; dado que el objeto de prediccion es simbolico, no se mencionan etapas de alineacion por preferencias humanas.

## Capacidades

- Generacion de melodia MIDI de 8 o 16 compases condicionada por tonalidad (por ejemplo Amin, C#min, F#min), BPM (por defecto 140), progresion de acordes (por defecto i,VI,III,VII) y patron ritmico de semicorcheas (por defecto 12112112).
- Generacion dual: melodia principal y pedal de bajo con la fundamental del acorde, ambas en la pista 1, separables en el DAW.
- Control de modo motivico: free, motif, plan y plan_root, con intensidad de variacion (--variation, rango 0-1) y pesos por plantilla (--w-template), repeticion (--w-repeat), salto (--w-leap), registro (--w-range) y seguimiento del bajo (--w-bass).
- Generacion por lotes con semillas distintas (--takes, --seed) y filtrado previo por metricas con el script lottery.py.
- Decodificacion greedy opcional (--greedy) y muestreo con temperatura configurable (--temperature).
- Salidas auxiliares: pista de acordes de referencia (--chord-track), impresion de piano roll en terminal (--show-roll) y estadisticas en JSON (--stats-json).
- No soporta tool calling, ni agentes, ni generacion de audio o timbres, ni estilos distintos del trance drop en menor a 140 BPM.

## Casos de uso

- Produccion musical asistida en DAW: generar un borrador de 8 compases de lead para un drop de trance con la tonalidad y la progresion ya definidas del proyecto, e importar el MIDI en FL Studio, Ableton o Cubase para asignar sintetizador y mezclar. La salida dual melodia/pedal cubre de una vez la voz principal y la referencia tonal del bajo.
- Exploracion rapida de ideas ("brainstorming"): lanzar 8 variantes con --takes y --seed distintos, filtrar con lottery.py por novedad frente a la plantilla motivica y quedarse con las dos o tres que mejor encajan en la sesion.
- Prototipado de plantillas motivicas: imponer un motivo y evaluar la coherencia motivica del resultado (0.486 de consistencia motivica media en v2 frente a 0.535 de referencia del corpus) para decidir si el motivo merece desarrollarse a mano.
- Generacion condicionada por armonia en proyectos de remezcla: alimentar una progresion y un patron ritmico concretos y obtener un lead en escala (100 % de notas in-scale) que respeta el 50-90 % de notas de acorde sin retoques manuales.
- Docencia de composicion asistida: usar el modelo CPU-only para mostrar la relacion entre progresion de acordes, registro del bajo y contorno melodico, con tiempos de generacion de 2-5 segundos por ventana de 8 compases.
- Investigacion sobre condiciones duras en generacion simbolica: entrenar variantes con --target-mode pitch frente a delta y sin condicionamiento de plantilla (--no-template) para estudiar la aportacion del motivo al control melodico, reproduciendo las metricas publicadas.
- Automatizacion de bibliotecas de MIDI: generar lotes masivos por linea de comandos con --stats-json para indexar y clasificar en un catalogo interno de ideas para cues o librerias de produccion.

## Benchmarks y rendimiento

Datos publicados en la model card sobre el conjunto de test (11 piezas no vistas, 44 ventanas de 8 compases, 3 modelos en conjunto por 3 semillas de muestreo). Comparacion de las dos variantes frente a la referencia del corpus:

| Metrica | Referencia del corpus | v2 (por defecto) | v1 |
|---|---|---|---|
| Tasa de notas en escala | 1.000 | 1.000 | 1.000 |
| Tasa de notas en acorde (banda contratada 50-90 %) | 0.676 | 0.726 | 0.823 |
| Intervalo medio (semitonos) | 3.00 | 2.68 | 2.33 |
| Ambito por compas | 5.30 | ~5.0 | 4.35 |
| Seguimiento del bajo (correlacion media por compas) | +0.497 | +0.59 | +0.58 |
| Tasa de saltos grandes (>7 semitonos) | 0.090 | 0.017 | 0.002 |
| Consistencia motivica | 0.535 | 0.486 | 0.460 |

La model card senala que v2 presenta mayor variedad intervaluica y de ambito (mas cercana al corpus) mientras que v1 es mas suave y estable. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K y similares) por no tratarse de un dominio de texto.

## Requisitos de hardware

- VRAM estimada: practicamente nula; con 0.33 M de parametros por modelo los pesos ocupan del orden de unos pocos MB, incluso con los tres modelos de conjunto cargados simultaneamente. No requiere GPU.
- GPU recomendadas: no se especifica ninguna; la model card declara explicitamente que no hace falta GPU. Cualquier CPU de escritorio es suficiente.
- Compatibilidad con GPU de consumo: el modelo cabe en cualquier CPU y, caso de usarse GPU, en cualquier aceleradora, incluso integradas, sin necesidad de cuantizacion.
- Despliegue: ejecucion local mediante Python 3.10+ (probado con 3.15 en desarrollo) con dependencias torch (solucion CPU), numpy y mido. No se documenta soporte para vLLM, TGI, llama.cpp ni Ollama, que no aplican a este formato de pesos y tarea.
- Latencia y throughput: generacion de una pieza de 8 compases en 2-5 segundos en CPU; entrenamiento de 12 epocas en aproximadamente 70 segundos en CPU. El paralelismo se controla con --threads (4 por defecto). No hay cifras publicadas de throughput agregado para lotes grandes.

## Comparativa con modelos similares

No se han proporcionado datos comparativos con otros modelos en la informacion disponible. Por categoria (generacion simbolica de MIDI condicionada por armonia) existirian alternativas en el ecosistema de generacion musical simbolica, pero no hay metricas ni fichas en la informacion suministrada que permitan contrastar parametros, contexto, rendimiento o licencia sin inventar cifras.

| Criterio | TranceDropMelodyGenerator | Alternativas |
|---|---|---|
| Parametros | 0.33 M por modelo | no disponible |
| Contexto | Ventanas de 8 y 16 compases | no disponible |
| Rendimiento | Metricas simbolicas propias (tasa in-scale 1.000, in-chord 0.726 en v2) | no disponible |
| Licencia | Codigo Apache-2.0; pesos OpenRAIL-M con clausula antidestilacion | no disponible |
| Disponibilidad | Hugging Face, GitHub y ModelScope | no disponible |

## Limitaciones y advertencias

- Dominio muy restringido: entrenado para trance drop en menor a unos 140 BPM con progresiones diatonicas tipicas. Fuera de este dominio (otros generos, tonalidades o ritmos muy alejados) la calidad no esta garantizada.
- Es un generador de borradores, no de resultados finales: la propia model card advierte de que no asegura que cada muestra sea agradable al oido y que se espera un flujo de generacion multiple con seleccion posterior.
- No produce audio ni timbres, no orquesta (sin bateria, bajo sintetizado ni pads) y no genera mas de dos voces (melodia y pedal).
- Ausencia de benchmarks estandarizados y de evaluacion subjetiva con oyentes: las metricas publicadas son simbolicas y autoreportadas sobre 11 piezas y 44 ventanas, una muestra pequena.
- Riesgo de alucinacion en sentido estricto no aplica, pero si el de "relleno": puede repetir motivos o caer en patrones genericos, mitigable con --w-template, --w-repeat y penalizaciones de salto.
- Restriccion de licencia: OpenRAIL-M en los pesos, con una clausula adicional que prohibe la destilacion competitiva. Para uso comercial conviene revisar LICENSE_WEIGHTS.md, ya que la licencia de codigo (Apache-2.0) y la de pesos (OpenRAIL-M + anexo) no son equivalentes.
- El repo figura con 0 descargas y 0 likes en la fecha de consulta y con un tamano declarado de 0.0 GB, lo que sugiere un proyecto con poca validacion externa; conviene reproducir el ejemplo de inferencia antes de integrarlo.
- Idioma de la documentacion: chino, con partes en ingles; no hay documentacion en castellano.

## Enlaces

- Hugging Face: https://huggingface.co/letri1412/TranceDropMelodyGenerator
- Licencia de pesos: https://huggingface.co/letri1412/TranceDropMelodyGenerator/blob/main/LICENSE_WEIGHTS.md
- GitHub: https://github.com/letri1412/TranceDropMelodyGenerator
- ModelScope: https://www.modelscope.cn/models/letri1412/TranceDropMelodyGenerator
- Otros enlaces (paper, blog, demo): no disponible
