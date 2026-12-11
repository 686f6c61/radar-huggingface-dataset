# flowmind-app/faster-whisper-base.en

## Resumen

faster-whisper-base.en es la conversion del modelo de reconocimiento automatico del habla (ASR) openai/whisper-base.en al formato de CTranslate2, empaquetada por el usuario flowmind-app como copia espejo del repositorio original de Systran. El modelo resuelve la tarea de transcripcion de audio a texto en ingles con un compromiso entre precision y velocidad: la version "base" de Whisper emplea unos 74 millones de parametros y esta optimizada para ejecutarse en CPU o GPU de gama baja con latencias reducidas gracias al motor CTranslate2, que aplica cuantizacion y kernels eficientes.

La relevancia de esta ficha radica en que el repositorio alojado por FlowMind no anade ninguna modificacion tecnica: es una copia byte a byte del checkpoint de Systran en la revision 3d3d5dee, con el unico proposito de evitar dependencias de terceros en la aplicacion FlowMind. El modelo original deriva de Whisper de OpenAI, una arquitectura transformer encoder-decoder entrenada con 680 000 horas de audio etiquetado de forma debil, y esta especializado exclusivamente en ingles (sufijo .en), lo que lo hace mas preciso en ese idioma que los modelos multilingues de igual tamano.

Al tratarse de una copia de conveniencia con cero descargas y cero likes en el momento de la consulta, su interes practico es limitado fuera del ecosistema FlowMind; para la mayoria de casos conviene referenciar directamente el repositorio de Systran o el de OpenAI. Aun asi, la ficha documenta sus especificaciones, capacidades y limitaciones para quien necesite evaluar el checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper de OpenAI), convertido a CTranslate2 |
| Parametros totales | ~74 millones (modelo base de Whisper) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventana de audio de 30 segundos por segmento (Whisper procesa audio en fragmentos de 30 s) |
| Tipos de cuantizacion | float16 en los pesos; CTranslate2 permite cambiar el tipo en carga mediante `compute_type` (int8, int8_float16, float32, etc.) |
| Idiomas soportados | ingles unicamente (sufijo .en) |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (binarios del motor), no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es Whisper base.en de OpenAI, un transformer encoder-decoder con atencion multi-cabeza estandar, disenado para la transcripcion de audio. El encoder procesa espectrogramas Mel de 80 canales extraidos de ventanas de 30 segundos; el decoder genera tokens de texto de forma autoregresiva. La version "base" cuenta con 6 capas en encoder y 6 en decoder, con una dimension de modelo de 512 y 8 cabezas de atencion, sumando aproximadamente 74 millones de parametros.

El entrenamiento original de Whisper se realizo sobre 680 000 horas de audio multilingue y multitarea recopilado de internet, con supervision debil (transcripciones no verificadas). La variante .en se entreno exclusivamente con datos en ingles, lo que elimina la confusion entre idiomas y mejora la precision en ese dominio frente a los modelos multilingues del mismo tamano. No se documento en la informacion disponible el uso de RLHF o DPO; Whisper se entrena con objetivos de prediccion de tokens supervisados. La conversion a CTranslate2 no modifica los pesos, solo el formato de almacenamiento y el motor de inferencia, que aplica optimizaciones como fusion de operaciones y decodificacion por lotes.

## Capacidades

- Transcripcion de audio a texto en ingles con marcas de tiempo a nivel de segmento.
- Deteccion de actividad de voz y segmentacion automatica del audio.
- Traduccion al ingles desde otros idiomas: no soportada en esta variante .en (solo transcripcion en ingles).
- Generacion de subtitulos con timestamps (formato SRT/VTT mediante post-procesado).
- Reconocimiento de habla en condiciones variables (ruido, acentos) dentro de las limitaciones del modelo base.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni modo agente.
- No soporta vision ni audio mas alla de la transcripcion.
- Capacidad multilingue: no disponible (solo ingles).

## Casos de uso

