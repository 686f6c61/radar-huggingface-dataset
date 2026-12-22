# desert-ant-labs/clips

## Resumen

Clips es un modelo de seleccion y ranking de fragmentos de texto desarrollado por Desert Ant Labs, disenado para extraer los momentos mas destacados de transcripciones de audio y video (podcasts, entrevistas, reuniones) y convertirlos en clips cortos. El modelo recibe una transcripcion dividida en frases y devuelve un conjunto de fragmentos no solapados, ordenados de mayor a menor puntuacion, listos para ser cortados como videos breves.

La propuesta diferencial es la ejecucion completamente en dispositivo: no requiere subir contenido a servidores, lo que permite procesar un catalogo completo de videos con el mismo coste que procesar uno solo. El modelo empaqueta dos funciones (selector de frases salientes y scorer de clips candidatos) en un unico archivo Ant Kernels de 297 MB en int8, con pesos compartidos, y en plataformas Apple el SDK genera un paquete Core ML con ambas funciones.

Es relevante para desarrolladores que construyen herramientas de edicion automatica de video, pipelines de clipping para redes sociales o sistemas de resumen de reuniones, especialmente en escenarios donde la privacidad y el coste por volumen son criticos. El modelo se distribuye bajo licencia source-available de Desert Ant Labs y esta disponible en iOS, macOS, tvOS, visionOS, Linux y Windows.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (dos funciones: selector y scorer, grafos de 128 y 256 tokens respectivamente, batch fijo de 16 frases) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Sin limite de longitud de transcripcion; el selector lee frases en lotes de 16 y trunca frases de mas de 64 tokens; grafo selector de 128 tokens, scorer de 256 tokens |
| Tipos de cuantizacion | int8 |
| Idiomas soportados | Multilingue (corpus de evaluacion mayoritariamente en escritura latina) |
| Licencia | desert-ant-labs-source-available (enlace: https://license.desertant.com/) |
| Formato de pesos | Ant Kernels (`ant/clips.antk`, int8, 297 MB); tokenizer Unigram (`clip_tokenizer.bin`, 4 MB); en Apple se compila a Core ML |

## Arquitectura y entrenamiento

Clips integra dos funciones en un unico archivo de pesos compartidos. La funcion `select` recibe `ids`, `mask` y `disc` y devuelve `saliency`, `start_p` y `end_p`; su grafo tiene 128 tokens de ancho y opera sobre lotes fijos de 16 frases. La funcion `score` recibe `ids` y `mask` y devuelve `score`; su grafo tiene 256 tokens de ancho. Las frases de mas de 64 tokens se truncan antes de llegar al selector. El modelo construye clips candidatos alrededor de las `4 x limit` frases mas salientes, y las pasadas del scorer suponen entre el 60 y el 85 por ciento del tiempo de ejecucion.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card indica que el corpus de evaluacion es mayoritariamente en escritura latina, lo que sugiere un entrenamiento centrado en idiomas de alfabeto latino. El selector lee la transcripcion en lotes de 16 frases, lo que permite escalar a transcripciones largas sin limite de longitud; la transcripcion mas larga documentada por el autor es un podcast de 835 frases.

## Capacidades

- Seleccion de momentos destacados en transcripciones de podcasts, entrevistas y reuniones, devolviendo clips no solapados ordenados por puntuacion.
- Ranking de fragmentos de texto mediante la funcion scorer, con puntuaciones de 1 a 5 y percentiles por video.
- Control del numero de clips mediante el parametro `limit` (por defecto 10), que tambien ajusta el coste computacional al reducir las pasadas del scorer.
- Modo automatico de limite (`limit: nil`) que fija el numero de clips segun la duracion del video.
- Ejecucion completamente en dispositivo sin subida de datos, en iOS, macOS, tvOS, visionOS, Linux y Windows.
- Soporte multilingue, aunque con evaluacion limitada fuera de escritura latina.
- Integracion con el modelo Title de Desert Ant Labs para generar titulos de cada clip.
- No dispone de generacion de texto libre, tool calling, vision ni audio; es un modelo especializado de ranking y seleccion.

## Casos de uso

- Clipping automatico de podcasts: el modelo procesa la transcripcion completa (sin limite de frases) y devuelve los momentos mas destacados con sus marcas de inicio y fin, listos para cortar y publicar en redes sociales sin intervencion manual.
- Resumen de reuniones: a partir de la transcripcion de una reunion, Clips identifica los fragmentos mas relevantes y los ordena por saliencia, permitiendo generar un acta con los puntos clave sin revisar la grabacion completa.
- Edicion automatica de video con umbral de percentil bajo: con un corte en el percentil 0,3 el modelo devuelve una media de 32,1 clips que cubren el 74 por ciento del video, adecuado para montajes extensos o resumenes largos.
- Extraccion de highlights para redes sociales: con un corte en el percentil 0,8 se obtienen unos 5 clips que cubren el 17 por ciento del video, ideal para piezas breves de alta relevancia.
- Procesamiento de catalogos completos en local: al ejecutarse en dispositivo sin subir contenido, el coste de procesar un archivo historico de videos es identico al de procesar uno solo, lo que resulta adecuado para estudios de podcast o archivos corporativos con requisitos de privacidad.
- Integracion en apps moviles de edicion: el SDK Swift compila el modelo a Core ML y lo ejecuta en iPhone con latencias de 355-420 ms para 12 frases de 60 segundos de habla, permitiendo seleccion de clips en tiempo real dentro de la app.
- Despliegue en dispositivos embebidos Linux: con Ant Kernels CPU el modelo se ejecuta en hardware como el Arduino VENTUNO Q con Qualcomm QCS8275 en 4,34 s para 12 frases, habilitando aplicaciones de borde en entornos industriales o de campo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente proporciona mediciones de latencia de inferencia:

| Dispositivo | Entrada | Tiempo |
|---|---|---|
| iPhone 18 Pro | 12 frases de 60 s de habla | 355 ms |
| iPhone 17 Pro | 12 frases de 60 s de habla | 420 ms |
| Arduino VENTUNO Q (Qualcomm QCS8275, Linux) | 12 frases de 60 s de habla | 4,34 s |

Las mediciones en iPhone corresponden a Core ML (mediana de 5 llamadas tras un calentamiento, heredadas del SDK 7.0.1) y las de Linux a Ant Kernels CPU (mediana de 15 llamadas), con Desert Ant SDK 7.0.3 y el modelo ya cargado.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido habitual; el archivo de pesos ocupa 297 MB en int8 y el tokenizer 4 MB, por lo que el modelo cabe en memoria de dispositivos moviles y embebidos.
- GPU recomendadas: no se especifican; en Apple se usa Core ML (Neural Engine/GPU segun la plataforma) y en Linux y Windows se ejecuta sobre CPU mediante Ant Kernels.
- Cabe en hardware consumer: si, incluidos telefonos (iPhone 17 Pro y 18 Pro con latencias de 355-420 ms) y placas embebidas Linux como el Arduino VENTUNO Q.
- Opciones de despliegue: SDK Swift de Desert Ant Core (version 7.0.3 o superior) para plataformas Apple, con compilacion a Core ML; Ant Kernels para Linux y Windows x86_64. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 355 ms en iPhone 18 Pro, 420 ms en iPhone 17 Pro y 4,34 s en Arduino VENTUNO Q para 12 frases de 60 s de habla. Las pasadas del scorer representan el 60-85 por ciento del tiempo de ejecucion, y reducir `limit` disminuye el numero de pasadas.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (seleccion de clips a partir de transcripciones en dispositivo).

## Limitaciones y advertencias

- Los bordes de los clips son el punto debil: un clip puede empezar en un pronombre cuyo referente estaba en la frase anterior, fusionar dos temas en uno, cortar antes del remate o incluir una lectura de patrocinador.
- Los videos cortos devuelven pocos clips; una transcripcion de dos minutos produce menos clips que un editor del lado servidor, y una transcripcion de menos de tres frases devuelve una lista vacia.
- El parametro `limit` es un maximo, no una cuota: pedir 10 clips no garantiza recibir 10.
- La seleccion es sensible a pequenos cambios en la puntuacion: intervalos candidatos alrededor de un mismo momento puntuan muy cerca, por lo que un runtime, unidad de computo o cuantizacion distinta devuelve un conjunto diferente pero comparable.
- Las escrituras no latinas estan poco probadas: el corpus de evaluacion es mayoritariamente de escritura latina.
- La duracion es un prior suave: un clip puede devolverse mas corto de lo esperado.
- La puntuacion `Clip.score` (rango 1-5) no esta calibrada entre videos; se recomienda aplicar umbrales sobre `percentile`. Un corte absoluto en 0,65 no devuelve nada en el 21 por ciento de los videos y en 0,75 en la mitad; los percentiles 95 por video oscilan entre 0,33 y 0,95.
- El resultado con `limit: 10` no es generalmente el primer subconjunto de 10 del resultado con `limit: 14`, ya que el modelo devuelve el conjunto no solapado de mayor puntuacion total.
- La licencia source-available de Desert Ant Labs puede imponer restricciones para uso comercial; es necesario consultar los terminos en https://license.desertant.com/.
- Clips no genera titulos; para ello debe combinarse con el modelo Title de Desert Ant Labs.
- El modelo no realiza generacion de texto, tool calling ni procesamiento de audio o vision; su alcance se limita a seleccion y ranking de fragmentos de transcripcion.

## Enlaces

- Hugging Face: https://huggingface.co/desert-ant-labs/clips
- Pesos v0.2.1: https://huggingface.co/desert-ant-labs/clips/tree/v0.2.1
- Licencia: https://license.desertant.com/
- Repositorio Desert Ant Core: https://github.com/Desert-Ant-Labs/desert-ant-core
- Documentacion del modelo Title: https://desertant.com/docs/title/
- Documentacion de descargas y cache: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#model-downloads-and-caching
