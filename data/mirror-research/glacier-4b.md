# mirror-research/Glacier-4B

## Resumen

Glacier 4B es un adaptador LoRA sobre el modelo fundacional OS-Atlas-Pro-4B (4.146.868.224 parametros, congelados) desarrollado por Mirror Research. Resuelve un problema concreto de automatizacion movil: dado un objetivo de alto nivel, una captura de pantalla y el historial de acciones previas, predice la siguiente accion sobre Android, especificando la operacion (`CLICK`, `TYPE`, `OPEN_APP`), las coordenadas o elementos sobre los que actuar y los argumentos exactos. El adaptador anade 3.145.728 parametros entrenables (rango 8, alpha 16, dropout 0,05) sobre las proyecciones de atencion y MLP de las capas de lenguaje 24 a 31.

El lanzamiento es relevante porque mejora en +10,7 puntos la precision de operacion, +12,9 la de grounding de clic y +12,0 la de accion exacta respecto a la misma base congelada en el conjunto de evaluacion MDI-150 (150 estados grabados de trayectorias AndroidControl). Ademas, la licencia Apache 2.0 y el hecho de que no requiera profesor externo ni planificador en inferencia lo hacen desplegable en entornos propios.

El modelo se publica como adaptador PEFT unicamente (el repositorio ocupa 0.0 GB), por lo que la base debe descargarse por separado desde una revision fijada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje) con base congelada OS-Atlas-Pro-4B + adaptador LoRA (PEFT) sobre proyecciones de atencion y MLP de las capas de lenguaje 24-31 |
| Parametros totales | 4.146.868.224 en la base congelada + 3.145.728 entrenables en el adaptador |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NF4 (configuracion medida y recomendada en CUDA); BF16 en Apple Silicon o CPU; Q4_K_M aparece en la evaluacion comparativa de Qwen, no del propio modelo |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT; la base se descarga aparte) |

## Arquitectura y entrenamiento

Glacier 4B mantiene congelada la base multimodal OS-Copilot/OS-Atlas-Pro-4B en la revision `06b790b907d82f29bb317ba889e6888805953036` y aplica un adaptador LoRA de rango 8, alpha 16 y dropout 0,05 sobre las proyecciones de atencion y MLP de las capas de lenguaje 24 a 31, con 3.145.728 parametros entrenables. La entrada es una tupla de (objetivo, captura de pantalla, historial observable) y la salida es la accion siguiente con operacion, coordenadas y argumentos. El pipeline es `image-text-to-text` y no requiere profesor externo ni planificador en inferencia.

El checkpoint publicado (DPO652) es una continuacion conservadora de optimizacion de preferencias offline sobre un adaptador supervisado anterior. Se entrenó con 218 pares de preferencia distintos y 652 exposiciones de pares, mas 163 exposiciones de retencion ordinaria, con fuentes principales de AndroidControl (126 pares distintos, 377 exposiciones) y de mundos ejecutables propios (92 pares, 275 exposiciones). El objetivo combina preferencia con referencia congelada y ancla supervisada: learning rate 2e-6, beta 0,1, peso del ancla SFT 0,25, 163 pasos de optimizador y 4.202 segundos de entrenamiento medido. Se verificaron gradientes finitos y paridad tras recarga. La card documenta 52 experimentos sobre qué sube y baja la precision en Android; las ejecuciones de entrenamiento posteriores no forman parte del lanzamiento.

## Capacidades

