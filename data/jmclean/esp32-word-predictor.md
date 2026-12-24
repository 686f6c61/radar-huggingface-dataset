# jmclean/esp32-word-predictor

## Resumen

ESP32 Word Predictor es un modelo de lenguaje a nivel de palabra desarrollado por Justin McLean (jmclean) que implementa un LSTM de una sola capa para ofrecer prediccion de siguiente palabra en un teclado tactil montado sobre un ESP32-S3 (concretamente el M5Stack CoreS3). El modelo sugiere las cinco palabras mas probables a continuacion de cada palabra escrita, al estilo de la barra predictiva de un telefono movil, y lo hace integramente en el microcontrolador, sin conexion externa, con una latencia de unos 70 ms.

El modelo cuenta con 1.357.362 pesos, de los cuales 960.192 residen en una tabla de palabras compartida entre entrada y salida (vocabulario de 10.000 palabras). Se distribuye en dos formatos: pesos en precision completa en `safetensors` (5,4 MB) y una version cuantizada a 8 bits por fila para el dispositivo (`words.bin`, 1,5 MB). La licencia es CC BY 4.0 y el entrenamiento se realizo en 23 minutos sobre un Apple M3 con PyTorch y MPS, partiendo del dataset SODA y de un fragmento de FineWeb con dominios australianos.

Es relevante ahora como ejemplo reproducible de inferencia en el borde (edge) en un microcontrolador con apenas 8 MB de PSRAM: demuestra que un modelo LSTM pequeno y cuantizado a int8 puede ahorrar dos tercios de las pulsaciones en teclados de dispositivo, con el codigo de firmware, las herramientas de exportacion y una demo en navegador publicados abiertamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LSTM de una capa a nivel de palabra, con tabla de palabras compartida entrada/salida y proyeccion |
| Parametros totales | 1.357.362 (960.192 en la tabla de palabras compartida) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explicita; el estado oculto del LSTM es de 256 y la secuencia se procesa palabra a palabra (los ejemplos de entrenamiento usan ventanas de 32 palabras) |
| Tipos de cuantizacion | int8 (redondeo a 8 bits por fila); pesos en precision completa en safetensors |
| Idiomas soportados | Ingles (variante australiana en la barra de sugerencias) |
| Licencia | CC BY 4.0 |
| Formato de pesos | `words.bin` (int8, 1,5 MB, para dispositivo) y `word-predictor.safetensors` (precision completa, 5,4 MB) |

Dimensiones adicionales de la arquitectura: embedding de 96 dimensiones por palabra, capa LSTM de 256 unidades y proyeccion de vuelta a 96 antes de puntuar contra la tabla de palabras con un sesgo por palabra. Vocabulario de 10.000 palabras, con los identificadores 10.000 y 10.001 reservados para inicio de frase y palabra desconocida.

## Arquitectura y entrenamiento

El modelo es un LSTM a nivel de palabra. Cada palabra se representa como un vector de 96 numeros; una unica capa LSTM de 256 unidades procesa la secuencia y una proyeccion devuelve la representacion a 96 dimensiones, que se compara contra la misma tabla de palabras usada en la entrada (pesos atados) mas un sesgo por palabra. La salida son puntuaciones para las 10.000 palabras del vocabulario, de las que se toman las cinco mejores. Un detalle de producto: al teclear letras, la barra se filtra a las palabras que empiezan por esas letras sin volver a ejecutar el modelo.

El entrenamiento se hizo con prediccion de siguiente palabra durante 10.000 pasos, con lotes de 256 secuencias de 32 palabras, optimizador AdamW, tasa de aprendizaje 3e-3 con 200 pasos de calentamiento y weight decay de 0,01 reducido a la mitad cuando la perdida en texto de validacion no mejoraba. Los datos proceden de SODA (146.000 dialogos cotidianos, 17,6 millones de palabras, en minusculas y una frase por linea), complementado con 14.885 frases que mencionan lugares australianos extraidas de las paginas .au de un fragmento de FineWeb. En la mitad de las lineas con nombres de persona se sustituyeron los nombres de SODA por nombres populares de Nueva Gales del Sur (1952-2024, segun datos de data.nsw.gov.au). El vocabulario son las 10.000 palabras mas frecuentes de SODA, con 348 de los nombres mas raros reemplazados por nombres y lugares australianos. El entrenamiento completo llevo 23 minutos en un Apple M3.

