# abdouaziz5/Wolof-HuBERT-CTC-cont

## Resumen

Wolof-HuBERT-CTC-cont es un modelo de reconocimiento automatico del habla (ASR) especializado en wolof, una lengua nigero-congolesa hablada por unos 12 millones de personas principalmente en Senegal, Gambia y Mauritania. Lo publica el usuario abdouaziz5 en Hugging Face y se obtiene mediante un ajuste fino continuado (continued fine-tuning) del modelo base `soynade-research/Wolof-HuBERT-CTC`, entrenado a su vez sobre el corpus `abdouaziz5/Wolof-ASR-Corpus`, que suma 107 horas de audio procedente de siete fuentes distintas.

El modelo emplea la arquitectura HuBERT (Hidden-Unit BERT), un transformer encoder preentrenado de forma auto-supervisada sobre representaciones acusticas discretas, con una cabeza CTC (Connectionist Temporal Classification) para la transcripcion directa de audio a texto sin necesidad de alineamientos forzados. Con 94,4 millones de parametros, es un modelo compacto que puede ejecutarse en GPU de consumo.

Su relevancia radica en que el wolof es una lengua de bajos recursos con escasa representacion en sistemas ASR comerciales. Este modelo ofrece una base abierta (licencia AGPL-3.0) con resultados medibles sobre 11.419 clips de test (15,73 horas) y un WER global del 22,61 %, lo que lo convierte en un punto de partida util para aplicaciones de transcripcion en wolof, aunque con una variabilidad notable segun la fuente de audio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HuBERT (transformer encoder) con cabeza CTC |
| Parametros totales | 94.440.922 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; ventana tipica HuBERT de ~10 s por clip) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | wolof (wo) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura HuBERT, un transformer encoder preentrenado de forma auto-supervisada mediante prediccion de unidades acusticas ocultas (clustering de features MFCC). Sobre esta base se anade una capa lineal de clasificacion CTC que mapea las representaciones del encoder a la secuencia de tokens de texto. El modelo base `soynade-research/Wolof-HuBERT-CTC` aporta el vocabulario y la normalizacion de texto, que se heredan sin cambios.

El ajuste fino continuado se realizo sobre el split de entrenamiento de `abdouaziz5/Wolof-ASR-Corpus` (107 horas, siete fuentes) con los siguientes hiperparametros: learning rate 5e-5, 10 epocas, batch size 32 y precision bf16. La receta es un continued CTC fine-tuning, es decir, se parte de un modelo ya entrenado para CTC en wolof y se refina sobre el corpus ampliado. No se menciona el uso de RLHF, DPO ni decodificacion especulativa; la decodificacion evaluada es greedy sin modelo de lenguaje.

## Capacidades

- Reconocimiento automatico del habla en wolof a partir de audio.
- Transcripcion con salida CTC (caracteres o subpalabras segun el vocabulario heredado del modelo base).
- Normalizacion de texto segun la receta del modelo base `soynade-research/Wolof-HuBERT-CTC`.
- Funcionamiento sin modelo de lenguaje externo (decodificacion greedy).
- No soporta tool calling ni function calling (es un modelo ASR).
- No soporta agentes ni razonamiento multi-paso.
- No soporta vision, audio generativo ni modo thinking.
- Capacidad multilingue limitada exclusivamente al wolof.

## Casos de uso

