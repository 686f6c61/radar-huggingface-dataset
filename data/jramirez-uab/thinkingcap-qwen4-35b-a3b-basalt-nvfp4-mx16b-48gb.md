# JRamirez-UAB/ThinkingCap-Qwen4-35B-A3B-Basalt-NVFP4-mx16b-48GB

## Resumen

ThinkingCap-Qwen4-35B-A3B-Basalt-NVFP4-mx16b-48GB es un pack cuantizado no oficial, publicado por el usuario JRamirez-UAB, del modelo bottlecapai/ThinkingCap-Qwen4-35B-A3B, un fine-tune Apache-2.0 de Qwen/Qwen4-35B-A3B. El objetivo del pack es empaquetar un modelo MoE de 35B parametros totales (3B activos) con vision y decodificacion especulativa en un unico archivo de 26,9 GiB que quepa, junto con la cache KV, en una GPU Blackwell de 48 GB, en concreto la RTX 5000. El autor lo usa en produccion desde el 9 de diciembre de 2026 para un agente local de administracion de sistemas Linux en espanol.

La innovacion del pack es la receta de cuantizacion mixta: los expertos enrutados van en NVFP4 salvo los de las capas 16-31, que se mantienen en MXFP8, mientras que las proyecciones densas y la cabeza van en INT8 y la hiper-conexion en FP8. Segun la ablacion del autor, esta seleccion de capas reduce el KLD frente al modelo BF16 de 0,0733 (todo NVFP4) a 0,0594, con un coste de tamano de 26,9 GiB frente a 22 GiB. El pack incluye un drafter DFlash2 embebido para decodificacion especulativa con MTP 8, pero no incluye la tabla n-gram PLE de 41 GB, que se sirve desde un repositorio companero.

El modelo esta pensado para sesiones de hasta 524.288 tokens con vision dinamica y KV en INT8, y se distribuye bajo licencia Apache-2.0 heredada del modelo base. Es un artefacto experimental, orientado a un caso de uso muy concreto (sysadmin con tool calling en espanol) y a un hardware muy concreto (Blackwell de 48 GB o mas), no un lanzamiento oficial de Qwen, BottleCap AI ni RadixArk.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con vision, hiper-conexiones, MTP y decodificacion especulativa DFlash2 |
| Parametros totales | 35B (modelo base) |
| Parametros activos | 3B (modelo base, MoE) |
| Longitud de contexto | 524.288 tokens por sesion |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), MXFP8 (expertos de capas 16-31), INT8 (proyecciones densas y cabeza), FP8 (hiper-conexion), KV INT8 |
| Idiomas soportados | Espanol (es), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Pack `.basalt` (28.904.408.350 bytes, 26,9 GiB); tabla PLE externa en BF16 |
| Libreria / runtime | Basalt 0.7.2 (solo Blackwell) con parche de tabla externa |
| Vision | Si, image-text-to-text con vision dinamica |
| Decodificacion especulativa | DFlash2 MTP 8 embebido |
| Tabla n-gram | No incluida; compartida via `service-ple` o `ple_file` (41 GB, repo companero) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parametros totales y 3B activos por token, al que BottleCap AI aplico un fine-tune ThinkingCap orientado a eficiencia de tokens (segun sus benchmarks, un 29 % menos de tokens de salida de media frente al modelo base, con la misma plantilla de chat y los mismos parametros de generacion). El pack anade capacidades de vision y un cabezal MTP con drafter DFlash2 (RadixArk/Qwen4-35B-A3B-Dflash2, Apache-2.0) para decodificacion especulativa.

El trabajo de JRamirez-UAB es exclusivamente de cuantizacion y empaquetado. Los expertos enrutados se cuantizan a NVFP4, con la excepcion de las capas 16-31, cuyos expertos se redondean una sola vez desde BF16 a MXFP8 porque la ablacion mostro que concentran la mayor parte del error de cuantizacion. Las proyecciones densas y la cabeza quedan en INT8 y la hiper-conexion en FP8. El autor no detalla el numero de tokens de entrenamiento ni la composicion del dataset del fine-tune original; lo que si indica es que sus trazas de calibracion incluyen conversaciones reales de sysadmin y agente en espanol, y que los numeros de calidad pueden diferir en otros dominios o idiomas.

