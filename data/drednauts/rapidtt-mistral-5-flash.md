# Drednauts/rapidtt-mistral-5-flash

## Resumen

rapidtt-mistral-5-flash es una conversión de los pesos de `mistralai/NemoChonk-Flash-422B-A24B-Preview` (revision `5941d164b2d55751022d52304750b9878eafac29`) al formato propietario del motor de inferencia **RapidTT**, desarrollado por Drednauts Engineering para aceleradores Tenstorrent Blackhole. No es un modelo nuevo: es el mismo modelo base (422B parámetros totales, 24B activos) cuantizado y reordenado para que únicamente RapidTT pueda leerlo; otros motores como vLLM, llama.cpp o TensorRT-LLM no son compatibles.

La relevancia de esta ficha es acotada pero significativa: demuestra que la familia Mistral 5 se está llevando a hardware no-GPU (Tenstorrent Blackhole P150A) mediante un runner propio, con dos niveles de cuantización (`compact` y `standard`) y despliegue distribuido en dos hosts con dos tarjetas cada uno (4 tarjetas en total). El proyecto está en estado alfa (`RapidTT v0.1.0-alpha.1`), el formato de ficheros puede cambiar sin aviso y solo se ha validado en una configuración de máquina concreta.

El repo ocupa 321,3 GB; con dos hosts, cada uno descarga 106,9 GB para `compact` o 136,5 GB para `standard`. La licencia base es la **Mistral 5 Ecosystem Open-Weight License**, una MIT modificada con condiciones comerciales para empresas de Model as a Service o con ingresos superiores a 1.000 millones de dólares en 12 meses.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base NemoChonk-Flash-422B-A24B-Preview) con atención lineal en parte de las capas; cuantizada y reordenada para RapidTT |
| Parametros totales | 422B (según nombre del modelo base) |
| Parametros activos | 24B (según nombre del modelo base) |
| Longitud de contexto | no disponible (se menciona una lectura de 16k tokens en las pruebas de velocidad) |
| Tipos de cuantizacion | `standard`: expertos en 4 bits oficiales reordenados; q, k, v, z de atención lineal en 4 bits; resto de matrices grandes en 8 bits (block floating point). `compact`: primera matriz (`up`) de cada experto en 2 bits, `down` en 4 bits oficiales; atención lineal q, k, v, z, experto compartido, FFN denso y cabeza de salida en 4 bits; encoder de imagen (`vision-5/`) en 8 bits con algunas matrices redondeadas a 5 bits efectivos |
| Idiomas soportados | no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (`license: other`) |
| Formato de pesos | formato propietario RapidTT (solo legible por RapidTT; no compatible con safetensors estándar, GGUF ni otros) |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base `mistralai/NemoChonk-Flash-422B-A24B-Preview`: un transformer de tipo Mixture of Experts con 422B parámetros totales y 24B activos por token, que además incorpora atención lineal (los tensores q, k, v y z son tratados explícitamente en el proceso de cuantización) y un encoder de imagen (`vision-5/`). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni la existencia de fases de RLHF o DPO en la información proporcionada.

La innovación técnica de esta publicación no está en el entrenamiento sino en el proceso de conversión: el autor cuantiza y reordena los pesos para que encajen en el formato de RapidTT sobre Tenstorrent Blackhole. El nivel `standard` mantiene 4 bits en expertos (valores oficiales) y 8 bits en el resto de matrices grandes, con un KL de 0,0093 y un 95,8% de *first choice* frente a los pesos oficiales sin redondear. El nivel `compact` baja la matriz `up` de cada experto a 2 bits y repercute en mayor degradación (KL 0,1971, *first choice* 86,7%); las matrices nuevas de 4 bits se ajustaron con 8.192 filas de documentos y código del proyecto. `compact` se publicó ajustado a textos externos al código fuente de RapidTT, por lo que la reconversión propia puede diferir ligeramente. Además, los expertos se reparten entre dos hosts (`--host 0` y `--host 1`).

