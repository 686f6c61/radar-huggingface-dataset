# d5v7/thuli-vad

## Resumen

Thuli VAD es un modelo experimental de deteccion de actividad vocal (voice activity detection, VAD) para audio mono a 16 kHz, desarrollado por el usuario d5v7 y publicado en Hugging Face bajo licencia Apache 2.0. Su proposito es clasificar cada trama de 32 ms (512 muestras) de una senal de audio y devolver una puntuacion de probabilidad de voz en el rango [0, 1]. El artefacto distribuido es un unico fichero ONNX de 29.271 bytes (opset 17), pensado para inferencia local y ligera en CPU o entornos WebAssembly.

El modelo se presenta explicitamente como un piloto de investigacion: se entreno desde inicializacion aleatoria con aproximadamente una hora de audio por idioma en once lenguas (ingles y diez idiomas indios: hindi, bengali, telugu, marathi, tamil, urdu, gujarati, kannada, malayalam y punyabi), usando LibriSpeech e IndicVoices como fuentes. Las etiquetas de entrenamiento fueron generadas automaticamente por Silero VAD 6.2.3, por lo que la concordancia con ese profesor no constituye una medida independiente de precision.

Su relevancia actual es la de un ejemplo de VAD ultraligero y multilingue para investigacion, con un contrato de entrada/salida muy simple y sin estado oculto ni contexto solapado. No obstante, el propio autor advierte de que no ha sido evaluado de forma independiente para produccion y de que puede activarse ante musica u otros sonidos no vocales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador convolucional compacto sobre forma de onda (waveform classifier) |
| Parametros totales | No disponible (el artefacto ONNX ocupa 29.271 bytes, pero no se indica el numero de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Sin contexto: procesa tramas independientes de 512 muestras (32 ms) sin solapamiento ni estado oculto |
| Tipos de cuantizacion | No disponible (un unico artefacto ONNX float32; no se documentan variantes cuantizadas) |
| Idiomas soportados | Entrenado con en, hi, bn, te, mr, ta, ur, gu, kn, ml, pa (idiomas de entrenamiento, no garantia de rendimiento) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 17), fichero `thuli-vad-multilingual.onnx` |

Contrato de entrada/salida del modelo:

| Elemento | Valor |
|---|---|
| Frecuencia de muestreo | 16.000 Hz |
| Canales | Mono |
| Entrada | `audio`: float32 `[1, 512]`, muestras finitas normalizadas a `[-1, 1]` |
| Salida | `speech_probability`: float32 `[1]`, puntuacion en `[0, 1]` |
| SHA-256 | `88cc80dd18a6f37a12058a36c78438445f4511f94ecf331096707fee74acd9ab` |

## Arquitectura y entrenamiento

El modelo es un clasificador convolucional compacto que opera directamente sobre la forma de onda. Cada inferencia recibe una trama de 512 muestras a 16 kHz (32 ms) y devuelve una unica probabilidad de voz. No mantiene estado oculto ni ventana de contexto solapada: cada trama se clasifica de forma aislada, y la captura de microfono, el remuestreo, el buffering, los umbrales, el suavizado y la calibracion quedan como responsabilidad de la aplicacion. La capa de decision opcional incluida en el proyecto queda fuera del modelo ONNX.

El entrenamiento partio de inicializacion aleatoria en Kaggle durante 20 epocas, exportando a ONNX los pesos con mejor perdida de validacion. Se usaron aproximadamente una hora de audio por idioma en once lenguas, procedente de LibriSpeech (revision `71cacbfb7e2354c4226d01e70d77d5fca3d04ba1`) e IndicVoices (revision `c96f9088f138cf89d419da7e8e643e1f05c00a87`). Las etiquetas se generaron automaticamente con Silero VAD 6.2.3: una trama se etiqueta como voz si al menos la mitad se solapa con un segmento del profesor. Los splits se asignaron mediante un hash determinista de hablante; en IndicVoices se uso el ID de hablante como proxy del ID de grabacion, por lo que hablantes distintos de una misma grabacion pueden cruzar splits, y la muestra en ingles no tuvo tramas de test reservadas. El piloto no incluye un corpus separado de musica o ruido para entrenamiento.

## Capacidades

- Deteccion de actividad vocal (VAD) sobre audio mono a 16 kHz con resolucion de trama de 32 ms.
- Salida de una puntuacion continua de voz en `[0, 1]` por trama, apta para aplicar umbrales y suavizado en la capa de aplicacion.
- Entrenado con once idiomas (ingles y diez idiomas indios), aunque no verifica ni identifica el idioma.
- Inferencia sin estado y sin contexto solapado, lo que simplifica el despliegue en streaming trama a trama.
- Ejecucion via ONNX Runtime en CPU y potencialmente en WebAssembly.
- No realiza transcripcion, identificacion de idioma, diarizacion ni ninguna otra tarea de reconocimiento de voz.
- No dispone de tool calling, capacidades de agente, vision ni audio generativo.

## Casos de uso

