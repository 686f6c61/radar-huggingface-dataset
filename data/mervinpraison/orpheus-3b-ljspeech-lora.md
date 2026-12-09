# mervinpraison/orpheus-3b-ljspeech-lora

## Resumen

Orpheus-3B LoRA LJSpeech es un adaptador LoRA de rango 64 sobre el modelo base `unsloth/orpheus-3b-0.1-ft`, un modelo de texto a voz (TTS) de 3.000 millones de parametros construido sobre una arquitectura transformer causal con decodificacion de tokens de audio mediante el codec neuronal SNAC a 24 kHz. Lo desarrolla mervinpraison y su proposito concreto es clonar la voz de la lectora del corpus LJSpeech (una unica hablante femenina en ingles con grabaciones de dominio publico), manteniendo la inteligibilidad del modelo base.

El adaptador se entrena con la herramienta PraisonAI Train 0.2.14 (tarea `tts`) sobre 1.950 clips (uno de los siete fragmentos de LJSpeech) durante 2 epocas, con un total de 488 pasos en 26 minutos y 24 segundos sobre una unica NVIDIA DGX Spark. El resultado reportado por el autor es una tasa de error de caracteres (CER) del 1,95 % y de palabras (WER) del 2,5 %, practicamente identicas al techo marcado por las grabaciones reales (1,9 % / 2,5 %), con una similitud de voz de 0,971 frente a 0,981 del limite superior.

Es relevante porque demuestra que un ajuste fino ligero y de bajo coste (menos de media hora en hardware de escritorio profesional) basta para transferir una identidad vocal concreta a un modelo TTS preentrenado, sin degradar la inteligibilidad. El adaptador ocupa 0,4 GB y se distribuye con licencia Apache 2.0, lo que lo hace directamente desplegable en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (LLM) que genera tokens de audio decodificados con el codec SNAC 24 kHz; adaptador LoRA r=64 sobre el modelo base |
| Parametros totales | 3.000 millones (modelo base); el adaptador LoRA ocupa 0,4 GB en safetensors |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (el ejemplo de uso emplea bfloat16) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere fusion con el modelo base para inferencia |
| Frecuencia de muestreo de audio | 24 kHz (SNAC 24 kHz) |
| Dataset de entrenamiento | klein-ml/LJSpeech-1.1-24KHz (1.950 clips, 2 epocas) |
| Herramienta de entrenamiento | PraisonAI Train 0.2.14, tarea `tts`, formato Orpheus |

## Arquitectura y entrenamiento

El modelo base Orpheus-3B es un transformer causal de 3.000 millones de parametros que trata la sintesis de voz como una tarea de generacion de tokens: el texto de entrada se tokeniza con el tokenizador del LLM y la salida es una secuencia de codigos de audio del codec SNAC, que se decodifican a una forma de onda de 24 kHz. El adaptador LoRA congela los pesos del modelo base e inyecta matrices de baja jerarquia (r=64, alpha=64) en las capas de atencion y proyeccion, de modo que solo se optimiza una fraccion minima de parametros.

El entrenamiento usa 1.950 clips de LJSpeech (uno de los siete fragmentos del corpus), con 50 clips reservados para evaluacion, batch de 4 por dispositivo, acumulacion de gradiente de 2 pasos, tasa de aprendizaje 2e-4, warmup del 5 %, maximo de 20 segundos de audio por muestra y bfloat16. Se ejecutaron 488 pasos en 26 minutos y 24 segundos, con una perdida de evaluacion que bajo de 4,82 a 3,96 y un pico de RAM de 7,0 GB. No se aplicaron tecnicas de RLHF ni DPO; el ajuste es puramente supervisado sobre pares audio-texto. La innovacion destacable es la eficiencia: un adaptador de 0,4 GB y media hora de entrenamiento transfiere una identidad vocal concreta sin degradar la inteligibilidad del modelo base.

## Capacidades

- Sintesis de voz (text-to-speech) en ingles a partir de texto plano, con salida de audio a 24 kHz.
- Clonacion de una identidad vocal concreta: la voz de la lectora de LJSpeech (hablante femenina, estilo calmado, registro de no ficcion de los anos 1880-1960).
- Mantenimiento de la inteligibilidad del modelo base: CER del 1,95 % y WER del 2,5 % medidos con Whisper-large-v3-turbo sobre 30 frases retenidas.
- Generacion con muestreo controlado (temperatura 0,6, top-p 0,95, penalizacion por repeticion 1,1) y semilla fija por frase.
- No soporta etiquetas de emocion ni de estilo (por ejemplo, etiquetas de risa del modelo base): el adaptador no fue entrenado con ellas.
- Solo ingles; no hay capacidades multilingues.
- No dispone de tool calling, function calling ni razonamiento multi-paso: es un modelo de sintesis, no un asistente.

## Casos de uso