- Transcripcion de reuniones y entrevistas en wolof: el modelo convierte audio en texto para actas o subtitulos, adecuado por su tamano compacto y su entrenamiento sobre 107 horas de audio real de siete fuentes.
- Subtitulado automatico de contenido audiovisual senegales: permite generar subtitulos en wolof para videos, con la advertencia de que el WER varia mucho segun la fuente (9,66 % en Alffa frente a 56,21 % en Waxal).
- Investigacion en lenguas de bajos recursos: sirve como baseline reproducible para experimentos de ASR en wolof, con resultados de test documentados por fuente.
- Preservacion linguistica y archivo: transcripcion de grabaciones orales para corpus digitales, aprovechando la licencia abierta AGPL-3.0.
- Asistentes de voz para servicios publicos en Senegal: integracion en pipelines de atencion ciudadana por voz, aunque requiere validacion por la variabilidad entre dominios.
- Pre-anotacion de datos para entrenamiento ASR: el modelo puede generar transcripciones iniciales que revisores humanos corrigen, acelerando la creacion de nuevos corpus en wolof.
- Analisis de llamadas en centros de contacto: transcripcion de conversaciones telefonicas en wolof para analitica, con la cautela de que el rendimiento en audio espontaneo (WER 25,72 %) es inferior al de audio leido.

## Benchmarks y rendimiento

Resultados de test publicados en la model card: 11.419 clips, 15,73 horas, decodificacion greedy sin modelo de lenguaje.

| Fuente | WER (%) | CER (%) |
|---|---|---|
| Todas | 22,61 | 8,91 |
| Alffa | 9,66 | 2,73 |
| CV | 15,18 | 5,43 |
| Fleurs | 40,32 | 14,48 |
| Kallaama | 27,45 | 13,04 |
| Spont | 25,72 | 8,48 |
| UB | 10,72 | 2,97 |
| Waxal | 56,21 | 27,11 |

No se han publicado comparaciones directas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 (94,4 M de parametros, ~378 MB de pesos); inferior a 500 MB en bf16/fp16.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en CPU para inferencia por lotes pequenos.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (GTX 1050, RTX 2060, RTX 4090) e incluso en CPU.
- Opciones de despliegue: transformers con `AutoModelForCTC` y `AutoProcessor` (como indica la model card); exportacion a ONNX o uso en pipelines de Hugging Face; no se mencionan integraciones especificas con vLLM, llama.cpp, Ollama ni TGI (orientados a modelos de texto generativos).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER (wolof) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wolof-HuBERT-CTC-cont | 94,4 M | no disponible | 22,61 % (global) | AGPL-3.0 | Hugging Face |
| soynade-research/Wolof-HuBERT-CTC | no disponible | no disponible | no disponible | no disponible | Hugging Face (base) |
| Whisper (OpenAI) | 39 M - 1,55 B | 30 s de audio | no disponible para wolof | MIT | Abierto |

No se dispone de datos de benchmarks comparativos directos con otros modelos ASR en wolof en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento muy variable segun la fuente de audio: el WER oscila entre el 9,66 % (Alffa) y el 56,21 % (Waxal), lo que indica una fuerte dependencia del dominio y la calidad de grabacion.
- WER elevado en audio espontaneo (25,72 %) y en Fleurs (40,32 %), lo que limita su uso en conversaciones naturales sin post-procesado.
- Decodificacion evaluada sin modelo de lenguaje; el rendimiento podria mejorar con un LM externo, pero no se documenta.
- Riesgo de alucinacion y errores de transcripcion en audio con ruido, acentos no representados o vocabulario tecnico.
- Sesgos derivados del corpus de entrenamiento (107 horas, siete fuentes), que puede no cubrir toda la variacion dialectal del wolof.
- Licencia AGPL-3.0: el uso comercial exige cumplir las obligaciones de copyleft de la AGPL, lo que puede ser restrictivo para productos propietarios.
- Solo soporta wolof; no es multilingue.
- Modelo con pocas descargas (11) y sin likes en el momento de la consulta, lo que sugiere poca validacion comunitaria.
- No hay informacion sobre sesgos demograficos ni sobre la composicion exacta de las siete fuentes del corpus.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abdouaziz5/Wolof-HuBERT-CTC-cont
- Modelo base: https://huggingface.co/soynade-research/Wolof-HuBERT-CTC
- Dataset de entrenamiento: https://huggingface.co/datasets/abdouaziz5/Wolof-ASR-Corpus
