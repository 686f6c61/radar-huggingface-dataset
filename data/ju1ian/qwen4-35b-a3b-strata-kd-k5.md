# ju1ian/Qwen4-35B-A3B-STRATA-KD-K5

## Resumen

`ju1ian/Qwen4-35B-A3B-STRATA-KD-K5` no es un modelo entrenado desde cero, sino un conjunto de pesos densos cuantizados del modelo `Qwen/Qwen4-35B-A3B` (35.000 millones de parametros totales, 3.000 millones activos en arquitectura MoE) destinado a la ruta de ejecucion `STRATA_KD` del motor Strata, en su rama `rdna2-leap`. El paquete `k5f.tar` (1,22 GB) contiene 415 ficheros de tensores cuantizados: 414 en formato `Q5_K` y uno en `Q4_K`.

La propuesta tecnica sustituye las lecturas densas por defecto en `Q8_0` por bloques `Q5_K`/`Q4_K` obtenidos mediante redondeo con retroalimentacion de error GPTQ. Segun el autor, esto reduce en unos 373 MB los bytes fijos leidos por ventana de decodificacion (de 1.765 MB a 1.392 MB), lo que se traduce en mejoras medidas de hasta un 7,3% en prompt y un 10,6% en generacion de codigo sobre dos RX 6700 XT de 12 GB.

