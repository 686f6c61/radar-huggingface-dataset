# jerrywangTT/gpt-oss-20b-qb2

## Resumen

gpt-oss-20b-qb2 es un paquete de despliegue publicado por jerrywangTT que sirve el modelo openai/gpt-oss-20b de OpenAI sobre hardware Tenstorrent p300x2 (dos aceleradores). No se trata de un modelo nuevo, sino de una distribucion empaquetada con tt-model-manager 0.1.0 que incluye pesos cuantizados con GPTQ (denominados "GPTQ-rounded") derivados del repositorio jerrywangTT/gpt-oss-20b-qb2-kgptq, junto con perfiles de servicio para vLLM sobre el stack de Tenstorrent.

El modelo subyacente es un transformer de mezcla de expertos (MoE) de 21.000 millones de parametros totales, 24 capas, 32 expertos con 4 activos por token y 3.600 millones de parametros activos. Soporta una longitud de contexto de 131.072 tokens, formato de chat Harmony, razonamiento, llamada a herramientas y hasta 32 usuarios concurrentes segun el perfil de servicio elegido.

Su relevancia radica en que demuestra la ejecucion de un MoE de 21B con contexto de 128K sobre aceleradores Tenstorrent, con decodificacion especulativa DFlash (un drafter de difusion por bloques que propone 7 tokens por ronda) y cacheado de prefijos para trafico de agentes multi-turno, todo bajo licencia Apache 2.0 y con una API compatible con OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), 24 capas, 32 expertos, 4 activos por token |
| Parametros totales | 21.000 millones (21B) |
| Parametros activos | 3.600 millones (3,6B) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | GPTQ (pesos "GPTQ-rounded" para expertos enrutados y decodificacion densa) |
| Idiomas soportados | Ingles (uso previsto declarado: texto en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (empaquetado en contenedor tt-model; pesos base en safetensors del modelo original) |

Datos adicionales del paquete: tamano del repositorio de 42,0 GB; hardware objetivo Tenstorrent p300x2; requiere aproximadamente 100 GB libres entre la cache de Hugging Face y la cache de tt-model en el primer arranque (13 GB de pesos del modelo, 38 GB de pesos GPTQ-rounded y unos 41 GB de caches de tensores y kernels); el drafter DFlash ocupa 1,6 GB adicionales.

## Arquitectura y entrenamiento

La arquitectura del modelo base es un transformer de mezcla de expertos con 24 capas, 32 expertos y 4 expertos activos por token, lo que da 3.600 millones de parametros activos sobre un total de 21.000 millones. Utiliza el formato de chat Harmony de OpenAI y esta disenado para generacion de texto con razonamiento y llamada a herramientas. El paquete qb2 no reentrena el modelo: sustituye los pesos de los expertos enrutados y de la decodificacion densa por copias redondeadas con GPTQ obtenidas de jerrywangTT/gpt-oss-20b-qb2-kgptq en una revision fijada.

La innovacion tecnica del paquete esta en el servicio: cinco perfiles sobre una misma imagen que cubren desde un unico usuario con decodificacion especulativa DFlash (el drafter z-lab/gpt-oss-20b-DFlash, de difusion por bloques, propone 7 tokens por ronda que el modelo objetivo verifica en una sola pasada) hasta 32 usuarios concurrentes con DFlash por lotes y cacheado de prefijos a granularidad de 256 tokens para trafico multi-turno de agentes. El muestreo especulativo es exacto: cada peticion usa su propia temperatura, top_k, top_p y semilla, aunque las penalizaciones se ignoran en los perfiles DFlash. Los detalles de entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) no estan disponibles en la informacion proporcionada y se remiten a la model card de openai/gpt-oss-20b.

## Capacidades

