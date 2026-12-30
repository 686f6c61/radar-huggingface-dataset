# nanguoyu/Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-minirun

## Resumen

Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-minirun es un contenedor de pesos derivado del release GGUF `ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF`, republicado por el usuario nanguoyu en formato Minirun `format_version: 3`. No es un modelo entrenado de nuevo: se trata de un empaquetado determinista, bit a bit, de los ficheros `Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-00001-of-00002.gguf` y `Qwen4-35B-A3B-ngram-Q8_0.gguf` del autor original, sin recuantizacion adicional.

El modelo subyacente pertenece a la familia Qwen4 en variante MoE de 35B parametros totales con 3B activos por token (`A3B`), cuantizado a `IQ3_XXS` y acompanado de un modulo de n-gramas `ngram-Q8_0`. El empaquetado Minirun reorganiza los superbloques GGML en flujos alineados a pagina, bundles de expertos `EXPB` v3 y paginas de filas de n-gramas `MNRNENG1` v3, con el objetivo de facilitar la carga en plataformas Metal (macOS/iOS).

Su relevancia practica es acotada: es un artefacto de distribucion para ejecucion local en Apple Silicon, con 37,5 GB repartidos en 93 ficheros (85 payloads y 8 ficheros de metadatos) y licencia Apache-2.0 heredada del release base. La model card no documenta capacidades, entrenamiento ni benchmarks propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo transformer (familia Qwen4, variante 35B-A3B); detalles internos no disponibles en la model card |
| Parametros totales | 35B (segun nomenclatura del ID; no desglosado en la model card) |
| Parametros activos | 3B (segun nomenclatura del ID; no desglosado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ3_XXS (pesos principales, 2 shards GGUF) y Q8_0 para el modulo de n-gramas |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Contenedor Minirun `format_version: 3` con superbloques GGML verbatim, bundles `EXPB` v3 y paginas `MNRNENG1` v3; origen empaquetado desde GGUF |
| Tamano del repo | 37,47 GB (93 ficheros: 85 payloads de manifiesto y 8 de metadatos) |
| Pipeline | no disponible |
| Etiquetas | qwen4_moe, minirun, gguf, gsq-rco, qwen4, metal, macos, ios |

## Arquitectura y entrenamiento

La arquitectura del modelo subyacente es un transformer con mezcla de expertos (MoE) de la serie Qwen4, con 35B parametros totales y 3B activos por token. La informacion proporcionada no detalla numero de capas, dimension de atencion, dimension de embedding, numero de expertos ni funcion de activacion, por lo que estos extremos se deben consultar en la documentacion del release base de ISTA-DASLab.

El denominador comun `GSQ-RCO` aparece tanto en el modelo base como en el nombre de este repositorio, pero la model card no lo describe; se indica como no disponible. Tampoco se documentan datos de entrenamiento, numero de tokens, composicion del dataset, fases de RLHF/DPO ni innovaciones tecnicas como decodificacion especulativa. Lo unico que el autor del repositorio describe es el proceso de empaquetado: la conversion a Minirun v3 copia cada superbloque GGML y payload de tensor de forma verbatim, sin cuantizacion propia (*no self-quantization*), en flujos deterministas alineados a pagina, sin modificar los pesos. El modulo adicional `ngram-Q8_0` se empaqueta como paginas de filas de n-gramas `MNRNENG1` v3, orientadas a acelerar la generacion mediante coincidencia de n-gramas.

## Capacidades

- Generacion de texto autoregresiva: heredada del modelo base Qwen4-35B-A3B, sin documentar en la model card.
- Razonamiento, codigo y matematicas: no disponible en la informacion proporcionada.
- Vision o audio: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multipaso: no disponible.
- Capacidades multilingues: no disponible; no se listan idiomas.
- Aceleracion por n-gramas: la inclusion del fichero `ngram-Q8_0` sugiere decodificacion asistida por coincidencia de n-gramas, aunque la model card no detalla el mecanismo, la tasa de aceptacion ni el impacto en latencia.
- Ejecucion nativa en Apple Silicon: las etiquetas `metal`, `macos` e `ios` indican que el contenedor Minirun esta pensado para su carga en Metal, pero no se documenta la version minima de sistema ni de framework.

## Casos de uso

- Ejecucion local en Mac con Apple Silicon: el contenedor de 37,47 GB esta disenado para cargarse en Metal desde macOS, lo que permite servir un MoE de 35B totales y 3B activos sin GPU dedicada de datacenter; el requisito practico es disponer de memoria unificada suficiente (ver seccion de hardware).
- Prototipos de generacion de texto en local sin telemetria: al estar empaquetado en un formato determinista y autocontenido, encaja en entornos aislados donde no se quiere descargar pesos desde el repositorio original en tiempo de ejecucion.
- Integracion en aplicaciones iOS experimentales: las etiquetas `ios` indican compatibilidad prevista con el runtime Minirun en dispositivos Apple; el uso real estaria limitado por la memoria disponible, ya que el contenedor ocupa 37,47 GB.
- Evaluacion comparativa de cuantizacion IQ3_XXS: el repositorio permite medir el impacto en calidad de la cuantizacion IQ3_XXS frente al GGUF original, ya que los pesos se copian bit a bit y no se recuantizan.
- Pruebas de decodificacion asistida por n-gramas: la inclusion del modulo `ngram-Q8_0` permite experimentar con aceptacion de n-gramas en generacion y medir velocidad frente a ejecucion sin ese modulo.
- Distribucion reproducible de pesos: al ser verbatim y con manifiesto (85 payloads), es utilizable en pipelines internos donde se requiere integridad bit-exacta y verificacion de checksums por fichero.
- Investigacion sobre formatos de empaquetado: sirve como caso de estudio de un contenedor Minirun v3 con bundles de expertos `EXPB` frente a un GGUF plano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni ninguna otra metrica de calidad, ni datos de latencia o throughput.

## Requisitos de hardware

- VRAM / memoria unificada estimada: el contenedor ocupa 37,47 GB, por lo que la carga completa requiere al menos esa cantidad de memoria en disco y un valor comparable en RAM o memoria unificada; no se documenta la memoria adicional de trabajo (KV cache, activaciones).
- GPU recomendadas: no disponible; las etiquetas apuntan a Metal (Apple Silicon) y no a GPUs NVIDIA o AMD. No hay datos sobre A100, H100, RTX 4090 ni consumidores NVIDIA.
- Cabe en GPU consumer: no disponible para GPUs NVIDIA; en Apple Silicon depende del modelo (los sistemas con 64 GB o mas de memoria unificada serian los unicos candidatos plausibles para cargar 37,47 GB completos).
- Opciones de despliegue: runtime Minirun (formato nativo `format_version: 3`); no se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI, dado que el fichero no es un GGUF plano sino un contenedor Minirun con paginas y bundles propios.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repositorio (Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-minirun) | 35B totales / 3B activos | no disponible | no disponible | Apache-2.0 | 100 descargas, 0 likes |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B totales / 3B activos | no disponible | no disponible | Apache-2.0 | Repo base GGUF, commit 5b8788d17dd22efd7ba0b78c05ac2d02ce35a121 |
| Otros formatos de Qwen4-35B-A3B | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica alternativa identificada es el release GGUF original del que deriva este repositorio; la diferencia es el formato de empaquetado (GGUF plano frente a contenedor Minirun v3) y el modulo adicional de n-gramas. No se dispone de datos de modelos comparables de la misma categoria verificados en la informacion proporcionada.

## Limitaciones y advertencias

- Es un republiquetado, no un modelo nuevo: todos los pesos proceden de `ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF`; cualquier evaluacion de calidad debe remitirse al release base.
- Cuantizacion IQ3_XXS: es una cuantizacion agresiva de 3 bits por peso; introduce degradacion frente al modelo en precision completa o superior, no cuantificada en la informacion disponible.
- Compatibilidad de runtime restringida: al no ser un GGUF plano, no puede asumirse su carga directa en llama.cpp, Ollama o vLLM; requiere el runtime Minirun.
- Licencia Apache-2.0: permite uso comercial, pero obliga a mantener avisos de atribucion y de licencia; su aplicabilidad efectiva depende tambien de la licencia del modelo base original, no documentada aqui.
- Sin datos de contexto, idiomas ni alineamiento: no se puede garantizar comportamiento multilingue, longitud de contexto efectiva ni seguridad de contenido.
- Repositorio de terceros con poca validacion aparente: 100 descargas y 0 likes; el autor del repack no documenta pruebas de integridad ni resultados de ejecucion.
- Sesgos y alucinacion: no documentados en la informacion proporcionada; al tratarse de un modelo de lenguaje, siguen siendo un riesgo en produccion.
- Toda cifra de arquitectura y rendimiento no listada aqui debe considerarse no disponible y no debe inferirse.

## Enlaces

- Hugging Face del repositorio: https://huggingface.co/nanguoyu/Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-minirun
- Repositorio base GGUF: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Fichero origen 1: `Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-00001-of-00002.gguf` (commit `5b8788d17dd22efd7ba0b78c05ac2d02ce35a121`)
- Fichero origen 2: `Qwen4-35B-A3B-ngram-Q8_0.gguf` (commit `5b8788d17dd22efd7ba0b78c05ac2d02ce35a121`)
