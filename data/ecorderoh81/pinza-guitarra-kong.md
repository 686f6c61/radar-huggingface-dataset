# ecorderoh81/pinza-guitarra-kong

## Resumen

`ecorderoh81/pinza-guitarra-kong` es un modelo de transcripcion automatica de musica (AMT) que convierte grabaciones de guitarra acustica o electrica en eventos de nota: altura, inicio, final y velocidad. Lo desarrolla el usuario `ecorderoh81` como componente del proyecto Pinza, y puestos a publicar, son el checkpoint de transcripcion de piano de Kong et al. (CRNN con regresion de onset, offset, frame y velocidad) ajustado sobre datos de guitarra.

El modelo resuelve un problema concreto: los transcriptores entrenados en piano (MAESTRO) toleran mal las caracteristicas espectrales, la polifonia por rasgueo y la afinacion de la guitarra, con una F de 0,518 sobre grabaciones de guitarra. Tras el ajuste con GuitarSet y Guitar-TECHS alcanza una F de 0,708 en solitario y 0,841 cuando se combina con el filtro de notas `guitarra-notas-kong.joblib` que acompana al repositorio.

El repositorio ocupa 0,1 GB e incluye los pesos (24 663 918 numeros en fp32, 316 tensores), el clasificador de filtrado en formato joblib y un diccionario de 126 notas de guitarra Takamine en `guitarra.npz`. Es relevante porque permite transcripcion de guitarra en local con hardware modesto, sin depender de servicios en la nube, aunque con limitaciones de licencia derivadas del dataset base MAESTRO.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con regresion de onset, offset, frame y velocidad (Regress_onset_offset_frame_velocity_CRNN) |
| Parametros totales | 24 663 918 (en fp32) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; segmentos de audio de 10 s (160 000 muestras a 16 kHz) procesados a 100 frames por segundo |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32) |
| Idiomas soportados | no aplica (modelo de audio); la model card no declara idiomas |
| Licencia | CC BY 4.0 (con aviso: el checkpoint base se entreno con MAESTRO, CC BY-NC-SA 4.0) |
| Formato de pesos | `.pth` (PyTorch), `.joblib` (scikit-learn) y `.npz` (NumPy) |
| Clases de salida | 88 notas (rango de piano, no las 6 cuerdas x 24 trastes de la guitarra) |
| Libreria | pytorch (mas joblib y numpy) |
| Tamano del repo | 0,1 GB |
| Descargas / likes | 0 / 0 |

Ficheros del repositorio:

| Fichero | Bytes | SHA-256 |
|---|---|---|
| `pinza-guitarra-025000.pth` | 98 750 182 | `82582d9df802dd6d3304d37451bc31c713eb13467de2915f192ed2099ab8a3f9` |
| `guitarra-notas-kong.joblib` | 801 386 | `fa748f12d9ba265fe30f45bd08ecc80d4f4e05495714853d322deb0ce13a2267` |
| `guitarra.npz` | 31 275 358 | `af7df3b937f640a6b7e1e482a7f4b2ce62abc17b0a506fe5b80c2b8eba0b30bf` |

## Arquitectura y entrenamiento

La arquitectura es la del transcriptor de piano de Kong et al.: una red convolucional recurrente (CRNN) que predice simultaneamente probabilidad de onset, probabilidad de frame activo, offset y velocidad de nota, a 100 frames por segundo y con 88 clases. Se han retirado los pesos de la parte de pedal del modelo original, de modo que el checkpoint publicado solo realiza transcripcion de notas. El modelo se carga con `Regress_onset_offset_frame_velocity_CRNN(frames_per_second=100, classes_num=88)` de la libreria `piano_transcription_inference`; la model card advierte de que no se debe usar el constructor `PianoTranscription(checkpoint_path=...)`, que descarta ficheros de menos de 160 MB y los sobrescribe con el modelo de piano.

El ajuste se realizo durante 30 000 pasos con lote de 4, muestras de 10 s, tasa de aprendizaje inicial de 1e-5 y transposicion aleatoria de +/-2 semitonos. Los datos de entrenamiento fueron GuitarSet (interpretes 00 a 04, 300 pistas) y Guitar-TECHS completo (208 pistas, contando por separado senal directa y microfono de amplificador); en Guitar-TECHS se corrigio el desfase audio-MIDI donde era grande y estable. La validacion uso el interprete 05 de GuitarSet (60 pistas), no visto en entrenamiento. Se publica el paso 25 000, el de mejor F en validacion (0,906, frente a 0,499 del modelo de piano sin ajustar). No consta RLHF ni DPO; es un ajuste supervisado sobre transcripciones de referencia. El filtro `guitarra-notas-kong.joblib` es un clasificador de scikit-learn entrenado con tres tomas adicionales de una guitarra con pastilla Fishman, distintas de las siete usadas en la evaluacion final.

