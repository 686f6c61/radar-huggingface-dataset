# JayanthaNayak/tulu-whisper-small-lora

## Resumen

`tulu-whisper-small-lora` es un adaptador LoRA experimental creado por JayanthaNayak sobre el modelo base `openai/whisper-small` de OpenAI, orientado al reconocimiento automatico del habla (ASR) en tulu (`tcy`), un idioma dravidico hablado en el suroeste de la India. El adaptador se entrena con datos de transcripcion humana limpia procedentes del corpus `ARTPARK-IISc/Vaani-transcription-part` y de clips de Wikimedia Commons y LanguagesHome, sumando 2.069 clips y 2,82 horas de audio (1.433 de entrenamiento, 330 de validacion y 306 de test reservado).

El modelo no es un Whisper completo, sino un adaptador PEFT que se carga sobre los pesos originales de `whisper-small` (unos 244 millones de parametros en el modelo base). Su relevancia radica en que el tulu es un idioma de bajos recursos con muy poca cobertura en los sistemas ASR comerciales; este adaptador explora si el ajuste fino con LoRA sobre Whisper puede ofrecer transcripcion fonetica util con solo unas horas de audio etiquetado.

El propio autor lo etiqueta como `EXPERIMENTAL_ALPHA`: los resultados actuales (WER del 69,37% y CER del 20,30% en el conjunto de test) lo hacen apto para investigacion, evaluacion fonetica y borradores, pero no para transcripcion exacta en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper-small (transformer encoder-decoder) con adaptador LoRA (PEFT) |
| Parametros totales | No disponible (modelo base Whisper-small: ~244 M; el adaptador LoRA no declara su numero de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio de Whisper-small: 30 s) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Tulu (`tcy`), kannada (`kn`), ingles (`en`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre `openai/whisper-small`, un transformer encoder-decoder disenado para ASR con ventanas de audio de 30 segundos. El ajuste se realiza mediante LoRA (Low-Rank Adaptation) gestionado con la libreria `peft`, lo que permite especializar el modelo en tulu sin modificar los pesos originales y manteniendo un coste de almacenamiento minimo (el repositorio ocupa 0,0 GB segun Hugging Face).

El entrenamiento utiliza 2.069 clips (2,82 horas) repartidos en 1.433 de entrenamiento, 330 de validacion y 306 de test reservado, procedentes de transcripciones humanas limpias del corpus Vaani y de clips no solapados de Wikimedia Commons y LanguagesHome. No se especifica en la informacion disponible el numero de tokens, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO (no aplicables en un modelo ASR). El modelo genera salida en tulu romanizado ASCII canonico (`language="english"`, `task="transcribe"`), que puede convertirse de forma determinista a escritura kannada y tigalari mediante la herramienta `Tulu-translator` del autor.

## Capacidades

- Reconocimiento automatico del habla en tulu (`tcy`) con salida en romanizacion ASCII canonica.
- Transcripcion fonetica util como borrador para revision humana.
- Conversion determinista de la salida romanizada a escritura kannada y tigalari (mediante herramienta externa).
- Soporte declarado de los idiomas `tcy`, `kn` y `en`, aunque el ajuste especifico se centra en tulu.
- Compatibilidad con el pipeline `automatic-speech-recognition` de Hugging Face y con `transformers` + `peft`.
- No se documentan capacidades de tool calling, agentes, vision, audio adicional ni modo de razonamiento.

## Casos de uso

- Investigacion en ASR de bajos recursos: el adaptador sirve como punto de partida reproducible para experimentos con LoRA sobre Whisper en idiomas dravidicos poco cubiertos, gracias a sus splits de validacion y test publicados.
- Borrador fonetico para linguistas: permite transcribir grabaciones de tulu a romanizacion ASCII y revisar manualmente, aprovechando que la salida es determinista y convertible a escritura nativa.
- Creacion de datasets etiquetados: puede pre-anotar audio en tulu para acelerar la construccion de corpus de entrenamiento, con revision humana posterior dado el WER del 69%.
- Evaluacion comparativa de adaptadores LoRA: su configuracion PEFT sobre `whisper-small` facilita comparar tecnicas de ajuste fino en el mismo modelo base.
- Prototipos de transcripcion multilingue para India: al declarar soporte de `tcy`, `kn` y `en`, puede integrarse en demos que combinen estos idiomas, siempre con validacion previa.
- Docencia y formacion en PEFT: el repositorio ilustra un flujo completo de carga de adaptador LoRA con `PeftModel` y `WhisperProcessor`, util como ejemplo practico.

## Benchmarks y rendimiento

| Conjunto | Tamano | Duracion | WER | CER | Loss |
|---|---|---|---|---|---|
| Test (reservado) | 306 clips | 0,46 h | 69,37% (media por item 70,29%, IC 95% [67,70%, 72,58%]) | 20,30% (media por item 20,50%, IC 95% [19,51%, 21,49%]) | No disponible |
| Validacion | 330 clips | 0,53 h | 73,31% | 22,95% | 1,3335 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el modelo base Whisper-small (~244 M de parametros) suele caber en GPU consumer de 4-8 GB en precision fp16, pero no se documenta una cifra oficial.
- GPU recomendadas: no disponible; por tamano del modelo base, cabe en RTX 3060, RTX 4070, RTX 4090, A100 o H100.
- Cabe en GPU consumer: si, por el tamano de Whisper-small, aunque no se especifica en la model card.
- Opciones de despliegue: `transformers` + `peft` (flujo documentado en la model card); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la informacion disponible. Como referencia estructural, el modelo base es `openai/whisper-small` (licencia MIT, 244 M de parametros, 30 s de ventana de audio, multilingue), pero no hay datos de rendimiento comparado con otros adaptadores ASR para tulu.

## Limitaciones y advertencias

- Modelo marcado como `EXPERIMENTAL_ALPHA` por el autor: no apto para transcripcion exacta en produccion.
- WER del 69,37% en test y CER del 20,30%: la salida requiere revision humana y no debe usarse como transcripcion definitiva.
- Entrenado con solo 2,82 horas de audio: riesgo alto de sobreajuste y baja generalizacion a dominios, acentos o condiciones acusticas no representadas.
- Sesgos conocidos: no documentados en la informacion disponible; el corpus procede de fuentes concretas (Vaani, Wikimedia Commons, LanguagesHome) que pueden sesgar el vocabulario y los hablantes.
- Riesgo de alucinacion: no documentado, pero inherente a modelos Whisper con audio fuera de dominio.
- Limitaciones de idioma: el ajuste se centra en tulu; el soporte de `kn` y `en` es declarado pero no se aportan metricas especificas.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribucion, pero el modelo base Whisper-small tiene su propia licencia MIT que debe respetarse.
- El repositorio aparece con 0 descargas y 0 likes, y un tamano de 0,0 GB: conviene verificar la integridad y disponibilidad real de los pesos antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/JayanthaNayak/tulu-whisper-small-lora
- Modelo base: https://huggingface.co/openai/whisper-small
- Herramienta de conversion de escritura: https://github.com/Jayantha1028/Tulu-translator
- Dataset Vaani: https://huggingface.co/datasets/ARTPARK-IISc/Vaani-transcription-part
- Dataset propio: https://huggingface.co/datasets/JayanthaNayak/tulu-speech-audioset