## Capacidades

- Generación de texto multi-turno con ventanas de al menos 16k tokens según las pruebas de lectura documentadas.
- Razonamiento y generación de código, heredados del modelo base (el ajuste de `compact` usa documentos y código del proyecto).
- Capacidades de visión a través del encoder de imagen (`vision-5/`), recuantizado a 8 bits.
- Procesamiento distribuido multi-host: el modelo se divide entre dos máquinas con dos tarjetas cada una.
- Cuantización selectiva por matriz (2/4/8 bits) controlada por nivel (`compact` o `standard`).
- Uso offline tras la descarga: no requiere conversión ni el release oficial del modelo base.
- No se documenta en la información proporcionada soporte explícito de tool calling, function calling, agentes, modo de razonamiento con etiquetas think ni audio.

## Casos de uso

- Despliegue de inferencia sobre Tenstorrent Blackhole P150A: cuando el objetivo es servir un modelo MoE de 422B/24B activos en aceleradores no-GPU, RapidTT es actualmente la única vía; los pesos solo funcionan con este motor.
- Servicio de chat con concurrencia moderada: el nivel `compact` entrega 552 tok/s agregados con 8 usuarios simultáneos en 2 hosts × 2 tarjetas, lo que permite atender picos de peticiones cortas con latencia por usuario aceptable.
- Generación de respuestas largas de un solo usuario: con `compact` se obtienen 155 tok/s (127 tok/s en `standard`), adecuado para resúmenes extensos o generación de documentos secuenciales.
- Ingesta de documentos de hasta 16k tokens: la velocidad de lectura de 16k tokens es de 7.711 tok/s en `compact` y 6.904 tok/s en `standard`, útil para pipelines de pregunta-respuesta sobre contexto largo.
- Flujos con entrada de imagen: el encoder `vision-5/` a 8 bits (algunas matrices a 5 bits efectivos) permite analizar capturas o documentos escaneados combinados con texto, dentro de las limitaciones de la cuantización.
- Evaluación de hardware alternativo para IA open source: investigadores que quieran comparar tenstorrent frente a GPU pueden usar la tabla de velocidad y la métrica KL como referencia reproducible en la configuración documentada.
- Experimentación interna de cuantización: `compact` está ajustado a 8.192 filas de documentos y código del proyecto, y el autor advierte de que una reconversión propia varía; sirve como base para estudiar degradación 2-bit frente a 4-bit en un MoE grande.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K y similares) en la información disponible. Los únicos números de calidad y rendimiento son del autor y comparan los pesos cuantizados con los oficiales sin redondear y la velocidad en la máquina de pruebas.

Calidad relativa frente a los pesos oficiales sin redondear:

| Nivel | GB por host | KL | First choice |
|---|---:|---:|---:|
| `compact` | 106.9 | 0.1971 | 86.7% |
| `standard` | 136.5 | 0.0093 | 95.8% |

Velocidad medida el 2026-12-26 en Blackhole P150A, 2 hosts × 2 tarjetas, Ryzen 5 7600X y 128 GB de RAM por host, PCIe Gen5 x16 y Gen4 x4, enlace de 800 Gb/s:

| Configuración | Nivel | 1 persona (tok/s) | 8 personas (tok/s) | Lectura 16k tokens (tok/s) |
|---|---|---:|---:|---:|
| 2 × 2 | `compact` | 155 | 552 | 7.711 |
| 2 × 2 | `standard` | 127 | 281 | 6.904 |

Estos valores no se han medido en otras máquinas.

## Requisitos de hardware