La tabla PLE (n-gram) de 41 GB en BF16 se mantiene fuera del pack y se comparte entre todos los packs Qwen4 y motores de la maquina, servida mediante `service-ple` o el parametro `ple_file` de Basalt. El pack requiere un parche de Basalt 0.7.2 (`basalt-ple.diff`) para soportar la tabla externa, con un PR pendiente de subir a upstream.

## Capacidades

- Generacion de texto y razonamiento con modo thinking (etiquetas think en la plantilla del modelo base).
- Comprension de imagenes (pipeline image-text-to-text) con vision dinamica.
- Tool calling y function calling, orientado a agentes de linea de comandos (opencode).
- Razonamiento multi-paso para tareas de administracion de sistemas.
- Generacion de codigo y comandos de shell en contexto Linux.
- Capacidades multilingues limitadas a espanol e ingles, con foco declarado en espanol.
- Decodificacion especulativa MTP 8 mediante el drafter DFlash2 embebido.
- Sesiones largas de hasta 524.288 tokens con KV en INT8.
- Eficiencia de tokens mejorada por el fine-tune ThinkingCap (menos tokens de salida que el base).

## Casos de uso

- Agente local de administracion de sistemas Linux: el caso de uso declarado por el autor; el modelo gestiona conversaciones multi-turno con tool calling en opencode para diagnosticar y resolver incidencias en servidores, con contexto de hasta 524.288 tokens para arrastrar logs y estado del sistema.
- Asistencia en terminal para equipos de TI universitarios: consultas en espanol sobre configuracion, permisos, systemd, redes o paquetes, con el modelo ejecutandose en una unica GPU de 48 GB dentro de la infraestructura del departamento y sin enviar datos a la nube.
- Analisis de imagenes de pantalla o diagramas de infraestructura: la entrada image-text-to-text permite adjuntar capturas de paneles de monitorizacion o diagramas de red y pedir diagnosticos o pasos de remediacion.
- Generacion y revision de scripts de automatizacion: el modelo puede producir scripts de shell y unidades de sistema, y revisar los existentes, apoyandose en el modo thinking para razonar sobre dependencias y efectos secundarios.
- Documentacion tecnica interna en espanol: redaccion de runbooks y procedimientos a partir de transcripciones de incidencias o de logs largos, aprovechando la ventana de contexto extendida.
- Despliegue de bajo coste en hardware de una sola GPU: al caber en 26,9 GiB mas KV en una RTX 5000 de 48 GB, permite servir hasta 8 sesiones concurrentes en una estacion de trabajo, sin cluster ni GPUs de datacenter.
- Evaluacion de cuantizacion para otros equipos: el pack y su ablacion de capas sirven como referencia reproducible para quien quiera medir el impacto de NVFP4/MXFP8 en un MoE de 35B con vision.

## Benchmarks y rendimiento

Calidad de cuantizacion medida por el autor contra el modelo BF16 de referencia (417 conversaciones, 204.170 tokens de respuesta, top-256):

| Metrica | Valor |
|---|---|
| KLD media | 0,059447 ± 0,003215 |
| KLD mediana / p90 / p95 / p99 | 0,000337 / 0,138203 / 0,302488 / 0,980938 |
| Mismo token top-1 | 94,09 % |
| PPL cuantizado / PPL base | 1,2164 / 1,1760 (ratio 1,0343) |

Ablacion de capas en MXFP8 (misma receta, KLD media y tamano del pack):

| Pack | Capas MXFP8 | KLD | Tamano |
|---|---|---|---|
| NVFP4 en todo | — | 0,0733 | 22 GiB |
| Bloques g00-g32 | 0-7 / 8-15 / 16-23 / 24-31 / 32-39 | 0,0657-0,0695 | 24-30 GiB |
| mx8 | 8 bloques | 0,0697 | 25 GiB |
| mx16 | conjunto estilo 16-23 | 0,0638 | 27 GiB |
| mx16b (este pack) | 16-31 | 0,0594 | 26,9 GiB |
| mx24 | conjunto estilo 24-31 | 0,0557 | 30 GiB |
| mxall | todas | 0,0459 | 36 GiB |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para este pack ni para el modelo base. Los datos de velocidad del apartado 9 de la model card estan truncados en la informacion proporcionada, por lo que no se recogen cifras de throughput o latencia.

