# MatinAminsabouri/whisper-small-fa-lora

## Resumen

Whisper-small-fa-lora es un adaptador LoRA para el modelo de reconocimiento automatico del habla openai/whisper-small, especializado en transcripcion de audio en persa (farsi). Lo desarrolla MatinAminsabouri y se publica bajo licencia Apache 2.0 en Hugging Face, con la libreria PEFT como formato de carga. El adaptador anade capacidad de ASR en persa sobre la base multilingue de Whisper sin reentrenar el modelo completo, lo que reduce drasticamente el coste de entrenamiento y el tamano del artefacto distribuido.

El modelo resuelve un problema concreto: Whisper-small, aunque multilingue, rinde de forma desigual en lenguas con menor representacion en sus datos de entrenamiento, como el persa. Este adaptador se entrena sobre el dataset Mana-TTS y reporta un WER del 27,20 % y un CER del 9,27 % en la evaluacion indicada por el autor. Con solo un 0,73 % de parametros entrenables (r=16, alpha=32), es un ejemplo tipico de ajuste eficiente para dominios o idiomas especificos.

Es relevante ahora porque demuestra el patron de bajo coste para adaptar modelos ASR open source a idiomas minoritarios: un adaptador pequeno que se puede cargar sobre la base original con PEFT, sin necesidad de infraestructura de entrenamiento a gran escala. La ficha se basa exclusivamente en la informacion publicada en la model card y en los metadatos del repositorio, que es escasa en algunos apartados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) con adaptadores LoRA (PEFT) |
| Parametros totales | no disponible (modelo base whisper-small: aproximadamente 244 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (Whisper procesa ventanas de audio de 30 s) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | persa (fa); el modelo base es multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Parametros entrenables | 0,73 % del total (r=16, alpha=32) |
| Modelo base | openai/whisper-small |
| Dataset de entrenamiento | MahtaFetrat/Mana-TTS |
| Descargas | 240 |
| Libreria | peft |

## Arquitectura y entrenamiento

La arquitectura subyacente es Whisper-small, un transformer encoder-decoder disenado para reconocimiento automatico del habla, con entrada de audio en ventanas de 30 segundos y salida de tokens de texto. Sobre esta base se aplica un ajuste mediante LoRA (Low-Rank Adaptation) con rango 16 y alpha 32, lo que introduce matrices de baja dimension en las capas del modelo y deja congelados los pesos originales. Segun la model card, solo el 0,73 % de los parametros son entrenables, lo que confirma un ajuste ligero y reproducible en hardware modesto.

El entrenamiento se realiza sobre el dataset Mana-TTS, un corpus de sintesis de voz en persa. La model card no detalla el numero de tokens de audio, la composicion exacta del dataset ni si se aplicaron tecnicas de aumento de datos, RLHF o DPO (no aplicables en ASR). Tampoco se especifican hiperparametros de entrenamiento, tasa de aprendizaje, numero de epocas ni estrategia de evaluacion mas alla de las metricas reportadas (WER 27,20 %, CER 9,27 %).

## Capacidades

- Reconocimiento automatico del habla en persa (transcripcion de audio a texto).
- Transcripcion de audio en ventanas de hasta 30 segundos, segun el diseno de Whisper.
- Capacidad multilingue heredada del modelo base, aunque el adaptador esta especializado en persa.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo thinking, vision ni audio mas alla de la entrada ASR.
- No se documenta traduccion explicita ni deteccion de idioma en la model card.

## Casos de uso

- Transcripcion de reuniones y entrevistas en persa: el adaptador convierte audio de hasta 30 segundos por ventana en texto, adecuado para actas y notas automaticas en entornos corporativos persohablantes.
- Subtitulado automatico de contenido audiovisual en persa: se puede integrar en pipelines de generacion de subtitulos para videos, podcasts o cursos, con la ventaja de un adaptador ligero que se carga sobre Whisper-small.
- Atencion al cliente en persa: transcripcion de llamadas o mensajes de voz para su analisis posterior, clasificacion o enrutamiento, aprovechando el ajuste al idioma frente al modelo base.
- Investigacion en ASR para lenguas minoritarias: sirve como punto de partida reproducible para experimentos de ajuste eficiente con LoRA sobre Whisper, con metricas de referencia publicadas.
- Accesibilidad: conversion de audio a texto para personas con discapacidad auditiva en contenido en persa, desplegable en entornos con recursos limitados.
- Analisis de datos de voz: transcripcion masiva de grabaciones para mineria de texto, estudios linguisticos o generacion de datasets etiquetados en persa.
- Prototipado rapido: al ser un adaptador PEFT, se puede cargar junto al modelo base en notebooks o entornos de desarrollo sin necesidad de GPU de gran capacidad.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| WER | 27,20 % |
| CER | 9,27 % |

No se han publicado resultados comparativos con otros modelos en la informacion disponible. Las metricas anteriores son las unicas reportadas por el autor en la model card y no se especifica el conjunto de evaluacion exacto ni el split utilizado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base whisper-small (aproximadamente 244 M de parametros) es ligero y cabe en GPUs consumer, pero el adaptador anade un overhead minimo.
- GPU recomendadas: no disponibles en la informacion proporcionada; por el tamano del modelo base, una RTX 3060 o superior seria suficiente en la practica, aunque no se confirma en la model card.
- Cabe en GPU consumer: probablemente si, dado el tamano del modelo base, aunque no se documenta.
- Opciones de despliegue: al ser un adaptador PEFT, se carga con la libreria peft sobre openai/whisper-small; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MatinAminsabouri/whisper-small-fa-lora | no disponible (base ~244 M) | ventanas de 30 s | persa | Apache 2.0 | Hugging Face |
| openai/whisper-small | ~244 M | ventanas de 30 s | multilingue | Apache 2.0 | Hugging Face |
| openai/whisper-base | ~74 M | ventanas de 30 s | multilingue | Apache 2.0 | Hugging Face |
| openai/whisper-medium | ~769 M | ventanas de 30 s | multilingue | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada. La comparativa se limita a parametros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- El WER del 27,20 % es relativamente alto y puede limitar su uso en produccion sin revision humana, especialmente en audio con ruido, acentos o vocabulario tecnico.
- El adaptador esta especializado en persa; su rendimiento en otros idiomas no esta documentado y probablemente sea inferior al del modelo base.
- No se documentan sesgos conocidos, pero al entrenarse sobre un dataset de TTS (Mana-TTS), puede presentar sesgos hacia el estilo y la calidad de audio sintetico del corpus.
- Riesgo de alucinacion en la transcripcion: como todo modelo ASR generativo, puede producir texto plausible pero incorrecto en segmentos de audio ambiguos o silenciosos.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del dataset Mana-TTS y del modelo base.
- No se documentan limitaciones de contexto mas alla de la ventana de 30 segundos propia de Whisper.
- La model card es muy escasa en detalles de entrenamiento y evaluacion, lo que dificulta la reproducibilidad y la comparacion rigurosa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MatinAminsabouri/whisper-small-fa-lora
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset de entrenamiento: https://huggingface.co/datasets/MahtaFetrat/Mana-TTS
