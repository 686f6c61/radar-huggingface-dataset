# KaanGoker/getsubtitles-translation

## Resumen

`KaanGoker/getsubtitles-translation` es un repositorio empaquetado de modelos de traduccion automatica neuronal derivados de la familia OPUS-MT del grupo de investigacion de la Universidad de Helsinki (Tiedemann y Thottingal, 2020). El autor, KaanGoker, ha convertido cada modelo original al formato CTranslate2 con pesos cuantizados a int8 y los ha organizado en carpetas independientes, una por direccion de traduccion, para que su aplicacion GetSubtitlesApp los descargue bajo demanda la primera vez que el usuario traduce subtitulos a un idioma concreto.

El repositorio no contiene un unico modelo, sino una coleccion de modelos de traduccion secuencia a secuencia basados en la arquitectura transformer original de OPUS-MT. El tamano total del repositorio es de 4,8 GB, lo que refleja la suma de todos los directorios de modelos incluidos. Cada carpeta incorpora el modelo CTranslate2 (`model.bin`, `config.json` y vocabulario), el modelo SentencePiece de origen en formato `tokenizers` (`source.json`), los ficheros `source.spm` y `target.spm` originales y un README con la licencia del modelo fuente.

Su relevancia practica radica en que ofrece una solucion de traduccion local, sin dependencias de API externas, optimizada para CPU mediante cuantizacion int8, orientada especificamente a la traduccion de subtitulos. No obstante, el repositorio tiene cero descargas y cero likes en el momento de la consulta, y no publica datos de idiomas soportados ni resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer secuencia a secuencia (OPUS-MT, Helsinki-NLP) convertido a CTranslate2 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (pesos cuantizados en la conversion a CTranslate2) |
| Idiomas soportados | no disponible (la model card indica que cada carpeta corresponde a una direccion de traduccion, sin listar el conjunto completo) |
| Licencia | cc-by-4.0 (los modelos tc-big); Apache-2.0 para el resto, segun la carpeta |
| Formato de pesos | CTranslate2 (`model.bin`, `config.json`) y SentencePiece (`source.json`, `source.spm`, `target.spm`) |

## Arquitectura y entrenamiento

Cada carpeta contiene un modelo OPUS-MT de Helsinki-NLP, una familia de modelos de traduccion neuronal basados en la arquitectura transformer encoder-decoder con tokenizacion SentencePiece. Los modelos originales se entrenaron sobre corpus paralelos del proyecto OPUS, aunque la model card no detalla el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de ajuste como RLHF o DPO.

La innovacion tecnica aportada por este repositorio no esta en el entrenamiento sino en el empaquetado y la optimizacion para inferencia: la conversion a CTranslate2 con cuantizacion int8 reduce el peso y acelera la ejecucion en CPU, y la inclusion del tokenizador en formato `tokenizers` (`source.json`) permite cargar el modelo directamente desde Python sin depender de la libreria original de OPUS-MT. La model card incluye un ejemplo de uso con `ctranslate2.Translator` y `tokenizers.Tokenizer`, aplicando `compute_type="int8"` y anadiendo el token `</s>` al final de la secuencia codificada.

## Capacidades

- Traduccion automatica de texto entre pares de idiomas, con una carpeta por direccion de traduccion (por ejemplo, `opus-mt-tc-big-tr-en`).
- Traduccion orientada a subtitulos, integrada en la aplicacion GetSubtitlesApp.
- Inferencia local en CPU gracias a la cuantizacion int8 de CTranslate2.
- Carga del tokenizador mediante la libreria `tokenizers` a partir de `source.json`.
- Uso programatico desde Python con la API `translate_batch` de CTranslate2.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Traduccion de subtitulos en escritorio: la aplicacion GetSubtitlesApp descarga la carpeta del par de idiomas requerido y traduce los subtitulos localmente con CTranslate2 en int8, sin enviar el texto a servicios en la nube.
- Traduccion por lotes en CPU: al estar cuantizados a int8, los modelos pueden ejecutarse en servidores sin GPU para procesar grandes volumenes de lineas de subtitulos o texto plano.
- Integracion en pipelines de localizacion: el ejemplo de la model card permite invocar `translate_batch` desde Python para traducir ficheros de subtitulos en un flujo automatizado de CI/CD o de procesamiento nocturno.
- Prototipado de traduccion multilingue: al disponer de multiples carpetas por direccion, un desarrollador puede seleccionar dinamicamente el par de idiomas segun la entrada del usuario.
- Aplicaciones de escritorio sin conectividad: el modelo se descarga una sola vez y funciona sin red, lo que resulta adecuado para entornos con conectividad limitada o requisitos de privacidad.
- Investigacion sobre traduccion de bajo coste: la combinacion de OPUS-MT con CTranslate2 int8 sirve como linea base reproducible para comparar calidad y latencia frente a modelos de traduccion mas grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; al tratarse de modelos OPUS-MT cuantizados a int8 y ejecutables en CPU, el requisito de memoria es reducido, pero el repositorio completo ocupa 4,8 GB en disco.
- GPU recomendadas: no disponible. CTranslate2 admite ejecucion en GPU, pero la model card solo documenta el uso con `compute_type="int8"` sin especificar GPU.
- GPU de consumo: no disponible; el diseno esta orientado a inferencia en CPU.
- Opciones de despliegue: CTranslate2 (libreria oficial), con carga del tokenizador mediante `tokenizers`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KaanGoker/getsubtitles-translation | no disponible | no disponible | no disponible | CC-BY-4.0 / Apache-2.0 segun carpeta | Hugging Face, 0 descargas |
| Helsinki-NLP OPUS-MT (modelos originales) | no disponible | no disponible | no disponible | Apache-2.0 / CC-BY-4.0 segun modelo | Hugging Face |
| Modelos de traduccion tipo NLLB-200 | no disponible | no disponible | no disponible | CC-BY-NC-4.0 (uso no comercial) | Hugging Face |

No se dispone de datos de rendimiento ni de parametros para establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- El repositorio no publica la lista de idiomas soportados ni el numero de carpetas incluidas, por lo que no es posible saber que pares de idiomas estan cubiertos sin inspeccionar el repositorio.
- No hay resultados de benchmarks ni evaluaciones de calidad (BLEU, COMET u otras) en la informacion disponible.
- La calidad de traduccion hereda las limitaciones de los modelos OPUS-MT originales, orientados a traduccion general y no especificamente a subtitulos.
- La licencia varia por carpeta: los modelos tc-big son CC-BY-4.0 y el resto Apache-2.0; es necesario revisar el README de cada directorio antes de un uso comercial.
- El repositorio tiene cero descargas y cero likes, y fue creado y actualizado en diciembre de 2026, por lo que no cuenta con validacion de la comunidad.
- No se documentan sesgos conocidos, riesgos de alucinacion ni limitaciones de contexto especificas.
- Al ser modelos de traduccion, no soportan generacion abierta, razonamiento ni tool calling, y su uso en produccion requiere un pipeline externo para segmentar y reconstruir los subtitulos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/KaanGoker/getsubtitles-translation
- Aplicacion GetSubtitlesApp: https://github.com/KaanGoker/GetSubtitlesApp
- Organizacion Helsinki-NLP en Hugging Face: https://huggingface.co/Helsinki-NLP