## Requisitos de hardware

- VRAM estimada: 26,9 GiB para el pack, mas cache KV en INT8 para 524.288 tokens por sesion y hasta 8 sesiones, mas la tabla PLE de 41 GB que se sirve aparte (proxy `service-ple` o `ple_file`).
- GPU probadas: NVIDIA RTX 5000 Blackwell 48 GB (produccion, desde 2026-12-09) y NVIDIA RTX PRO 6000 Blackwell Server 96 GB a 300 W (bench, 2026-12-10).
- No cabe en GPUs de menos de 48 GB: el pack mas la KV no entra.
- Solo arquitectura Blackwell; no hay soporte para Ampere, Ada ni anteriores.
- Software: Basalt 0.7.2 con el parche `basalt-ple.diff` de este repositorio, CUDA 13.2.
- Opciones de despliegue: motor Basalt (unico runtime soportado); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este pack.
- Latencia y throughput: no disponibles en la informacion proporcionada (la seccion de velocidad de la model card esta truncada).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThinkingCap-Qwen4-35B-A3B-Basalt-NVFP4-mx16b-48GB (este pack) | 35B totales, 3B activos | 524.288 | NVFP4 + MXFP8 + INT8, pack de 26,9 GiB | Apache-2.0 | Hugging Face, 0 descargas |
| bottlecapai/ThinkingCap-Qwen4-35B-A3B (base) | 35B totales, 3B activos | no disponible | BF16 | Apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (modelo original) | 35B totales, 3B activos | no disponible | BF16 y variantes oficiales | Apache-2.0 | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 (drafter) | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face |

La comparativa se limita a la familia Qwen4-35B-A3B porque la informacion proporcionada no incluye datos de modelos de otros fabricantes con los que contrastar rendimiento. No hay cifras de benchmarks comparables entre estas variantes mas alla del KLD y la perplejidad frente al BF16.

## Limitaciones y advertencias

- Pack experimental y no oficial: no es un lanzamiento de Qwen, BottleCap AI ni RadixArk; el autor lo marca explicitamente como EXPERIMENTAL.
- Solo funciona en GPUs Blackwell y con el motor Basalt 0.7.2 mas un parche no integrado en upstream; el soporte depende de un unico mantenedor.
- La tabla PLE de 41 GB no esta incluida y debe servirse aparte; sin ella el pack no funciona segun lo descrito.
- La calibracion se hizo con conversaciones de sysadmin en espanol; la calidad en otros dominios o idiomas puede degradarse y no esta medida.
- Riesgo de alucinacion inherente al modelo base, agravado en tareas de administracion de sistemas donde un comando incorrecto puede tener efectos destructivos; requiere supervision humana.
- KLD media de 0,0594 y un 5,9 % de posiciones que no conservan el token top-1 frente al BF16; la cola p99 llega a 0,98, lo que indica divergencias puntuales importantes.
- Licencia Apache-2.0 heredada, permite uso comercial, pero el autor no ofrece garantias y el modelo base arrastra los sesgos de sus datos de entrenamiento, no documentados en esta ficha.
- Idiomas limitados a espanol e ingles; el resto de idiomas no esta soportado de forma declarada.
- Cero descargas y cero likes en el momento de la consulta: no hay validacion independiente de los resultados del autor.

## Enlaces

- Pack en Hugging Face: https://huggingface.co/JRamirez-UAB/ThinkingCap-Qwen4-35B-A3B-Basalt-NVFP4-mx16b-48GB
- Modelo base del pack: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Repositorio de la tabla PLE: https://huggingface.co/datasets/JRamirez-UAB/Qwen4-35B-A3B-PLE-BF16
- Motor Basalt: https://github.com/jesdga95/basalt
