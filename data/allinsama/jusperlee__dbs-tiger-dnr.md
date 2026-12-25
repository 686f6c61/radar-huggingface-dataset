# Allinsama/JusperLee__DBS-TIGER-DnR

## Resumen

DBS-TIGER (DnR v2) es un modelo de separacion de fuentes de audio desarrollado por el autor JusperLee (repositorio alojado por Allinsama en Hugging Face). Su tarea es descomponer una banda sonora monocanal de 44,1 kHz en tres pistas independientes: musica, efectos de sonido (SFX) y voz. A diferencia de los separadores clasicos basados en mascaras tiempo-frecuencia con bandas fijas, DBS-TIGER introduce Dynamic Band Splitting: los limites en frecuencia de los 128 tokens de banda se predicen dinamicamente a partir de cada mezcla.

El modelo es extremadamente ligero, con aproximadamente 1,01 millones de parametros (1.013.702 segun los metadatos del Hub), lo que lo hace apto para inferencia en CPU o GPU de gama baja. Se entrena desde cero sobre el conjunto de entrenamiento DnR v2 y reporta un SI-SDR medio de 10,13 dB sobre 973 pistas de test (7,78 dB en musica, 15,90 dB en voz y 6,70 dB en efectos de sonido). Su relevancia actual radica en que propone una alternativa arquitectonica a la segmentacion fija en banda, un cuello de botella habitual en separacion de audio cinematografico, con una huella de memoria minima y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Separador de audio con Dynamic Band Splitting y 128 tokens de banda; backbone transformer no disponible en detalle |
| Parametros totales | 1.013.702 (aproximadamente 1,0 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; procesa ventanas de 6 s con solapamiento de 3 s (overlap-add) |
| Tipos de cuantizacion | No disponibles |
| Idiomas soportados | No disponibles (modelo de audio, no de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria pytorch) |
| Entrada | Audio mono a 44,1 kHz |
| Salida | Tres pistas: music, sfx, speech |
| Pipeline | audio-to-audio |

## Arquitectura y entrenamiento

DBS-TIGER se basa en el separador TIGER, al que anade Dynamic Band Splitting: en lugar de fijar las fronteras de frecuencia de las bandas que usa el modelo, estas se predicen para cada mezcla concreta. El modelo opera con 128 tokens de banda y devuelve, ademas de las tres pistas separadas, las fronteras predichas de cada region de frecuencia mediante `model(mixture, return_aux=True)`. El procesamiento se realiza en modo chunked con ventanas de 6 segundos y hop de 3 segundos (overlap-add) a 44,1 kHz.

El modelo se entrena desde cero sobre el conjunto de entrenamiento DnR v2, usando la configuracion publicada como `configs/dnr/dbs_tiger.yaml` en el repositorio de codigo. No se dispone de informacion sobre el numero de tokens de audio, la composicion detallada del dataset ni sobre si se emplearon tecnicas de RLHF o DPO (no aplicables a una tarea de separacion de audio). La innovacion tecnica destacable es la prediccion dinamica de fronteras de banda, que permite al modelo adaptar la particion frecuencial al contenido de cada mezcla en lugar de asumir una separacion espectral fija.

## Capacidades

- Separacion de fuentes de audio en tres categorias: musica, efectos de sonido y voz.
- Procesamiento de audio monocanal a 44,1 kHz, orientado a bandas sonoras cinematograficas.
- Prediccion de las fronteras de frecuencia de cada banda (Dynamic Band Splitting) via salida auxiliar.
- Inferencia por fragmentos con overlap-add (6 s de ventana, 3 s de solapamiento) para audio de duracion arbitraria.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, vision ni tool calling (no es un modelo multimodal de lenguaje).

## Casos de uso

- Restauracion de bandas sonoras cinematograficas: descomponer la mezcla final en dialogos, musica y efectos para remezclar o regrabar una pista aislada, gracias a la separacion especifica de las tres categorias y al soporte de audio a 44,1 kHz.
- Creacion de pistas de doblaje o localizacion: extraer la pista de voz limpia para sustituir dialogos o para alimentar un posterior reconocimiento automatico del habla, aprovechando el SI-SDR de 15,90 dB en voz.
- Postproduccion y diseno sonoro: aislar los efectos de sonido para reutilizarlos o limpiarlos en una nueva produccion, util por la separacion explicita de la categoria SFX.
- Limpieza de archivos de archivo audiovisual: eliminar musica de fondo o efectos de grabaciones historicas antes de su digitalizacion, con un modelo de apenas 1 M de parametros y licencia permisiva.
- Extraccion de musica para recomendacion o analisis: obtener la pista musical de trailers o cortos para catalogacion y sistemas de recomendacion, con inferencia ligera en CPU.
- Pipeline de investigacion en separacion de audio: usar el modelo como linea base reproducible con salida de fronteras de banda para estudiar segmentacion dinamica en frecuencia, dado que el codigo y la configuracion de entrenamiento son publicos.
- Herramientas de edicion en el navegador o en local: al tener 1 M de parametros y pesos safetensors ligeros, puede integrarse en aplicaciones de escritorio o demos interactivas sin requerir GPU dedicada.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de test DnR v2 (973 pistas), metrica SI-SDR en dB:

| Fuente | Music | Speech | SFX | Avg. |
|---|---|---|---|---|
| DBS-TIGER (DnR v2 test) | 7,78 | 15,90 | 6,70 | 10,13 |

No se han publicado resultados comparativos con otros modelos (como Demucs o separadores de dialogo) en la informacion disponible, ni datos de MMLU, HumanEval, GSM8K u otros benchmarks de texto, que no aplican a este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 1,01 M de parametros y ventanas de 6 s a 44,1 kHz, la huella es minima (del orden de centenares de MB incluyendo activaciones y audio en memoria).
- GPU recomendadas: no se especifican; por tamano, cualquier GPU consumer seria suficiente y tambien cabe en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1-2 GB de memoria libre (RTX 4090, RTX 3060, GTX 1650, incluso integradas).
- Opciones de despliegue: libreria propia `dbs` instalada desde GitHub (`pip install git+https://github.com/JusperLee/Dynamic-Band-Splitting.git`), con `DBSTIGER.from_pretrained` y la funcion `separate` en modo chunked. No constan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de comparativas publicadas con modelos alternativos en la informacion proporcionada. Como referencia de categoria (separacion de audio en musica/voz/efectos), no se han incluido datos de otros separadores como Demucs, HDemucs o sistemas de separacion de dialogo, por lo que la comparativa se marca como no disponible.

| Modelo | Parametros | Contexto/ventana | SI-SDR (DnR v2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DBS-TIGER (DnR v2) | 1,01 M | 6 s (hop 3 s) | 10,13 dB avg. | Apache 2.0 | Hugging Face (repo ligerisimo) |
| Alternativas de separacion de audio | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos en la informacion disponible; al entrenarse sobre DnR v2, su comportamiento puede degradarse con generos musicales, idiomas o efectos poco representados en ese conjunto.
- Riesgo de artefactos y separacion imperfecta: el SI-SDR medio es 10,13 dB, con SFX en 6,70 dB; las pistas separadas pueden contener bleeding entre fuentes, especialmente en efectos de sonido.
- Limitaciones de entrada: el modelo espera audio mono a 44,1 kHz; las mezclas estereo deben convertirse a mono (promedio de canales) antes de la inferencia.
- No es un modelo de lenguaje: no soporta texto, tool calling ni agentes; no debe usarse para tareas fuera de separacion de audio.
- Restricciones de licencia: Apache 2.0, que permite uso comercial, modificacion y redistribucion con atribucion y cumplimiento de los terminos de la licencia; no se indican restricciones adicionales.
- Caveats de produccion: el repositorio en Hugging Face pertenece a Allinsama, mientras que la model card y el codigo referencian a JusperLee; conviene verificar la procedencia y reproducibilidad de los pesos antes de integrarlos en un pipeline productivo. El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa conocida.

## Enlaces

- [Hugging Face: Allinsama/JusperLee__DBS-TIGER-DnR](https://huggingface.co/Allinsama/JusperLee__DBS-TIGER-DnR)
- [Paper (arXiv 2610.14993)](https://arxiv.org/abs/2610.14993)
- [PDF del paper](https://arxiv.org/pdf/2610.14993)
- [Pagina del paper en HF](https://huggingface.co/papers/2610.14993)
- [Codigo: Dynamic-Band-Splitting](https://github.com/JusperLee/Dynamic-Band-Splitting)
- [Configuracion de entrenamiento (dbs_tiger.yaml)](https://github.com/JusperLee/Dynamic-Band-Splitting/blob/main/configs/dnr/dbs_tiger.yaml)
- [Pagina del proyecto](https://cslikai.cn/Dynamic-Band-Splitting/)
- [Demo en Hugging Face Spaces](https://huggingface.co/spaces/JusperLee/DBS-Demo)
