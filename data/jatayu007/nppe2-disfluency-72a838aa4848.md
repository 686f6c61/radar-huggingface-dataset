# Jatayu007/nppe2-disfluency-72a838aa4848

## Resumen

El modelo `Jatayu007/nppe2-disfluency-72a838aa4848` es un ajuste fino de Whisper Small orientado a una tarea poco habitual: la restauracion de disfluencias en transcripciones de audio en hindi. No se trata de un modelo de reconocimiento automatico del habla (ASR) puro, sino de un componente dentro de un pipeline que recibe audio en hindi junto con una transcripcion limpia y devuelve una version con las muletillas y disfluencias insertadas de forma coherente, preservando las palabras correctas del texto original.

El autor es el usuario de Hugging Face Jatayu007, y el modelo parte de `vasista22/whisper-hindi-small`, un Whisper Small ya adaptado al hindi. El entrenamiento se realizo dentro de Kaggle sobre 720 ejemplos de ajuste de una competicion, con solo 45 actualizaciones del optimizador y sin datos externos adicionales, lo que lo convierte en un experimento acotado y de proposito muy especifico mas que en un modelo de produccion generalista.

Su relevancia es limitada pero concreta: sirve como pieza de un sistema mayor (la funcion `restore_text` descrita en la model card) para generar audio o texto con disfluencias realistas a partir de material limpio, probablemente en contextos de aumento de datos o evaluacion de sistemas de ASR. Con 241,7 millones de parametros, licencia Apache 2.0 y un unico idioma soportado (hindi), debe evaluarse como un artefacto de investigacion mas que como un modelo listo para desplegar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Small) |
| Parametros totales | 241.734.912 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana de audio de 30 segundos (limite estandar de Whisper) |
| Tipos de cuantizacion | no disponible (pesos en FP32 segun la model card) |
| Idiomas soportados | hindi (hi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | vasista22/whisper-hindi-small |
| Procesador | openai/whisper-small |
| Tamano del repo | 1.0 GB |
| Libreria | transformers |
| Pipeline declarado | automatic-speech-recognition |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper Small: un transformer encoder-decoder con atencion estandar, disenado originalmente para ASR multilingue y reutilizado aqui para una tarea de restauracion de disfluencias. El ajuste fino se realizo en Kaggle sobre 720 ejemplos de ajuste de una competicion, con solo 45 actualizaciones del optimizador y sin datos externos adicionales. La inicializacion parte de `vasista22/whisper-hindi-small`, un Whisper Small ya adaptado al hindi, y el procesador se toma de `openai/whisper-small`.

El metodo completo no es solo el modelo: la model card describe un pipeline que combina la salida del modelo con un script (`restoration.py`) y un fichero de configuracion (`restoration_settings.json`) para preservar las palabras limpias e insertar unicamente las muletillas soportadas por la lista. La politica elegida se denomina `complete_audio`: cuando la entrada limpia esta vacia, se usa audio compuesto solo de muletillas si esta disponible y, en caso contrario, un fallback aprendido del conjunto de ajuste. La decodificacion recomendada es greedy en FP32, con salida de secuencia completa, configuracion de generacion guardada y comprobacion de EOS tras el prefijo de tarea en hindi. El audio debe remuestrearse a 16 kHz con `scipy.signal.resample_poly` y no debe truncarse silenciosamente si supera los 30 segundos.

## Capacidades

- Restauracion de disfluencias en hindi: dado audio en hindi y una transcripcion limpia, inserta muletillas y disfluencias coherentes con la lista soportada.
- Reconocimiento automatico del habla en hindi como capacidad base heredada de Whisper Small.
- Preservacion de las palabras limpias del texto de entrada mediante el pipeline `restore_text`.
- Manejo de entradas limpias vacias mediante la politica `complete_audio` y un fallback aprendido.
- Salida con senal de finalizacion (`finished_with_eos`) y limite de longitud (`length_limit`) para controlar la generacion.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni modo de pensamiento explicito.
- No soporta vision ni audio mas alla de la ventana estandar de 30 segundos.
- Multilingue: no, unicamente hindi.

## Casos de uso

- Aumento de datos para ASR en hindi: generar transcripciones con disfluencias realistas a partir de texto limpio para entrenar o evaluar sistemas de reconocimiento mas robustos a habla espontanea.
- Evaluacion de robustez de pipelines de ASR: comparar como se comporta un sistema de reconocimiento ante audio con muletillas insertadas de forma controlada y reproducible.
- Investigacion en procesamiento de habla espontanea: disponer de un componente que modela disfluencias en hindi, un idioma con menos recursos que el ingles en esta tarea.
- Generacion de material sintetico para pruebas de usabilidad: crear muestras de audio o texto con disfluencias para validar interfaces de transcripcion o subtitulado.
- Reproduccion de experimentos: el paquete incluye scripts, configuracion y procedencia de inicializacion, lo que permite replicar el pipeline en Kaggle sin API alojada.
- Formacion y docencia: ejemplo acotado de ajuste fino de Whisper Small sobre un conjunto pequeno (720 ejemplos) para ilustrar tecnicas de adaptacion con recursos limitados.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Notas |
|---|---|---|---|
| WER de desarrollo | 5,648 % | 180 ejemplos de validacion | Tokens en bruto separados por espacios; la politica se selecciono sobre esta misma particion, por lo que no es una puntuacion de test independiente ni una puntuacion de Kaggle |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor advierte explicitamente de que algunas predicciones siguen empeorando respecto al texto limpio y de que el modelo no se reentreno sobre las 900 filas totales.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: en torno a 1 GB para los pesos (241,7 M de parametros) mas memoria para activaciones y buffers de audio; cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; una RTX 3060, RTX 4060 o superior es mas que suficiente. No requiere A100 ni H100.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna e incluso en CPU para inferencia puntual.
- Opciones de despliegue: `transformers` con `WhisperForConditionalGeneration`, `WhisperTokenizer`, `WhisperFeatureExtractor` y `GenerationConfig` cargados desde un commit fijo del repositorio. El autor indica que la inferencia se ejecuta localmente en Kaggle y que no se necesita API alojada. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI para este modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Tarea |
|---|---|---|---|---|---|
| Jatayu007/nppe2-disfluency-72a838aa4848 | 241,7 M | audio de 30 s | hindi | Apache 2.0 | Restauracion de disfluencias + ASR |
| vasista22/whisper-hindi-small | ~241 M | audio de 30 s | hindi | no disponible en esta ficha | ASR en hindi |
| openai/whisper-small | ~241 M | audio de 30 s | multilingue | MIT (heredada de OpenAI) | ASR multilingue |

La comparativa se limita a los modelos citados en la propia model card, ya que no se dispone de datos de rendimiento de alternativas especificas de restauracion de disfluencias en hindi. No disponible informacion adicional sobre modelos comparables en esta categoria.

## Limitaciones y advertencias

- El modelo se entreno con solo 45 actualizaciones del optimizador sobre 720 ejemplos, lo que limita su generalizacion.
- El WER de 5,648 % se midio sobre la misma particion usada para seleccionar la politica, por lo que no constituye una evaluacion independiente.
- El autor reconoce que algunas predicciones siguen empeorando y que el modelo no se reentreno sobre las 900 filas totales.
- Solo soporta hindi; no es utilizable en otros idiomas sin reentrenamiento.
- La ventana de audio esta limitada a 30 segundos y no debe truncarse silenciosamente; el pipeline debe gestionar grabaciones mas largas.
- El modelo no funciona de forma autonoma: requiere el script `restoration.py` y el fichero `restoration_settings.json` para producir el resultado final, y la funcion `restore_text` no lee audio ni llama al modelo por si misma.
- Riesgo de alucinacion inherente a los modelos generativos de Whisper, especialmente en segmentos con ruido o silencio.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el procesador tienen sus propias condiciones que deben verificarse por separado.
- No se documentan sesgos especificos, pero al entrenarse sobre un conjunto pequeno de una competicion, puede reflejar las caracteristicas de ese corpus concreto.
- No hay API alojada ni resultados de benchmarks independientes; su uso en produccion requeriria una evaluacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jatayu007/nppe2-disfluency-72a838aa4848
- Modelo base: https://huggingface.co/vasista22/whisper-hindi-small/tree/fb4a24afc20c42906deed31c3689e4be31da41fe
- Procesador: https://huggingface.co/openai/whisper-small/tree/973afd24965f72e36ca33b3055d56a652f456b4d