- Segmentacion previa a ASR en pipelines de reconocimiento de voz: el modelo actua como puerta de entrada que descarta tramas sin voz antes de invocar un modelo ASR, reduciendo el coste computacional en audio con silencios prolongados.
- Deteccion de inicio y fin de turno en asistentes de voz locales: al procesar tramas de 32 ms de forma independiente, puede alimentar una maquina de estados de turno con umbrales y suavizado definidos por la aplicacion.
- Filtrado de audio en grabaciones de reuniones: permite recortar silencios y generar marcas temporales de actividad vocal antes de almacenar o transcribir el audio.
- Procesamiento en navegador mediante WebAssembly: su tamano de 29 KB y su formato ONNX lo hacen candidato para VAD en cliente sin enviar audio a servidores, siempre que se valide el rendimiento en el dispositivo objetivo.
- Investigacion comparativa de VAD compactos: sirve como linea base reproducible para estudiar el equilibrio entre tamano, latencia y precision en entornos con recursos limitados.
- Control de consumo en dispositivos embebidos: puede activar o suspender etapas posteriores de procesamiento de audio (por ejemplo, un decodificador ASR) solo cuando hay voz, reduciendo el consumo energetico.
- Evaluacion de sesgo y cobertura multilingue: al incluir diez idiomas indios en entrenamiento, es util para estudiar el comportamiento de VAD ligeros en lenguas con menos recursos, aunque el propio autor advierte de que el rendimiento por idioma no esta verificado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks independientes en la informacion disponible. El autor incluye un diagnostico preliminar de concordancia con el profesor (F1 redondeado a umbral 0,5 sobre 512-1.280 tramas por idioma, 7.680 tramas en total, solo para diez idiomas indios y sin ingles), pero el propio autor aclara que esas etiquetas de referencia las genera el mismo Silero VAD usado en entrenamiento, que las tramas no son grabaciones independientes y que los valores estan redondeados y reportados manualmente. No se dispone de precision, recall, F1, falsos disparos por hora ni errores de inicio/fin revisados por humanos.

| Metrica | Valor |
|---|---|
| Precision / recall / F1 revisados por humanos | No disponible |
| Falsos disparos por hora | No disponible |
| Error de inicio/fin | No disponible |
| Velocidad y memoria por dispositivo | No disponible |
| Concordancia con Silero VAD (diagnostico preliminar) | Reportada en grafico del repositorio; no constituye precision independiente |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el artefacto ONNX ocupa 29.271 bytes y el modelo esta pensado para ejecucion en CPU, por lo que la huella de pesos es minima y el consumo dominante sera el de ONNX Runtime y el buffering de audio.
- GPU recomendadas: no se especifican; el ejemplo oficial usa `CPUExecutionProvider`. Cualquier GPU compatible con ONNX Runtime podria ejecutarlo, pero no hay datos de rendimiento.
- Cabe en cualquier GPU consumer y en CPU: el tamano del fichero (29 KB) lo permite, si bien no se han publicado mediciones de latencia ni throughput.
- Opciones de despliegue: ONNX Runtime (Python, C++, WebAssembly); el ejemplo de inicio rapido usa `numpy` y `onnxruntime` con `CPUExecutionProvider`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo VAD de este tipo.
- Latencia y throughput estimados: no disponibles. El autor advierte de que la duracion de trama (32 ms) no equivale a la latencia extremo a extremo medida.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto por inferencia | Idiomas | Licencia | Estado |
|---|---|---|---|---|---|---|
| Thuli VAD | VAD convolucional sobre waveform, ONNX | 29.271 bytes (fichero) | 512 muestras (32 ms), sin contexto | Entrenado en 11 idiomas | Apache 2.0 | Piloto de investigacion |
| Silero VAD 6.2.3 | VAD neuronal | No disponible en la informacion | No disponible en la informacion | No disponible en la informacion | No disponible en la informacion | Usado como profesor en el entrenamiento de Thuli |
| Otros VAD comerciales o academicos | VAD | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparacion documentada es con Silero VAD 6.2.3, que actuo como generador de etiquetas durante el entrenamiento de Thuli; el autor no reporta comparativas de precision ni de rendimiento frente a el ni frente a otros sistemas VAD.

## Limitaciones y advertencias

- Modelo experimental sin evaluacion independiente de precision ni de uso en produccion; el autor desaconseja confiar en el para decisiones de alto riesgo o no supervisadas.
- Puede activarse ante musica y otros sonidos no vocales; el piloto no incluye un corpus separado de musica o ruido para entrenamiento.
- Las etiquetas de entrenamiento y de diagnostico fueron generadas por Silero VAD, de modo que la concordancia con ese profesor no mide precision real.
- Las muestras de entrenamiento son pequenas (aproximadamente una hora por idioma) y no representativas; el rendimiento por idioma, microfono, ruido, voz infantil, habla silenciosa o cambio de codigo no esta verificado.
- La salida no esta calibrada como probabilidad independiente y requiere un umbral validado por la aplicacion.
- Los splits de IndicVoices usan el ID de hablante como proxy del ID de grabacion, por lo que hablantes de una misma grabacion pueden aparecer en splits distintos; la muestra en ingles no tiene tramas de test reservadas.
- El modelo no identifica el idioma ni transcribe audio; los once idiomas son idiomas de entrenamiento, no garantias de cobertura.
- El modelo no gestiona captura de microfono, remuestreo, buffering, umbrales, suavizado ni calibracion; todo ello debe implementarse en la aplicacion. Un remuestreo incorrecto (cambiar solo la etiqueta de frecuencia) invalida la inferencia.
- Los 29 KB corresponden solo al fichero del modelo; ONNX Runtime, WebAssembly, codigo de aplicacion, memoria y buffering anaden sobrecarga.
- Los datasets de origen (LibriSpeech e IndicVoices) y el profesor (Silero VAD) conservan sus propias licencias y condiciones de acceso, que deben respetarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/d5v7/thuli-vad
- Dataset LibriSpeech ASR: https://huggingface.co/datasets/openslr/librispeech_asr
- Dataset IndicVoices: https://huggingface.co/datasets/ai4bharat/IndicVoices
- Repositorio Silero VAD: https://github.com/snakers4/silero-vad
- Ejemplo de inferencia en el repositorio: `examples/inference.py`
- Manifiestos de datos en el repositorio: `manifests/`
- Notas de atribucion en el repositorio: `ATTRIBUTION.md`
