# basecompute/Qwen3.8-Flash-Next-DFlash2

## Resumen

Qwen3.8-Flash-Next-DFlash2 es un modelo auxiliar de decodificacion especulativa (drafter) desarrollado por incoai y empaquetado por basecompute para el runtime baseRT. No es un modelo generativo autonomo: su funcion es proponer varios tokens candidatos por ronda que luego son verificados y aceptados o rechazados por un modelo objetivo mayor, en concreto basecompute/Qwen3.8-Flash-Next-BaseQuant-V1. El modelo base sobre el que se construye es Qwen/Qwen3.8-Flash-Next.

El repositorio distribuye los pesos originales de incoai convertidos a un unico fichero `.base` de 1,21 GB en precision BF16 (con vectores auxiliares en F16), pensado para ejecutarse en Apple Silicon mediante baseRT 0.6.2 o superior. Su relevancia practica es acotada pero concreta: reduce la latencia de decodificacion en inferencia de un solo flujo. Segun las mediciones del autor, en un M3 Ultra con contexto de 512 tokens el drafter eleva el rendimiento de 68,7 a 90,0 tokens por segundo (1,31x), mientras que en escenarios de cuatro peticiones simultaneas el resultado se invierte y la decodificacion sin especulacion es mas rapida.

La ficha se limita a lo que documenta la model card y los metadatos de Hugging Face. No hay informacion publicada sobre arquitectura interna del drafter, datos de entrenamiento, benchmarks academicos ni idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo drafter de decodificacion especulativa, familia DFlash 2) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no consta que sea MoE) |
| Longitud de contexto | no disponible (evaluado hasta 16.384 tokens de contexto en las mediciones del autor) |
| Tipos de cuantizacion | BF16 en los pesos principales; F16 en los vectores pequenos; cuantizacion adicional no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.base` (formato propietario de baseRT); un unico fichero `Qwen3.8-Flash-Next-DFlash2-BF16.base` de 1,21 GB |
| Modelo base | incoai/Qwen3.8-Flash-Next-DFlash2 (revision `a22a1744e85c17364dcc54a6a420af7135d4c7f6`) |
| Modelo objetivo | basecompute/Qwen3.8-Flash-Next-BaseQuant-V1 |
| Libreria / runtime | basert (baseRT >= 0.6.2) |
| Pipeline | text-generation |
| Tamano del repositorio | 1,2 GB |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del drafter. Lo que si documenta es su papel en el esquema de decodificacion especulativa: el drafter propone 7 tokens por ronda y el modelo objetivo los puntua en una sola pasada, aceptando en la practica entre 2,5 y 3,1 tokens de media. El objetivo verifica cada borrador antes de aceptarlo, de modo que la salida final es la del modelo objetivo, no la del drafter.

Los pesos se conservan en la precision del origen (BF16, con vectores pequenos en F16) y se han convertido desde el repositorio de incoai en la revision indicada. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, si hubo fases de RLHF o DPO, ni sobre innovaciones tecnicas adicionales mas alla del propio mecanismo de drafting. Tampoco se detalla la arquitectura del modelo objetivo Qwen3.8-Flash-Next mas alla de su nombre y su condicion de modelo base.

## Capacidades

- Propuesta de tokens candidatos en decodificacion especulativa: genera borradores de hasta 7 tokens por ronda para que el modelo objetivo los verifique.
- Aceleracion de inferencia en un solo flujo: mejora la tasa de decodificacion del modelo objetivo en escenarios de una peticion.
- Integracion con baseRT: se carga mediante la opcion `--speculate dflash:<ruta al .base>` del servidor de baseRT.
- Ejecucion en Apple Silicon: las mediciones del autor se realizaron en un M3 Ultra.
- No es un modelo autonomo: no genera texto por si mismo, no soporta tool calling, ni agentes, ni razonamiento multi-paso, ni capacidades multilingues declaradas.
- No consta soporte de vision, audio ni modos de razonamiento extendido.

## Casos de uso

- Inferencia interactiva de un solo usuario en Mac con Apple Silicon: el drafter se activa junto al modelo objetivo para reducir la latencia percibida en generacion de texto, con una mejora medida de 1,31x a contexto de 512 tokens y 1,23x a 16.384 tokens.
- Asistentes de chat locales con peticiones secuenciales: al servir una peticion cada vez, el esquema especulativo aprovecha la mejora de throughput del drafter sin la penalizacion que aparece en lotes concurrentes.
- Redaccion y resumen de documentos largos en local: con contextos de hasta 16.384 tokens medidos, el drafter mantiene una mejora de 1,23x sobre la decodificacion simple, util para tareas de generacion larga en un unico hilo.
- Pruebas de evaluacion de calidad de borradores: el mecanismo de verificacion del objetivo permite medir la tasa de aceptacion (2,5 a 3,1 de 7 tokens propuestos) y ajustar configuraciones de drafting.
- Despliegue de bajo coste en hardware de consumo: al no requerir GPU dedicada y ejecutarse en Apple Silicon, encaja en entornos de desarrollo y demostracion sin infraestructura de centro de datos.
- Integracion en pipelines de generacion con requisitos de latencia estricta y carga de un solo flujo, donde la mejora de 1,2x a 1,3x en tokens por segundo es relevante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor si publica mediciones de tasa de decodificacion para 128 tokens nuevos con muestreo greedy, en un M3 Ultra con una build preliminar de baseRT 0.6.2, promediando dos pasadas de benchmark de 3 ejecuciones cada una:

| Contexto | 1 peticion: sin especulacion | 1 peticion: DFlash 2 | 4 peticiones: sin especulacion | 4 peticiones: DFlash 2 |
|---:|---:|---:|---:|---:|
| 512 | 68,7 tok/s | 90,0 tok/s (1,31x) | 156,7 tok/s | 136,2 tok/s |
| 4.096 | 66,8 tok/s | 84,7 tok/s (1,27x) | 152,6 tok/s | 122,8 tok/s |
| 16.384 | 65,8 tok/s | 81,2 tok/s (1,23x) | 150,5 tok/s | 122,1 tok/s |

El modelo objetivo empleado en la medicion fue una build BaseQuant Medium de Flash-Next, posterior al fichero V1 publicado. El autor advierte de que la salida greedy es la del objetivo salvo diferencias de redondeo, ya que al puntuar varios tokens en una pasada los logits pueden diferir ligeramente de la decodificacion token a token, lo que en empates cercanos puede cambiar el texto generado.

## Requisitos de hardware

- VRAM o memoria unificada: el fichero del drafter ocupa 1,21 GB en BF16; debe sumarse a la memoria del modelo objetivo, cuyo tamano no se detalla en la informacion disponible.
- GPU recomendadas: no se documentan GPU dedicadas; las mediciones oficiales se hicieron en un Apple M3 Ultra.
- Compatibilidad con GPU de consumo: no consta soporte para GPU NVIDIA o AMD; el runtime baseRT y el etiquetado `apple-silicon` apuntan a ejecucion en chips de Apple.
- Opciones de despliegue: baseRT 0.6.2 o superior, con el comando `basert serve <Qwen3.8-Flash-Next .base> --speculate dflash:./Qwen3.8-Flash-Next-DFlash2-BF16.base`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: entre 81,2 y 90,0 tokens por segundo con una peticion en M3 Ultra segun contexto, frente a 65,8-68,7 tokens por segundo sin especulacion; con 4 peticiones concurrentes el drafter rinde entre 122,1 y 136,2 tokens por segundo, por debajo de la decodificacion simple (150,5-156,7 tokens por segundo).

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La unica referencia disponible es la comparacion interna del propio autor entre decodificacion con y sin el drafter sobre el mismo modelo objetivo:

| Configuracion | Contexto 512 | Contexto 4.096 | Contexto 16.384 |
|---|---:|---:|---:|
| 1 peticion, sin especulacion | 68,7 tok/s | 66,8 tok/s | 65,8 tok/s |
| 1 peticion, con DFlash 2 | 90,0 tok/s | 84,7 tok/s | 81,2 tok/s |
| 4 peticiones, sin especulacion | 156,7 tok/s | 152,6 tok/s | 150,5 tok/s |
| 4 peticiones, con DFlash 2 | 136,2 tok/s | 122,8 tok/s | 122,1 tok/s |

No hay datos sobre otros drafters de la misma familia ni sobre modelos de decodificacion especulativa alternativos.

## Limitaciones y advertencias

- El modelo no funciona de forma autonoma: requiere el modelo objetivo basecompute/Qwen3.8-Flash-Next-BaseQuant-V1 y el runtime baseRT 0.6.2 o superior.
- Con 4 peticiones concurrentes el drafter degrada el rendimiento en todos los contextos medidos (122,1-136,2 tok/s frente a 150,5-156,7 tok/s sin especulacion); debe desactivarse en despliegues con batching.
- La salida greedy puede diferir de la decodificacion simple en empates cercanos, porque el objetivo puntua varios tokens en una sola pasada y sus logits cambian ligeramente.
- Las mediciones proceden de una build preliminar de baseRT 0.6.2 y de una build BaseQuant Medium posterior al fichero V1 publicado; los numeros pueden no reproducirse con otras versiones.
- No hay informacion sobre sesgos, riesgo de alucinacion ni comportamiento multilingue del drafter, ya que su salida la determina el modelo objetivo.
- La licencia Apache-2.0 permite uso comercial, pero el repositorio solo empaqueta pesos de terceros; conviene revisar tambien las condiciones del modelo objetivo y de incoai.
- No consta soporte fuera de Apple Silicon, lo que limita su uso en infraestructura de GPU convencional.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la libreria `basert` es de nicho, con lo que el soporte de la comunidad es limitado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/basecompute/Qwen3.8-Flash-Next-DFlash2
- Modelo drafter original de incoai: https://huggingface.co/incoai/Qwen3.8-Flash-Next-DFlash2
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Modelo objetivo empaquetado: https://huggingface.co/basecompute/Qwen3.8-Flash-Next-BaseQuant-V1
