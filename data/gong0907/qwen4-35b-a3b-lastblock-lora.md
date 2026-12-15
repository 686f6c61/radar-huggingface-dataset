# gong0907/Qwen4-35B-A3B-LastBlock-LoRA

## Resumen

`gong0907/Qwen4-35B-A3B-LastBlock-LoRA` es un adaptador LoRA experimental publicado sobre el modelo base `Qwen/Qwen4-35B-A3B` (arquitectura MoE de 35.000 millones de parámetros totales y 3.000 millones activos, segun la nomenclatura del modelo base; el autor no detalla las cifras en la ficha). El adaptador entrena exclusivamente las proyecciones K y V de la capa de atencion del ultimo bloque decodificador (capa 39), con rango 8, alpha 16 y 40.960 parametros entrenables, mientras que las 39 capas anteriores y la cabeza de salida permanecen congeladas.

El objetivo declarado es un estudio reproducible de adaptacion de backbone centrado en el comportamiento de formato en generacion de tablas JSON, no una mejora de capacidad general. Sobre 64 tareas de validacion de tablas, el adaptador eleva la parseabilidad JSON de 58/64 a 64/64, pero la exactitud completa del objeto JSON se mantiene en 4/64 y la exactitud en 32 preguntas de matematicas baja de 23/32 a 22/32. El autor lo presenta explicitamente como un experimento de investigacion, no como un modelo para produccion.

Su relevancia es metodologica: documenta un flujo de entrenamiento de solo la ultima capa sobre una MetaX C550 de 64 GB mediante estados de prefijo congelados, con codigo, datos y salidas de evaluacion publicados para su reproduccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre modelo base MoE Qwen4-35B-A3B; objetivo: `decoder.layers.39.self_attn.k_proj` y `v_proj` |
| Parametros totales | 40.960 parametros entrenables en el adaptador (el modelo base no se incluye en el repositorio) |
| Parametros activos | No disponible para el adaptador; el modelo base se denomina 35B-A3B |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (entrenamiento e inferencia de referencia en BF16) |
| Idiomas soportados | Chino (`zh`) segun la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre la capa decodificadora 39 del modelo base, concretamente sobre las proyecciones `k_proj` y `v_proj` de la atencion, con LoRA de rango 8, alpha 16 y dropout 0. El resto de la red (capas 0 a 38, mezclador hyper-connection y cabeza de salida) queda congelado. El entrenamiento se realizo en una unica MetaX C550 de 64 GB, en BF16, con AdamW, tasa de aprendizaje 0,00005, clipping 1,0, semilla 731224 y 2 epocas, seleccionando la epoca 2 por NLL de validacion. La NLL nativa de validacion paso de 0,105135 a 0,098657 y los aciertos de token de validacion de 2845 a 2855 sobre 2966.

El conjunto de entrenamiento son 101 ejemplos de tabla recalculados por completo, con 5.365 tokens supervisados, procedentes de los datasets `gong0907/StructTrace-Replay-218` y `gong0907/StructTrace-LastBlock-States`. La innovacion tecnica del estudio es el flujo de entrenamiento en una sola GPU: el motor BF16 del fabricante extrae estados de prefijo congelados justo antes de la ultima capa decodificadora (materializando antes la inyeccion de hyper-connection retardada), y un proceso nativo de Transformers carga solo la ultima capa, el mezclador y la cabeza de salida para recalcular el contexto de atencion y propagar gradientes a traves de operaciones MoE y de mezcla congeladas hasta el LoRA de K/V. El autor advierte de que los kernels nativos y los del fabricante difieren numericamente (coseno medio en torno a 0,9998 en tres sondas, minimo aproximado de 0,982 en algunos estados de token), por lo que no se afirma equivalencia bit a bit.

## Capacidades

- Generacion de texto en chino con el modelo base Qwen4-35B-A3B.
- Generacion de objetos JSON estructurados para tareas de tabla: el adaptador mejora la parseabilidad JSON de 58/64 a 64/64 en el conjunto de validacion del estudio.
- Extraccion de respuestas en formato de objeto JSON en problemas de matematicas (23/32 en el brazo base frente a 22/32 con el adaptador).
- Soporte de tool calling / function calling: no disponible (no evaluado en el estudio).
- Soporte de agentes y razonamiento multi-paso: no establecido; el autor indica explicitamente que el comportamiento en contexto largo y agentes no fue evaluado.
- Capacidades multilingues: solo chino declarado.
- Capacidad especial: el adaptador esta pensado para estudiar el efecto del ajuste de la ultima capa en el comportamiento de formato; no anade capacidades nuevas al modelo base.

## Casos de uso

