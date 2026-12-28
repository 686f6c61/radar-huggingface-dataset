# MrFadiAi/qwen4-35b-a3b-16gb-recipe

## Resumen

Este repositorio no contiene pesos de un modelo propio, sino una receta de despliegue completa para ejecutar el modelo Qwen4-35B-A3B de Alibaba en una única GPU de 16 GB (clase RTX 40, probada en una RTX 4080 16 GB). La receta combina el modelo base (MoE de 35 000 millones de parámetros totales y unos 3 000 millones activos, con visión nativa y 1 048 576 tokens de contexto nativo), un pack cuantizado de la comunidad en formato `.basalt` a 3,0 bits por peso (26,56 GiB) que conserva la torre de visión, y el motor de inferencia Basalt-RTX40 forkeado bajo licencia MIT.

El valor del repositorio está en la configuración, las mediciones y las notas operativas: un único comando de servicio con KV en nvfp4, desbordamiento de KV a RAM fijada (`--kv-resident 20480`), borrador especulativo integrado (`dflash2`) y visión en modo dinámico que alcanza alrededor de 294 tokens por segundo de decodificación media en contexto de 1M con una mezcla de tareas (ensayo, código, lista y matemáticas). Todos los números se presentan con ficheros de resultados enlazados en `results/` y se midieron con el arnés oficial del fork.

Es relevante porque documenta un caso concreto de ingeniería de despliegue local: cómo llevar un MoE grande con contexto de un millón de tokens a hardware de consumo, qué parámetros son imprescindibles, cuánta VRAM y RAM se consumen (~15,3 GiB de VRAM y ~3,4 GiB de RAM como suelo) y qué riesgos operativos existen. El repositorio se creó y se actualizó el 28 de diciembre de 2026 y no registra descargas ni "likes" en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible para el modelo base; el repositorio no describe la arquitectura interna, solo indica que es MoE con visión nativa |
| Parametros totales | 35 000 millones (Qwen4-35B-A3B) |
| Parametros activos | aproximadamente 3 000 millones |
| Longitud de contexto | 1 048 576 tokens nativos (configuración principal); 262 144 tokens en la variante relajada |
| Tipos de cuantizacion | pack cuantizado a 3,000 bpw (bits por peso) en formato `.basalt`; KV en nvfp4; ruta de prefill W4A4 INT8 en el motor |
| Idiomas soportados | no disponible |
| Licencia | MIT para el repositorio y la receta; el modelo base Qwen4-35B-A3B es Apache 2.0 según el README; el motor Basalt-RTX40 es MIT |
| Formato de pesos | `.basalt` (pack cuantizado de la comunidad, `Qwen4-35B-A3B-STQ-3.000bpw-16GB.basalt`, 26,56 GiB) |

Especificaciones adicionales del despliegue:

| Parametro | Valor |
|---|---|
| Version del motor | Basalt-RTX40 fork v0.3.19 |
| Borrador especulativo | `dflash2`, integrado en el motor |
| Modo de vision | `dynamic` (valores válidos: `off`, `dynamic`, `cpu`, `<gpu#>`) |
| KV residency | 20 480 en RAM fijada (`--kv-resident 20480`) |
| Consumo de VRAM medido | ~15,3 GiB |
| Suelo de RAM en el arranque | ~3,4 GiB |
| Tiempo de carga | ~40-50 s |
| Hardware de referencia | RTX 4080 16 GB (Ada, sm_89) |
| Esfuerzo de razonamiento | `xhigh` |
| Puerto y proxy | 8080, con `--allowed-host` repetible para protección contra DNS rebinding |

## Arquitectura y entrenamiento

El repositorio no documenta el entrenamiento del modelo base. Según la receta, Qwen4-35B-A3B es un modelo de mezcla de expertos con 35 000 millones de parámetros totales y aproximadamente 3 000 millones activos por token, visión nativa y ventana de contexto nativa de 1 048 576 tokens, desarrollado por Alibaba bajo licencia Apache 2.0. No se ofrece información sobre número de tokens de entrenamiento, composición del dataset, uso de RLHF o DPO ni innovaciones de entrenamiento.

