# izureta/nano-guitar-pitch

## Resumen

Nano Guitar Pitch es un modelo de transcripcion automatica de audio a MIDI desarrollado por izureta, publicado en Hugging Face bajo el identificador `izureta/nano-guitar-pitch`. Su proposito es convertir una pista de guitarra aislada en una secuencia de notas con tono MIDI, tiempo de inicio y tiempo de fin en milisegundos, exportable a MIDI o JSON. Es un checkpoint de PyTorch de 208.003 parametros y 866 KB, lo que lo situa en la categoria de modelos ultraligeros orientados a inferencia en CPU o dispositivos con recursos muy limitados.

El modelo cubre el rango E2-B6 con pasos temporales de 20 ms y soporta acordes. Su relevancia radica en su tamano minimo combinado con una tarea especializada: la transcripcion monofonica y polifonica de guitarra, un problema donde los modelos genericos de audio a MIDI suelen ser mucho mas pesados. No obstante, el repositorio no incluye pipeline declarado, licencia, idiomas ni pesos visibles en el momento de la consulta, y la model card advierte que el modelo no predice cuerdas, trastes ni bends.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal con features de audio multi-resolucion, contexto armonico y GRU bidireccional |
| Parametros totales | 208.003 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa audio en pasos de 20 ms; rango de pitch E2-B6) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de audio, no de texto) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`weights.pt`) |

## Arquitectura y entrenamiento

La arquitectura combina features de audio multi-resolucion, contexto armonico y una GRU bidireccional. El modelo opera sobre audio de guitarra aislada y produce eventos de nota con pitch MIDI, inicio y fin en milisegundos, con una resolucion temporal de 20 ms. La salida MIDI tiene velocity fija y el modelo no predice cuerdas, trastes ni bends.

El entrenamiento se realizo sobre 2.040 archivos procedentes de los datasets GuitarSet, GAPS y EGDB, durante 2.400 pasos con semilla 521. La model card no detalla la composicion exacta del dataset ni si se emplearon tecnicas de aumento de datos o regularizacion. La evaluacion reportada usa F1 medio por archivo, con criterios de coincidencia de pitch en ventana de 50 ms para onset, tolerancia de 50 ms o 20% de la duracion de la nota para offset, y comprobacion de actividad de pitch cada 25 ms para el frame. La model card advierte que el conjunto de test de GuitarSet comparte los mismos seis interpretes que el entrenamiento y que experimentos anteriores usaron parte del material de test, por lo que las cifras reflejan una evaluacion repetida.

## Capacidades

- Transcripcion de audio de guitarra a eventos de nota con pitch MIDI, inicio y fin en milisegundos.
- Soporte de acordes (polifonia) dentro del rango E2-B6.
- Exportacion a MIDI y a JSON.
- Resolucion temporal de 20 ms en la deteccion de eventos.
- Procesamiento de una pista de guitarra aislada; la model card indica que hay que aislar la guitarra antes de transcribir una mezcla completa.
- No predice cuerdas, trastes ni bends.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues de texto, al ser un modelo de audio especializado.
- No se documenta modo de pensamiento ni etiquetas think.

## Casos de uso

- Transcripcion de grabaciones de guitarra para generar partituras o tablaturas: el modelo convierte una pista aislada en eventos MIDI con pitch e instantes de inicio y fin, adecuado para flujos de notacion musical donde no se requiere prediccion de trastes.
- Analisis de interpretaciones en investigacion musical: al cubrir E2-B6 con pasos de 20 ms y soportar acordes, permite extraer secuencias de notas para estudios de armonia, ritmo o comparacion entre interpretes.
- Sincronizacion de audio y MIDI en produccion musical: la exportacion a MIDI con tiempos en milisegundos facilita alinear una pista de guitarra con un DAW o con pistas virtuales.
- Prototipado de aplicaciones de practica de guitarra: el modelo puede alimentar herramientas que muestren las notas detectadas en tiempo casi real sobre una grabacion aislada, gracias a su tamano de 208.003 parametros y su inferencia ligera.
- Etiquetado automatico de datasets de audio: al ser un checkpoint de 866 KB, puede ejecutarse en lote sobre colecciones de pistas de guitarra para generar anotaciones preliminares de pitch y onset.
- Integracion en pipelines de recuperacion musical: los eventos JSON con pitch, inicio y fin pueden indexarse para busqueda por similitud melodica o armonica.
- Educacion musical y correccion de transcripciones: el modelo sirve como primera pasada que un musico revisa, especialmente en pasajes monofonicos donde el F1 de onset reportado es mas alto.

## Benchmarks y rendimiento

La model card reporta F1 medio por archivo en tres conjuntos. Las metricas son OnP (coincidencia de pitch en ventana de 50 ms de onset), OnPOff (fin dentro de 50 ms o 20% de la duracion de la nota, lo que sea mayor) y Frm (actividad de pitch cada 25 ms).

| Dataset | Archivos | OnP | OnPOff | Frm |
|---|---:|---:|---:|---:|
| GuitarSet | 240 | 0,902 | 0,790 | 0,900 |
| GAPS | 30 | 0,910 | 0,599 | 0,759 |
| EGDB | 150 | 0,874 | 0,547 | 0,748 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 208.003 parametros y 866 KB de pesos, el modelo cabe holgadamente en cualquier GPU consumer y previsiblemente en CPU.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU consumer (por ejemplo, GTX 1060, RTX 3060, RTX 4090) es suficiente, y tambien es viable en CPU.
- Cabe en consumer GPU: si, con margen amplio.
- Opciones de despliegue: el paquete del proyecto se instala con `python -m pip install .` en Python 3.10+ y se usa mediante la clase `Transcriber` o la CLI `nano-guitar-pitch`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos de transcripcion de guitarra a MIDI en la informacion proporcionada. La model card no menciona alternativas ni referencias externas.

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nano Guitar Pitch | 208.003 | Pasos de 20 ms, rango E2-B6 | OnP 0,874-0,910 segun dataset | no disponible | Hugging Face (`izureta/nano-guitar-pitch`) |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia no disponible: no puede confirmarse el uso comercial ni las condiciones de redistribucion.
- El modelo requiere una pista de guitarra aislada; la model card indica que hay que separar la guitarra antes de transcribir una mezcla completa.
- No predice cuerdas, trastes ni bends, lo que limita su utilidad para tablaturas detalladas.
- La velocity del MIDI exportado es fija.
- El conjunto de test de GuitarSet comparte los mismos seis interpretes que el entrenamiento y experimentos previos usaron material de test, por lo que las metricas reportadas pueden estar optimistas.
- El rendimiento de offset (OnPOff) cae notablemente en GAPS (0,599) y EGDB (0,547) frente a GuitarSet (0,790), lo que sugiere menor fiabilidad en la deteccion de finales de nota fuera del dominio de entrenamiento.
- No hay informacion sobre sesgos, alucinacion en sentido generativo ni limitaciones de idioma, al no ser un modelo de texto.
- El repositorio figura con 0 descargas y 0 likes y un tamano de 0,0 GB en el momento de la consulta, lo que puede indicar que los pesos no estan disponibles o que el repositorio es reciente.
- No se documentan cuantizaciones ni formatos alternativos a PyTorch.

## Enlaces

- Hugging Face: https://huggingface.co/izureta/nano-guitar-pitch
- Perfil del autor: https://huggingface.co/izureta
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
