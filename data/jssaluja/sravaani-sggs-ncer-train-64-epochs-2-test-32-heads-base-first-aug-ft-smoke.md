# jssaluja/sravaani-sggs-ncer-train-64-epochs-2-test-32-heads-base-first-aug-ft-smoke

## Resumen

SraVaani-sggs-ncer es un modelo de reconocimiento automatico del habla (ASR) especializado en punyabi gurbani, es decir, la recitacion del Sri Guru Granth Sahib (paath) y el canto devocional (kirtan). Lo desarrolla el usuario jssaluja como un ajuste fino del encoder FastConformer preentrenado SraVaani-1.0 de ARTPARK-IISc, sobre el que se anade un nuevo vocabulario SentencePiece BPE de 512 piezas orientado al gurbani y una cabeza CTC nueva. El modelo parte de pesos preentrenados y se reentrena de extremo a extremo sobre un conjunto privado de audio punyabi.

El checkpoint publicado es un experimento de validacion ("smoke") con solo 64 filas de entrenamiento y 32 de evaluacion, y el modelo final es la media de las dos primeras epocas. Su interes es fundamentalmente metodologico: demuestra que un encoder ASR multilingue preentrenado puede adaptarse a un dominio tan especifico como el gurbani con muy pocos datos y un vocabulario reducido, obteniendo tasas de error de palabra en torno al 11,95 % en el conjunto de prueba global.

No es un modelo listo para produccion ni un checkpoint de transformers: se distribuye como pesos PyTorch (`final/model.pt`) que requieren el tokenizador SentencePiece asociado, el frontend de 128 bins de SraVaani y decodificacion CTC voraz. La licencia no esta declarada, lo que limita su uso comercial sin aclaracion previa del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (encoder SraVaani-1.0) + cabeza convolucional 1x1 + CTC |
| Parametros totales | 433.524.336 (pesos y buffers) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (audio empaquetado por lotes hasta 100 s) |
| Tipos de cuantizacion | no disponible (se menciona exportacion a ONNX) |
| Idiomas soportados | punyabi (codigo `pan`), dominio gurbani |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`final/model.pt`), no es un `.nemo` ni un checkpoint de transformers |

## Arquitectura y entrenamiento

El modelo reutiliza el encoder FastConformer de SraVaani-1.0, un transformer convolucional optimizado para ASR, y lo combina con una cabeza convolucional 1x1 seguida de una capa CTC. La salida son 512 piezas SentencePiece mas el token blank (id 512, el ultimo). El entrenamiento se realiza en dos fases: una primera con el encoder congelado y solo la cabeza entrenable (1 epoca, learning rate 0,001) y una segunda de ajuste completo (1 epoca, learning rate 2e-5 para el encoder y 10 veces mayor para la cabeza). Se usa AdamW con warmup lineal de 1000 pasos, weight decay 0,01, autocast bf16, SpecAugment heredado del modelo base y batches empaquetados por duracion hasta 100 segundos. La semilla es 42 y los pesos finales son la media de las dos epocas.

Los datos de entrenamiento son muy reducidos: 64 filas en entrenamiento (56 clips de voz y 8 clips solo de musica con transcripcion vacia, muestreados al 2,5 % de cada epoca) y 32 filas de evaluacion. La coleccion de origen no se publica. El `train_scope` es `verse_only`. La innovacion principal es el vocabulario especifico de gurbani y la inclusion de clips musicales negativos para que el modelo no transcriba musica instrumental, ademas de cabezas auxiliares para letras base y letras iniciales.

## Capacidades

- Reconocimiento de voz punyabi en el dominio gurbani (paath y kirtan) con decodificacion CTC voraz.
- Transcripcion de audio mono a 16 kHz con frontend de 128 bins.
- Rechazo de musica instrumental: en el conjunto de prueba, 0 de 8 clips musicales generaron texto.
- Cabezas auxiliares para letras base y letras iniciales, con CER propio.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo puramente acustico.
- No tiene modo thinking, vision ni audio de entrada mas alla del propio ASR.
- Capacidad multilingue limitada al punyabi; no se declaran otros idiomas.

## Casos de uso

- Transcripcion de paath para buscadores de escrituras: el modelo convierte recitaciones en texto acustico que despues se alinea con el texto real del Guru Granth Sahib para indexacion y busqueda.
- Subtitulado de kirtan en retransmisiones: con WER del 16,39 % en kirtan, sirve como primera pasada que un revisor humano corrige antes de publicar.
- Investigacion linguistica y religiosa: permite generar corpus transcritos de recitaciones para estudios de pronunciacion y variantes regionales.
- Filtrado de audio no deseado: al no transcribir musica, puede usarse como detector de segmentos puramente musicales en archivos largos de grabaciones devocionales.
- Prototipado de asistentes devocionales: integrado en un pipeline que empareja la salida cruda con el texto canonico, puede alimentar busquedas por voz de versos.
- Evaluacion de tecnicas de adaptacion de dominio: sirve como referencia para medir cuanto mejora un encoder preentrenado con vocabulario reducido y pocos datos en un dominio especializado.
- Generacion de datos de entrenamiento: las transcripciones con CER del 4,08 % pueden usarse como pseudoetiquetas para ampliar corpus de gurbani.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (fracciones, menor es mejor):

