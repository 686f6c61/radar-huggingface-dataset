# ecorderoh81/pinza-guitarra-kong

## Resumen

`ecorderoh81/pinza-guitarra-kong` es un modelo de transcripción automática de guitarra (audio a notas MIDI) desarrollado por el usuario ecorderoh81 para el proyecto Pinza. Se trata de un ajuste fino del checkpoint de transcripción de piano de Kong et al. (2021), adaptado específicamente a grabaciones de guitarra mediante entrenamiento sobre los conjuntos GuitarSet y Guitar-TECHS. El modelo convierte una señal de audio de guitarra en eventos de nota con altura (MIDI), tiempo de inicio, tiempo de final y fuerza (velocity).

La arquitectura subyacente es una CRNN (red convolucional recurrente) que regresa tiempos de onset y offset junto con la velocidad de cada nota, con 88 clases de altura MIDI y una resolución temporal de 100 frames por segundo. El checkpoint publicado contiene 24 663 918 parámetros en fp32 (316 tensores) y pesa aproximadamente 98,7 MB. La parte de pedal del modelo original de piano fue eliminada durante el ajuste.

Su relevancia radica en que demuestra que un modelo de transcripción de piano puede transferirse con éxito a guitarra mediante ajuste fino con datos específicos del instrumento: el F-score en validación con GuitarSet pasa de 0,499 (modelo de piano sin ajustar) a 0,906 (modelo ajustado). Es un caso práctico de reutilización de checkpoints de transcripción musical para un instrumento distinto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (regresión de onset, offset y velocity por frame) |
| Parámetros totales | 24 663 918 (fp32, 316 tensores) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio; segmentos de 10 s durante entrenamiento, 160 000 muestras en inferencia) |
| Tipos de cuantización | no disponible (solo pesos fp32 publicados) |
| Idiomas soportados | no aplica (modelo de audio musical) |
| Licencia | CC BY 4.0 (obra derivada; base entrenada con MAESTRO, CC BY-NC-SA 4.0) |
| Formato de pesos | PyTorch `.pth` (`pinza-guitarra-025000.pth`, 98 750 182 bytes) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint de transcripción de piano de Kong et al. («High-resolution Piano Transcription with Pedals by Regressing Onset and Offset Times», TASLP 2021), una CRNN que opera a 100 frames por segundo sobre 88 clases de altura MIDI. El ajuste fino se realizó sobre GuitarSet (intérpretes 00 a 04, 300 pistas) y Guitar-TECHS completo (208 pistas, contando por separado señal directa y micrófono de amplificador; se corrigió el desfase audio-MIDI donde era grande y estable). La validación usó el intérprete 05 de GuitarSet (60 pistas), no visto en entrenamiento.

El ajuste consistió en 30 000 pasos, lote de 4, muestras de 10 s, tasa de aprendizaje inicial de 1e-5 y aumento de datos por transposición de ±2 semitonos. Se publica el paso 25 000, seleccionado por mejor F-score en validación (0,906 frente a 0,499 del modelo de piano sin ajustar). Respecto al original, los pesos de la parte de notas se ajustaron con guitarra y la parte de pedal se eliminó.

## Capacidades

- Transcripción de audio de guitarra a eventos de nota: altura MIDI, tiempo de inicio (onset), tiempo de final (offset) y fuerza (velocity).
- Detección de notas polifónicas (acordes y notas simultáneas), no solo melodía monofónica.
- Salida en eventos MIDI exportables, apta para generar partituras o archivos MIDI.
- Funciona sobre señal de audio mono a la frecuencia de muestreo esperada por `piano_transcription_inference` (`sample_rate`).
- No incluye detección de pedal (eliminada respecto al modelo base).
- No identifica cuerda ni traste de cada nota.
- No soporta tool calling, agentes ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Transcripción de grabaciones de guitarra a MIDI para producción musical: el modelo convierte una toma de guitarra en eventos de nota con altura, inicio, final y velocity, que pueden importarse en una DAW para editar o reasignar a un instrumento virtual.
- Generación de partituras y tablaturas asistidas: a partir de los eventos MIDI (altura, onset, offset) se puede construir una representación de partitura; conviene aplicar un filtro posterior de notas porque el modelo en solitario añade notas de más.
- Análisis musicológico y educativo: extracción de notas y tiempos para estudiar interpretaciones, comparar versiones de una misma pieza o generar material didáctico de guitarra.
- Etiquetado automático de datasets de audio de guitarra: el modelo puede preanotar notas para revisión humana en la construcción de corpus de transcripción.
- Integración en la aplicación Pinza: el modelo es el transcriptor que Pinza descarga la primera vez que transcribe una guitarra; dentro de Pinza, con su filtro de notas aparte, el F-score sube a 0,841 en las tomas de prueba.
- Búsqueda y sincronización musical: los eventos de nota permiten alinear una grabación con una partitura de referencia o localizar pasajes concretos por altura y tiempo.
- Prototipado de sistemas de acompañamiento o corrección: la salida de notas con tiempos sirve como entrada para motores que evalúan afinación, ritmo o ejecución.