- Estudio de adaptacion de backbone: reproducir el flujo de entrenamiento de solo la ultima capa con estados de prefijo congelados en una GPU de 64 GB, usando el codigo y los datos publicados, para comparar el efecto de distintas ubicaciones de parametros entrenables.
- Investigacion sobre comportamiento de formato en JSON: analizar por que un ajuste de 40.960 parametros en K/V del ultimo bloque mejora la parseabilidad JSON (58/64 a 64/64) sin mejorar la exactitud del objeto completo (4/64), como base para disenos de regularizacion o datos.
- Validacion de tuberias de evaluacion tipada: reutilizar el criterio de comparacion JSON canonico con tipos preservados (sin la conversion implicita entre booleanos e enteros de Python) en benchmarks propios de generacion estructurada.
- Pruebas de compatibilidad PEFT y vLLM: verificar la carga del adaptador con `PeftModel.from_pretrained` (Transformers 5.27.1, PEFT 0.22.0) y la integracion del incremento K/V escalado en vLLM tras empaquetar las proyecciones QKV.
- Docencia y formacion tecnica: ilustrar el coste y los limites de entrenar solo la ultima capa frente a entrenar capas mas tempranas, que exigirian recalcular el prefijo correspondiente.
- Analisis de divergencia numerica entre kernels: usar los datos de `compatibility.json` y las sondas de coseno para estudiar diferencias entre motores de inferencia nativos y del fabricante.

## Benchmarks y rendimiento

Resultados publicados en la model card (generacion emparejada, decodificacion greedy, semilla 1412, razonamiento desactivado, maximo 512 tokens de salida):

| Brazo | Tabla exacta | Tabla JSON parseable | Matematica extraida | Matematica truncada |
|---|---:|---:|---:|---:|
| Base | 4/64 | 58/64 | 23/32 | 2 |
| Adaptador (backbone) | 4/64 | 64/64 | 22/32 | 0 |

La exactitud estricta del objeto completo en matematicas es 0/32 en ambos brazos. La exactitud de tabla comprueba el objeto JSON completo, conservando tipos primitivos y orden de arrays, ignorando el orden de claves de objeto y los espacios en blanco; las claves duplicadas y las constantes no finitas se consideran fallos. El autor advierte de que los mismos datos de validacion se usaron para seleccionar pesos, por lo que no es una prueba ciega.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base Qwen4-35B-A3B en BF16 o cuantizado y no se documenta en la ficha.
- GPU recomendadas: no disponible para inferencia. Para entrenamiento del adaptador se uso 1 x MetaX C550 de 64 GB.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: PEFT (`PeftModel.from_pretrained`) sobre el modelo base ya cargado, con Transformers 5.27.1 y PEFT 0.22.0; vLLM del fabricante para generacion completa, anadiendo el incremento K/V escalado tras empaquetar las proyecciones QKV.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El adaptador no es directamente comparable con modelos completos por su naturaleza (40.960 parametros entrenables sobre un modelo base de 35B-A3B) y el autor no publica comparaciones con otros adaptadores o modelos.

| Modelo | Parametros entrenables | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-LastBlock-LoRA | 40.960 (LoRA r=8 sobre K/V de capa 39) | No disponible | Apache 2.0 | Hugging Face, ModelScope |
| Alternativas | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No es una mejora de capacidad general: la exactitud completa en tablas se mantiene en 4/64 y la de matematicas baja de 23/32 a 22/32; el autor lo declara explicitamente.
- La validacion se uso para seleccionar pesos, por lo que los resultados no constituyen una evaluacion ciega.
- La exactitud estricta del objeto completo en matematicas es 0/32 en ambos brazos.
- Los datos de entrenamiento (101 IDs) ya se habian usado en un experimento previo de cabeza de salida; no son datos fuente nuevos.
- Las perdidas son teacher-forced y no deben interpretarse como tasas de tareas resueltas.
- Solo se declara soporte de chino; el comportamiento en otros idiomas no esta documentado.
- No se evaluaron razonamiento amplio, contexto largo ni comportamiento de agentes.
- Diferencias numericas entre kernels nativos y del fabricante (coseno minimo aproximado de 0,982 en algunos estados de token); no se reclama equivalencia bit a bit.
- El adaptador no contiene pesos del modelo base: requiere cargar Qwen4-35B-A3B en la revision original.
- La prueba PEFT valida la carga y el calculo numerico de las dos proyecciones, pero no ejecuta la generacion completa con Transformers nativos; debe reverificarse en la ruta de despliegue propia.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible.
- Uso comercial: la licencia Apache 2.0 lo permite, pero el autor desaconseja tratarlo como un modelo de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gong0907/Qwen4-35B-A3B-LastBlock-LoRA
- Modelo en ModelScope: https://modelscope.cn/models/gongfan990/Qwen4-35B-A3B-LastBlock-LoRA
- Repositorio de estudio y reproduccion: https://github.com/VanGong1999/Qwen4-RepairLab/tree/main/studies/backbone
- Dataset de estados de prefijo congelados: https://huggingface.co/datasets/gong0907/StructTrace-LastBlock-States
- Dataset de entrenamiento: https://huggingface.co/datasets/gong0907/StructTrace-Replay-218
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
