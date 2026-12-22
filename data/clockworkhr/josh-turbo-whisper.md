# clockworkhr/josh-turbo-whisper

## Resumen

josh-turbo-whisper es un adaptador LoRA sobre `openai/whisper-large-v3-turbo` publicado por Josh Craig (usuario `clockworkhr`), una persona con paralisis cerebral y habla disartrica, para mejorar el reconocimiento automatico del habla (ASR) sobre su propia voz. El modelo aborda un problema concreto: los sistemas ASR comerciales y open source fallan de forma sistematica con habla atipica, justo en los casos en que la dictacion por voz es una necesidad de accesibilidad y no una comodidad.

El repositorio incluye tanto el adaptador PEFT (en safetensors y GGUF) como el dataset de voz disartrica `clockworkhr/josh-dysarthric-speech`, liberado con consentimiento del autor y con datos privados redactados. La aproximacion sigue el metodo del articulo "DIY Customized Speech Recognition for a Person with Speech Disabilities" (Condado y Lobo, arXiv:2611.11327), que demuestra que un fine-tune con LoRA sobre las grabaciones del propio usuario reduce drasticamente la tasa de error de palabra (WER) en hardware de consumo.

Es relevante ahora porque expone una receta reproducible y un corpus escaso de habla disartrica publica, y porque muestra que la personalizacion por hablante con LoRA sobre Whisper large-v3-turbo es viable con ~6 horas de audio propio y una GPU de Colab.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper large-v3-turbo (transformer encoder-decoder) con adaptador LoRA (PEFT) |
| Parametros totales | no disponible (el recuento del hub no esta verificado; no se infiere tamano de pesos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper procesa ventanas de audio de hasta 30 s; los segmentos de entrenamiento se cortaron a <=28 s) |
| Tipos de cuantizacion | GGUF (variantes concretas no disponibles) |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador LoRA PEFT) y GGUF |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de bajo rango aplicado sobre `openai/whisper-large-v3-turbo`, un transformer encoder-decoder de ASR. No se modifica la arquitectura base: el adaptador se entrena con PEFT y se distribuye como pesos safetensors, con una conversion adicional a GGUF para inferencia en llama.cpp.

El entrenamiento se realizo sobre grabaciones del propio autor: unas 8 horas de audio bruto en ~1.100 grabaciones (notas de voz, dictado, Voice Memos), filtradas con un modelo de embeddings de hablante (ECAPA) contra una media de 60 notas conocidas para eliminar voces ajenas. El audio se segmento en pausas naturales (huecos >=0,3 s) hasta piezas de <=28 s, obteniendo 1.763 segmentos (413 minutos), de los que 395 minutos pasaron el filtro de hablante. Las etiquetas son automaticas, no verificadas por humanos: cada segmento se transcribio con AssemblyAI (universal-3-pro) y Whisper large-v3-turbo local; cuando ambos coincidian (WER normalizado entre ellos <=15%) se conservo el texto de AssemblyAI (1.419 segmentos); los 265 desacuerdos se resolvieron con ElevenLabs Scribe v2 como arbitro (149 a favor de AssemblyAI, 28 de Whisper); los 88 segmentos sin acuerdo entre dos servicios se descartaron. El conjunto final fue de 1.596 segmentos (379 minutos, 6,3 horas). La particion es temporal: test con las grabaciones mas recientes (desde 2026-11-12; 159 segmentos, 38 minutos), validacion con un 8% aleatorio de las antiguas (123 segmentos, 31 minutos) y entrenamiento con el resto (1.314 segmentos, 5,2 horas).

El entrenamiento se ejecuto en una GPU NVIDIA RTX PRO 6000 Blackwell Server Edition de 96 GB en Google Colab (opcion G4), con un consumo medido de 11,2 unidades de computo por hora (aproximadamente 1,12 USD/hora en la tarifa Pay As You Go de 9,99 USD por 100 unidades). No se menciona uso de RLHF ni DPO.

## Capacidades