Lo que sí se describe en detalle es la pila de inferencia. El pack cuantizado de la comunidad (`Qwen4-35B-A3B-STQ-3.000bpw-16GB.basalt`, 26,56 GiB a 3,0 bpw, autor florian862-art en Hugging Face) preserva la torre de visión, lo que permite mantener capacidades multimodales tras la cuantización. El motor Basalt-RTX40 v0.3.19 aporta ajustes específicos para Ada y sm_89 (ruta de prefill W4A4 INT8 y caché adaptativa de expertos del borrador), que según las mediciones del autor explican un aumento del 12,5 % en decodificación de chat y del 7,2 % en lectura de prompt de 32K respecto a la versión v0.3.12, sin cambios en el pack. El borrador especulativo `dflash2` viene integrado en el motor. El KV se almacena en nvfp4 y, para contexto de 1M, se desborda a RAM fijada mediante `--kv-resident 20480`; sin ese parámetro, el pool de KV queda residente en VRAM, opción válida hasta 262K.

## Capacidades

- Generación de texto en modo chat, con esfuerzo de razonamiento configurable (`--reasoning-effort xhigh`).
- Comprensión de imágenes nativa a través de la torre de visión conservada en el pack cuantizado; probada de extremo a extremo a través de un proxy inverso con descripción correcta de formas, colores y texto incrustado en aproximadamente 1 s.
- Contexto de hasta 1 048 576 tokens con recuperación verificada en profundidad ("needle"): 3 de 3 aciertos en 27 066, 54 123 y 107 079 tokens de prompt.
- Decodificación especulativa mediante el borrador `dflash2` integrado en el motor.
- Decodificación estructurada: se mide la modalidad "structured/JSON" en los benchmarks (601,8 tok/s en v0.3.19).
- Razonamiento matemático y generación de código verificados dentro de la mezcla de sondeo a 1M (categorías code y math del Probe4).
- Servicio HTTP compatible con proxy inverso, con protección de DNS rebinding configurable por host.
- Multilingüismo: no disponible; el README no indica idiomas soportados.

## Casos de uso

- Análisis de repositorios y documentos muy extensos: con 1M de tokens de contexto y 3/3 aciertos en el test de aguja en profundidad, el modelo permite cargar bases de código o documentación completa en una sola petición sin troceado ni recuperación externa, y responder sobre fragmentos concretos.
- Asistentes de código en local con privacidad: la decodificación de código en el sondeo de 1M rinde 212,2 tok/s y la decodificación estructurada 601,8 tok/s, lo que permite generación de código y salida en JSON en una estación de trabajo con una sola RTX 4080, sin enviar código a servicios externos.
- Extracción de datos estructurados desde documentos escaneados: combinación de entrada de imagen (torre de visión) y salida JSON (601,8 tok/s) para tareas de facturas, formularios o informes en pipelines internos.
- Agentes de larga duración con memoria persistente: el desbordamiento de KV a RAM (`--kv-resident 20480`) mantiene sesiones largas dentro de 16 GB de VRAM, lo que encaja con flujos multi-paso que acumulan historial y resultados de herramientas.
- Análisis de documentación técnica y matemáticas: el sondeo a 1M mide 433,5 tok/s en la categoría de matemáticas y 161,8 tok/s en ensayo, adecuado para resolver problemas sobre documentación técnica extensa.
- Servidor local autoalojado para prototipado de producto: el repositorio incluye `examples/serve-1m.cmd`, `examples/basalt_swift_config.json`, `scripts/watchdog.vbs` (vigilancia con comprobación cada 5 minutos y relanzamiento) y `scripts/run_needle.py`, lo que permite dejarlo en producción doméstica con reinicio automático.
- Verificación de calidad en CID: `scripts/run_needle.py` y el arnés oficial del fork permiten re-ejecutar el test de aguja y los números de rendimiento tras cada actualización del motor, ya que los ajustes de motor (Ada/sm_89) pueden aportar mejoras sin cambiar el pack.

