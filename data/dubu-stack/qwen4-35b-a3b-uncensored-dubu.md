# dubu-stack/Qwen4-35B-A3B-Uncensored-DUBU

## Resumen

`dubu-stack/Qwen4-35B-A3B-Uncensored-DUBU` es una cuantizacion nativa en formato `.dubu` del modelo `OpenUncensored/Qwen4-35B-A3B-Uncensored`, a su vez derivado de `Qwen/Qwen4-35B-A3B`. El identificador indica una arquitectura de mezcla de expertos (MoE) con 35.000 millones de parametros totales y unos 3.000 millones activos por token, aunque en la informacion disponible no se confirman estos datos de forma explicita. Lo publica el usuario `dubu-stack` el 27 de diciembre de 2026 y el repositorio ocupa 99,8 GB.

El proposito de la publicacion es ofrecer pesos ya cuantizados para el runtime `dubu` (commit `94a31e3`), de modo que el usuario pueda ejecutar el modelo en local sin pasar por el proceso de cuantizacion. Se distribuyen dos perfiles: `20gb` y `42gb`, ambos con comandos de `dubu pull` y `dubu serve` listos para usar, y con sumas SHA-256 publicadas para verificar la integridad. El modelo se presenta como "uncensored", es decir, una variante con las restricciones de rechazo reducidas respecto al modelo base.