- Transcripcion de reuniones y notas de voz en ingles: el modelo procesa fragmentos de 30 segundos y devuelve segmentos con marcas de tiempo, adecuado para generar actas automaticas en aplicaciones de productividad.
- Generacion de subtitulos para videos en ingles: con la salida segmentada se pueden construir archivos SRT directamente, y su bajo coste computacional permite procesar horas de video en CPU.
- Indexacion y busqueda de contenido hablado: transcribir podcasts o clases para alimentar motores de busqueda o sistemas RAG, gracias a la salida con timestamps que permite enlazar fragmentos de audio con texto.
- Asistentes de voz embebidos: al caber en CPU y en GPUs de gama baja, puede integrarse en aplicaciones de escritorio o moviles para dictado y comandos de voz en ingles.
- Pre-procesado de datasets de audio: transcripcion masiva de corpus en ingles para anotacion automatica o mineria de datos, donde el throughput de CTranslate2 con int8 es ventajoso.
- Moderacion y analisis de llamadas: transcripcion de grabaciones de atencion al cliente en ingles para analisis de sentimiento o cumplimiento, con despliegue local que evita enviar audio a terceros.
- Accesibilidad: conversion de audio a texto para personas con discapacidad auditiva en entornos donde solo se habla ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de WER (word error rate) ni comparativas numericas. Para referencia, el modelo original openai/whisper-base.en reporta en la literatura de OpenAI un WER de aproximadamente 5,0 % en LibriSpeech clean y 11,5 % en other, pero estos datos no aparecen en la informacion proporcionada y deben verificarse en la model card de OpenAI.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en FP16; menos de 500 MB con cuantizacion int8.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria; funciona bien en NVIDIA T4, GTX 1650, RTX 3060 y superiores. Tambien puede ejecutarse en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en Raspberry Pi con CPU.
- Opciones de despliegue: faster-whisper (libreria Python), CTranslate2 directamente, servidores compatibles con CTranslate2; no es compatible con vLLM, llama.cpp ni Ollama, que no soportan este formato.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; en la practica, faster-whisper con int8 en CPU suele transcribir audio en tiempo real o mas rapido, pero no hay cifras oficiales en la ficha.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| faster-whisper-base.en (este) | ~74 M | 30 s por segmento | Ingles | MIT | CTranslate2 |
| openai/whisper-base.en | ~74 M | 30 s por segmento | Ingles | MIT | PyTorch (safetensors/bin) |
| openai/whisper-small.en | ~244 M | 30 s por segmento | Ingles | MIT | PyTorch |
| faster-whisper-small.en | ~244 M | 30 s por segmento | Ingles | MIT | CTranslate2 |

La diferencia principal frente a whisper-base.en es el formato y el motor: faster-whisper ofrece mayor velocidad de inferencia y menor uso de memoria con cuantizacion, a costa de depender de CTranslate2. Frente a small.en, este modelo es menos preciso pero aproximadamente tres veces mas ligero y rapido.

## Limitaciones y advertencias

- Solo transcribe en ingles; el audio en otros idiomas producira salidas incorrectas o traducciones forzadas al ingles.
- Riesgo de alucinacion en pasajes de silencio, ruido o musica, donde Whisper puede generar texto inventado.
- Precision limitada por el tamano base: acentos marcados, jerga tecnica y audio con ruido degradan el WER frente a modelos medium o large.
- Ventana de 30 segundos por segmento: audios mas largos requieren segmentacion y pueden perder coherencia entre fragmentos.
- Licencia MIT permite uso comercial sin restricciones, pero el repositorio es una copia no oficial de FlowMind; para produccion conviene referenciar el repositorio original de Systran u OpenAI para garantizar trazabilidad y actualizaciones.
- Cero descargas y cero likes: no hay evidencia de uso comunitario ni mantenimiento por parte del autor de la copia.
- No soporta tool calling, agentes ni vision; es exclusivamente un modelo ASR.
- La fecha de creacion indicada (2026-12-11) es futura respecto a la mayoria de referencias, lo que sugiere un posible error de metadatos del repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/flowmind-app/faster-whisper-base.en
- Repositorio original de Systran: https://huggingface.co/Systran/faster-whisper-base.en
- Modelo original de OpenAI: https://huggingface.co/openai/whisper-base.en
- Repositorio CTranslate2: https://github.com/OpenNMT/CTranslate2
- Repositorio faster-whisper: https://github.com/systran/faster-whisper
- Documentacion de cuantizacion de CTranslate2: https://opennmt.net/CTranslate2/quantization.html