## Benchmarks y rendimiento

Mediciones del autor en la misma máquina (RTX 4080 16 GB, arnés oficial del fork, tres pasadas, medias en caliente) para la actualización de motor v0.3.12 → v0.3.19 con el mismo pack:

| Metrica | v0.3.12 | v0.3.19 | Variacion |
|---|---|---|---|
| Lectura de prompt 32K | 9 208,6 tok/s | 9 873,5 tok/s | +7,2 % |
| Decodificacion de chat | 240,2 ± 9,5 tok/s | 270,3 ± 15,5 tok/s | +12,5 % |
| Structured/JSON | 535,3 ± 8,2 tok/s | 601,8 ± 5,9 tok/s | +12,4 % |
| Decodificacion de prosa | 195,3 ± 5,3 tok/s | 220,8 ± 10,9 tok/s | +13,1 % |

Sondeo Probe4 con mezcla de chat a 1M de contexto (`results/probes/probe_stq_1m.json`):

| Categoria | Tok/s |
|---|---|
| Ensayo | 161,8 |
| Codigo | 212,2 |
| Lista | 370,6 |
| Matematicas | 433,5 |
| Media | 294,5 |

Otras mediciones:

| Prueba | Resultado |
|---|---|
| Test de aguja a 1M (27 066 / 54 123 / 107 079 tokens de prompt) | 3/3 encontrados |
| Vision de extremo a extremo por proxy inverso | descripcion correcta en ~1 s |
| Tiempo de carga | ~40-50 s |

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la informacion disponible.

Notas de operacion registradas por el autor: la versión v0.3.16 del motor se descartó tras medir cero ganancia con este pack; las mejoras de v0.3.18/19 sí se transfirieron. El vendor había declarado un +5,9 %, inferior al +12,5 % medido en esta configuración.

## Requisitos de hardware