La relevancia es limitada: se trata de un modelo recien creado, con cero descargas y cero "likes" en el momento de la consulta, sin pipeline declarado, sin idiomas declarados y con los benchmarks de `lm-eval` aun pendientes segun la propia model card. Su interes principal es practico (despliegue local con SSD offload) mas que cientifico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), segun el identificador `35B-A3B`; detalles de arquitectura no disponibles |
| Parametros totales | 35B (inferido del identificador; no confirmado en la model card) |
| Parametros activos | 3B (inferido del identificador; no confirmado en la model card) |
| Longitud de contexto | 32768 tokens en los comandos de ejemplo (`--ctx 32768`); contexto maximo de entrenamiento no disponible |
| Tipos de cuantizacion | Perfiles `20gb` y `42gb` en formato nativo `.dubu`; perfil `28gb` retirado temporalmente |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.dubu` (cuantizacion nativa del runtime `dubu`) |

Otros datos tecnicos: `kv-dtype q8` en los comandos de ejemplo, offload a SSD activado por defecto (`ssd.offload=on`), y tamano del repositorio de 99,8 GB.

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `Qwen/Qwen4-35B-A3B` a traves de `OpenUncensored/Qwen4-35B-A3B-Uncensored`. El patron de nombres `35B-A3B` corresponde a un transformer con mezcla de expertos de 35.000 millones de parametros totales y aproximadamente 3.000 millones activos en cada paso de inferencia. La model card no detalla el numero de expertos, el enrutador, ni la composicion del dataset de entrenamiento del modelo base; esta informacion deberia consultarse en las tarjetas de los repositorios de origen.

La model card unicamente describe el proceso de cuantizacion: los pesos se derivan del commit fijado `4bca3b992a93299a11376a709667af8681d673f7` de `OpenUncensored/Qwen4-35B-A3B-Uncensored`. Existen dos perfiles disponibles, `20gb` y `42gb`, con sumas SHA-256 publicadas para `weights/20gb/model.dubu` y `weights/42gb/model.dubu`. El perfil `28gb` queda retenido a la espera de una investigacion sobre cuantizacion mixta DQ4/Q8_0. No se aportan datos sobre numero de tokens de entrenamiento, datas de RLHF o DPO, ni innovaciones tecnicas de decodificacion.

## Capacidades

- Generacion de texto autoregresiva con modo de razonamiento activable mediante el flag `--reasoning` en `dubu serve`.
- Capacidad de razonamiento en varios pasos, segun se desprende del soporte del flag `--reasoning` y del contexto de 32768 tokens.
- Finalizacion de codigo mediante el endpoint `/v1/completions`; la model card advierte que el modelo puede anteponer comentarios o cabeceras antes del cuerpo de la funcion.
- Compatibilidad con la API de inferencia de `dubu` expuesta en rutas estilo `/v1/completions`.
- Variante "uncensored": el modelo base del que deriva reduce los rechazos ante peticiones que el modelo original filtraria. No hay documentacion sobre el alcance exacto de esa modificacion.
- Soporte de tool calling, function calling, agentes, vision, audio y capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de consumo: el perfil `20gb` permite cargar el modelo en una GPU de 24 GB con cuantizacion adicional y `kv-dtype q8`, reduciendo la huella de memoria respecto a los pesos en precision completa.
- Servidor de inferencia personal con `dubu serve`: el comando de ejemplo arranca un servidor con 32768 tokens de contexto y modo de razonamiento, util para integrar el modelo en un cliente local compatible con la API `/v1/completions`.
- Generacion de codigo en entornos con requisitos de privacidad: al ejecutarse en local con pesos descargados del repositorio, el codigo fuente no sale de la maquina, lo que resulta adecuado para prototipado interno y autocompletado en editors que consuman `/v1/completions`.
- Experimentacion en investigacion sobre modelos sin filtrado: el modelo permite estudiar el comportamiento de un LLM con rechazos reducidos en tareas de evaluacion de sesgo, toxicidad y adherencia a instrucciones.
- Evaluacion comparativa de cuantizaciones: al existir dos perfiles (`20gb` y `42gb`) con sumas de verificacion publicadas, se pueden comparar perdidas de calidad entre ambos niveles de compresion sobre las mismas tareas.
- Educacion y formacion en infraestructura de IA: los comandos `dubu pull` y `dubu serve` sirven para demonstrar el flujo completo de descarga, verificacion de checksums, carga con offload a SSD y exposicion de un endpoint de inferencia.
- Trabajo con contexto largo en un unico equipo: la ventana de 32768 tokens permite procesar documentos extensos o conversaciones multi-turno sin servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las evaluaciones unificadas de 6 tareas con `lm-eval` (commit `94a31e3` de `dubu`, con razonamiento activado) estan pendientes. El repositorio incluye un archivo `benchmarks.json`, pero su contenido no se ha proporcionado.

## Requisitos de hardware

- Perfil `20gb`: requiere alrededor de 20 GB para los pesos, mas el espacio del KV cache para 32768 tokens con `kv-dtype q8`. Cabe en GPUs de 24 GB (RTX 3090, RTX 4090) si se reserva margen para el cache.
- Perfil `42gb`: requiere del orden de 42 GB, por lo que encaja en GPUs de 48 GB (A6000, L40S) o en configuraciones multi-GPU.
- Perfil `28gb`: retirado temporalmente; no disponible para descarga.
- Offload a SSD activado por defecto (`ssd.offload=on`): la model card exige mantener el archivo del modelo en una unidad SSD, lo que sugiere que parte de los pesos pueden residir en disco y consultarse bajo demanda.
- Opciones de despliegue: unicamente el runtime `dubu` (commit `94a31e3`) aparece documentado. No se mencionan vLLM, llama.cpp, Ollama, TGI ni otros backends, y al tratarse de un formato propio `.dubu` no cabe esperar compatibilidad directa.
- Latencia y throughput: no disponibles. No se publican mediciones de tokens por segundo.
- VRAM total del modelo en precision completa: no disponible; el repositorio de 99,8 GB incluye ambos perfiles y artefactos asociados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `dubu-stack/Qwen4-35B-A3B-Uncensored-DUBU` | 35B totales / 3B activos (inferido) | 32768 en ejemplo | Apache 2.0 | `.dubu` | Cuantizado para runtime `dubu`, sin benchmarks publicados |
| `OpenUncensored/Qwen4-35B-A3B-Uncensored` | no disponible | no disponible | no disponible | no disponible | Modelo base directo del que se quantiza; tampoco con datos en la informacion disponible |
| `Qwen/Qwen4-35B-A3B` | 35B totales / 3B activos (inferido) | no disponible | no disponible | no disponible | Modelo original sin modificacion "uncensored" |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria. La informacion proporcionada solo cubre los tres eslabones de la cadena de derivacion del modelo.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan. Al ser una variante "uncensored", cabria esperar una tasa de generacion de contenido sensible significativamente mayor que el modelo base; la model card no cuantifica este efecto.
- Riesgo de alucinacion: no se ha evaluado. Los benchmarks de `lm-eval` estan pendientes.
- Autocompletado de codigo: la model card advierte que en `/v1/completions` el modelo puede insertar comentarios o cabeceras antes del cuerpo de la funcion, lo que puede romper inserciones automaticas en archivos si no se revisa el inicio de la respuesta.
- Idiomas: no disponibles. No se declara que idiomas soporta, por lo que el comportamiento multilingue no esta garantizado.
- Compatibilidad: el formato `.dubu` solo funciona con el runtime `dubu` (commit `94a31e3`), lo que descarta los backends habituales como vLLM o llama.cpp.
- Perfil `28gb` retirado: no esta disponible para uso en produccion; la cuantizacion mixta DQ4/Q8_0 sigue en investigacion.
- Requisitos de disco: la model card exige SSD y mantiene el offload a SSD activado por defecto, lo que penalizara la latencia en sistemas con almacenamiento lento.
- Adopcion: el repositorio tiene 0 descargas y 0 "likes", y no se ha publicado informacion sobre pruebas extensivas; no debe tratarse como modelo validado para produccion.
- Licencia: Apache 2.0 permite uso comercial, pero exige conservar atribuciones y avisos de modificacion al redistribuir. Al ser una cadena de derivaciones (Qwen -> OpenUncensored -> dubu-stack), hay que verificar que todas las condiciones de las capas intermedias se cumplen.
- Intentar ejecutar el modelo fuera del runtime `dubu` no esta soportado segun la documentacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dubu-stack/Qwen4-35B-A3B-Uncensored-DUBU
- Modelo base directo: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Commit fijado del modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored/tree/4bca3b992a93299a11376a709667af8681d673f7
- Modelo Qwen original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Archivos del repositorio: `SHA256SUMS`, `manifest.json`, `benchmarks.json` y `LICENSE` en el propio repositorio de Hugging Face.

Los resultados de busqueda web proporcionados corresponden a entidades homonimas sin relacion con el modelo (un estudio de fotografia en Francia, el dibujante del webtoon Solo Leveling, una tienda y una base de datos de K-pop), por lo que no se listan como enlaces relevantes.
