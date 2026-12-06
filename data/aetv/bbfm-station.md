# AETV/BBFM-Station

## Resumen

AETV/BBFM-Station es un paquete de artefactos de audio orientado a radioaficionados, publicado por el autor AETV en Hugging Face. No se trata de un modelo de lenguaje generativo al uso, sino de una coleccion de componentes para el procesamiento y la sintesis de voz en el contexto de estaciones de radio amateur: un codificador, un decodificador y un refinador de voz en formato ONNX (bajo la denominacion KVAE), junto con archivos RADE que incluyen el checkpoint LMR60, codigo Python y una libreria nativa de voz.

El repositorio tiene un tamano de 0,7 GB y esta etiquetado con `audio`, `onnx` y `amateur-radio`. La model card indica que la descarga de los archivos se produce en el primer uso de la aplicacion BBFM Station, que selecciona el modo de voz correspondiente. Los pesos congelados de KVAE-Audio proceden del laboratorio Kandinsky Lab, y el codigo y checkpoint de RADE provienen del repositorio de drowe67.

La relevancia de esta ficha es acotada: se trata de un artefacto muy especifico, sin descargas ni interacciones registradas en el momento de la consulta, y sin pipeline declarado. Su interes se limita a desarrolladores que trabajen en comunicaciones de radio digital o en cadenas de codificacion y mejora de voz de baja tasa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (combinacion de codificador/decodificador ONNX KVAE y modelo RADE LMR60) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica a un modelo de audio) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | ONNX (componentes KVAE); archivos RADE con checkpoint LMR60 y libreria nativa |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna de los componentes. Se sabe que KVAE incluye un codificador y un decodificador ONNX descritos como "spectral-tight", ademas de un refinador de voz de AETV, y que sus pesos congelados provienen de KVAE-Audio de Kandinsky Lab. Por su parte, los archivos RADE contienen el checkpoint LMR60, codigo Python y una libreria nativa de voz, con origen en el proyecto radae de drowe67.

No se proporcionan datos sobre el numero de tokens, la composicion del dataset, el proceso de entrenamiento ni si hubo etapas de ajuste fino o alineacion. Tampoco se documentan innovaciones tecnicas mas alla de la propia naturaleza de la cadena de codificacion de voz para radio.

## Capacidades

- Procesamiento de audio de voz mediante un codificador y un decodificador ONNX.
- Refinado o mejora de la senal de voz con el componente AETV speech refiner.
- Codificacion y decodificacion de voz en el marco del proyecto RADE (Radio Autoencoder).
- Integracion en la aplicacion BBFM Station, que descarga el archivo del modo de voz seleccionado en el primer uso.
- Soporte de despliegue multiplataforma mediante archivos especificos por plataforma.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, vision, tool calling ni agentes.

## Casos de uso

- Comunicacion de voz en radio amateur: el paquete RADE permite codificar y decodificar voz para transmision en banda estrecha, un escenario tipico de radioaficionados que necesitan comprimir audio con calidad aceptable.
- Mejora de la inteligibilidad de senales recibidas: el refinador de voz de AETV puede aplicarse a audio degradado por ruido o desvanecimiento para mejorar la escucha.
- Integracion en aplicaciones de escritorio de estaciones de radio: la aplicacion BBFM Station descarga bajo demanda el archivo del modo de voz, lo que simplifica la distribucion de los componentes.
- Investigacion en codificacion neuronal de audio: los componentes KVAE en ONNX permiten experimentar con codificadores y decodificadores de voz en entornos con soporte ONNX.
- Despliegue en plataformas heterogeneas: al incluir librerias nativas por plataforma, el paquete puede integrarse en distintos sistemas operativos usados por radioaficionados.
- Prototipado de cadenas de voz de baja tasa: util para quienes desarrollan modos digitales de voz y necesitan un punto de partida con pesos ya entrenados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ejecucion mediante ONNX Runtime para los componentes KVAE y mediante la libreria nativa incluida en los archivos RADE; la aplicacion BBFM Station gestiona la descarga de los archivos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (codificacion de voz para radio amateur o codecs neuronales de audio) con datos verificables de parametros, contexto o rendimiento.

## Limitaciones y advertencias

- La licencia no esta declarada en los metadatos; la model card indica que cada archivo RADE incluye sus avisos de licencia aplicables, por lo que es imprescindible revisarlos antes de un uso comercial.
- No hay informacion sobre sesgos, idiomas soportados ni calidad de la voz generada.
- El repositorio registra cero descargas y cero interacciones, lo que sugiere ausencia de validacion por parte de la comunidad.
- No se declara pipeline ni se proporcionan ejemplos de uso verificables.
- El modelo depende de componentes de terceros (Kandinsky Lab y drowe67/radae) fijados a commits concretos; cambios en esos origenes pueden afectar a la reproducibilidad.
- No es un modelo de lenguaje: no debe evaluarse con criterios de MMLU, HumanEval o GSM8K.

## Enlaces

- Hugging Face: https://huggingface.co/AETV/BBFM-Station
- Pesos KVAE-Audio de origen: https://huggingface.co/kandinskylab/KVAE-Audio/tree/89b310f988ec2107bcfab98a6a5d375b0da3ae04
- Repositorio RADE de origen: https://github.com/drowe67/radae/tree/a8f934f6e1e5dfd35f15da59eed381a4dd987b97
- Guia del operador de BBFM Station: https://github.com/plaingca/AETV/blob/codex/bbfm-station/docs/bbfm-station.md