## Capacidades

- Transcripcion de audio de guitarra a eventos de nota con altura, inicio, final y velocidad (MIDI-style).
- Polifonia: maneja acordes y rasgueos, no solo notas aisladas.
- Modelo ligero (24,7 M de parametros) apto para inferencia en CPU.
- Compatible con el ecosistema `piano_transcription_inference` y con `librosa` para carga y preprocesado de audio a 16 kHz mono.
- Filtro de notas opcional (clasificador scikit-learn) que reduce falsos positivos, con el que la F sube de 0,708 a 0,841 sobre las siete tomas de prueba.
- Diccionario de notas de referencia (`guitarra.npz`) con 126 notas de una Takamine, grabadas con microfono y pastilla piezo a 44,1 kHz, con cuerda y traste asociados.
- No incluye: deteccion de cuerda/traste, transcripcion de pedal, vision, audio generativo, tool calling, agentes, capacidades multilingues ni modo de razonamiento.

## Casos de uso

- **Transcripcion de grabaciones de guitarra a MIDI para DAW:** el modelo convierte un riff o un acompanamiento grabado a eventos temporizados con velocidad, que un software puede volcar a MIDI para editar en un DAW. Es adecuado porque entrega altura, inicio, final y fuerza, que es exactamente el conjunto de datos que consume un flujo MIDI.
- **Generacion de tablaturas asistida (con postproceso):** aunque el modelo no indica cuerda ni traste, sus eventos de nota alimentan un asignador posterior (heuristica de posicion en el mastil o modelo aparte) para producir tablatura. Sirve como primera etapa en una herramienta de notacion para guitarra.
- **Analisis musical y musicologia computacional:** con 24,7 M de parametros y ejecucion en CPU, se pueden transcribir corpus completos de guitarra para estudiar densidad de acordes, voicings, rangos o repertorio sin depender de APIs de pago por minuto.
- **Alimentacion de pipelines de practica o correccion:** un tutor de guitarra puede comparar los eventos detectados en la grabacion del alumno con la partitura de referencia y marcar omisiones o notas sobrantes; el filtro `guitarra-notas-kong.joblib` reduce el ruido de falsos positivos antes de esa comparacion.
- **Acompanamiento automatico y sincronizacion:** los eventos de inicio y velocidad permiten alinear una grabacion con un metronomo o disparar muestras en el instante en que se detecta cada nota, con el desfase habitual de inicio a menos de 50 ms en el 97 % de los aciertos.
- **Busqueda de similitud entre tomas:** transcribir dos interpretaciones y comparar sus secuencias de eventos para medir similitud interpretativa o detectar material repetido en un catalogo de grabaciones.
- **Integracion en el escritorio Pinza:** el modelo se descarga automaticamente la primera vez que Pinza transcribe una guitarra, por lo que es el componente que alimenta la funcionalidad principal de esa aplicacion.

## Benchmarks y rendimiento

Validacion interna y evaluacion sobre siete tomas de guitarra real con pastilla MIDI Fishman (ninguna usada en el ajuste; una sola guitarra y un solo guitarrista):

| Conjunto y configuracion | Precision | Exhaustividad | F |
|---|---|---|---|
| Validacion GuitarSet (interprete 05), tras ajuste | no disponible | no disponible | 0,906 |
| Validacion GuitarSet (interprete 05), modelo de piano sin ajustar | no disponible | no disponible | 0,499 |
| Tomas Fishman: modelo de piano sin ajustar, solo | 0,474 | 0,596 | 0,518 |
| Tomas Fishman: este modelo, solo | 0,584 | 0,926 | 0,708 |
| Tomas Fishman: este modelo con filtro `guitarra-notas-kong.joblib` | 0,829 | 0,857 | 0,841 |