## Benchmarks y rendimiento

Resultados en validación con GuitarSet (intérprete 05, 60 pistas, criterio de 50 ms):

| Modelo | F-score en validación |
|---|---|
| Modelo de piano sin ajustar | 0,499 |
| Este modelo (paso 25 000) | 0,906 |

Resultados con una guitarra real (pastilla MIDI Fishman, siete tomas no usadas en el ajuste; criterio de 300 ms para onset, más ancho que los 50 ms habituales por el barrido de cuerdas; el 97 % de los aciertos empieza a menos de 50 ms):

| Configuración | Precisión | Exhaustividad | F |
|---|---|---|---|
| Modelo de piano sin ajustar, solo | 0,474 | 0,596 | 0,518 |
| Este modelo, solo | 0,584 | 0,926 | 0,708 |
| Este modelo dentro de Pinza, con su filtro de notas | 0,829 | 0,857 | 0,841 |

El filtro de notas de la última fila no está en este repositorio: es un clasificador aparte entrenado con otras tres tomas de la misma guitarra. Con estos pesos solos se obtiene la segunda fila. El final y la fuerza no se puntúan en estas pruebas.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; los pesos ocupan unos 99 MB en fp32 (24,7 M de parámetros), por lo que la inferencia cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU consumer (por ejemplo, RTX 3060 o superior) acelera la inferencia, pero no es necesaria.
- Cabe en cualquier GPU consumer y en CPU.
- Opciones de despliegue: inferencia directa con PyTorch mediante la librería `piano-transcription-inference==0.0.6` (cargando los pesos manualmente, ver más abajo), o exportación a otros runtimes de PyTorch. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no es un modelo de lenguaje).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

Nota de carga: no usar el constructor `PianoTranscription(checkpoint_path=...)` de la librería, porque da por incompleto cualquier fichero de menos de 160 MB y lo sobrescribe con el modelo de piano. Cargar los pesos con `torch.load` sobre `Regress_onset_offset_frame_velocity_CRNN(frames_per_second=100, classes_num=88)` y asignarlos a una instancia de `PianoTranscription` creada con `__new__`, como se muestra en la model card.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (pinza-guitarra-kong) | 24,7 M | Segmentos de audio; 100 fps, 88 clases MIDI | F 0,906 en validación GuitarSet; F 0,708 en 7 tomas reales | CC BY 4.0 (base con MAESTRO CC BY-NC-SA 4.0) | Hugging Face |
| Checkpoint de piano de Kong et al. (base) | no disponible en la información | 100 fps, 88 clases MIDI, con pedal | F 0,499 en validación GuitarSet | CC BY 4.0 (entrenado con MAESTRO CC BY-NC-SA 4.0) | Zenodo 4034264 |
| Modelo dentro de Pinza con filtro de notas | no disponible | no disponible | F 0,841 en 7 tomas reales | no disponible | No incluido en este repositorio |

No se dispone de datos de otros transcriptores de guitarra en la información proporcionada.

## Limitaciones y advertencias

- En solitario, el modelo encuentra casi todas las notas pero añade de más: en las siete tomas de prueba, aproximadamente cuatro de cada diez notas sobran (precisión 0,584).
- No indica en qué cuerda ni en qué traste se toca cada nota.
- En una escucha con afinación Drop D perdió notas graves de la sexta cuerda.
- El final y la fuerza de las notas no se puntúan en las pruebas con guitarra real.
- Las métricas con guitarra real usan un criterio de 300 ms para onset, más ancho que los 50 ms habituales, por lo que no son comparables directamente con las de otros artículos.
- Advertencia de licencia: los pesos se publican como CC BY 4.0, pero el modelo base se entrenó con MAESTRO, un conjunto con licencia CC BY-NC-SA 4.0 (no comercial). Quien vaya a hacer un uso comercial debe valorarlo por su cuenta.
- El filtro de notas que mejora la precisión dentro de Pinza no está en este repositorio; es un clasificador aparte entrenado con otras tres tomas de la misma guitarra.
- Las pruebas con guitarra real son de una sola guitarra y un solo guitarrista, por lo que la generalización a otros instrumentos y estilos no está cuantificada.
- El modelo no está validado en la información disponible para otros instrumentos ni para audio con ruido o mezclas complejas.

## Enlaces

- Hugging Face: https://huggingface.co/ecorderoh81/pinza-guitarra-kong
- Modelo base de piano (Kong et al.): https://zenodo.org/records/4034264
- Dataset GuitarSet: https://zenodo.org/records/3371780
- Dataset Guitar-TECHS: https://zenodo.org/records/14963133
- Paper de Kong et al. (TASLP 2021): https://doi.org/10.1109/TASLP.2021.3121991
- Paper de Guitar-TECHS (ICASSP 2025): https://doi.org/10.1109/ICASSP49660.2025.1088
- Dataset MAESTRO: https://magenta.tensorflow.org/datasets/maestro
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
