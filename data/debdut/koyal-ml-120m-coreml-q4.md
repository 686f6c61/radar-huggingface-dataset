# debdut/koyal-ml-120m-coreml-q4

## Resumen

koyal-ml-120m-coreml-q4 es la version convertida a CoreML y cuantizada a 4 bits del modelo de reconocimiento automatico del habla (ASR) adalat-ai/koyal-ml-120m-1.0, publicado por el usuario debdut en Hugging Face. Se trata de un modelo especifico para malabar (malayalam), pensado para ejecutarse en el ecosistema Apple (CoreML) con un consumo de memoria muy reducido.

El modelo emplea una arquitectura hibrida Conformer con decodificacion TDT-CTC (Token-and-Duration Transducer combinada con CTC), con 17 capas, dimension de modelo de 512 y entrada de 80 canales mel a 16 kHz. Su tamano en disco tras la cuantizacion es de 79,1 MB, lo que lo hace adecuado para inferencia en dispositivos con recursos limitados.

Su relevancia practica radica en que permite transcripcion offline de audio en malabar en hardware Apple con un WER del 20,00% y un CER del 2,58% segun la model card, con un factor de tiempo real (RTFx) de 115,1x. El repositorio ocupa 0,1 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer hibrido TDT-CTC (17 capas, d_model=512, 80 mels, striding x4, duraciones 0-4) |
| Parametros totales | 120M (segun el nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR, entrada de audio a 16 kHz mono) |
| Tipos de cuantizacion | Q4 (4 bits) en formato CoreML |
| Idiomas soportados | Malayalam (escritura malabar) |
| Licencia | no disponible |
| Formato de pesos | CoreML (.mlmodelc para pre_encode y encoder) y safetensors (rnnt_decoder.safetensors) |

## Arquitectura y entrenamiento

El modelo es un sistema ASR hibrido Conformer que combina un encoder de 17 capas con d_model de 512 y una cabeza de decodificacion TDT-CTC. La entrada es audio mono a 16 kHz representado con 80 filtros mel, con un factor de reduccion temporal (striding) de 4. La decodificacion TDT emplea duraciones discretas de 0 a 4, lo que permite al modelo emitir tokens junto con la duracion de cada paso, y se combina con una salida CTC. La decodificacion es greedy y offline.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de ajuste como RLHF o DPO. El modelo original proviene de adalat-ai/koyal-ml-120m-1.0, y esta version es una conversion a CoreML con cuantizacion a 4 bits realizada por debdut. Se preservan las capacidades del modelo base: audio offline a 16 kHz mono, decodificacion TDT greedy y ortografia rica (puntuacion y numerales en malabar).

## Capacidades

- Reconocimiento automatico del habla (ASR) offline en malabar.
- Transcripcion con ortografia rica, incluyendo puntuacion y numerales.
- Decodificacion TDT greedy con duraciones discretas de 0 a 4.
- Ejecucion en CoreML con `MLComputeUnits.all`, lo que permite usar CPU, GPU y Neural Engine de Apple.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes ni modo thinking.

## Casos de uso

- Transcripcion de notas de voz en dispositivos Apple: el modelo puede procesar audio mono a 16 kHz localmente con CoreML, sin conexion, gracias a su tamano de 79,1 MB y su bajo consumo de memoria.
- Subtitulado offline de contenido en malabar: con un RTFx de 115,1x y decodificacion greedy, es viable transcribir grabaciones largas en tiempo muy inferior al de reproduccion.
- Aplicaciones de accesibilidad en iOS o macOS: integracion del encoder y decoder CoreML en apps nativas para dictado en malabar con ortografia rica (puntuacion y numerales).
- Procesamiento por lotes en servidores con hardware Apple: despliegue mediante CoreML para transcribir archivos de audio de forma local sin depender de servicios en la nube.
- Archivado y busqueda de audio en malabar: transcripcion previa de grabaciones para indexar y buscar por texto, aprovechando el CER del 2,58%.
- Prototipado de pipelines ASR en entornos con memoria limitada: el modelo cabe en 79,1 MB de memoria pico, lo que facilita pruebas en dispositivos de gama baja o entornos embebidos Apple.

## Benchmarks y rendimiento

Los datos publicados en la model card son los siguientes:

| Metrica | Valor |
|---|---|
| WER global | 20,00% |
| CER global | 2,58% |
| RTFx | 115,1x |
| Tamano en disco | 79,1 MB |
| Tiempo de carga | 1,86 s |
| Memoria pico | 79,1 MB |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- Memoria pico estimada: 79,1 MB segun la model card, lo que permite ejecucion en dispositivos con muy poca RAM.
- Hardware objetivo: ecosistema Apple con soporte CoreML (`MLComputeUnits.all`), incluyendo CPU, GPU y Neural Engine.
- Cabe en dispositivos consumer Apple (iPhone, iPad, Mac con chip Apple Silicon) gracias a su tamano reducido.
- Despliegue mediante CoreML: carga de `pre_encode.mlmodelc`, `encoder_ane_*.mlmodelc` y `rnnt_decoder.safetensors`.
- No se documentan opciones de despliegue con vLLM, llama.cpp, Ollama o TGI, al tratarse de un modelo ASR en formato CoreML.
- Tiempo de carga: 1,86 s. Throughput: RTFx de 115,1x. Latencia absoluta no disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. El modelo base adalat-ai/koyal-ml-120m-1.0 es la referencia directa, pero no se han publicado datos comparativos con otras alternativas ASR para malabar en la informacion disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| koyal-ml-120m-coreml-q4 | 120M | no disponible | WER 20,00%, CER 2,58%, RTFx 115,1x | no disponible | Hugging Face (CoreML) |
| adalat-ai/koyal-ml-120m-1.0 | 120M | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas ASR en malabar | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo solo soporta malabar (escritura malabar); no se documentan otros idiomas.
- El WER global del 20,00% indica un margen de error relevante en transcripcion, aunque el CER del 2,58% es bajo.
- La licencia no esta disponible, por lo que no se puede confirmar el uso comercial sin consultar al autor o al modelo base.
- La model card no detalla sesgos conocidos ni riesgos de alucinacion especificos; al ser un modelo ASR, el riesgo principal es la transcripcion erronea de palabras.
- Requiere audio mono a 16 kHz; no se documenta soporte para otras frecuencias de muestreo o canales.
- La ejecucion esta ligada a CoreML y al ecosistema Apple; no se documentan formatos alternativos para otros entornos.
- El repositorio no registra descargas ni likes, lo que limita la validacion comunitaria del modelo.
- No se dispone de informacion sobre el proceso de entrenamiento ni sobre la composicion del dataset, lo que dificulta evaluar posibles sesgos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/debdut/koyal-ml-120m-coreml-q4
- Modelo base: https://huggingface.co/adalat-ai/koyal-ml-120m-1.0