- VRAM estimada: ~15,3 GiB en la configuración de 1M; el pack pesa 26,56 GiB en disco pero se sirve con desbordamiento de KV a RAM fijada.
- RAM: suelo de ~3,4 GiB; el motor tiene una autoprotección a partir de 2 GiB libres y finaliza si hay presión de memoria. El autor recomienda ~5 GiB de margen libre y evitar ejecutar compilaciones u otras tareas pesadas en la misma máquina.
- GPU recomendada: RTX 4080 16 GB (medido). La receta está orientada a GPU de clase RTX 40 (Ada, sm_89) con 16 GB de VRAM.
- Variante de menor exigencia: `--max-context 262144` sin `--kv-resident`, con el pool de KV completamente en VRAM.
- Otras GPU: no disponible; no se han publicado mediciones en A100, H100 ni modelos RTX de gama inferior.
- Opciones de despliegue: servidor Basalt-RTX40 (fork v0.3.19, `basalt.exe serve`), lanzador de ejemplo `examples/serve-1m.cmd`, configuración `examples/basalt_swift_config.json`, watchdog `scripts/watchdog.vbs`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: decodificación de chat de 270,3 tok/s (v0.3.19, contexto estándar) y media de 294,5 tok/s en el sondeo a 1M; lectura de prompt de 32K a 9 873,5 tok/s; procesamiento de una imagen en ~1 s.
- Requisitos adicionales: DLL de cuBLAS 13 (documentado como problema conocido en `docs/SETUP.md`); ejecución desacoplada con salida capturada, ya que los servidores en ventana de consola mueren con ella.
- Nota de plataforma: el procedimiento de puesta en marcha está escrito para Windows (`docs/SETUP.md`, `examples/serve-1m.cmd`, `scripts/watchdog.vbs`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (modelo base) | 35B totales / ~3B activos | 1M nativo | no disponible en esta ficha | Apache 2.0 (segun el README) | Alibaba; pack comunitario en HF |
| Qwen4-35B-A3B + receta 16 GB (este repositorio) | 35B totales / ~3B activos, pack a 3,0 bpw | 1 048 576 (o 262 144 en variante relajada) | 294,5 tok/s media a 1M; 270,3 tok/s chat; 3/3 aguja a 1M | Repositorio MIT; modelo Apache 2.0; motor MIT | Hugging Face + GitHub |
| Alternativas de 16 GB con contexto comparable | no disponible | no disponible | no disponible | no disponible | no disponible |
| Motores de inferencia local habituales (vLLM, llama.cpp, TGI) | no aplicable | no aplicable | no disponible para este pack | varía | amplia |

No se proporcionan comparaciones con otros modelos en la información disponible.

## Limitaciones y advertencias

- Naturaleza del repositorio: es una receta y un conjunto de mediciones, no un checkpoint del modelo; el pack cuantizado lo publica un tercero (florian862-art en HF) y el motor es un fork comunitario (FahadAlAlawi/basalt-RTX40), no un binario oficial de Alibaba.
- Contexto de 1M con memoria ajustada: el autor describe explícitamente el perfil de 1M como "RAM-tight" y relata cierres del motor durante una compilación pesada en la misma máquina; conviene mantener ~5 GiB de RAM libre o usar la variante de 262K.
- Autoprotección del motor: termina el proceso cuando quedan menos de 2 GiB de memoria libre, por lo que es necesario supervisión externa (el watchdog incluido).
- Riesgo de alucinación: no se documenta ninguna evaluación de tasas de alucinación ni de fidelidad fuera del test de aguja; el test de aguja mide recuperación de un dato literal, no razonamiento fiable sobre contexto largo.
- Sesgos: no hay información sobre sesgos demográficos, culturales o lingüísticos en la receta ni en el modelo base.
- Idiomas: no disponibles; no se indica la cobertura lingüística tras la cuantización.
- Licencias: la receta y el motor son MIT y el modelo base se declara Apache 2.0, pero el pack cuantizado tiene una licencia no especificada en la información disponible; conviene verificarla antes de uso comercial.
- Cuantización agresiva: el pack a 3,0 bpw puede degradar la calidad respecto a los pesos originales; el autor no publica comparación de calidad frente al modelo sin cuantizar.
- Ganancia de benchmark no extrapolable: el autor advierte que las afirmaciones dependen del pack y que hay que repetir las mediciones tras cada actualización de motor; una versión (v0.3.16) no produjo ninguna mejora.
- Errores de configuración conocidos: `--vision` exige un valor en v0.3.19 (la opción sin valor da error) y el acceso a través de proxy inverso requiere `--allowed-host` repetible para no activar la protección contra DNS rebinding.
- Plataforma: la guía de instalación está orientada a Windows y menciona la dependencia de la DLL de cuBLAS 13; no hay instrucciones para Linux ni macOS.
- Madurez del proyecto: 0 descargas y 0 "likes" en Hugging Face en el momento de la consulta, creado el 28 de diciembre de 2026, sin pipeline declarado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/MrFadiAi/qwen4-35b-a3b-16gb-recipe
- Repositorio GitHub del autor (mencionado como "this repo" y "Mirrors: GitHub" en la model card): no disponible la URL exacta en la información proporcionada
- Repositorio relacionado del autor, strata-sm89-sdraft (GitHub): https://github.com/MrFadiAi/strata-sm89-sdraft
- Repositorio relacionado, strata-sm89-sdraft (Hugging Face): https://huggingface.co/MrFadiAi/strata-sm89-sdraft
- Motor Basalt-RTX40: https://github.com/FahadAlAlawi/basalt-RTX40
- Pack cuantizado del modelo: publicado en Hugging Face por florian862-art (URL exacta no disponible en la información proporcionada)
- Guía de instalación: `docs/SETUP.md` (dentro del repositorio, sin URL absoluta en la información disponible)
- Ficheros de ejemplo en el repositorio: `examples/serve-1m.cmd`, `examples/basalt_swift_config.json`, `scripts/watchdog.vbs`, `scripts/run_needle.py`
- Resultados de medición en el repositorio: `results/basalt_upgrade/` y `results/probes/probe_stq_1m.json`
- Papers, blogs y demos adicionales: no disponibles en la información proporcionada
