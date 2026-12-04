# Jatayu007/nppe2-disfluency-ecc69e1f3aef

## Resumen

nppe2-disfluency-ecc69e1f3aef es un ajuste fino del modelo de reconocimiento automatico del habla Whisper Small para hindi, desarrollado por el usuario Jatayu007. El modelo parte de vasista22/whisper-hindi-small y se ha especializado en una tarea concreta: la restauracion de disfluencias, es decir, tomar audio en hindi junto con una transcripcion limpia y generar una salida que preserve las palabras limpias e inserte las muletillas y elementos disfluentes que aparecen realmente en el habla. No se trata por tanto de un ASR generico, sino de un componente dentro de un pipeline mas amplio de restauracion.

El ajuste se realizo en Kaggle sobre 720 ejemplos de entrenamiento durante 45 actualizaciones del optimizador, sin datos externos adicionales. Con 241,7 millones de parametros, hereda la arquitectura encoder-decoder transformer de Whisper Small y una ventana de audio de 30 segundos, con soporte exclusivo para hindi. Su relevancia es acotada pero clara: cubre un nicho poco atendido como es la reconstruccion de habla disfluente en hindi para corpus, subtitulado o evaluacion de sistemas de ASR.

La licencia Apache 2.0 y el formato safetensors facilitan su reutilizacion, aunque el autor advierte explicitamente de que el WER de desarrollo (5,648 %) se midio sobre el mismo split usado para seleccionar la politica de restauracion, por lo que no constituye una evaluacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Small) |
| Parametros totales | 241.734.912 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 segundos (Whisper); no se especifica longitud de contexto textual |
| Tipos de cuantizacion | no disponible (entrenamiento e inferencia en FP32 segun la model card) |
| Idiomas soportados | Hindi (hi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un Whisper Small estandar, un transformer encoder-decoder con atencion completa disenado para ASR, inicializado desde vasista22/whisper-hindi-small y con el procesador de openai/whisper-small. El ajuste fino se ejecuto dentro de Kaggle sobre 720 ejemplos de la competicion durante solo 45 actualizaciones del optimizador, sin datos de entrenamiento externos. La innovacion no esta en la arquitectura, sino en el procedimiento: el modelo no produce por si solo la respuesta final, sino que se combina con el script restoration.py y el fichero restoration_settings.json para preservar las palabras limpias de la transcripcion de entrada e insertar las muletillas admitidas por la politica elegida, denominada complete_audio.

El pipeline exige cargar WhisperForConditionalGeneration, WhisperTokenizer, WhisperFeatureExtractor y GenerationConfig desde un commit fijo del repositorio, usar la configuracion de environment.json, decodificacion greedy en FP32, salida de secuencia completa y remuestreo de la onda mono a 16 kHz con scipy.signal.resample_poly. No se deben truncar silenciosamente grabaciones de mas de 30 segundos, y la decodificacion del tokenizer debe usar skip_special_tokens=True y clean_up_tokenization_spaces=False. La funcion restore_text recibe la prediccion, el indicador finished_with_eos y el limite de longitud, pero no lee audio ni llama al modelo por si misma.

## Capacidades

- Reconocimiento automatico del habla en hindi con ventana de audio de 30 segundos.
- Restauracion de disfluencias: preserva las palabras de una transcripcion limpia e inserta muletillas compatibles con la politica configurada.
- Gestion de entradas limpias vacias mediante audio de solo muletillas o un fallback aprendido del split de ajuste.
- Deteccion de fin de secuencia (EOS) tras el prefijo de tarea en hindi para controlar la generacion.
- Integracion con un helper externo (restoration.py) para la logica de restauracion.
- No soporta tool calling, function calling, agentes, vision, audio de entrada mas alla de la transcripcion ni modo de razonamiento explicito.
- Capacidad multilingue limitada al hindi.

## Casos de uso

- Reconstruccion de corpus de habla espontanea: dado un audio en hindi y su transcripcion limpia, el modelo genera una version que refleja las disfluencias reales, util para entrenar o evaluar sistemas de ASR mas robustos.
- Evaluacion de sistemas de reconocimiento: permite comparar la salida limpia frente a la salida con muletillas y medir el impacto de las disfluencias en metricas como WER.
- Generacion de datos sinteticos de habla disfluente: combinado con restoration.py, sirve para aumentar corpus de entrenamiento con muletillas controladas.
- Subtitulado y transcripcion editorial: ayuda a decidir que muletillas conservar o eliminar en una transcripcion final segun la politica configurada.
- Investigacion en linguistica de corpus: facilita el estudio de patrones de disfluencia en hindi a partir de grabaciones y transcripciones limpias.
- Prototipado en entornos Kaggle: el paquete esta pensado para inferencia local en Kaggle sin API alojada, lo que simplifica experimentos reproducibles.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| WER de desarrollo | 5,648 % | 180 ejemplos de validacion, tokens separados por espacios |

El autor advierte de que la politica se selecciono sobre el mismo split de validacion, por lo que la cifra no es un test independiente ni una puntuacion de Kaggle. No se han publicado resultados adicionales de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP32, unos 1 GB para los pesos (241,7 M de parametros) mas overhead de activaciones y del feature extractor; en la practica, cabe en GPUs consumer con 4 GB o mas.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o GPU de datacenter (A100, H100) para lotes grandes; el modelo es pequeno y no requiere hardware especializado.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con 4 GB o mas, e incluso en CPU para inferencia puntual.
- Opciones de despliegue: transformers con WhisperForConditionalGeneration; el autor documenta inferencia local en Kaggle. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nppe2-disfluency-ecc69e1f3aef | 241,7 M | 30 s | Hindi | Apache 2.0 | Hugging Face |
| vasista22/whisper-hindi-small (base) | ~241,7 M | 30 s | Hindi | no disponible en la informacion | Hugging Face |
| openai/whisper-small | 241,7 M | 30 s | Multilingue | MIT (Whisper) | Hugging Face |

La comparativa se limita al modelo base y al Whisper Small original, ya que no se dispone de datos de rendimiento de alternativas especializadas en restauracion de disfluencias para hindi en la informacion proporcionada.

## Limitaciones y advertencias

- El WER de desarrollo se midio sobre el mismo split usado para seleccionar la politica, por lo que no es una evaluacion independiente; el autor indica que algunas predicciones aun empeoran respecto al objetivo.
- El modelo se entreno solo con 720 ejemplos y 45 actualizaciones, lo que limita su robustez fuera de la distribucion de la competicion.
- Solo soporta hindi; no hay capacidades multilingues.
- No se deben truncar silenciosamente grabaciones de mas de 30 segundos; el pipeline debe gestionar ese caso explicitamente.
- El helper restoration.py no lee audio ni llama al modelo, por lo que la integracion completa requiere codigo adicional del usuario.
- Riesgo de alucinacion en la insercion de muletillas si la politica no se ajusta bien al dominio.
- No se documentan sesgos especificos ni restricciones adicionales de licencia; Apache 2.0 permite uso comercial con atribucion.
- El paquete no incluye grabaciones originales, tablas de entrenamiento/validacion, caches de predicciones ni checkpoints del optimizador, lo que limita la reproducibilidad completa del ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jatayu007/nppe2-disfluency-ecc69e1f3aef
- Modelo base: https://huggingface.co/vasista22/whisper-hindi-small/tree/fb4a24afc20c42906deed31c3689e4be31da41fe
- Procesador: https://huggingface.co/openai/whisper-small/tree/973afd24965f72e36ca33b3055d56a652f456b4d