Criterios de evaluacion declarados en la model card: una nota cuenta como acierto si coincide la altura y su inicio esta a menos de 300 ms de la referencia; este umbral es mas ancho que los 50 ms habituales porque un rasgueo recorre las cuerdas, por lo que las cifras no son comparables con las de otros articulos. El 97 % de los aciertos empieza a menos de 50 ms. El final y la fuerza no se puntuan. La validacion con GuitarSet si usa 50 ms. No hay resultados de MMLU, HumanEval, GSM8K ni benchmarks estandar de LLM, al no ser un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: muy baja; los pesos ocupan aproximadamente 99 MB en fp32 (24,7 M de parametros), de modo que caben con holgura en cualquier GPU con 1 GB o mas, y la inferencia es viable en CPU.
- GPU recomendadas: no hay requisito minimo; funciona en RTX 3060/4090, A100, H100 o incluso en un portatil sin GPU dedicada. No se publican configuraciones especificas.
- GPU de consumo: si, cabe en cualquier GPU de consumo (o en CPU) con memoria trivial; el cuello de botella es el preprocesado de audio, no la memoria.
- Opciones de despliegue: inferencia directa con PyTorch y la libreria `piano_transcription_inference==0.0.6`; no hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje ni tiene formato GGUF.
- Dependencias declaradas: `torch`, `librosa`, `matplotlib`, `scikit-learn` (para el joblib) y `numpy`.
- Latencia y throughput: no disponibles en la informacion proporcionada. Los segmentos de audio se procesan a 160 000 muestras (10 s a 16 kHz) con 100 frames por segundo.
- Aviso de seguridad: `guitarra-notas-kong.joblib` es un pickle cuyo cargado ejecuta codigo; hay que verificar su huella con `SHA256SUMS` antes de abrirlo. `guitarra.npz` debe cargarse con `numpy.load(..., allow_pickle=False)`.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| pinza-guitarra-kong (este modelo) | CRNN de transcripcion de piano ajustado a guitarra | 24,7 M | Audio mono a 16 kHz, segmentos de 10 s | F 0,708 solo; 0,841 con filtro, en 7 tomas Fishman con criterio de 300 ms | CC BY 4.0 (base entrenada con MAESTRO, CC BY-NC-SA) | Hugging Face, 0 descargas |
| Modelo de piano de Kong et al. (sin ajustar) | CRNN de transcripcion de piano | mismo orden (checkpoint base) | Audio mono a 16 kHz | F 0,518 en las mismas tomas de guitarra; F 0,499 en validacion GuitarSet | CC BY 4.0 | Zenodo 4034264 |
| Otros transcriptores de guitarra especificos de cuerda/traste (p. ej. modelos con salida de tablatura) | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada |

Comparado con el checkpoint base, este modelo gana 0,19 puntos de F en las tomas de prueba (0,518 a 0,708) al mismo coste de computo, a cambio de eliminar la salida de pedal y de heredar la advertencia de licencia del dataset MAESTRO.

## Limitaciones y advertencias

- En modo solo, el modelo tiende a sobre-detectar: exhaustividad 0,926 frente a precision 0,584, es decir, unas cuatro de cada diez notas detectadas sobran en las siete tomas de evaluacion. Sin el filtro `guitarra-notas-kong.joblib`, la precision cae a 0,584.
- No indica cuerda ni traste: la salida son 88 clases de nota en rango de piano, no una representacion de tablatura.
- Con afinacion Drop D pierde notas graves de la sexta cuerda.
- El umbral de evaluacion de 300 ms es mas laxo que los 50 ms de la literatura; las cifras no son directamente comparables con otros trabajos.
- La evaluacion externa usa una sola guitarra (pastilla Fishman) y un solo guitarrista, y el filtro se entreno con tres tomas de esa misma guitarra: hay riesgo de sobreajuste al instrumento y la pastilla.
- Licencia: los pesos se publican con CC BY 4.0, pero el checkpoint base se entreno con MAESTRO (CC BY-NC-SA 4.0, no comercial). Quien vaya a usar el modelo comercialmente debe valorarlo por su cuenta.
- Riesgo de alucinacion: no aplica generacion de texto, pero si hay falsos positivos de notas, especialmente con ruido, distorsion o polifonia densa.
- El fichero `guitarra-notas-kong.joblib` es un pickle y ejecuta codigo al cargarse; es obligatorio verificar el SHA-256 antes de abrirlo.
- La libreria `piano_transcription_inference` describe en su API el atributo mal escrito `offset_threshod` y su constructor `PianoTranscription(checkpoint_path=...)` sobrescribe checkpoints de menos de 160 MB: hay que cargar los pesos manualmente segun el ejemplo de la model card.
- No se han publicado datos de rendimiento para otros idiomas (no aplica), longitudes de audio mayores que los segmentos de 10 s (requeririan segmentado y pegado) ni licencias especificas fuera de CC BY 4.0.
- El modelo no se ha actualizado ni tiene descargas ni likes; no hay evidencia comunitaria de validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/ecorderoh81/pinza-guitarra-kong
- Modelo base de piano de Kong et al.: https://zenodo.org/records/4034264
- Dataset GuitarSet (Xi et al.): https://zenodo.org/records/3371780
- Dataset Guitar-TECHS (Pedroza et al.): https://zenodo.org/records/14963133
- Dataset MAESTRO: https://magenta.tensorflow.org/datasets/maestro
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