## Capacidades

- Prediccion de la siguiente palabra: devuelve las cinco palabras mas probables tras la ultima palabra escrita.
- Filtrado incremental en la barra: al teclear letras se restringe a palabras con ese prefijo sin reinferencia.
- Vocabulario de 10.000 palabras con adaptaciones al ingles australiano (por ejemplo, "colour", "mum", "rubbish", "holiday").
- Tratamiento especial de nombres propios: los nombres solo aparecen en la barra tras teclear dos letras.
- Ejecucion local en microcontrolador: el modelo corre en un ESP32-S3 sin salida a red.
- Inferencia rapida: 18 ms para ejecutar el LSTM tras una palabra y 56 ms para puntuar las 10.000 palabras (unos 70 ms en total a 240 MHz).
- Compatibilidad de exportacion: un script convierte los pesos y las listas auxiliares en `words.bin` para el dispositivo.
- Demo en navegador que reproduce la misma aritmetica que la placa usando `words.bin`.
- Verificacion de dispositivo mediante fichero `golden.txt` con las cinco mejores predicciones para 12 inicios de frase.
- No dispone de razonamiento, generacion de texto libre, codigo, matematicas, vision, audio, tool calling ni capacidades de agente; el modelo solo ordena palabras candidatas.

## Casos de uso

- Teclado predictivo en dispositivo empotrado: integrado en el firmware de un M5Stack CoreS3, ofrece una barra de cinco palabras al estilo de un telefono movil y reduce las pulsaciones en un 68% en frases cotidianas segun la evaluacion del autor.
- Interfaz accesible de bajo consumo: en un dispositivo con pantalla tactil pequena y sin conectividad, el modelo funciona con 1,5 MB y 70 ms por palabra, lo que permite pulsar botones mas grandes al sugerir la palabra completa.
- Demostracion educativa de IA en el borde: el repositorio incluye firmware, script de exportacion y fichero `golden.txt` de referencia, por lo que sirve para ensenar el flujo completo de entrenamiento, cuantizacion int8 y despliegue en un microcontrolador.
- Kioscos y paneles de entrada textual: en un terminal industrial o punto de informacion con teclado en pantalla, la prediccion reduce la entrada de formularios sencillos sin depender de un servicio en la nube.
- Prototipos de teclados alternativos: la separacion entre `vocab.txt`, `au_spelling.txt` y `names.txt` permite sustituir el diccionario o el conjunto de nombres sin reentrenar, util para generar variantes regionales o de dominio cerrado.
- Validacion de portabilidad con la demo en navegador: antes de flashear el dispositivo, la demo del Space ejecuta `words.bin` con la misma aritmetica, lo que permite comprobar predicciones y resultados esperados contra `golden.txt`.
- Investigacion sobre cuantizacion de modelos minimos: el par de ficheros `word-predictor.safetensors` y `words.bin` permite comparar el impacto de int8 en un LSTM pequeno, con datos de evaluacion declarados por el autor (59,4% frente a 59,3% de acierto con la palabra correcta en la barra).

## Benchmarks y rendimiento

Evaluacion del autor sobre 300 frases de SODA reservadas (2.879 palabras), escribiendo con la barra de sugerencias; se mide el porcentaje de veces que la palabra correcta aparece en la barra y las pulsaciones ahorradas frente a escribir todas las letras y el espacio:

| Metrica | Precision completa | 8 bits (dispositivo) |
|---|---|---|
| Palabra correcta en la barra sin teclear letras | 59,4% | 59,3% |
| Pulsaciones ahorradas solo con la barra | 41,5% | 41,4% |
| Pulsaciones ahorradas con barra y letras | 68,1% | 68,0% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparaciones directas con otros modelos.

