# batiai/batisay-ko-nano

## Resumen

batisay-ko-nano es un modelo de reconocimiento automatico del habla (ASR) especializado en coreano, desarrollado por BatiAI. Se trata de un ajuste fino del modelo Cohere Transcribe 2.0 Nano (0,45 B de parametros) orientado especificamente a dominios de conversacion telefonica, reuniones y dialogo espontaneo, donde el modelo base presenta tasas de error mas elevadas. El resultado se distribuye unicamente en formato GGUF cuantizado Q8_0 (528 MB) para su ejecucion con el runtime transcribe.cpp en CPU, CUDA, Metal y Vulkan.

El modelo aborda un problema concreto: la transcripcion de audio conversacional coreano de baja calidad (llamadas a 8 kHz, reuniones con solapamiento de hablantes, habla espontanea) con un consumo de recursos minimo. Frente al modelo original, reduce el CER en dominios conversacionales entre 1,2 y 2,7 puntos porcentuales, a costa de un empeoramiento en dominios de lectura y noticias. Su relevancia actual reside en que ofrece inferencia local rapida: transcribe una llamada de 4 minutos en 8,2 segundos con 8 hilos de CPU y 0,9 GB de memoria.

La arquitectura subyacente es la del Cohere Transcribe 2.0 Nano, un modelo de 456 millones de parametros con cabecera CTC, adaptado mediante un epoch adicional de entrenamiento sobre datos coreanos de telefonia, reunion y conversacion. La licencia es propietaria (BatiAI Community License v2), no Apache 2.0 como el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cohere Transcribe 2.0 Nano (encoder-decoder con cabecera CTC), ajustada para ASR |
| Parametros totales | 456.018.823 (0,45 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; el runtime segmenta audio en ventanas de 35 segundos |
| Tipos de cuantizacion | Q8_0 unicamente (Q6_K y Q5_K_M descartadas por bucles de repeticion) |
| Idiomas soportados | coreano (ko) |
| Licencia | BatiAI Community License v2 (propietaria) |
| Formato de pesos | GGUF (transcribe.cpp) |
| Tamano del archivo | 528 MB (Q8_0) |
| Frecuencia de muestreo recomendada | 16 kHz mono WAV |
| Runtime | transcribe.cpp v0.6.0 o superior |

## Arquitectura y entrenamiento

El modelo parte del checkpoint Cohere Transcribe 2.0 Nano, un transformer de 0,45 B de parametros con salida CTC, y se ajusta durante un epoch sobre datos coreanos de telefonia, reunion, conversacion y habla libre. El conjunto de entrenamiento excluye Zeroth (lectura de frases con numeros escritos como sonidos) y aplica una aumentacion consistente en concatenar frases cortas en segmentos de 15 a 30 segundos con probabilidad del 20 %. Sin esta aumentacion, el modelo omitia el final de las llamadas largas (8,18 % de CER en ese escenario).

La conversion al formato GGUF sigue una ruta especifica: checkpoint de transformers, reordenamiento de claves al esquema NeMo, restauracion a BF16, conversion mediante el script `convert-cohere_v2.py` de transcribe.cpp y fusion de valores fijos independientes del entrenamiento (vocabulario CTC, filtro mel, ventana) con los del GGUF oficial. El autor verifica que aplicar el mismo proceso al modelo Nano original produce un GGUF identico byte a byte al oficial, lo que valida la fidelidad de la conversion. Solo se publica la cuantizacion Q8_0; las variantes Q6_K y Q5_K_M se descartaron porque generaban bucles de repeticion en llamadas y conversaciones largas.

## Capacidades

- Transcripcion de voz a texto en coreano para audio de telefonia (8 kHz), reuniones, conversacion espontanea y habla libre.
- Procesamiento de audio largo: el runtime segmenta automaticamente en ventanas de 35 segundos, permitiendo transcribir llamadas de varios minutos u horas.
- Inferencia en CPU sin GPU: 8 hilos de CPU transcriben 4 minutos de llamada en 8,2 segundos con 0,9 GB de memoria.
- Soporte de aceleracion por hardware mediante transcribe.cpp en CUDA, Metal y Vulkan.
- Salida CTC determinista con decodificacion greedy.
- Manejo de audio mono a 16 kHz como entrada recomendada.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente ASR.
- No dispone de capacidades de vision, audio generativo ni traduccion.

## Casos de uso

- Transcripcion de llamadas de atencion al cliente: el modelo esta entrenado especificamente sobre llamadas telefonicas a 8 kHz y reduce el CER a 5,91 % en el conjunto de evaluacion AI-Hub 100, frente al 8,44 % del modelo base. Se integraria en un pipeline que recibe el audio de la centralita, lo normaliza a 16 kHz mono y ejecuta transcribe-cli.
- Actas automaticas de reuniones: con un CER de 8,72 % en el conjunto AI-Hub 132 (reuniones), es adecuado para generar transcripciones de reuniones internas y alimentar sistemas de resumen o busqueda. La segmentacion automatica en ventanas de 35 segundos permite procesar reuniones de una hora sin intervencion.
- Analisis de conversaciones de centro de contacto: al procesar llamadas de 4 minutos en 8,2 segundos en CPU, permite transcribir lotes completos de grabaciones en servidores sin GPU para su posterior analisis de calidad, cumplimiento o sentiment analysis.
- Subtitulado de contenido conversacional coreano: util para podcasts, entrevistas y programas de dialogo donde el habla es espontanea. No es recomendable para lectura de noticias o audiolibros, donde el modelo base rinde mejor.
- Investigacion en linguistica coreana: la baja huella de memoria (0,9 GB) y la licencia gratuita para proyectos no comerciales permiten desplegar transcripcion masiva en entornos academicos con hardware modesto.
- Asistentes de voz locales en coreano: el modelo puede ejecutarse en un portatil o en un mini-PC sin GPU, habilitando dictado y transcripcion en tiempo real en aplicaciones de escritorio o moviles con backend CPU.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse integramente en local con transcribe.cpp, el audio no sale del dispositivo, lo que lo hace apto para entornos sanitarios o legales donde la transcripcion en la nube no es aceptable.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card. Metrica CER (%), menor es mejor, decodificacion greedy con Q8_0 en transcribe.cpp.

| Evaluacion | Cohere Transcribe 2.0 Nano | batisay-ko-nano |
|---|---:|---:|
| Conversacion libre (KsponSpeech clean) | 9,93 | 7,21 |
| Conversacion libre (KsponSpeech other) | 11,26 | 8,64 |
| Reunion (AI-Hub 132) | 10,85 | 8,72 |
| Conversacion cotidiana (AI-Hub 130) | 4,05 | 2,69 |
| Llamada de consulta 8 kHz (AI-Hub 100) | 8,44 | 5,91 |
| Llamada larga 4 min x 15 (56 min) | 6,78 | 5,58 |
| Lectura (Zeroth) | 6,61 | 8,82 |
| Lectura (FLEURS ko, no entrenado) | 4,80 | 5,94 |

Datos de rendimiento en inferencia:

| Metrica | Valor |
|---|---|
| Audio de 4 min en CPU de 8 hilos | 8,2 s |
| Memoria en esa ejecucion | 0,9 GB |
| 56 min de audio en GPU de servidor (transformers) | 11,2 s |
| 56 min de audio con batisay-ko-turbo (GPU, transformers) | 36,3 s |

## Requisitos de hardware

- VRAM/ memoria: 0,9 GB de RAM en inferencia CPU con Q8_0; el archivo pesa 528 MB.
- GPU: no requiere GPU. Compatible con CUDA, Metal y Vulkan a traves de transcribe.cpp.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) y en CPU de portatil o mini-PC.
- Despliegue: transcribe.cpp v0.6.0 o superior mediante `transcribe-cli`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que el formato es GGUF especifico de transcribe.cpp.
- Latencia: 8,2 segundos para 4 minutos de audio en CPU de 8 hilos (factor de tiempo real aproximado de 29x). En GPU de servidor con transformers, 11,2 segundos para 56 minutos (factor aproximado de 300x).
- Throughput estimado: no disponible de forma agregada; el autor no publica medidas de lote.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano | Runtime | CER llamada larga (4 min) | Licencia |
|---|---:|---:|---|---:|---|
| batisay-ko-nano | 0,45 B | 528 MB (Q8_0) | transcribe.cpp | 5,58 | BatiAI Community v2 |
| batisay-ko-turbo | 0,8 B (Whisper turbo) | 548 MB (q5_K) | whisper.cpp | 5,24 | no disponible en la informacion |
| Cohere Transcribe 2.0 Nano (base) | 0,45 B | no disponible | transcribe.cpp | 6,78 | Apache 2.0 |