- Prediccion de la siguiente accion de interfaz en Android a partir de objetivo, captura de pantalla e historial observable.
- Clasificacion de operacion entre `CLICK`, `TYPE` y `OPEN_APP`.
- Grounding de punto sobre la pantalla para acciones de clic (coordenadas o elemento objetivo).
- Generacion de argumentos exactos para acciones de escritura y apertura de aplicaciones.
- Razonamiento en multiples pasos encadenando el historial de acciones previas dentro de una trayectoria.
- Uso como agente GUI movil sin planificador ni modelo profesor adicional.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Automatizacion de pruebas de interfaz en Android: el modelo predice la siguiente accion dado el estado de pantalla y el historial, lo que permite generar trayectorias de prueba sobre builds reales o emuladores y comparar la accion esperada con la ejecutada.
- Agentes moviles para tareas repetitivas: integrado en un bucle observacion-accion, define operandos y argumentos exactos sobre la pantalla activa sin necesitar interpretacion humana del estado.
- Asistencia a usuarios con diversidad funcional: dado un objetivo expresado en lenguaje natural y el contexto visual actual, propone la accion concreta (`CLICK`, `TYPE`, `OPEN_APP`) y sus argumentos.
- Migracion y documentacion de flujos: al ejecutar trayectorias sobre una aplicacion se pueden registrar secuencias reproducibles de operaciones para documentar guias paso a paso.
- Investigacion en agentes GUI: con MDI-150 como punto de partida reproducible, permite comparar variantes de adaptadores, tecnicas de preferencia y protocolos de evaluacion (exact action, point grounding, operation accuracy).
- Monitorizacion y verificacion de grounding: el modelo puntua el acierto de localizacion de elemento sobre pantallas reales, util en pipelines de validacion de interfaces antes de publicar una release.
- Prototipado en equipos sin GPU de datacenter: en NF4 sobre CUDA, o en BF16 sobre Apple Silicon o CPU (~9 GB libres), se puede ejecutar la inferencia completa sin infraestructura dedicada.

## Benchmarks y rendimiento

Resultados declarados por el autor (MDI-150, 150 estados grabados de trayectorias AndroidControl TRAIN; 70 CLICK, 40 TYPE, 40 OPEN_APP). Los datos provienen del model-index y de la tabla de la model card; ground truth de accion completa con tolerancia congelada de punto o payload exacto. No son tasas de exito autonomo de tarea.

| Modelo | Operacion | Point grounding | Exact full action | Mediana en host |
|---|---:|---:|---:|---:|
| **Glacier 4B** | 137/150 (91,33%) | 48/70 (68,57%) | 107/150 (71,33%) | 4457,7 ms |
| GUI-Owl 1.5 2B Instruct | 131/150 (87,33%) | 48/70 (68,57%) | 100/150 (66,67%) | 3188,7 ms |
| OS-Atlas-Pro-4B | 121/150 (80,67%) | 39/70 (55,71%) | 89/150 (59,33%) | 3521,6 ms |
| Laya-Android | 92/150 (61,33%) | 26/70 (37,14%) | No soporta generacion de accion completa | 63,2 ms |
| Qwen3-VL-4B-Instruct Q4_K_M | 8/150 (5,33%) | 0/70 | 7/150 (4,67%) | 2167,9 ms |

Notas del autor sobre la comparativa: Qwen genero 135 salidas con formato invalido bajo el protocolo congelado y no debe interpretarse como una clasificacion amplia de capacidades; Laya usa entradas reales de accesibilidad, no capturas de pantalla, y no puede generar payloads arbitrarios de `TYPE`/`OPEN_APP`; InternVL2 no completo y queda excluido; los tiempos de host no son latencia de telefono; Atlas y Glacier usan NF4 en lenguaje y BF16 en vision, GUI-Owl nativo en BF16.

Resultados adicionales del autor:
- Sobre un holdout separado de 120 estados para el checkpoint publicado: 92/120 de operacion, 19/34 de grounding y 73/120 de accion exacta. Son estados independientes, no el test oficial completo.
- Sobre 160 pasos retenidos, el autor midio OS-Atlas-Pro-4B en 52,5% de operacion frente al 84,69% reportado por el fabricante; los protocolos difieren (variante de modelo, split, nivel de objetivo y scorer), asi que no es una reejecucion equivalente.
- El adaptador anterior (pre-DPO) obtuvo 112/160 de operacion, 57/88 de grounding y 86/160 de accion exacta sobre un subset distinto de 160 pasos derivado de la validacion oficial (25 trayectorias), frente a 84/160, 40/88 y 59/160 de la base. No son resultados del checkpoint publicado.

## Requisitos de hardware