- Memoria: no hay cifra de VRAM explícita; el autor indica 106,9 GB por host para `compact` y 136,5 GB por host para `standard` en una configuración de dos hosts, y señala RAM de 128 GB por host en la máquina de pruebas.
- Aceleradores: Tenstorrent Blackhole P150A, dos tarjetas por host, dos hosts (cuatro tarjetas en total). Es la única configuración soportada documentada; "runs on four cards of two hosts only".
- No cabe en GPU de consumo: el formato es propietario de RapidTT y el despliegue exige hardware Tenstorrent.
- Opciones de despliegue: únicamente RapidTT (`v0.1.0-alpha.1` o superior), con `bin/rapidtt get`, `bin/rapidtt setup --hosts localhost,you@host2` y `bin/rapidtt serve`. No hay soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 155 tok/s (1 usuario) y 552 tok/s (8 usuarios) en `compact`; 127 y 281 tok/s respectivamente en `standard`; lectura de 16k tokens a 7.711 y 6.904 tok/s. Son mediciones del autor en una sola máquina.
- Red e interconexión: dos PCs unidos por enlaces de 800 Gb/s; cada host se comunica por PCIe Gen5 x16 y Gen4 x4.
- Almacenamiento: repo de 321,3 GB; la descarga incremental evita redundancias entre niveles. `compact` sin `standard` deja un hueco en el fichero correspondiente a la matriz `up` de 4 bits oficial.

## Comparativa con modelos similares

| Modelo | Parametros / activos | Contexto | Hardware objetivo | Motor | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Drednauts/rapidtt-mistral-5-flash | 422B / 24B (base) | no disponible (prueba a 16k) | Tenstorrent Blackhole (4 tarjetas, 2 hosts) | RapidTT (solo) | Mistral 5 Ecosystem Open-Weight | HF, 0 descargas, 0 likes |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422B / 24B | no disponible | Según el release oficial | Según el release oficial | Mistral 5 Ecosystem Open-Weight | HF (modelo base) |
| Otros modelos MoE abiertos de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Como referencia contextual, el único comparable directo documentado es el propio modelo base oficial, del que esta publicación es una cuantización reordenada; el resto de alternativas equivalentes en el ecosistema Mistral 5 o en el mismo rango de parámetros no aparece en la búsqueda web proporcionada.

## Limitaciones y advertencias

- Estado alfa: `RapidTT v0.1.0-alpha.1`, con formato de ficheros cambiante sin aviso; si cambia, los pesos deben descargarse de nuevo.
- Solo una máquina evaluada: dos hosts × dos tarjetas Blackhole P150A con Ryzen 5 7600X y 128 GB de RAM; sin garantías fuera de esa configuración.
- Exclusividad de motor: los pesos solo los lee RapidTT; no se pueden usar en vLLM, llama.cpp, Ollama, TGI ni otros.
- Restricción de hardware: no se ha probado en una sola tarjeta ni en menos de dos hosts; el reparto de expertos entre hosts es obligatorio (`--host 0` y `--host 1`).
- Degradación de calidad real y medible: KL 0,1971 y *first choice* 86,7% en `compact`; el autor recomienda `standard` (KL 0,0093, 95,8%) y reserva `compact` para hosts con poca RAM.
- Divergencia en reconversión: `compact` se ajustó a textos externos al código de RapidTT, por lo que reajustar uno mismo produce resultados distintos.
- Restricciones de licencia: empresas de Model as a Service o con ingresos (incluidas filiales) superiores a 1.000 millones de dólares en cualquier período de 12 meses consecutivos necesitan una licencia comercial separada de Mistral antes de cualquier uso, salvo evaluación interna temporal y uso a través de productos oficiales de Mistral.
- Obligaciones de atribución: incluir la nota de copyright (2026 - Mistral) y la nota de permiso en toda copia.
- Idiomas soportados no documentados; riesgo de alucinación y sesgos heredados del modelo base sin evaluar específicamente en esta cuantización.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la captura.

## Enlaces

- Hugging Face: https://huggingface.co/Drednauts/rapidtt-mistral-5-flash
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Revision del modelo base: `5941d164b2d55751022d52304750b9878eafac29`
- Repositorio RapidTT: https://github.com/Drednauts-Engineering/RapidTT
- Documentación de compilación de RapidTT: `docs/build.md` del repositorio
- Licencia: `LICENSE.md` en el repositorio de Hugging Face
