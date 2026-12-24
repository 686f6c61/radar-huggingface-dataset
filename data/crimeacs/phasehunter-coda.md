# crimeacs/PhaseHunter-Coda

## Resumen
PhaseHunter-Coda es una red neuronal pequena (2,67 millones de parametros, 11 MB) disenada para la deteccion de clics, inicios y finales de codas de cachalote en grabaciones acusticas pasivas submarinas. Lo desarrolla el usuario crimeacs y deriva de PhaseHunter, un detector de fases sismicas, trasladando la idea de localizar eventos transitorios a la bioacustica marina. El modelo procesa audio de 32 kHz o superior y produce, para cada milisegundo, tres puntuaciones independientes: clic, inicio de coda y fin de coda.

Es relevante porque el monitoreo acustico pasivo de cetaceos genera horas de grabacion que requieren automatizacion fiable: el modelo logra F1 de 0,955 en deteccion de clics y 0,766 en inicios de coda en el conjunto de Dominica, con un error medio de 0,48 ms en la localizacion del inicio de cada coda, muy por encima de metodos clasicos basados en energia o filtros de clic. Se distribuye bajo licencia Apache 2.0 en PyTorch (safetensors) y ONNX para navegador, con pesos de tres semillas (42, 137 y 2026) y dos versiones (v3 y v4).

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | U-Net 1D con atencion; entrada de envolventes en 3 bandas de frecuencia a 1000 muestras/s; salida multitarea (clic, inicio de coda, fin de coda) por milisegundo |
| Parametros totales | 2,67 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de inferencia por tramos; ejemplo de 3 s a 1 kHz de sobremuestreo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de audio); no obstante, las grabaciones empleadas son acustica marina, sin idioma natural |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch) y ONNX (para navegador) |

## Arquitectura y entrenamiento
PhaseHunter-Coda es una U-Net 1D con mecanismo de atencion. La senal de entrada se transforma en envolventes de amplitud en tres bandas de frecuencia, remuestreadas a 1000 Hz (una prediccion por milisegundo). La red recibe esos tres canales y emite tres cabeceras logisticas que estiman, para cada instante, si hay un clic, si empieza una coda y si termina. La implementacion de referencia esta en `model/phasehunter_coda.py` dentro del repositorio, y el detalle arquitectonico en `model/ARCHITECTURE.md`.

El entrenamiento parte de la idea del detector sismico PhaseHunter: localizar eventos transitorios con precision sub-milisegundo en lugar de clasificar fragmentos completos. La model card no especifica el numero de tokens, la composicion exacta del dataset ni si se empleo RLHF o DPO; solo menciona que existen tres ejecuciones de entrenamiento con semillas 42, 137 y 2026, y que los pesos publicados corresponden a la semilla 137. Los datos de entrenamiento y evaluacion se relacionan con el dataset OpenWhale del mismo autor y con grabaciones de Dominica y una segunda coleccion no identificada.

## Capacidades
- Deteccion de clics individuales de cachalote en audio submarino, con una puntuacion por milisegundo.
- Segmentacion temporal de codas: prediccion del instante de inicio y fin de cada rafaga de clics.
- Localizacion precisa de inicios de coda (error medio de 0,48 ms en Dominica con la version 3).
- Entrada en audio mono a 32 kHz o superior; conversion interna a envolventes en tres bandas.
- Exportacion a ONNX para ejecucion en navegador y en linea (la version 4 es la que se usa en el sitio en vivo).
- Incluye un detector adicional en la carpeta `live/` para ballena azul, rorcual comun, yubarta y ballena franca, ademas de una comprobacion de sonar y un servicio de votacion.
- No realiza generacion de texto, razonamiento linguistico, codigo ni matematicas; su dominio es exclusivamente la bioacustica marina.

## Casos de uso
- Monitorizacion acustica pasiva de poblaciones de cachalote: procesar horas de grabaciones de hidrofonos y obtener automaticamente marcas temporales de codas para estudiar frecuencias de vocalizacion y estructura social. El modelo ofrece una puntuacion por milisegundo y un F1 de 0,939 en la segunda coleccion, adecuado para pre-filtrado a gran escala.
- Analisis de repertorios de codas: separar cada coda del fondo y medir su duracion e intervalo entre clics, util para clasificar dialectos y repertorios entre grupos de cachalotes.
- Deteccion en tiempo casi real en estaciones costeras: el modelo pesa 11 MB y funciona con una salida por milisegundo, por lo que puede ejecutarse en hardware modesto junto a un detector de sonar para descartar senales antropogenicas.
- Procesado en navegador con ONNX: el archivo ONNX permite clasificar grabaciones de usuario directamente en el cliente sin servidor, como en la demo interactiva del autor para escuchar y votar grabaciones.
- Etiquetado asistido para creacion de datasets: la salida de clics y de inicio/fin de coda sirve para reducir el trabajo manual al construir nuevas anotaciones; el propio autor lo usa en el dataset OpenWhale.
- Investigacion comparativa de metodos de deteccion: los pesos y el script de referencia, junto con `benchmark/bakeoff_results.json`, permiten reproducir la comparativa contra detectores basados en energia y filtros clasicos.
- Despliegue en embarcaciones o boyas con recursos limitados: con 2,67 millones de parametros y formato safetensors de 11 MB, cabe en microcontroladores de placa o en CPU sin GPU, y puede integrarse en pipelines de Python con PyTorch.

## Benchmarks y rendimiento
Los resultados publicados por el autor (version 3, media de tres semillas, con rango) se comparan con un detector tipo Bermant, un detector de energia y un filtro de clic clasico:

