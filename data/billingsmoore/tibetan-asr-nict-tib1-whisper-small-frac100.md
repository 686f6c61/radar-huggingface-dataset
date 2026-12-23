# billingsmoore/tibetan-asr-nict-tib1-whisper-small-frac100

## Resumen

`tibetan-asr-nict-tib1-whisper-small-frac100` es un checkpoint de reconocimiento automatico del habla (ASR) para tibetano de Lhasa (བོད་སྐད), obtenido mediante ajuste fino completo de `openai/whisper-small` sobre el 100 % del conjunto de entrenamiento de NICT-Tib1. Lo publica el investigador Jacob Moore (usuario `billingsmoore`) como material reproducible de un estudio de evaluacion y benchmarking sobre ASR tibetano, no como modelo listo para produccion.

El modelo parte de la arquitectura Whisper Small de OpenAI (transformer encoder-decoder con 241.734.912 parametros) y conserva el tokenizador y el extractor de caracteristicas originales, por lo que debe cargarse el procesador desde `openai/whisper-small` con `language="bo"`. Su relevancia radica en que el tibetano es un idioma de bajos recursos con escasa cobertura en sistemas ASR comerciales, y este checkpoint aporta cifras de referencia verificables (CER 0.1116, SER 0.1701) sobre el conjunto de test estandar de 1.547 enunciados.

El entrenamiento se realizo con todos los parametros durante 4,24 epocas a una tasa de aprendizaje de 1,25e-5, sin seleccion de checkpoint final. Se distribuye bajo licencia Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper Small (transformer encoder-decoder para ASR) |
| Parametros totales | 241.734.912 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de Whisper Small: 30 s de entrada) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion posterior via herramientas estandar) |
| Idiomas soportados | tibetano (`bo`), variante de Lhasa |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo (todos los parametros) de `openai/whisper-small`, un transformer encoder-decoder disenado para transcripcion de audio. La entrada es audio muestreado a 16 kHz procesado por el feature extractor de Whisper, y la salida son tokens de texto tibetano generados de forma autoregresiva. No se modifican ni el tokenizador ni el extractor de caracteristicas respecto al modelo base.

El entrenamiento utilizo el 100 % del split de entrenamiento de NICT-Tib1 (tibetano de Lhasa), con una tasa de aprendizaje de 1,25e-5 y un presupuesto fijo de 4,24 epocas independientemente de la fraccion de datos empleada. El checkpoint publicado corresponde a los pesos finales, sin seleccion de mejor checkpoint. Forma parte del brazo de ajuste fino completo de un ablation de rango LoRA frente a volumen de datos descrito en el preprint arXiv:2610.27002. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Transcripcion de voz a texto en tibetano de Lhasa (dialecto u-tsang), con salida en escritura tibetana.
- Reconocimiento de audio de hasta 30 segundos por ventana, segun la configuracion estandar de Whisper Small.
- Decodificacion greedy con un maximo de 444 tokens nuevos, tal como se empleo en la evaluacion.
- Evaluacion multi-granularidad: el checkpoint se ha medido con CER, SER, BoTok-SWER, BERT-SWER y PER (tasa de error fonologico).
- No dispone de soporte documentado de tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio mas alla de la transcripcion.
- Capacidad multilingue limitada al tibetano; no se documenta comportamiento en otros idiomas.

## Casos de uso

- Reproduccion de resultados de investigacion: cargar el checkpoint con el procesador de `openai/whisper-small` y evaluar sobre el split de test de NICT-Tib1 para verificar el CER de 0.1116 y el SER de 0.1701 reportados en el preprint.
- Linea base en experimentos de ASR de bajos recursos: usar este ajuste fino completo como referencia frente a variantes LoRA, adaptaciones de bajo rango o modelos multilingues mas grandes en tibetano.
- Transcripcion de corpus de Lhasa para linguistica computacional: procesar grabaciones del corpus NICT-Tib1 o similares para generar transcripciones preliminares que despues se revisan manualmente.
- Prototipado de interfaces de voz en tibetano: integrar el modelo en un pipeline de `transformers` para demostraciones de dictado o busqueda por voz en entornos de investigacion, asumiendo tasas de error superiores en hablantes fuera del dominio de entrenamiento.
- Evaluacion de metricas alternativas: emplear el checkpoint para calcular BoTok-SWER o BERT-SWER y comparar su comportamiento frente al CER en estudios de metricas segmentadas.
- Punto de partida para ajuste adicional: continuar el entrenamiento con datos de otros dialectos (Amdo, Kham, Shigatse) o condiciones acusticas distintas, ya que el autor lo presenta explicitamente como base para trabajo futuro.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto de test original de NICT-Tib1 (1.547 enunciados, micro-promediado, decodificacion greedy con maximo 444 tokens nuevos):