batisay-ko-turbo ofrece una precision ligeramente superior (5,24 frente a 5,58 en llamadas largas) pero es mas lento en GPU de servidor (36,3 s frente a 11,2 s para 56 minutos) y requiere whisper.cpp. El modelo base Cohere Transcribe 2.0 Nano es peor en todos los dominios conversacionales pero mejor en lectura y noticias, y su licencia Apache 2.0 permite uso comercial sin restricciones.

## Limitaciones y advertencias

- Sesgos: el ajuste se ha realizado exclusivamente sobre datos coreanos de telefonia, reunion y conversacion; el rendimiento en otros acentos o registros del coreano no esta documentado.
- Alucinacion y bucles: en aproximadamente 3.100 frases evaluadas se observaron repeticiones de la misma palabra de 2 a 3 veces como maximo. El runtime transcribe.cpp no incluye mecanismo de interrupcion de bucles, por lo que un bucle ocasional se emitira tal cual. Se recomienda monitorizar la longitud de salida.
- Dominio: empeora en lectura y noticias. El CER en Zeroth sube de 6,61 a 8,82 y en FLEURS ko de 4,80 a 5,94. El autor recomienda usar el modelo base para lectura de articulos o audiolibros.
- Numeros: el modelo tiende a escribir numeros en cifras arabigas, lo que penaliza en evaluaciones cuyo ground truth usa numeros escritos como sonidos.
- Contexto: la ventana efectiva es de 35 segundos por segmento; audios mas largos dependen de la segmentacion del runtime.
- Idioma: solo coreano. No soporta otros idiomas.
- Licencia: BatiAI Community License v2 es propietaria. Uso gratuito para empresas con facturacion inferior a 500 millones de wones coreanos, uso no comercial y startups iniciales; el resto requiere negociacion con support@bati.ai. No es una licencia de codigo abierto.
- Cuantizacion: solo se publica Q8_0. Las variantes Q6_K y Q5_K_M no se distribuyen por producir bucles de repeticion.
- Validacion: el autor indica que no se ha medido aun sobre llamadas reales de clientes; las cifras de llamadas largas provienen de audio sintetico concatenado a partir de un conjunto de evaluacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/batiai/batisay-ko-nano
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Modelo hermano batisay-ko-turbo: https://huggingface.co/batiai/batisay-ko-turbo
- Runtime transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Repositorio de scripts de BatiAI: https://github.com/batiai/batisai-models/tree/main/scripts/runtime
- Licencia BatiAI Community v2: https://github.com/batiai/batiai-models/blob/main/LICENSE-BATIAI-COMMUNITY.md
- Sitio del autor: https://flow.bati.ai
- Foro de discusiones del modelo: https://huggingface.co/batiai/batisay-ko-nano/discussions