| Prueba | PhaseHunter-Coda, media (rango) | Red tipo Bermant | Detector de energia | Filtro de clic clasico |
|---|---:|---:|---:|---:|
| Dominica, clics, F1 | 0,955 (0,948-0,962) | 0,937 | 0,433 | 0,411 |
| Dominica, inicios de coda, F1 | 0,766 (0,760-0,778) | 0,414 | 0,190 | 0,140 |
| Dominica, error de inicio de coda | 0,48 ms (0,39-0,55) | 8,81 ms | 17,6 ms | 0,64 ms |
| Dominica, codas con todos los clics encontrados | 90,9 % (88,2-93,4) | 92,5 % | 98,9 % | 38,9 % |
| Segunda coleccion, clics, F1 | 0,939 (0,933-0,948) | 0,918 | 0,398 | 0,332 |
| Segunda coleccion, inicios de coda, F1 | 0,761 (0,745-0,773) | 0,384 | 0,144 | 0,060 |

Notas: el conjunto Dominica tiene 260 ventanas de 13 grabaciones (cuatro realizadas el mismo dia que las de entrenamiento con otra etiqueta); la segunda coleccion tiene 50 ventanas. El detector de energia encuentra casi todos los clics porque dispara con casi todo. Los resultados de la version 4 no se incluyen en esta comparativa; en grabaciones largas de un dia no visto, la version 4 encontro 161 de 172 inicios de coda con 799 falsos positivos extra, y con comprobaciones adicionales 142 inicios y 78 falsos positivos.

## Requisitos de hardware
- VRAM estimada: no disponible en la model card; con 2,67 millones de parametros y 11 MB de pesos, la inferencia en CPU es viable y la huella de memoria es muy reducida (inferior a 1 GB en la mayoria de configuraciones).
- GPU recomendadas: innecesaria; cualquier CPU moderna o GPU de gama baja (por ejemplo, GTX 1650 o superior) es suficiente. Tambien funciona en entornos sin GPU con PyTorch.
- Cabe en GPU de consumo: si, en practicamente cualquier modelo de los ultimos anos, y tambien en hardware edge.
- Opciones de despliegue: PyTorch (safetensors), ONNX Runtime (incluido archivo ONNX para navegador), integracion via `huggingface_hub` y script `live/detect.py`; compatible con despliegue en CPU en entornos Python.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. La salida es por milisegundo de audio, lo que implica inferencia paso a paso sobre tramos; el ejemplo del autor procesa 3 segundos de audio.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto / entrada | Rendimiento (clic F1 / inicio F1) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| PhaseHunter-Coda (v3) | 2,67 M | Audio mono, prediccion por ms | 0,955 / 0,766 (Dominica) | Apache 2.0 | Hugging Face y GitHub |
| Red tipo Bermant | no disponible | no disponible | 0,937 / 0,414 | no disponible | no disponible (implementada por el autor) |
| Detector de energia | no aplica (metodo clasico) | no disponible | 0,433 / 0,190 | no disponible | no disponible |
| Filtro de clic clasico | no aplica (metodo clasico) | no disponible | 0,411 / 0,140 | no disponible | no disponible |

No se identifican en la informacion disponible otros modelos abiertos comparables de deteccion de codas de cachalote con pesos publicados; los tres metodos restantes son implementaciones del propio autor para la comparativa.

## Limitaciones y advertencias
- Las puntuaciones de salida no son probabilidades calibradas: el autor recomienda elegir un umbral propio sobre grabaciones etiquetadas.
- El modelo fue entrenado y evaluado sobre cachalotes y grabaciones de Dominica y otra coleccion; no se garantiza generalizacion a otras especies o a otras condiciones acusticas.
- Grabaciones largas son mas dificiles: en un dia no visto, la version 4 produjo 799 falsos positivos extra para 161 inicios encontrados sin comprobaciones adicionales.
- El conjunto de evaluacion Dominica incluye cuatro grabaciones del mismo dia que las de entrenamiento con otra etiqueta, lo que puede introducir sesgo optimista; la segunda coleccion solo tiene 50 ventanas.
- La version 4 no ha pasado la comparativa publicada y genera menos marcas de clic que la version 3 en la muestra de ejemplo.
- Licencia Apache 2.0: permite uso comercial con atribucion; no se indican restricciones adicionales en la model card.
- No hay datos sobre cuantizacion ni sobre el comportamiento bajo audio con sonar o ruido antropogenico; el autor menciona un detector de sonar en la carpeta `live/`, pero no se documenta su rendimiento.
- El modelo no soporta generacion de texto ni tareas generales; cualquier aplicacion fuera de bioacustica de cetaceos no es adecuada.

## Enlaces
- Hugging Face: https://huggingface.co/crimeacs/PhaseHunter-Coda
- Repositorio PhaseHunter (detector de fases sismico originario): https://github.com/crimeacs/PhaseHunter
- Demo en vivo: https://crimeacs.github.io/phasehunter-coda-live/
- Biblioteca de grabaciones para votar: https://crimeacs.github.io/phasehunter-coda-live/library/
- Dataset OpenWhale: https://huggingface.co/datasets/crimeacs/OpenWhale
- Proyecto de investigacion whales2human: https://github.com/DenisSergeevitch/whales2human
- Documentacion de arquitectura: model/ARCHITECTURE.md (dentro del repositorio de Hugging Face)
- Resultados de la comparativa: benchmark/bakeoff_results.json (dentro del repositorio de Hugging Face)