- Reconocimiento automatico del habla en ingles sobre voz disartrica y habla atipica asociada a paralisis cerebral.
- Transcripcion de dictado, notas de voz y audio de hasta 30 s por ventana (herencia de Whisper).
- Adaptacion personalizada a un unico hablante: el adaptador esta especializado en la voz del autor, no en habla disartrica generica.
- Compatibilidad con el pipeline `automatic-speech-recognition` de Hugging Face y con PEFT.
- Distribucion en GGUF para ejecucion local con llama.cpp.
- No dispone de tool calling, modo de razonamiento, vision ni audio generativo: es exclusivamente un modelo ASR.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Dictado personal asistido: el modelo transcribe las notas de voz del autor con menor WER que Whisper large-v3-turbo sin adaptar, lo que permite usar la voz como entrada principal en herramientas de productividad cuando escribir a mano no es viable.
- Integracion en asistentes de IA por voz: al reducir errores en las frases dificiles, los comandos dictados a asistentes llegan intactos y las acciones ejecutadas corresponden a lo que el usuario quiso decir.
- Base para investigacion en ASR accesible: el repositorio publica el dataset y la receta, de modo que otros investigadores pueden replicar el pipeline LoRA sobre hablantes con disartria.
- Evaluacion comparativa de servicios ASR: el dataset etiquetado (aunque con etiquetas automaticas) sirve para medir WER de APIs comerciales sobre habla atipica.
- Prototipos de accesibilidad en entornos educativos o laborales: transcripcion de clases, reuniones o mensajes de voz de personas con paralisis cerebral.
- Fine-tuning de referencia para nuevos hablantes: el flujo (filtrado con ECAPA, segmentacion en pausas, etiquetado con consenso entre ASR y arbitraje) es reutilizable para crear adaptadores LoRA personalizados con ~6 horas de audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona comparaciones cualitativas con servicios comerciales (ElevenLabs Scribe, AssemblyAI, Whisper large-v3-turbo, Deepgram, Speechmatics, gpt-4o-transcribe y dictado de Apple) y con modelos especializados en disartria (`parakeet-dysarthric-0.6b` y un FastConformer de SAPC2), pero las cifras concretas no aparecen en el extracto disponible. El articulo de referencia reporta una reduccion de WER de large-v3 del 30% al 12% en su propio conjunto de test, dato que corresponde al paper y no a este adaptador.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; el repo ocupa 0,9 GB y el modelo base es Whisper large-v3-turbo, por lo que la inferencia en precision completa requiere una GPU con varios GB de memoria (no se especifica la cifra).
- GPU recomendadas: el entrenamiento se realizo en una NVIDIA RTX PRO 6000 Blackwell Server Edition (96 GB) en Colab G4; para inferencia basta una GPU consumer moderna, aunque no se detalla el minimo.
- Cabe en GPU consumer: si, previsiblemente en tarjetas con suficiente VRAM para Whisper large-v3-turbo; el dato concreto no esta disponible.
- Opciones de despliegue: PEFT sobre `openai/whisper-large-v3-turbo` con la libreria `transformers`, y GGUF mediante llama.cpp (se distribuye una conversion GGUF).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Rendimiento en voz disartrica | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| josh-turbo-whisper | Adaptador LoRA sobre Whisper large-v3-turbo | Ventanas de 30 s | Especializado en un hablante; sin cifras publicadas en la informacion disponible | MIT | Hugging Face (safetensors + GGUF) |
| openai/whisper-large-v3-turbo | no disponible en la informacion | Ventanas de 30 s | Base sin adaptar; peor que el adaptador en la voz del autor segun la model card | MIT | Hugging Face |
| parakeet-dysarthric-0.6b | 0,6 B (segun el nombre) | no disponible | Peor que Whisper sin adaptar en la voz del autor, segun la model card | no disponible | no disponible |
| FastConformer SAPC2 (streaming) | no disponible | no disponible | Peor que Whisper sin adaptar en la voz del autor, segun la model card | no disponible | no disponible |

## Limitaciones y advertencias

- El adaptador esta entrenado exclusivamente con la voz de un hablante; no generaliza a otras personas con disartria ni a habla neurotipica sin degradar el rendimiento.
- Las etiquetas de entrenamiento son automaticas y no estan verificadas por humanos, lo que introduce ruido en el ground truth.
- El conjunto de test es pequeno (159 segmentos, 38 minutos) y de un solo hablante, por lo que las metricas tienen alta varianza.
- Solo soporta ingles.
- Riesgo de alucinacion de Whisper en segmentos con silencio o ruido, heredado del modelo base.
- El filtrado de hablante con ECAPA puede descartar audio valido o dejar pasar fragmentos ajenos.
- La licencia MIT permite uso comercial, pero el modelo no es adecuado para produccion con usuarios distintos del autor sin reentrenamiento.
- La model card no documenta sesgos especificos ni evaluaciones de robustez frente a ruido o microfonos distintos.
- El recuento de parametros del hub no esta verificado; no debe usarse para estimar VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/clockworkhr/josh-turbo-whisper
- Dataset en Hugging Face: https://huggingface.co/datasets/clockworkhr/josh-dysarthric-speech
- Dataset en Kaggle: https://www.kaggle.com/datasets/clockworkhr01/josh-dysarthric-speech
- Codigo, adaptador y resultados: https://github.com/clockworksquirrel/josh-turbo-whisper
- Articulo de referencia (arXiv:2611.11327): https://arxiv.org/abs/2611.11327
- Codigo del articulo: https://github.com/pacondado/ASR-for-people-with-speech-disabilities
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Precios de Colab: https://colab.research.google.com/signup/pricing