- Generacion de texto en ingles con razonamiento explicito (etiquetas think) y modo de chat Harmony.
- Llamada a herramientas y funciones, con parser `--tool-call-parser openai` habilitado en el servidor.
- Razonamiento multi-paso y flujos de agente, con cacheado de prefijos para conversaciones largas.
- Contexto de 131.072 tokens, adecuado para documentos extensos e historiales largos.
- Servicio concurrente de hasta 32 usuarios segun el perfil (`p300x2-throughput`, `p300x2-dflash-throughput`, `p300x2-dflash-agent`).
- API compatible con OpenAI en `/v1` (chat completions, completions y `/v1/models`), con el identificador de modelo `openai/gpt-oss-20b`.
- Decodificacion especulativa DFlash para peticiones codiciosas (temperatura 0) y por lotes para varios usuarios.
- Capacidades multimodales (vision, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno en ingles con hasta 131.072 tokens de contexto; el perfil `p300x2-dflash-agent` reutiliza la KV cache de prefijos compartidos, lo que reduce el coste de prefill en historiales largos.
- Agentes autonomos con llamada a herramientas: el soporte de tool calling con parser OpenAI permite conectar el modelo a APIs externas en bucles de razonamiento multi-paso, con el perfil de agente optimizado para trafico multi-turno (unas 3 veces mas tokens por segundo por usuario que `p300x2-dflash-throughput` en trafico de 32 usuarios).
- Asistentes de codigo y analisis tecnico: con 128K de contexto puede ingerir repositorios o ficheros extensos y responder con razonamiento intermedio; la licencia Apache 2.0 facilita su integracion en productos comerciales.
- Procesamiento de documentos largos: resumen, extraccion de entidades y preguntas y respuestas sobre contratos o informes de hasta 131.072 tokens en una sola pasada.
- Despliegue en entornos con hardware Tenstorrent: el paquete ofrece un comando unico (`tt serve jerrywangTT/gpt-oss-20b-qb2`) con perfiles preconfigurados para latencia (un usuario) o throughput (32 usuarios), util para equipos que evaluan alternativas a GPU.
- Servicio de inferencia compatible con OpenAI: al exponer la API estandar en el puerto 20000, se puede sustituir un backend OpenAI por este servidor sin cambiar el codigo cliente.
- Evaluacion de decodificacion especulativa: el perfil por defecto `p300x2-dflash` permite medir el impacto de DFlash con 7 borradores por ronda en peticiones codiciosas frente a la decodificacion batch-1 simple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la model card de openai/gpt-oss-20b para detalles de entrenamiento y evaluacion, y no incluye cifras de MMLU, HumanEval, GSM8K ni similares. Tampoco se publican cifras absolutas de latencia o throughput; solo se indica que el perfil `p300x2-dflash-agent` alcanza aproximadamente 3 veces mas tokens por segundo por usuario que `p300x2-dflash-throughput` en trafico de agentes multi-turno con 32 usuarios, y que el primer arranque tarda unos 15 minutos tras la descarga en un QuietBox 2.

## Requisitos de hardware

- Hardware objetivo: Tenstorrent p300x2 (dos aceleradores), con malla P300x2. No se contempla ejecucion en GPU en este paquete.
- Almacenamiento: unos 100 GB libres en el primer arranque (13 GB de pesos del modelo, 38 GB de pesos GPTQ-rounded y unos 41 GB de caches de tensores y kernels); 1,6 GB adicionales para el drafter DFlash en los perfiles que lo usan.
- Software: CLI de Tenstorrent (`tt`, instalable con `uv tool install tenstorrent`), Docker y acceso a red en el primer arranque para descargar los pesos redondeados.
- Despliegue: `tt serve jerrywangTT/gpt-oss-20b-qb2` o, sin tt-cli, `tt-model serve jerrywangTT/gpt-oss-20b-qb2`; servidor compatible con OpenAI en el puerto 20000 (o el siguiente libre).
- Perfiles: `p300x2-dflash` (por defecto, un usuario, DFlash para peticiones codiciosas), `p300x2` (un usuario, decodificacion batch-1 fusionada), `p300x2-throughput` (hasta 32 usuarios, KV cache de 133.120 tokens en 2.080 bloques de 64), `p300x2-dflash-throughput` (hasta 32 usuarios con DFlash por lotes) y `p300x2-dflash-agent` (igual que el anterior con cacheado de prefijos a 256 tokens).
- Latencia y throughput: no disponibles cifras absolutas; el primer arranque compila kernels durante varios minutos y el servidor esta listo cuando registra `Application startup complete`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| gpt-oss-20b-qb2 (este paquete) | 21B totales / 3,6B activos (MoE) | 131.072 tokens | Apache 2.0 | Paquete Tenstorrent p300x2 via tt-model |
| openai/gpt-oss-20b | 21B totales / 3,6B activos (MoE) | 131.072 tokens | Apache 2.0 | Pesos originales en Hugging Face, ejecutables en GPU con vLLM u otros motores |
| jerrywangTT/gpt-oss-20b-qb2-kgptq | 21B totales / 3,6B activos (MoE) | No disponible | No disponible | Pesos GPTQ-rounded de origen para el paquete qb2 |

El paquete qb2 se distingue del modelo original por el formato de servicio (perfiles Tenstorrent, DFlash, cacheado de prefijos) y por los pesos GPTQ-rounded; el modelo base es el mismo. No se dispone de datos de rendimiento comparativo entre ambos en la informacion proporcionada.

## Limitaciones y advertencias

- Idioma: el uso previsto declarado es texto en ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- El paquete esta atado a hardware Tenstorrent p300x2; no es portable a GPU sin recurrir al modelo base openai/gpt-oss-20b.
- Los pesos son copias redondeadas con GPTQ, lo que puede introducir degradacion de precision frente a los pesos originales; la model card no publica evaluaciones de accuracy comparativas.
- En los perfiles DFlash las penalizaciones (penalties) se ignoran; solo se respetan temperatura, top_k, top_p y semilla.
- El primer arranque requiere acceso a red, unos 100 GB de disco y varios minutos de compilacion de kernels; no es un despliegue instantaneo.
- La decodificacion especulativa DFlash del perfil por defecto solo se aplica a peticiones codiciosas (temperatura 0); el resto usa decodificacion batch-1 simple.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada; deben evaluarse antes de uso en produccion.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones del modelo base openai/gpt-oss-20b y del drafter z-lab/gpt-oss-20b-DFlash, cuyas licencias no se detallan aqui.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un paquete reciente y poco validado por la comunidad.

## Enlaces

- Repositorio del paquete: https://huggingface.co/jerrywangTT/gpt-oss-20b-qb2
- Pesos GPTQ-rounded de origen: https://huggingface.co/jerrywangTT/gpt-oss-20b-qb2-kgptq
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Drafter DFlash: https://huggingface.co/z-lab/gpt-oss-20b-DFlash
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Prerrequisitos de la CLI de Tenstorrent: https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
