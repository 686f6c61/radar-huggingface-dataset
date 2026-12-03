# IAHispano/HSVC-Base-48k_v2_21M

## Resumen

HSVC-Base-48k v2 (identificador `HSVC-Base-48k_v2_21M`) es un modelo de conversión de voz y de voz cantada (voice conversion y singing voice conversion) desarrollado por IAHispano para su ecosistema Applio. Convierte audio de una voz origen en una voz destino preservando el contenido lingüístico y la expresividad, y está diseñado como un checkpoint universal de 48 kHz que se adapta también a muestreos de 24, 32, 40 y 44,1 kHz. Su tamaño es deliberadamente compacto: 21,33 millones de parámetros en el generador, lo que lo hace viable en GPUs de consumo.

El modelo se entrena sobre un corpus de 755,97 horas (729,80 h de entrenamiento) con 566.463 clips de 597 hablantes y cantantes en 15 idiomas, más un conjunto de validación de 21,81 horas con 22 hablantes no vistos. La propuesta es un modelo base ("Base") pensado para fine-tuning rápido sobre voces concretas: según la model card, 400 pasos (~75 segundos) sobre 3 minutos de audio de una voz no vista bastan para obtener resultados competitivos.

Es relevante ahora porque combina una huella de inferencia pequeña (982-1.413 MB de VRAM), velocidad de 75-97× tiempo real en una RTX 3060 Ti y licencia MIT, lo que lo sitúa como una alternativa práctica y permisiva frente a sistemas de conversión de voz de mayor tamaño y licencias más restrictivas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HSVC-Base (Harmonic-Spectral Voice Conversion), `use_spec_res=False` desde el paso 0 |
| Parametros totales | 21,33 M (18,46 M núcleo + banco de timbre de 661 slots) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio, no de texto) |
| Tipos de cuantizacion | FP32 (generador, 82 MB) y FP16 (generador, 41 MB); discriminador FP32 de 10,99 M de parámetros |
| Idiomas soportados | 15 idiomas en el corpus de entrenamiento (lista concreta no disponible) |
| Licencia | MIT |
| Formato de pesos | `.pth` (PyTorch) |
| Frecuencia de muestreo | 48 kHz nativo; adaptación universal a 24k / 32k / 40k / 44,1k / 48k |
| Pipeline | audio-to-audio |
| Tamaño del repo | 0,2 GB |

## Arquitectura y entrenamiento

La arquitectura HSVC-Base es un sistema de conversión de voz con un generador de 21,33 M de parámetros y un discriminador DualDomainDiscriminator de 10,99 M. Una decisión técnica destacable es `use_spec_res=False` desde el primer paso, que según el autor elimina los artefactos de peine ("comb artifacts") de la STFT a 200 Hz y permite un suelo de silencio digital puro de -240,0 dBFS. El modelo incorpora un banco de timbre de 661 slots para cubrir las identidades de hablante y cantante del corpus. El mismo checkpoint se adapta a distintas frecuencias de muestreo sin checkpoints separados.

El entrenamiento se extendió 156.000 pasos en una RTX 3060 Ti. Los primeros 150.000 pasos usaron muestreo de idioma basado en temperatura con XLS-R (α = 0,5), una mezcla de 75% habla y 25% canto, un anclaje fonético ContentVec con pérdida hinged de 6,0 × ReLU(0,84 − cos) y un Gradient Reversal Layer (GRL) con peso 0,25 para desacoplar identidad y contenido. Los 6.000 pasos finales consistieron en un pulido de banda completa con máscara de sonoridad y F0 bajo sin desplazamiento. El corpus de preentrenamiento es `blaise-tk/hsvc-48k-flac-756h`, con 755,97 horas totales y separación estricta entre entrenamiento y validación.

## Capacidades

- Conversión de voz (voice conversion) audio-a-audio preservando contenido fonético y expresividad.
- Conversión de voz cantada (singing voice conversion), con evaluación específica en técnicas vocales.
- Multihablante: banco de timbre de 661 slots que cubre 597 hablantes y cantantes del corpus.
- Multilingüe: entrenado sobre 15 idiomas con muestreo de idioma por temperatura.
- Adaptación universal de frecuencia de muestreo: 24, 32, 40, 44,1 y 48 kHz con un único checkpoint.
- Fine-tuning rápido sobre voces no vistas: 400 pasos (~75 s) sobre 3 minutos de audio.
- Inferencia en streaming: chunks de 80 ms con latencia p50 de 8,9-11,7 ms.
- No dispone de tool calling, function calling, razonamiento multi-paso ni capacidades de texto, visión o audio comprensivo: es un modelo puramente generativo de audio.

## Casos de uso

- Doblaje y localización: convertir la voz de un actor a la identidad de otro hablante manteniendo prosodia y fonética, con 48 kHz nativo para producción de vídeo; el multilingüismo del corpus facilita trabajar con material en varios idiomas.
- Producción musical y covers: conversión de voz cantada con evaluación específica en técnicas vocales (VocalSet, GTSinger), adecuada para transformar pistas vocales entre timbres sin re-grabar.
- Clonación de voz personalizada con fine-tuning ligero: 400 pasos sobre 3 minutos de audio de una voz nueva permiten obtener un modelo específico en menos de dos minutos en una RTX 3060 Ti, útil para prototipado rápido de voces.
- Asistentes de voz y TTS con identidad propia: integrar el modelo como etapa de conversión de timbre sobre la salida de un TTS, aprovechando la latencia de 8,9-11,7 ms por chunk de 80 ms para conversación en tiempo real.
- Restauración y postproducción de audio: normalizar el timbre de grabaciones con múltiples hablantes hacia una voz consistente, con suelo de silencio digital de -240,0 dBFS y sin artefactos de peine.
- Investigación en conversión de voz: al ser un modelo base compacto con licencia MIT y benchmark reproducible (`vc-benchmark`), sirve como punto de partida y línea base para experimentos académicos y comparativas.
- Preservación de archivos de voz: adaptar grabaciones históricas o de baja calidad a un timbre de referencia, con la ventaja de que el modelo está entrenado para robustez en condiciones degradadas (5 condiciones acústicas evaluadas).

