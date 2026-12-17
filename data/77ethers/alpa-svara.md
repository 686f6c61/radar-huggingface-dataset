# 77ethers/alpa-svara

## Resumen

Svara es un sistema de síntesis de voz y canto en sánscrito desarrollado por 77ethers (proyecto Alpa), publicado como "Study 10". Su objetivo es generar interpretaciones vocales de versos métricos sánscritos —en modo recitado (Chant), lectura del Gita (Gita) o canto (Sing)— directamente en el navegador, sin necesidad de servidor ni de grabaciones humanas de referencia. El proyecto se distribuye como un paquete offline con runtime WebAssembly y pesos ONNX.

Técnicamente no es un modelo de lenguaje grande, sino un pipeline de síntesis acústica compacto: un predictor acústico convolucional (checkpoint `voice4-step3500.pt` de 3.500 pasos) que recibe contexto de fonemas, temporización, guía de tono y características de movimiento, y predice filtros armónicos y de ruido. Un renderizador fuente-filtro independiente genera el audio final a 24 kHz. Los cinco ficheros ONNX suman 5,83 MB, lo que permite inferencia local en el navegador.

Su relevancia radica en la combinación de un dominio muy específico (sánscrito métrico con tres modos de interpretación), un despliegue extremadamente ligero (WebAssembly en Chrome de escritorio) y una evaluación reproducible publicada junto al modelo. El proyecto se publica con fecha de creación en diciembre de 2026 y cuenta con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Predictor acustico convolucional + renderizador fuente-filtro |
| Parametros totales | No disponible (pesos ONNX totales: 5,83 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada: verso metrico sánscrito) |
| Tipos de cuantizacion | No disponible (pesos ONNX precompilados) |
| Idiomas soportados | Sánscrito (`sa`) |
| Licencia | No disponible |
| Formato de pesos | ONNX (5 ficheros) y checkpoint PyTorch (`voice4-step3500.pt`) |

## Arquitectura y entrenamiento

El sistema se compone de dos etapas. La primera es un predictor acústico convolucional compacto que toma como entrada contexto de fonemas, información de temporización, una guía de tono (pitch guide) y características de movimiento, y predice filtros armónicos y de ruido. La segunda es un renderizador fuente-filtro separado que convierte esas predicciones en forma de onda a 24 kHz. El grafo de voz por sí solo no acepta texto plano ni produce un waveform terminado: es necesario usar el instrumento incluido (el runtime del navegador) para la síntesis de extremo a extremo.

La inferencia se organiza en cinco ficheros ONNX: `phrasing.onnx` (usado por Sing y Chant), `reading.onnx` (usado por Gita), y tres compartidos por los tres modos: `voice4c.onnx`, `movement.onnx` y `timbre1.onnx`. Cada interpretación usa cuatro de los cinco. El fichero `config.json` contiene la partitura musical, perfiles de temporización, ajustes de síntesis y digests SHA-256.

El entrenamiento se apoyó en varios conjuntos de datos: Vāgdhenu (lecturas acústicas y temporización), Bhagavad Gita Audio (temporización y fraseo del Gita), Su-śrotā (medidas de registro agrupadas) y VocalSet (transiciones cantadas y comparaciones de resonancia). Alpa Sense aporta el análisis opcional de palabras. No se especifican en la información disponible el número de tokens, la composición exacta del dataset ni si hubo RLHF o DPO.

## Capacidades

- Síntesis de voz en sánscrito a 24 kHz a partir de versos métricos en Devanagari o IAST.
- Tres modos de interpretación: Chant (recitado), Gita (lectura del Bhagavad Gita) y Sing (canto melódico).
- Ajuste de tónica y tempo, y opción experimental de variación de vocales sostenidas en modo canto.
- Análisis opcional de límites de palabras mediante Alpa Sense (propone segmentaciones sin alterar el texto de superficie).
- Ejecución completamente local en el navegador mediante WebAssembly y ONNX, sin envío de datos a servidor.
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso.

## Casos de uso

- Interpretación de versos sánscritos en aplicaciones educativas: el usuario introduce un verso en Devanagari o IAST y obtiene una interpretación en modo Chant, Gita o Sing, útil para practicar métrica y pronunciación sin depender de grabaciones humanas.
- Bibliotecas digitales de textos sánscritos: generar audio bajo demanda para pasajes del Bhagavad Gita (89 versos soportados en la muestra de evaluación) y otros textos métricos, con temporización controlada.
- Herramientas de estudio de métrica: comparar timing y fraseo entre modos (Chant frente a Gita) para analizar cómo se ajusta la prosodia a patrones métricos concretos.
- Aplicaciones web offline de bajo consumo: el paquete `Svara-10.zip` permite distribuir un instrumento de síntesis en el navegador sin backend, con inferencia local y privacidad total del texto del usuario.
- Prototipado de música y canto sintético: el modo Sing con ajuste de tónica y tempo sirve para explorar melodías sobre versos métricos en un entorno de escritorio.
- Investigación en síntesis de voz de bajo recurso: el código de entrenamiento, la evaluación y los pesos están publicados, lo que permite reproducir el protocolo y extender el enfoque a otros idiomas o patrones métricos.
- Análisis lingüístico asistido: el análisis opcional de Alpa Sense propone límites de palabras sobre el verso, útil en tareas de segmentación morfológica o didáctica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor publica una evaluación propia en `results.json`:

| Metrica | Valor |
|---|---|
| Muestra de evaluacion | 89 versos de Gita + 41 versos de Vagdhenu (x3 modos) |
| Salidas que coinciden con el conteo de frames planificado | 212 de 212 |
| Tiempo mediano de sintesis | 18-21 ms por segundo de audio (Chrome, escritorio, 1 hilo WebAssembly, sin carga de modelo) |
| Ediciones recurrentes detectadas (Gita) | 73 sobre 7.037 fonemas esperados |
| Ediciones recurrentes detectadas (Chant) | 52 sobre 4.630 fonemas esperados |
| Ediciones recurrentes detectadas (Sing) | 49 sobre 4.630 fonemas esperados |

Las ediciones recurrentes se detectaron con un reconocedor offline que exigía el mismo cambio de posición y fonema en al menos dos de tres pasadas. El autor advierte que estas cifras no miden preferencia humana ni establecen precisión de pronunciación.

## Requisitos de hardware

- Inferencia en navegador: Chrome de escritorio con WebAssembly y un hilo; no requiere GPU dedicada.
- VRAM estimada: no disponible; los pesos ONNX suman 5,83 MB, por lo que la huella de memoria es mínima.
- GPU recomendadas: no aplica; el despliegue previsto es CPU en navegador.
- Cabe en cualquier equipo de escritorio actual; Safari y el rendimiento en móvil no están verificados.
- Opciones de despliegue: paquete offline `Svara-10.zip` (páginas congeladas y runtime), ficheros ONNX con `config.json`, y checkpoint PyTorch `voice4-step3500.pt` para entrenamiento o experimentación.
- Latencia: 18-21 ms por segundo de audio en el equipo de prueba del autor, excluyendo la carga del modelo; resultado de una sola máquina.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Los sistemas de síntesis de voz en sánscrito con despliegue en navegador son poco habituales, y no se han encontrado en la información disponible alternativas con las que comparar parámetros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- La licencia no está disponible en la información proporcionada, por lo que no puede confirmarse el uso comercial.
- El modelo solo soporta sánscrito (`sa`) y los patrones métricos incluidos en su partitura; no es un TTS general.
- Se documentan imperfecciones en clústeres rápidos, cantidad vocálica corta, notas agudas, pausas sugeridas y finales de frase.
- No está validado para acento védico autoritativo ni para instrucción ritual.
- El rendimiento en Safari y en dispositivos móviles no está verificado.
- Las métricas de evaluación proceden de una sola máquina y de un reconocedor automático; no sustituyen a evaluaciones humanas de preferencia o precisión de pronunciación.
- El grafo de voz aislado no acepta texto plano ni genera waveform: es obligatorio usar el instrumento incluido para la síntesis de extremo a extremo.
- La voz es sintética; los instrumentos, efectos de sala y masterización del vídeo de presentación son independientes de la salida del navegador.
- Las etiquetas de razonamiento no aplican a este modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/77ethers/alpa-svara
- Paquete offline Svara-10.zip: https://huggingface.co/77ethers/alpa-svara/resolve/main/Svara-10.zip?download=true
- Demo online: https://alpa.blog/svara/
- Página del proyecto: https://alpa.blog
- Código fuente (revisión correspondiente): https://github.com/77ethers/Alpa/tree/009c48786ff1dc955232072f5a9ce83b0b8018ba
- Dataset Vāgdhenu: https://huggingface.co/datasets/prathoshap/vagdhenu-data
- Dataset Bhagavad Gita Audio: https://huggingface.co/datasets/JDhruv14/Bhagavad-Gita_Audio
- Dataset Su-śrotā: https://huggingface.co/datasets/prathoshap/sushrota-sanskrit-asr-data
- Dataset VocalSet: https://zenodo.org/records/1442513
- Modelo Alpa Sense: https://huggingface.co/77ethers/alpa-sense
- Checksums: https://huggingface.co/77ethers/alpa-svara/blob/main/SHA256SUMS
- Informe de investigación: https://huggingface.co/77ethers/alpa-svara/blob/main/Alpa-Svara-Study-10.pdf
- Evaluación: https://huggingface.co/77ethers/alpa-svara/blob/main/results.json
- Atribuciones: https://huggingface.co/77ethers/alpa-svara/blob/main/NOTICES.txt
