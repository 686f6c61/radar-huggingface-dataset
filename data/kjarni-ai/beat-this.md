# kjarni-ai/beat-this

## Resumen

Beat This! (beat-this) es un modelo de seguimiento de pulsos y tiempos fuertes (beat y downbeat tracking) para grabaciones musicales, desarrollado originalmente por Francesco Foscarin, Jan Schlüter y Gerhard Widmer en el Institute of Computational Perception de la JKU Linz. Predice la posicion de cada pulso y del primer pulso de cada compas (downbeat) a una resolucion de 50 frames por segundo, es decir, con precision de 20 ms sobre la linea temporal del audio.

El modelo tiene 20,3 millones de parametros y pesa aproximadamente 78 MB en el checkpoint original. Esta ficha corresponde a la conversion a safetensors realizada por kjarni-ai para la libreria Kjarni: los tensores son identicos al checkpoint original, con dos tensores adicionales extraidos del codigo original (`rotary.freqs` para las embeddings rotatorias y `mel.fb` para el banco de filtros mel de 128 bandas, escala Slaney, de 30 Hz a 11 kHz). Se distribuye bajo licencia MIT.

Su relevancia radica en que elimina el postprocesado basado en DBN (Dynamic Bayesian Network) que era habitual en el estado del arte en beat tracking, aplicando directamente el modelo sobre logits de beat y downbeat. La reproduccion de la inferencia original en Kjarni coincide en menos de 2e-3 en los logits y produce los mismos instantes de beat y downbeat en los audios de prueba, incluido uno de duracion superior a la ventana de 30 s del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con embeddings rotatorias (rotary embeddings) compartidas entre capas de atencion; procesa espectrogramas mel |
| Parametros totales | 20.318.592 (~20,3 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 s, con resolucion temporal de 50 frames/s |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (audio); no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (checkpoint original convertido; tamano del repo 0,1 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer con embeddings rotatorias aplicadas en las capas de atencion, que opera sobre espectrogramas mel calculados con torchaudio (128 bandas, escala Slaney, rango de 30 Hz a 11 kHz, banco de filtros incluido en el repositorio como `mel.fb`). La salida son logits de beat y de downbeat a 50 Hz, lo que permite localizar pulsos y tiempos fuertes con una resolucion temporal de 20 ms. No utiliza postprocesado DBN, a diferencia de los sistemas clasicos de beat tracking, que dependian de un modelo dinamico bayesiano para convertir las activaciones en secuencias de pulsos.

El checkpoint distribuido es el modelo final de la publicacion original ("final0"), con los mismos tensores que el checkpoint de origen mas los dos tensores auxiliares mencionados. El metodo de entrenamiento detallado, la composicion del dataset y el uso de tecnicas como RLHF o DPO no se especifican en la informacion disponible; para ello debe consultarse el articulo de ISMIR 2024 referenciado en la model card. La inferencia en Kjarni reproduce los logits del codigo original con un error inferior a 2e-3 y genera los mismos instantes de beat y downbeat en los audios de prueba; el config.json recoge los hiperparametros del checkpoint original.

## Capacidades

- Deteccion de pulsos (beat tracking) sobre audio musical a 50 frames por segundo (resolucion de 20 ms).
- Deteccion de downbeats: identifica el primer pulso de cada compas, lo que permite inferir el compas y la estructura metrica.
- Clasificacion de audio musical mediante logits de beat y downbeat.
- Procesado de grabaciones mas largas que la ventana de 30 s del modelo, con resultados equivalentes a los del codigo original segun la model card.
- Interfaz a traves de la libreria Kjarni, compatible con el pipeline `audio-classification` del Hub.
- Prediccion directa sin postprocesado DBN.
- No se documentan capacidades de generacion de texto, tool calling, agentes ni vision.

## Casos de uso

- Analisis de estructura ritmica en bibliotecas musicales: detectar beats y downbeats de forma automatica para indexar y clasificar un catalogo por tempo y compas. El modelo procesa espectrogramas mel y devuelve activaciones a 50 Hz, suficiente para derivar BPM y posicion de compas.
- Sincronizacion de musica en aplicaciones de reproduccion: alinear visualizaciones, letras o efectos de luces con los pulsos y el inicio de cada compas gracias a la resolucion temporal de 20 ms.
- Produccion musical y edicion asistida: localizar los tiempos de compas en grabaciones para cuantizar, recortar o hacer loop de secciones con precision de pulso.
- Generacion musical y acompanamiento automatico: usar la salida de beat y downbeat como entrada para modelos de generacion condicionados al ritmo, por ejemplo para alinear improvisacion o bateria generativa con una grabacion existente.
- Investigacion en MIR (Music Information Retrieval): reproducir la linea base del articulo de ISMIR 2024 sin el postprocesado DBN, para comparar tecnicas de tracking o entrenar modelos derivados.
- Sincronizacion de DJ y transiciones: detectar downbeats para hacer coincidir el primer pulso de compas entre dos pistas y automatizar transiciones.
- Extraccion de caracteristicas para señalizacion o danza: alinear anotaciones de movimiento y video con los pulsos musicales usando los instantes de beat predichos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de rendimiento reportada es la equivalencia de inferencia respecto al codigo original: los logits de beat y downbeat coinciden con un error maximo de 2e-3 y los instantes predichos son identicos en los audios de prueba, incluido uno de mas de 30 s.

## Requisitos de hardware

- Con 20,3 M de parametros (78 MB en el checkpoint), la inferencia cabe holgadamente en cualquier GPU de consumo; el modelo puede ejecutarse en CPU para audios cortos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM libre; RTX 4090, A100 o H100 estan sobredimensionadas para este modelo y solo tendrian sentido con procesamiento por lotes masivo.
- Ventana de 30 s por inferencia: audios mas largos se procesan por segmentos con los resultados equivalentes reportados por la model card.
- Opciones de despliegue: libreria Kjarni, indicada como `library_name` en el Hub. No se documentan otras opciones (vLLM, llama.cpp, Ollama, TGI no son aplicables a un modelo de clasificacion de audio de este tamano).
- Latencia y throughput estimados: no disponibles; dependen de la preparacion de los espectrogramas mel y del hardware.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas en la informacion proporcionada, por lo que la comparativa cuantitativa es no disponible. Como referencia cualitativa, el propio articulo de ISMIR 2024 situa a Beat This! frente a los sistemas clasicos de beat tracking con postprocesado DBN.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Beat This! (beat-this) | 20,3 M | 30 s de audio a 50 Hz | MIT | Hugging Face (Kjarni) y GitHub CPJKU | Sin postprocesado DBN |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Riesgo de alucinacion en el sentido de predicciones de beat o downbeat en pasajes sin pulso claro, silencios o musica no ritmica; la model card no documenta analisis de errores por genero o instrumentacion.
- Ventana de 30 s: las grabaciones mas largas requieren segmentacion; la model card afirma equivalencia con el original en un audio mas largo, pero no detalla la estrategia de solapamiento.
- Sesgos conocidos: no disponibles en la informacion proporcionada; los sesgos dependen del dataset de entrenamiento original, que no se describe en la model card.
- Idiomas: no aplica a audio; el rendimiento por genero musical o estilo no se documenta.
- Licencia MIT en codigo y pesos; el archivo LICENSE contiene la licencia original. Uso comercial permitido con atribucion, sin restricciones documentadas adicionales.
- Para produccion, validar la salida en dominios alejados de la distribucion de entrenamiento y tener en cuenta que el pipeline del Hub es `audio-classification` con la libreria Kjarni, no un endpoint de inferencia estandar de transformers.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de comunidad ni mantenimiento posterior a la conversion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kjarni-ai/beat-this
- Repositorio original Beat This!: https://github.com/CPJKU/beat_this
- Libreria Kjarni: https://github.com/kjarni-ai/kjarni
- Articulo: Foscarin, Schlüter y Widmer, "Beat this! Accurate beat tracking without DBN postprocessing", ISMIR 2024 (proceedings de la 25th International Society for Music Information Retrieval Conference)
