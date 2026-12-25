# desert-ant-labs/clips

## Resumen

Clips es un modelo de selección de fragmentos y ranking de texto desarrollado por Desert-Ant Labs, disenado para extraer de forma automatica los momentos mas destacados de transcripciones de video y audio con habla (podcasts, entrevistas y reuniones) y convertirlos en clips cortos. Recibe una transcripcion dividida en frases y devuelve un conjunto de fragmentos no solapados, ordenados de mejor a peor, listos para cortar en videos breves.

El modelo esta pensado para ejecucion on-device en iOS, macOS, tvOS, visionOS, Android, Linux y Windows, lo que significa que todo el procesamiento ocurre en el dispositivo sin subir contenido a la nube. Empaqueta dos funciones (seleccion y puntuacion) en un unico archivo Ant Kernels cuantizado a int8 de 297 MB, que en plataformas Apple se compila a un paquete Core ML. El repositorio completo ocupa 1,2 GB.

Su relevancia actual radica en que resuelve un problema de produccion muy concreto (el clipping automatico de catalogos de audio y video) con coste marginal nulo por volumen: segmentar un catalogo completo cuesta lo mismo que segmentar un solo video. No esta disenado para generacion de texto ni razonamiento general, sino como componente especializado dentro de un pipeline de transcripcion y titulacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de ranking/extraccion de texto con selector y scorer; grafo selector de 128 tokens y scorer de 256, batch fijo de 16 frases) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | Sin limite de longitud de transcripcion; el selector procesa en lotes de 16 frases y trunca frases de mas de 64 tokens; grafo selector de 128 tokens y scorer de 256 |
| Tipos de cuantizacion | int8 (formato Ant Kernels); conversiones a Core ML en Apple |
| Idiomas soportados | Multilingue |
| Licencia | desert-ant-labs-source-available (licencia de codigo disponible, con enlace a license.desertant.com) |
| Formato de pesos | Ant Kernels (`ant/clips.antk`, 297 MB, int8) y tokenizer Unigram (`clip_tokenizer.bin`, 4 MB); paquete Core ML en Apple |

## Arquitectura y entrenamiento

Clips combina dos funciones en un unico archivo de pesos: una funcion `select` que recibe `ids`, `mask` y `disc` y devuelve `saliency`, `start_p` y `end_p`, y una funcion `score` que recibe `ids` y `mask` y devuelve `score`. El grafo del selector trabaja con 128 tokens y el del scorer con 256, ambos con un batch fijo de 16 frases. Las frases de mas de 64 tokens se truncan antes de llegar al modelo. En plataformas Apple, el SDK compila una sola funcion Core ML con dos operaciones que comparten pesos, lo que reduce el tamano en disco.

El mecanismo de seleccion construye clips candidatos alrededor de las `4 x limit` frases mas salientes, de modo que un `limit` menor implica menos pasadas del scorer. Las pasadas del scorer representan entre el 60 % y el 85 % del tiempo de ejecucion. El modelo devuelve el conjunto de clips no solapados con la maxima puntuacion total, por lo que el resultado con `limit: 10` no es simplemente el resultado con `limit: 14` recortado. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Seleccion de fragmentos destacados a partir de transcripciones divididas en frases en orden hablado.
- Ranking de los mejores momentos, devolviendo los clips ordenados de mejor a peor.
- Garantia de no solapamiento entre fragmentos devueltos.
- Puntuacion por clip con `score`, identificacion de frases abarcadas mediante `sentenceIDs`, duracion estimada (`estimatedDurationSec`) y percentil.
- Tramos de reproduccion (`ranges` / `playbackRanges`) con hasta 150 ms de relleno en cada borde y fusion de tramos adyacentes o solapados.
- Control del numero de clips devueltos mediante `limit` (fijo o automatico segun la duracion estimada de la transcripcion).
- Procesamiento multilingue e inferencia on-device sin subida de contenido.
- Integracion con el modelo Title de Desert-Ant para generar titulos para cada clip.
- No incluye generacion de titulos, generacion de texto libre ni otras capacidades conversacionales.