El detalle critico es que los pesos se derivaron de un checkpoint **abliterado (sin censura)** de Qwen4-35B-A3B, en concreto `SC117/Qwen4-35B-A3B-abliterated-UD-IQ4_XS`, y no del lanzamiento oficial de Qwen. La licencia declarada es Apache 2.0. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) derivada de Qwen4-35B-A3B; el paquete contiene unicamente pesos densos cuantizados |
| Parametros totales | 35B (segun el nombre del modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (segun el nombre del modelo base Qwen4-35B-A3B) |
| Longitud de contexto | Hasta 262.144 tokens en la configuracion de referencia del motor Strata (`--max-context 262144`) |
| Tipos de cuantizacion | Q5_K para 414 tensores densos y Q4_K para `blk.1.ple_key.weight.k4`; redondeo GPTQ con ajuste de escalas por grupo por minimos cuadrados ponderados |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Tensores ggml sin cabecera (`.k5`/`.k4`) empaquetados en `k5f.tar`, no safetensors ni GGUF completos |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos con 35.000 millones de parametros totales y 3.000 millones activos por token. Este repositorio no redistribuye el modelo completo, sino una fraccion: los tensores densos (todo lo que no es matriz de expertos) reempacados en bloques `Q5_K` y `Q4_K` de ggml. Los expertos se cargan por separado, en el caso de referencia del autor con cuantizacion `UD-IQ4_XS`.

No hay entrenamiento adicional de instrucciones ni de alineacion en este repositorio. El proceso es puramente de cuantizacion: redondeo con retroalimentacion de error GPTQ, con escalas ajustadas por grupo mediante minimos cuadrados ponderados, aplicado directamente sobre los formatos de bloque `Q5_K`/`Q4_K` de ggml. El conjunto de calibracion utilizado suma aproximadamente 17.000 tokens de prompts publicos y sinteticos junto con respuestas generadas por el modelo, con la siguiente composicion por categoria: `agent` 5.666, `office` 5.596, `ood` 2.249, `code` 1.853, `chat` 796, `file` 644 y `reason` 185. El autor declara que no se usaron chats privados, notas personales ni datos de clientes.

Una innovacion relevante es la combinacion con decodificacion especulativa: el repositorio tiene como companero el drafter `ju1ian/Qwen4-35B-A3B-DFlash2-Strata` (`drafter-f2.pack` en las pruebas). El otro punto tecnico destacable es que la cuantizacion abliterada del modelo base altera el comportamiento de rechazo, algo que el propio autor advierte de forma explicita.

## Capacidades

- Generacion de texto autoregresiva en modo `text-generation`.
- Razonamiento de varios pasos y modo de razonamiento extendido: en las pruebas del autor se mide una columna especifica de "thinking" a 262 tok/s.
- Generacion de codigo: se evalua con tareas con tests ocultos y con una tasa de 386 tok/s en la configuracion con `STRATA_KD`.
- Matematicas basicas verificadas en la prueba de cordura del autor: 24/24 en un conjunto de 12 preguntas.
- Decodificacion especulativa mediante drafter separado (`DFlash2`), que acelera la generacion en el motor Strata.
- Ejecucion sobre GPU AMD RDNA2 mediante HIP, con KV cache en `int8` y KV cache residente de 20.480 tokens (`--kv-resident 20480`).
- Capacidad de tool calling y de agentes: no disponible de forma verificada en la informacion proporcionada; la calibracion incluye una categoria `agent`, pero no se documentan resultados funcionales.
- Capacidades de vision, audio o multimodalidad: no disponible.
- Comportamiento sin censura (abliterado) heredado del checkpoint de origen `SC117/Qwen4-35B-A3B-abliterated-UD-IQ4_XS`.

## Casos de uso

- **Inferencia local en estaciones con GPU AMD RDNA2**: el paquete se disena especificamente para la ruta `rdna2-leap` de Strata sobre tarjetas como la RX 6700 XT (12 GB) y la RX 6600. Sustituye las lecturas densas `Q8_0` por `Q5_K`/`Q4_K`, reduciendo el trafico de memoria por ventana de decodificacion, lo que es el cuello de botella real en inferencia MoE con expertos fuera de la VRAM de la tarjeta.
- **Generacion de codigo asistida con contexto largo**: con hasta 262.144 tokens de contexto y KV cache cuantizada en int8, el modelo puede mantener repositorios o ficheros extensos en el prompt. La prueba del autor reporta 386 tok/s en generacion de codigo con el perfil `k5f`, frente a 349 tok/s sin el.
- **Analisis de documentos ofimicos extensos**: la categoria `office` es la segunda mas representada en los datos de calibracion (5.596 tokens), lo que indica que el ajuste de escalas de cuantizacion se optimizo para ese tipo de contenido. Apropiado para extraccion y resumen de documentos largos.
- **Procesos agente de varios pasos**: la categoria `agent` es la mayor del conjunto de calibracion (5.666 tokens). El modelo encaja en pipelines donde se encadenan llamadas con contexto persistente y se requiere baja latencia por token (262 tok/s en modo razonamiento segun la medicion).
- **Despliegue con decodificacion especulativa**: combinado con el drafter `DFlash2` del mismo autor, permite acelerar la generacion en el mismo motor, util para servidores de inferencia con requisitos de throughput estrictos.
- **Investigacion sobre cuantizacion de modelos MoE**: el repositorio publica checksums SHA-256 y la metodologia de redondeo, por lo que sirve como material reproducible para estudiar el impacto de GPTQ sobre formatos de bloque ggml y la degradacion medida en KL (de 0,083 a 0,086 respecto al modelo BF16 publicado, en Windows con expertos GPTQ).
- **Escenarios que requieren respuestas sin rechazo**: dado el origen abliterado, puede emplearse en tareas de red teaming, evaluacion de sesgos o generacion de contenido que el modelo oficial rechazaria, siempre que el caso de uso lo justifique y se asuma el riesgo.

## Benchmarks y rendimiento

Datos proporcionados por el autor sobre Arch Linux, 2x RX 6700 XT de 12 GB, PCIe 3.0 x8, con `drafter-f2.pack`, `STRATA_RR=1 STRATA_RT=0`, `--max-context 262144 --kv int8 --kv-resident 20480`, promedio de dos lanzamientos espejo por fila:

| Configuracion | Prompt (tok/s) | Razonamiento (tok/s) | Codigo (tok/s) |
|---|---:|---:|---:|
| Sin `STRATA_KD` (fila 4) | 1675 | 259 | 349 |
| Con `STRATA_KD` (`k5f`, fila 7) | 1798 (+7,3%) | 262 (+1,2%) | 386 (+10,6%) |

Prueba de cordura adicional (temperatura 0, dos ejecuciones):

| Configuracion | Matematicas (12 preguntas) | Codigo con tests ocultos (6 tareas) |
|---|---:|---:|
| Sin `STRATA_KD` (fila 4) | 24/24 | 8/12 |
| Con `STRATA_KD` (`k5f`, fila 7) | 24/24 | 9/12 |

En Windows (RX 6700 XT + RX 6600, 12-08, con expertos GPTQ), sustituir las lecturas densas por defecto por GPTQ `Q5_K` ahorro aproximadamente 0,8 ms por ventana y movio la divergencia KL frente al modelo BF16 publicado de 0,083 a 0,086 (`held-picks`).

No hay resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada**: el repositorio solo distribuye los pesos densos (1,22 GB en `k5f.tar`, 1,22 GB extraidos). Los expertos MoE se cargan aparte. En la configuracion de referencia se usan expertos `UD-IQ4_XS` sobre dos tarjetas de 12 GB, con KV cache `int8` y 20.480 tokens residentes de KV.
- **GPU recomendadas**: AMD RDNA2 (RX 6700 XT de 12 GB y RX 6600 son las probadas por el autor). La ruta es HIP via el motor Strata, rama `rdna2-leap`, por lo que no se documenta compatibilidad con CUDA ni con otras generaciones de GPU.
- **Cabe en GPU de consumo**: si, segun la evidencia proporcionada con dos RX 6700 XT de 12 GB en PCIe 3.0 x8.
- **Opciones de despliegue**: exclusivamente el motor Strata (`Stickman803/Strata`, rama `rdna2-leap`). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que el formato son tensores ggml crudos con `library_name: strata`, no un GGUF completo con cabecera.
- **Latencia y throughput estimados**: 1798 tok/s de prompt, 262 tok/s en modo razonamiento y 386 tok/s en codigo en la configuracion descrita; el ahorro de memoria es de unos 373 MB fijos por ventana de decodificacion (1.765 MB -> 1.392 MB) y el ahorro de latencia medido en Windows es de aproximadamente 0,8 ms por ventana.
- **Tamano de descarga**: 1,2 GB de repositorio, de los cuales `k5f.tar` ocupa 1.223.649.280 bytes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ju1ian/Qwen4-35B-A3B-STRATA-KD-K5` (este) | 35B totales / 3B activos (base) | 262.144 tokens en la config de referencia | Tensores ggml `Q5_K`/`Q4_K` para ruta `STRATA_KD` | Apache 2.0 | Repo HF, 0 descargas, 0 likes; espejo en GitHub Releases |
| `Qwen/Qwen4-35B-A3B` | 35B totales / 3B activos | no disponible en esta ficha | Modelo base oficial y completo | no disponible en esta ficha | Repositorio oficial de Qwen |
| `SC117/Qwen4-35B-A3B-abliterated-UD-IQ4_XS` | Derivado de 35B/3B | no disponible | Checkpoint abliterado con cuantizacion `UD-IQ4_XS` | no disponible | Origen de los pesos densos de este repo |
| `ju1ian/Qwen4-35B-A3B-DFlash2-Strata` | Drafter companero | no disponible | Modelo de decodificacion especulativa para Strata | no disponible | Repositorio HF del mismo autor |

La comparativa no es de igual a igual: este repositorio no es un modelo autonomo, sino un componente de pesos densos que requiere el modelo base, los expertos y el motor Strata para funcionar. Frente al modelo oficial `Qwen/Qwen4-35B-A3B`, la diferencia principal es el formato (tensores ggml `Q5_K`/`Q4_K` frente a pesos completos) y el comportamiento abliterado.

## Limitaciones y advertencias

- **Origen abliterado**: los pesos se redondearon desde un checkpoint sin censura, no desde el lanzamiento oficial de Qwen. Advertencia literal del autor: "These dense weights were rounded from an abliterated (uncensored) checkpoint of Qwen4-35B-A3B, not the stock Qwen release". Esto puede cambiar las respuestas y los rechazos del modelo. No usar si ese comportamiento no es aceptable para el caso de uso.
- **Combinacion experimental de expertos**: en el entorno Windows del autor se uso `k5f` con expertos GPTQ emparejados, no con `UD-IQ4_XS` estandar. La prueba en Linux con expertos `UD-IQ4_XS` estandar es la primera confirmacion de que la mezcla funciona; el autor pide tratarla como experimental, sin barrido completo de KL ni de tasas de rechazo sobre el par mixto.
- **Degradacion frente a BF16**: la divergencia KL frente al modelo BF16 publicado empeora ligeramente al pasar de 0,083 a 0,086 (`held-picks`) al sustituir las lecturas densas por GPTQ `Q5_K`.
- **Muestras de evaluacion muy pequenas**: las pruebas de cordura son 12 preguntas de matematicas y 6 tareas de codigo, insuficientes para conclusiones estadisticas.
- **Restricciones de plataforma**: la ruta `STRATA_KD` solo esta documentada en AMD RDNA2 con HIP via Strata. No hay soporte documentado para CUDA, Apple Silicon ni CPU.
- **Configuracion fragil**: en builds antiguas de `rdna2-leap` (por ejemplo `1d0191f2e`) no hay que poner `LP_KD`/`LP_FH` a `0` y hay que compilar con `-DSTRATA_KD_FORMATS=ON` si el build usa pesos densos GGUF por defecto.
- **Calidad del conjunto de calibracion**: aproximadamente 17.000 tokens, con solo 185 tokens de la categoria `reason` y 644 de `file`; categorias con poca representacion pueden cuantizarse peor.
- **Licencia y responsabilidad**: la licencia declarada es Apache 2.0, pero el comportamiento abliterado puede implicar requisitos regulatorios o de politica de contenido en despliegues comerciales. No hay datos sobre el modelo base oficial que confirmen la compatibilidad de licencias en la informacion disponible.
- **Riesgo de alucinacion**: no se han publicado evaluaciones de alucinacion ni de sesgos en la informacion disponible.
- **Estado del repositorio**: creado el 2026-12-30, con 0 descargas y 0 likes; no hay evidencia de uso comunitario independiente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ju1ian/Qwen4-35B-A3B-STRATA-KD-K5
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint abliterado de origen: `SC117/Qwen4-35B-A3B-abliterated-UD-IQ4_XS`
- Drafter companero: https://huggingface.co/ju1ian/Qwen4-35B-A3B-DFlash2-Strata
- Motor Strata (rama `rdna2-leap`): https://github.com/Stickman803/Strata/tree/rdna2-leap
- Releases con espejo de pesos: https://github.com/Stickman803/Strata/releases/tag/rdna2-leap-weights
- Motor upstream: https://github.com/Niko1221/Strata
- Discusion tecnica: https://github.com/Niko1221/Strata/issues/9239
- Autor en GitHub: https://github.com/Stickman803