Rendimiento en hardware: sobre un ESP32-S3 a 240 MHz, 18 ms para ejecutar el LSTM tras una palabra y 56 ms para puntuar las 10.000 palabras, alrededor de 70 ms en total. El entrenamiento completo (10.000 pasos) requirio 23 minutos en un Apple M3.

## Requisitos de hardware

- Inferencia en dispositivo: ESP32-S3 a 240 MHz con 8 MB de PSRAM (placa M5Stack CoreS3); el modelo ocupa 1,5 MB en int8.
- Inferencia en ordenador: cualquier equipo con PyTorch puede cargar `word-predictor.safetensors` (5,4 MB); no requiere GPU.
- VRAM estimada: inferior a 1 GB en cualquier configuracion; el modelo cabe en CPU sin problema.
- GPU recomendadas: no aplica; no necesita GPU dedicada. El entrenamiento de referencia se hizo en GPU integrada Apple M3 (MPS).
- Opciones de despliegue: firmware PlatformIO del repositorio (`pio run -t upload`), carga de `words.bin` por tarjeta SD en `/models/wordpred/words.bin` o por USB con `sd_upload.py`; en servidor, inferencia PyTorch o la demo en navegador con la misma aritmetica.
- Latencia y throughput: 18 ms por palabra para el paso LSTM y 56 ms para el puntuado de las 10.000 palabras en ESP32-S3 (unos 70 ms por prediccion completa).
- El modelo no esta pensado para vLLM, llama.cpp, Ollama ni TGI; no se ha publicado soporte para esos motores.

## Comparativa con modelos similares

No se dispone de comparaciones publicadas con otros modelos de prediccion de siguiente palabra para microcontroladores en la informacion proporcionada. A continuacion se resumen las caracteristicas del modelo frente a los datos disponibles de la ficha del propio autor:

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ESP32 Word Predictor (jmclean) | 1.357.362 | Ventana de 32 palabras en entrenamiento; estado LSTM de 256 | LSTM de palabra, int8, dispositivo | CC BY 4.0 | Hugging Face y GitHub |
| Otros modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgo de los datos: el modelo se entreno con dialogos generados por un modelo de lenguaje (SODA), mas ordenados que la escritura real de personas; el autor indica que los resultados en texto real serian inferiores.
- Variante linguistica: SODA es estadounidense; se renombraron 112 palabras y la ortografia en la barra, pero permanecen giros estadounidenses.
- Cobertura lexical limitada: las 10.000 palabras no incluyen argot australiano como "arvo", "footy" o "reckon".
- No genera contenido ni conoce hechos: solo ordena palabras candidatas; no debe usarse para responder preguntas, redactar ni recuperar informacion.
- Riesgo de alucinacion: no aplica en el sentido habitual, pero las sugerencias pueden ser irrelevantes fuera de frases cotidianas por la limitacion de vocabulario y de contexto.
- Licencia: CC BY 4.0 permite uso comercial con atribucion; el modelo deriva de SODA (CC BY 4.0), FineWeb (ODC-By 1.0) y datos de nombres populares de Nueva Gales del Sur (data.nsw.gov.au), cuyas condiciones de atribucion hay que respetar.
- Caveat de produccion: el modelo esta disenado para el ESP32-S3 con 8 MB de PSRAM y para un firmware concreto; no hay datos publicados de integracion en otros microcontroladores ni de robustez ante errores de entrada.
- Popularidad nula en el momento de la ficha: 0 descargas y 0 likes, lo que implica ausencia de validacion independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jmclean/esp32-word-predictor
- Demo en navegador (Space): https://huggingface.co/spaces/jmclean/esp32-word-predictor-demo
- Repositorio de inferencia y firmware: https://github.com/justinmclean/esp32-word-predictor
- Dataset SODA: https://huggingface.co/datasets/allenai/soda
- Paper de SODA (Kim et al., 2023): https://arxiv.org/abs/2212.10465
- Dataset FineWeb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Datos de nombres populares de NSW: data.nsw.gov.au