## Casos de uso

- Clipping automatico de podcasts: dado el catalogo de transcripciones, Clips identifica los mejores fragmentos para convertirlos en videos cortos sin coste de inferencia por volumen, ya que todo se ejecuta on-device.
- Generacion de resumenes en video para reuniones: enviar la transcripcion por frases y obtener automaticamente los momentos clave con duracion estimada para construir un resumen jugable.
- Produccion editorial de highlights de entrevistas: ordenar de mejor a peor los fragmentos candidatos y seleccionar los diez mejores mediante `limit: 10` para revision humana.
- Aplicaciones moviles de edicion de video en iOS y Android: integrar el SDK en Swift o Kotlin para detectar clips en el dispositivo del usuario, sin enviar video ni audio a servidores externos.
- Sistemas de gestion de bibliotecas de contenido: procesar transcripciones de 835 frases o mas sin limite de longitud, segmentando en lotes internos de 16 frases.
- Generacion de tarjetas con titulo para redes: combinar Clips con el modelo Title para obtener, para cada clip, un titulo alineado por indice (`cards(for:)`).
- Previsualizacion con reproduccion precisa: usar `ranges` para reproducir los tramos exactos del audio original con padding de 150 ms, destacando los momentos detectados en el reproductor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Los pesos ocupan 297 MB en formato Ant Kernels int8, lo que reduce los requisitos de memoria frente a un modelo en precision completa; no se especifica la VRAM necesaria para inferencia.
- El modelo esta disenado para ejecucion on-device en iOS, macOS, tvOS, visionOS, Android, Linux y Windows, por lo que cabe en dispositivos de consumo.
- No se indican GPU recomendadas (A100, H100, RTX 4090 u otras).
- Opciones de despliegue: SDK Swift (`desert-ant-core` 7.1.1, producto `Clips`) y SDK Kotlin (`ai.desertant:clips`, BOM `ai.desertant:bom:7.1.1`); en Apple se compila a Core ML.
- Las pasadas del scorer consumen entre el 60 % y el 85 % del tiempo de ejecucion; reducir `limit` reduce el numero de pasadas del scorer.
- La descarga de pesos se realiza desde Hugging Face en el primer uso y se almacena en cache.
- No se proporcionan cifras de latencia ni de throughput; el tiempo depende de la longitud de la transcripcion (se menciona como referencia una transcripcion de podcast de 835 frases).

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Clips (desert-ant-labs) | no disponible | sin limite de transcripcion | no disponible | desert-ant-labs-source-available | Hugging Face + SDK Swift/Kotlin |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Con transcripciones de menos de tres frases, Clips devuelve una lista vacia (`[]`).
- Las frases de mas de 64 tokens se truncan antes de entrar al modelo.
- El resultado depende del orden y la segmentacion de las frases; se recomienda mantener el espaciado original del reconocedor al agrupar palabras.
- El resultado con un `limit` dado no coincide necesariamente con el subconjunto de un resultado con un `limit` mayor.
- Clips no genera titulos: hace falta emparejarlo con el modelo Title para obtenerlos.
- La licencia es `desert-ant-labs-source-available`, no una licencia abierta estandar; hay que revisar los terminos en license.desertant.com antes de un uso comercial.
- No se dispone de datos sobre sesgos, tasa de alucinacion ni comportamiento por idioma dentro del soporte multilingue.
- Los fallos de carga y de seleccion se exponen como `ClipsException`; conviene gestionar los distintos `kind` (pesos no disponibles, dispositivos no soportados, etc.) en produccion.
- La inferencia on-device implica que el rendimiento depende del dispositivo del usuario y no se han publicado metricas de latencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/desert-ant-labs/clips
- Pesos v0.2.1: https://huggingface.co/desert-ant-labs/clips/tree/v0.2.1
- Licencia: https://license.desertant.com/
- Repositorio desert-ant-core: https://github.com/Desert-Ant-Labs/desert-ant-core
- Requisitos Swift/Android: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md
- Documentacion del modelo Title: https://desertant.com/docs/title/