| Split | Clips | WER | CER | NCER | CCER | Clips de musica con texto |
|:--|--:|--:|--:|--:|--:|--:|
| Global | 32 | 0,1195 | 0,0408 | 0,0325 | 0,0473 | - |
| Paath | 16 | 0,1062 | 0,0335 | 0,0243 | 0,0407 | - |
| Kirtan | 16 | 0,1639 | 0,0650 | 0,0594 | 0,0689 | - |
| Musica | 8 | - | - | - | - | 0 (0,00 %) |

Resultados por epoca:

| Epoca | Split | WER | CER | NCER | CCER |
|--:|:--|--:|--:|--:|--:|
| 1 | Global | 0,1139 | 0,0365 | 0,0310 | 0,0424 |
| 1 | Paath | 0,0963 | 0,0268 | 0,0202 | 0,0323 |
| 1 | Kirtan | 0,1721 | 0,0684 | 0,0660 | 0,0752 |
| 2 | Global | 0,1195 | 0,0408 | 0,0325 | 0,0473 |
| 2 | Paath | 0,1062 | 0,0335 | 0,0243 | 0,0407 |
| 2 | Kirtan | 0,1639 | 0,0650 | 0,0594 | 0,0689 |

Cabezas auxiliares (CER de letras):

| Split | Letras base CER | Mismas, salida principal | Letras iniciales CER | Mismas, salida principal |
|:--|--:|--:|--:|--:|
| Global | 0,0364 | 0,0325 | 0,0361 | 0,0266 |
| Paath | 0,0283 | 0,0243 | 0,0247 | 0,0148 |
| Kirtan | 0,0627 | 0,0594 | 0,0738 | 0,0656 |

No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; con 433 millones de parametros en fp32 los pesos ocupan aproximadamente 1,7 GB, y en bf16 unos 0,9 GB, mas el coste de activaciones del encoder.
- GPU recomendadas: no especificadas por el autor; por tamano, cabe en GPUs de consumo con al menos 4-6 GB de VRAM, como RTX 3060 o superiores.
- Cabe en GPU de consumo: si, por el tamano del modelo, aunque no hay cifras oficiales.
- Opciones de despliegue: NeMo (fork de AI4Bharat) con el tokenizador `final/gurbani_512.model`; el autor proporciona un script de exportacion a ONNX (`export_sravaani_onnx.py`) para servir con ONNX Runtime. No es compatible con `pipeline()` de transformers, vLLM ni llama.cpp.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER declarado | Licencia | Formato |
|---|---|---|---|---|---|
| SraVaani-sggs-ncer (este) | 433 M | no disponible | 0,1195 (global, 32 clips) | no disponible | PyTorch / ONNX |
| SraVaani-1.0 (base) | no disponible | no disponible | no disponible | no disponible | NeMo |
| Whisper (variantes multilingues) | no disponible en la informacion | no disponible | no disponible | no disponible | safetensors / GGUF |

No hay datos publicados que permitan una comparacion cuantitativa fiable con alternativas; los unicos resultados son los del propio autor sobre 32 clips.

## Limitaciones y advertencias

- Conjunto de evaluacion muy pequeno (32 clips) y de origen privado, por lo que las metricas tienen alta varianza y no son extrapolables.
- Solo 64 filas de entrenamiento: riesgo alto de sobreajuste y de baja generalizacion a hablantes, acentos o calidades de audio distintas.
- La salida es texto acustico crudo y debe alinearse con el texto real del gurbani antes de mostrarse a usuarios; errores de transcripcion pueden alterar el sentido religioso.
- No es un checkpoint de transformers ni un `.nemo`; requiere el tokenizador y el frontend especificos, lo que complica su integracion.
- Licencia no declarada: no se puede asumir uso comercial sin autorizacion explicita del autor.
- Idioma limitado al punyabi; no se declaran capacidades multilingues.
- No hay informacion sobre sesgos demograficos ni sobre el rendimiento con voces femeninas, infantiles o con ruido de fondo.
- Riesgo de alucinacion en segmentos musicales o de silencio, aunque en la prueba declarada no se genero texto en musica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jssaluja/sravaani-sggs-ncer-train-64-epochs-2-test-32-heads-base-first-aug-ft-smoke
- Historial de entrenamiento (TensorBoard): https://huggingface.co/jssaluja/sravaani-sggs-ncer-train-64-epochs-2-test-32-heads-base-first-aug-ft-smoke/tensorboard
- Modelo base SraVaani-1.0: https://huggingface.co/ARTPARK-IISc/SraVaani-1.0
- Repositorio de herramientas y exportacion ONNX: https://github.com/jsaluja/gurbani-asr-tools/blob/main/export_sravaani_onnx.py
