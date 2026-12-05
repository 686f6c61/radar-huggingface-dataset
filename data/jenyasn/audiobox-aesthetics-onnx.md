# jenyasn/audiobox-aesthetics-onnx

## Resumen

Audiobox Aesthetics es un modelo de evaluacion automatica de calidad de audio desarrollado por Meta (FAIR / Reality Labs) que puntua una pieza de audio sin necesidad de una referencia, en cuatro ejes independientes: disfrute del contenido (CE), utilidad del contenido (CU), complejidad de produccion (PC) y calidad de produccion (PQ). Cada eje se devuelve en una escala aproximada de 1 a 10. El modelo se basa en WavLM y esta descrito en el paper arXiv:2502.05139.

Este repositorio concreto, `jenyasn/audiobox-aesthetics-onnx`, no es un modelo nuevo ni un reentrenamiento: es una exportacion a ONNX de los pesos originales de `facebook/audiobox-aesthetics`, publicada por un tercero. Su interes practico es que permite ejecutar el modelo sin depender de PyTorch, lo que simplifica el despliegue en entornos de produccion con ONNX Runtime, y que la normalizacion por eje (media y desviacion tipica del checkpoint) ya esta incluida dentro del grafo, de modo que las salidas son directamente interpretables.

El modelo resuelve un problema concreto: la evaluacion objetiva y sin referencia de calidad de voz, musica y sonido, algo util para filtrar datasets de audio, monitorizar pipelines de sintesis o priorizar contenido. El repositorio ocupa 0,4 GB, contiene un unico grafo de 416 MB en float32 con opset 17 y no registra descargas ni interacciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | WavLM (transformer sobre representaciones de audio), exportado a ONNX |
| Parametros totales | no disponible (el grafo ONNX ocupa 416 MB en float32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventanas de 10 s (160.000 muestras a 16 kHz); el audio completo se procesa por ventanas y se agrega |
| Tipos de cuantizacion | no disponible; el repositorio solo distribuye pesos float32 (opset 17) |
| Idiomas soportados | no disponible (el modelo evalua audio, no genera texto; el paper cubre voz, musica y sonido) |
| Licencia | CC-BY 4.0 |
| Formato de pesos | ONNX (`audiobox-aesthetics.onnx`, 416.017.844 bytes, SHA-256 `ff86086d28f9a3a259c4cd26c39f0b069e20582ba5e8c4e072de0a8e54e7a3cf`) |

Interfaz del grafo:

| | Nombre | Forma | Descripcion |
|---|---|---|---|
| Entrada | `wav` | [1, 160000] float32 | una ventana de 10 s, 16 kHz mono (canales promediados) |
| Entrada | `mask` | [1, 160000] bool | verdadero donde hay audio real, falso en el relleno de ceros |
| Salida | `scores` | [1, 4] float32 | CE, CU, PC, PQ |

## Arquitectura y entrenamiento

El modelo original de Meta emplea una arquitectura basada en WavLM, un transformer que opera sobre representaciones de audio, y produce cuatro cabezas de regresion correspondientes a los ejes CE, CU, PC y PQ. La evaluacion es sin referencia: no se compara contra un audio limpio o patron, sino que el modelo estima la calidad directamente a partir de la senal. Este repositorio no aporta informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO; esos detalles corresponden al paper original y a la model card de `facebook/audiobox-aesthetics`.

La innovacion tecnica de esta version concreta es la exportacion a ONNX con opset 17 y la incorporacion de la desnormalizacion dentro del grafo: la media y la desviacion tipica por eje del checkpoint forman parte del calculo, de modo que `scores` sale ya en la escala 1-10 sin postprocesado. El autor documenta dos comprobaciones de fidelidad: frente a PyTorch en una ventana con mascara parcial, la diferencia maxima absoluta es de 4,3e-6; frente al `AesPredictor` del paquete original en float32 sobre una cancion de 30 s, todos los ejes quedan dentro de 3e-6. El script `export.py` permite reconstruir y verificar el archivo.

El procedimiento de inferencia para un archivo completo, tal como lo describe la model card, es: remuestrear a 16 kHz, promediar canales, cortar en ventanas de 10 s cada 10 s, rellenar con ceros la ultima ventana (con la mascara a falso en el relleno), ejecutar cada ventana y promediar cada eje sobre las ventanas ponderando por la longitud de audio real de cada una.

## Capacidades

- Evaluacion de calidad de audio sin referencia en cuatro ejes: CE (disfrute del contenido), CU (utilidad del contenido), PC (complejidad de produccion) y PQ (calidad de produccion), con salidas en escala aproximada de 1 a 10.
- Procesamiento de voz, musica y efectos de sonido, segun el alcance del paper original.
- Puntuacion por ventanas de 10 s con agregacion ponderada por longitud de audio real, lo que permite evaluar archivos de duracion arbitraria.
- Manejo explicito de relleno mediante la mascara booleana, que evita que los ceros de padding contaminen la puntuacion.
- Ejecucion sin PyTorch gracias al formato ONNX, integrable en runtimes de inferencia ligeros.
- No es un modelo generativo: no produce texto, no soporta tool calling, no tiene modo de razonamiento ni capacidades de agente.

## Casos de uso

- Filtrado de datasets de audio: puntuar automaticamente miles de clips de voz o musica con PQ y CU para descartar grabaciones de baja calidad antes de usarlas en el entrenamiento de otros modelos, sin necesidad de escucha manual.
- Control de calidad en pipelines de sintesis de voz: ejecutar el modelo sobre cada audio generado por un TTS y rechazar o regenerar las muestras con PQ por debajo de un umbral, aprovechando que la exportacion ONNX se integra en servicios de inferencia sin PyTorch.
- Monitorizacion de emisiones de radio o podcast: puntuar por ventanas de 10 s y detectar tramos con caidas de calidad de produccion (ruido, clipping, micros mal ecualizados) para alertar al equipo tecnico.
- Curacion de bibliotecas musicales: ordenar un catalogo por CE y PQ para construir listas de reproduccion o destacar contenido, usando la escala 1-10 ya desnormalizada como criterio directo.
- Evaluacion de modelos generativos de musica y sonido: comparar la calidad media de las salidas de distintos sistemas generativos sobre el mismo conjunto de prompts, con una metrica objetiva y reproducible.
- Investigacion en percepcion de audio: usar los cuatro ejes como variables dependientes en estudios sobre preferencia humana, correlacionando las puntuaciones del modelo con valoraciones subjetivas recogidas en pruebas con oyentes.
- Despliegue en dispositivos o entornos embebidos: al ser un grafo ONNX de 416 MB en float32, puede ejecutarse con ONNX Runtime en CPU o GPU sin el stack de PyTorch, lo que simplifica la integracion en servicios ya existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente documenta verificaciones de equivalencia numerica entre la exportacion ONNX y la implementacion de referencia en PyTorch (diferencia maxima de 4,3e-6 en una ventana con mascara parcial y de 3e-6 por eje en una cancion de 30 s), que miden fidelidad de la conversion, no calidad del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: el grafo en float32 ocupa 416 MB, por lo que la huella de pesos ronda los 0,4 GB; a ello hay que sumar activaciones y buffers de la ventana de 160.000 muestras, no cuantificados en la informacion disponible.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, cualquier GPU consumer con al menos 2 GB de VRAM libre deberia poder alojar los pesos, aunque no se documentan requisitos oficiales.
- Cabe en GPU consumer: previsiblemente si, dado el tamano del grafo, si bien no hay confirmacion del autor.
- Opciones de despliegue: ONNX Runtime (CPU o GPU) es la via natural; el repositorio no menciona soporte para vLLM, llama.cpp, Ollama ni TGI, que ademas no aplican a un modelo de clasificacion de audio.
- Latencia y throughput: no disponible. Dependen del hardware, del runtime y del numero de ventanas de 10 s por archivo.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| jenyasn/audiobox-aesthetics-onnx | Evaluacion de calidad de audio sin referencia (WavLM) | no disponible (grafo de 416 MB) | ventanas de 10 s | CC-BY 4.0 | ONNX | Hugging Face |
| facebook/audiobox-aesthetics | Evaluacion de calidad de audio sin referencia (WavLM) | no disponible | ventanas de 10 s | CC-BY 4.0 | PyTorch | Hugging Face |
| NISQA | Evaluacion de calidad de voz | no disponible | no disponible | no disponible | PyTorch | Codigo abierto |
| DNSMOS | Evaluacion de calidad de voz (MOS proxy) | no disponible | no disponible | no disponible | ONNX / PyTorch | Codigo abierto |

La comparativa se limita a caracteristicas estructurales: la exportacion ONNX de este repositorio es funcionalmente equivalente al checkpoint original de Meta, con la ventaja de no requerir PyTorch y la desventaja de no ofrecer variantes cuantizadas. NISQA y DNSMOS se incluyen como referencias de la misma categoria (evaluacion de calidad de audio), pero no se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de evaluacion, no generativo: no produce texto, codigo ni audio; cualquier expectativa de generacion es erronea.
- Sesgos: no documentados en la informacion disponible; al ser un modelo entrenado por Meta sobre datos no descritos aqui, pueden existir sesgos hacia determinados generos musicales, acentos o condiciones de grabacion.
- Riesgo de alucinacion en sentido estricto no aplica, pero las puntuaciones son estimaciones automaticas y pueden no correlacionar con la percepcion humana en dominios alejados de los datos de entrenamiento.
- Limitacion de contexto: cada ventana cubre 10 s; la agregacion para archivos largos es una media ponderada, lo que puede diluir defectos localizados y no captura estructura musical de largo alcance.
- Idiomas: no disponible; el modelo evalua audio y no se documenta el comportamiento por idioma.
- Licencia CC-BY 4.0: permite uso comercial con atribucion a Meta y a los autores originales; este repositorio solo convierte los pesos y no fue reentrenado.
- Repositorio de terceros con 0 descargas y 0 likes: no hay garantia de mantenimiento, soporte ni actualizaciones; conviene verificar el SHA-256 del archivo antes de usarlo en produccion.
- Solo se distribuyen pesos float32: no hay versiones cuantizadas oficiales en este repositorio, lo que limita la reduccion de memoria y el despliegue en hardware muy restringido.

## Enlaces

- Repositorio ONNX: https://huggingface.co/jenyasn/audiobox-aesthetics-onnx
- Modelo original: https://huggingface.co/facebook/audiobox-aesthetics
- Paper: https://arxiv.org/abs/2502.05139
- Codigo oficial: https://github.com/facebookresearch/audiobox-aesthetics