## Benchmarks y rendimiento

Resultados publicados en la model card, evaluados sobre 9 corpus no vistos × 5 condiciones acústicas (2.430 evaluaciones totales):

| Metrica | HSVC-Base-48k v2 | v1 (100k) | Diferencia |
|---|---|---|---|
| Claridad fonética (CV Phonetic ↑) | 0,865 | 0,847 | +0,018 |
| Dinámica (RMS Corr ↑) | 0,908 | 0,906 | +0,002 |
| VocalSet (técnicas vocales) | 61,4 | 58,5 | +2,9 |
| GTSinger (canto) | 79,4 | 78,5 | +0,9 |
| EARS Whisper | 63,4 | 63,0 | +0,4 |

Fine-tuning downstream sobre voces no vistas (400 pasos, ~75 s):

| Corpus | Metrica | v2 | v1 |
|---|---|---|---|
| EARS Expressive | VC | 80,5 | 79,5 |
| EARS Expressive | CV | 0,954 | 0,945 |
| EARS Expressive | Pitch F1 | 0,924 (6,0 cents) | 0,901 |
| EARS Expressive | RMS | 0,961 | no disponible |
| Español femenino | SV Target | 0,814 | 0,805 |
| Español femenino | RMS | 0,979 | 0,970 |
| Español femenino | CV | 0,938 | no disponible |

Rendimiento de inferencia en RTX 3060 Ti: 75-97× tiempo real en modo offline, 8,9-11,7 ms p50 por chunk de 80 ms en streaming, 982-1.413 MB de VRAM en inferencia y ~3,4 GB para fine-tuning.

## Requisitos de hardware

- VRAM de inferencia: 982-1.413 MB según configuración; el generador FP16 ocupa 41 MB en disco y el FP32 82 MB.
- VRAM de fine-tuning: aproximadamente 3,4 GB.
- GPU recomendadas: RTX 3060 Ti (medido por el autor); cualquier GPU con al menos 2 GB de VRAM para inferencia y 4 GB para fine-tuning.
- Cabe en GPU de consumo: sí, en toda la gama RTX 30/40 y equivalentes con 4 GB o más.
- Despliegue: integración nativa en Applio; al ser pesos `.pth` de PyTorch, requiere el entorno Applio o un wrapper propio. No se documentan soportes de vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo de audio.
- Latencia y throughput: 75-97× tiempo real offline; 8,9-11,7 ms p50 por chunk de 80 ms en streaming, suficiente para uso interactivo.

## Comparativa con modelos similares

| Modelo | Parametros | Muestreo | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| HSVC-Base-48k v2 | 21,33 M | 48 kHz (adaptativo) | MIT | Hugging Face | Base con banco de 661 timbres, 15 idiomas |
| HSVC-Base v1 (100k) | no disponible | 48 kHz | MIT | Hugging Face | Línea base del mismo autor; métricas ligeramente inferiores |
| Otros modelos de voice conversion | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

No se dispone de información sobre alternativas de terceros (por ejemplo, RVC, So-VITS-SVC u otros) en los materiales facilitados, por lo que la comparativa se limita a la versión anterior del mismo autor.

## Limitaciones y advertencias

- Sesgos: el corpus cubre 597 hablantes en 15 idiomas; la representación desequilibrada de idiomas, acentos y géneros puede degradar la calidad en voces poco representadas. La lista concreta de idiomas no está disponible.
- Alucinación y artefactos: como modelo generativo de audio, puede introducir artefactos espectrales o inestabilidad en F0 en condiciones acústicas muy degradadas o en voces fuera de distribución; el autor reporta robustez en 5 condiciones, pero no garantiza ausencia de fallos.
- Limitaciones de contexto: no aplica ventana de texto; la calidad depende de la duración y limpieza del audio de entrada y de la cantidad de datos de la voz destino.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, pero el usuario debe verificar los derechos sobre las voces y los datos de audio utilizados, así como las licencias del corpus de entrenamiento.
- Caveats de producción: requiere el entorno Applio o un wrapper propio; no hay soporte documentado para servidores de inferencia estándar (vLLM, TGI, etc.). El modelo es un base, no un modelo afinado para una voz concreta: para producción con una identidad específica conviene el fine-tuning de 400 pasos.
- Uso responsable: la conversión de voz puede emplearse para suplantación; es responsabilidad del usuario obtener consentimiento y cumplir la normativa aplicable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IAHispano/HSVC-Base-48k_v2_21M
- Repositorio Applio: https://github.com/IAHispano/Applio
- Benchmark `vc-benchmark`: https://github.com/IAHispano/vc-benchmark
- Dataset de preentrenamiento: https://huggingface.co/datasets/blaise-tk/hsvc-48k-flac-756h
- Tablas completas de benchmark: `BENCHMARK.md` en el repositorio del modelo