| Metrica | Valor |
|---|---|
| CER | 0.1116 |
| SER | 0.1701 |
| BoTok-SWER | 0.2075 |
| BERT-SWER | 0.3362 |
| PER | 0.1007 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos en la misma tabla.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1 GB para los pesos (241,7 M de parametros) mas el overhead de activaciones y el buffer de audio de 30 segundos; en la practica cabe holgadamente en cualquier GPU con 4 GB o mas.
- En fp16/bf16 los pesos ocupan unos 0,5 GB; el repositorio completo ocupa 1,0 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; tambien funciona en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: `transformers` (ruta oficial documentada, cargando el procesador desde `openai/whisper-small`), y en general herramientas compatibles con Whisper como `faster-whisper` o `whisper.cpp` tras conversion, aunque no se documentan en la model card.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | CER/SER en NICT-Tib1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tibetan-asr-nict-tib1-whisper-small-frac100 | 241,7 M | 30 s por ventana | CER 0.1116 / SER 0.1701 | Apache 2.0 | Hugging Face |
| openai/whisper-small (base, sin ajuste) | 241,7 M | 30 s por ventana | no disponible en la informacion proporcionada | MIT (modelo base de OpenAI) | Hugging Face |
| Otras variantes de la coleccion Tibetan ASR de billingsmoore (LoRA y otros subconjuntos) | no disponible | 30 s por ventana | no disponible en la informacion proporcionada | no disponible | Coleccion en Hugging Face |

La model card menciona que el resultado "Standard" de Whisper Small del articulo base se evaluo sobre el mismo conjunto de test, pero no se incluyen sus cifras en la informacion disponible. No se dispone de comparativas con modelos ASR multilingues de mayor tamano (por ejemplo, Whisper Large) en los datos proporcionados.

## Limitaciones y advertencias

- Es un checkpoint de investigacion, no un modelo de produccion: el propio autor advierte que no es el mejor modelo disponible para ASR tibetano y que debe evaluarse en datos propios antes de cualquier uso.
- Entrenado y evaluado solo en tibetano de Lhasa; se esperan mas errores con otros hablantes, dialectos (Amdo, Kham, Shigatse) y condiciones de grabacion distintas.
- Riesgo de alucinacion y errores de transcripcion en audio ruidoso o fuera de dominio, comun en modelos Whisper ajustados con datos limitados.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- El checkpoint no incluye procesador; es obligatorio cargar el feature extractor y el tokenizador desde `openai/whisper-small` con `language="bo"`.
- Licencia Apache 2.0 para el modelo; el dataset NICT-Tib1 se distribuye bajo CC BY 4.0, por lo que su uso debe respetar la atribucion correspondiente.
- Publicado con pesos finales sin seleccion de checkpoint, lo que puede implicar variabilidad frente a un checkpoint elegido por validacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/billingsmoore/tibetan-asr-nict-tib1-whisper-small-frac100
- Dataset NICT-Tib1 (repackaging): https://huggingface.co/datasets/billingsmoore/nict-tib1
- Dataset original en OpenSLR: https://www.openslr.org/158/
- Coleccion Tibetan ASR: https://huggingface.co/collections/billingsmoore/tibetan-asr-6b297ea763ed64dff0417ab2
- Preprint arXiv: https://arxiv.org/abs/2610.27002
- Articulo IEEE Access: doi 10.1109/ACCESS.2026.3709206
- Articulo NICT-Tib1 (O-COCOSDA 2022): https://doi.org/10.1109/O-COCOSDA202257103.2022.9997917
- Modelo base: https://huggingface.co/openai/whisper-small