- Inferencia en NF4 sobre NVIDIA CUDA: configuracion medida y mas rapida segun el autor.
- Sin GPU NVIDIA: el codigo cae a BF16 en Apple Silicon o CPU, con aproximadamente 9 GB de memoria libre y mas lentitud.
- GPU recomendadas: no disponibles de forma especifica; la base tiene 4.146.868.224 parametros y el adaptador 3.145.728 parametros.
- Cabe en GPU de consumo: no disponible el dato concreto de VRAM y modelo de tarjeta.
- Despliegue: el autor indica inferencia con el repo `mirror-research/glacier` (`inference: false` en la metadata de la model card; la base se descarga por separado desde la revision fijada). Soporte con vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia medida en host (no en telefono): mediana de 4457,7 ms para Glacier 4B en MDI-150, frente a 3521,6 ms de la base OS-Atlas-Pro-4B, 3188,7 ms de GUI-Owl 1.5 2B, 63,2 ms de Laya-Android y 2167,9 ms de Qwen3-VL-4B Q4_K_M.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MDI-150 (operacion / grounding / accion exacta) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Glacier 4B | 4,15B base congelada + 3,15M adaptador | no disponible | 91,33% / 68,57% / 71,33% | Apache 2.0 | Hugging Face (adaptador PEFT) |
| GUI-Owl 1.5 2B Instruct | no disponible (2B segun nombre) | no disponible | 87,33% / 68,57% / 66,67% | no disponible en la informacion | Referencia en la tabla del autor |
| OS-Atlas-Pro-4B | 4.146.868.224 | no disponible | 80,67% / 55,71% / 59,33% | no disponible en la informacion | Hugging Face (OS-Copilot/OS-Atlas-Pro-4B) |
| Laya-Android | no disponible | no disponible | 61,33% / 37,14% / no soporta accion completa | no disponible | Usa accesibilidad en lugar de capturas |

## Limitaciones y advertencias

- MDI-150 es un subconjunto congelado de 150 estados procedentes de trayectorias TRAIN de AndroidControl, no el test oficial; los resultados no son tasas de exito autonomo de tarea.
- El autor detecto solapamiento heuristico de similitud visual en 5/150 estados; el solapamiento con el preentrenamiento de la base es desconocido.
- El repositorio publicado contiene solo el adaptador; es necesario descargar la base `OS-Copilot/OS-Atlas-Pro-4B` en la revision `06b790b907d82f29bb317ba889e6888805953036`. Una revision distinta invalida la reproducibilidad de los numeros publicados.
- El checkpoint DPO652 se entreno con 218 pares y 163 pasos; el autor lo describe como una continuacion conservadora, con fuentes limitadas (AndroidControl y mundos ejecutables propios).
- Las ejecuciones de entrenamiento posteriores al lanzamiento no estan incluidas; los resultados del adaptador previo (pre-DPO) no corresponden al checkpoint publicado.
- Las latencias de la tabla son medidas en host, no en telefono; no deben extrapolarse a produccion movil.
- La comparativa con Qwen3-VL-4B Q4_K_M se ve afectada por 135 salidas con formato invalido bajo el protocolo congelado; la cifra no debe leerse como una clasificacion general de capacidades del modelo.
- Laya-Android emplea entradas de accesibilidad en lugar de capturas y no genera payloads arbitrarios; la comparacion no es homogenea en entradas.
- Los resultados de OS-Atlas en la tabla del autor (52,5%) y los publicados por el fabricante (84,69%) no son comparables directamente por diferencias de protocolo.
- No hay informacion publicada sobre sesgos, idiomas soportados ni longitud de contexto maxima en esta ficha.
- Aunque la licencia del adaptador es Apache 2.0, no se dispone de confirmacion sobre la licencia de la base subyacente en la informacion consultada; conviene verificarla antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/mirror-research/Glacier-4B
- Codigo: https://github.com/mirror-research/glacier
- Dataset MDI-150: https://huggingface.co/datasets/mirror-research/MDI-150
- Releases: https://github.com/mirror-research/glacier/releases
- Informe tecnico (Parte I): https://github.com/mirror-research/glacier/blob/main/docs/Glacier-Technical-Report-Part-I.pdf
- Modelo base: https://huggingface.co/OS-Copilot/OS-Atlas-Pro-4B
- Referencia arXiv asociada a la etiqueta del modelo: arxiv:2410.23218