- Audiolibros y narracion de dominio publico: el adaptador reproduce el estilo de lectura calmado de LJSpeech, adecuado para narrar textos de no ficcion de forma consistente a lo largo de horas de audio, con una identidad vocal estable entre fragmentos.
- Locucion para contenido editorial: articulos, boletines o newsletters convertidos a audio con una voz femenina en ingles de calidad de estudio, sin necesidad de contratar locucion.
- Accesibilidad y lectura de pantalla: integracion en lectores de documentos que requieran una voz natural en ingles, con CER por debajo del 2 % que garantiza comprension en frases complejas.
- Generacion de voces para prototipos y demos: al ocupar 0,4 GB y entrenarse en media hora, sirve para validar rapidamente una identidad vocal concreta antes de invertir en un ajuste a mayor escala.
- Investigacion en clonacion de voz con pocos datos: caso de referencia reproducible para estudiar la transferencia de identidad vocal con LoRA sobre modelos TTS basados en LLM, con metricas objetivas (CER, WER, WavLM) publicadas.
- Doblaje y postproduccion de bajo presupuesto: sustitucion de locuciones en ingles en videos o cursos, con la ventaja de que el modelo base ya produce habla clara y el adaptador solo cambia el timbre.
- Datos sinteticos para entrenamiento: generacion de corpus de audio en ingles con una voz controlada y conocida para aumentar datasets de ASR o de diarizacion.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 30 frases retenidas de LJSpeech (cada una sintetizada una vez, muestreo con semilla fija). La inteligibilidad se mide con Whisper-large-v3-turbo (CER/WER) y la similitud de voz con un embedding WavLM (`microsoft/wavlm-base-plus-sv`) frente a la media de 30 clips reales de entrenamiento.

| Voz | CER / WER | Similitud de voz (WavLM) |
|---|---|---|
| Grabaciones reales de LJSpeech (techo) | 1,9 % / 2,5 % | 0,981 |
| Orpheus base, sin nombre de voz | 3,4 % / 4,5 % | 0,902 |
| Orpheus base, voz "tara" | 2,7 % / 4,3 % | 0,851 |
| Este adaptador | 1,95 % / 2,5 % | 0,971 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no aplican a un modelo TTS.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 3.000 millones de parametros en bfloat16 requiere aproximadamente 6-7 GB de VRAM; el adaptador fusionado anade una cantidad marginal. El pico de RAM durante el entrenamiento fue de 7,0 GB.
- GPU recomendadas: el autor entreno en una NVIDIA DGX Spark (GPU de clase profesional con memoria unificada). Para inferencia son suficientes una RTX 4090 (24 GB), una RTX 3090 (24 GB) o una A100/H100 si se necesita mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8 GB de VRAM en bfloat16 o cuantizacion; una RTX 4060 Ti de 16 GB o una RTX 4070 de 12 GB son suficientes.
- Opciones de despliegue: el ejemplo oficial usa `transformers` + `peft` + `snac` en Python; tambien puede servirse con vLLM o TGI tras fusionar el adaptador con el modelo base, y con llama.cpp/Ollama si se dispone de una conversion GGUF (no documentada en la informacion proporcionada).
- Latencia y throughput: no disponibles; el autor solo reporta el tiempo de entrenamiento (26 min 24 s para 488 pasos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Orpheus-3B + LoRA LJSpeech) | 3.000 M (base) + LoRA 0,4 GB | no disponible | TTS con clonacion de voz via LoRA | Apache 2.0 | Hugging Face |
| unsloth/orpheus-3b-0.1-ft (base) | 3.000 M | no disponible | TTS generativo con multiples voces predefinidas | no disponible en la informacion | Hugging Face |
| Orpheus-3B original (Canopy Labs) | 3.000 M | no disponible | TTS generativo con etiquetas de emocion | no disponible en la informacion | Hugging Face |

La comparacion se limita al modelo base y a su version original porque la informacion proporcionada no incluye datos de benchmarks ni especificaciones de alternativas como XTTS-v2, Bark o Tortoise-TTS. No se dispone de cifras comparativas de CER, WER o similitud de voz frente a esos sistemas.

## Limitaciones y advertencias

- Solo ingles: no soporta otros idiomas, lo que limita su uso en mercados no angloparlantes.
- Voz unica: el adaptador esta especializado en la lectora de LJSpeech; no permite seleccionar otras voces sin reentrenar.
- Sin control emocional: no se entrenaron etiquetas de emocion, por lo que las etiquetas de risa o estilo del modelo base pueden no funcionar.
- Estilo de lectura acotado: LJSpeech es no ficcion de los anos 1880-1960 en un estilo calmado; el modelo puede sonar poco adecuado para publicidad, narracion dramatica o conversacion espontanea.
- Escala de similitud estrecha: el propio autor advierte que incluso una voz distinta ("tara") obtiene 0,85 en WavLM, por lo que la metrica debe complementarse con escucha humana de las muestras.
- Riesgo de alucinacion acustica: como todo modelo generativo, puede producir artefactos, repeticiones o prosodia incorrecta en frases largas o con vocabulario poco frecuente; se recomienda validacion con ASR (CER/WER) en produccion.
- Sesgos: la voz esta sesgada hacia una hablante femenina, adulta y angloparlante con un registro culto; no representa diversidad de acentos ni de edades.
- Licencia: Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base `unsloth/orpheus-3b-0.1-ft` y del codec SNAC, no detalladas en la informacion proporcionada.
- Caveat de produccion: el adaptador debe fusionarse con el modelo base (`merge_and_unload`) antes de servirse; el repo solo contiene los pesos LoRA (0,4 GB), no el modelo completo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mervinpraison/orpheus-3b-ljspeech-lora
- Modelo base: https://huggingface.co/unsloth/orpheus-3b-0.1-ft
- Dataset de entrenamiento: https://huggingface.co/datasets/klein-ml/LJSpeech-1.1-24KHz
- Codec SNAC 24 kHz: https://huggingface.co/hubertsiuzdak/snac_24khz
- Modelo de similitud de voz WavLM: https://huggingface.co/microsoft/wavlm-base-plus-sv
- Herramienta de entrenamiento PraisonAI Train: https://pypi.org/project/praisonai-train/
