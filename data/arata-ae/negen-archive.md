# arata-ae/negen-archive

## Resumen

negen-archive es un repositorio agregado publicado por el usuario arata-ae que reúne varios modelos convertidos a Core ML para su ejecución local en dispositivos Apple, empaquetados en carpetas independientes para las aplicaciones de Negen (negen.ai). No se trata de un modelo único, sino de una colección de cuatro conversiones cuantizadas a 8 bits: dos sistemas de síntesis de voz (Irodori-TTS v4.1 Small y Qwen3-TTS en variantes de 0,6B y 1,7B) y un sistema de reconocimiento automático del habla (Qwen3-ASR 0,6B). El repositorio ocupa 5,4 GB en total y está pensado para inferencia on-device en iOS 18 o macOS 15 y posteriores.

El interés del repositorio reside en su enfoque de despliegue: cada carpeta contiene todo lo necesario para su modelo (pesos Core ML, README propio, licencias y avisos), las aplicaciones fijan un commit concreto del repositorio y verifican cada archivo descargado contra su digest SHA-256. Esto lo convierte en un ejemplo práctico de distribución reproducible de modelos para aplicaciones móviles, más que en una contribución de investigación original.

Los modelos subyacentes son obra de terceros: Irodori-TTS proviene de AILogDev, Qwen3-ASR de aufklarer y los Qwen3-TTS de Qwen. negen-archive solo los copia o convierte, sin afiliación ni respaldo de sus autores. La licencia no es única: se gestiona por carpeta, con componentes MIT y Apache-2.0 en el caso de Irodori y Apache-2.0 en los modelos Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conversiones Core ML de modelos TTS y ASR basados en transformer (no se detalla la arquitectura interna de cada modelo original) |
| Parametros totales | 0,6B y 1,7B en los modelos Qwen3-TTS; 0,6B en Qwen3-ASR; no disponible para Irodori-TTS v4.1 Small |
| Parametros activos | no disponible (no se indica que sean MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (weights 8-bit; en Qwen3-ASR, pesos paletizados a 8 bits) |
| Idiomas soportados | Japones (Irodori-TTS); diez idiomas en Qwen3-TTS; 30 idiomas en Qwen3-ASR con identificacion del idioma detectado; metadatos globales: ja, en, ko, zh |
| Licencia | per-folder (por carpeta): MIT y Apache-2.0 en Irodori-TTS; Apache-2.0 en las carpetas Qwen3 |
| Formato de pesos | Core ML (paquetes .mlpackage/.mlmodelc), pesos de 8 bits |

Desglose por carpeta:

| Carpeta | Funcion | Tamano | Modelo de origen | Licencia |
|---|---|---|---|---|
| Irodori-TTS-v4.1-Small-MF-CoreML-8bit | TTS en japones | 1,80 GB | AILogDev/Irodori-TTS-v4.1-Small-MF-CoreML | MIT y Apache-2.0 |
| Qwen3-ASR-0.6B-CoreML-8bit | ASR en 30 idiomas | 0,90 GB | aufklarer/Qwen3-ASR-CoreML | Apache-2.0 |
| Qwen3-TTS-12Hz-0.6B-Base-CoreML-8bit | TTS en diez idiomas con clonacion de voz (movil) | 0,82 GB | Qwen/Qwen3-TTS-12Hz-0.6B-Base | Apache-2.0 |
| Qwen3-TTS-12Hz-1.7B-Base-CoreML-8bit | TTS en diez idiomas con clonacion de voz | 1,91 GB | Qwen/Qwen3-TTS-12Hz-1.7B-Base | Apache-2.0 |

## Arquitectura y entrenamiento

El repositorio no documenta el entrenamiento de los modelos: son conversiones y cuantizaciones de modelos ya entrenados por terceros. La innovacion tecnica que aporta el repositorio es el pipeline de conversion a Core ML con pesos de 8 bits (paletizados en el caso de Qwen3-ASR), lo que permite ejecutar TTS y ASR en hardware Apple sin GPU dedicada. Los modelos Qwen3-TTS operan a una tasa de 12 Hz (indicada en el nombre), lo que sugiere una representacion de audio de baja frecuencia de tokens para reducir el coste computacional.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si los modelos originales emplearon RLHF o DPO. La model card se limita a describir el empaquetado, las licencias y el mecanismo de descarga verificada por SHA-256, sin detalles de arquitectura interna mas alla de la referencia a los modelos base.

## Capacidades

- Sintesis de voz en japones con Irodori-TTS v4.1 Small (1,80 GB, 8 bits).
- Sintesis de voz en diez idiomas con Qwen3-TTS, en dos tamanos (0,6B y 1,7B), incluyendo clonacion de voz.
- Reconocimiento automatico del habla en 30 idiomas con Qwen3-ASR 0,6B, indicando el idioma que detecta.
- Ejecucion totalmente on-device en iOS 18 o macOS 15 y posteriores mediante Core ML.
- Verificacion de integridad de cada archivo descargado mediante digest SHA-256.
- Descarga selectiva por carpeta con `hf download` y fijacion de revision por commit.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni vision o audio mas alla de las tareas TTS y ASR descritas.

## Casos de uso

- Lectura por voz de textos en japones en aplicaciones iOS: Irodori-TTS v4.1 Small, con 1,80 GB en 8 bits, permite sintetizar voz nipona sin conexion, adecuado para apps de accesibilidad o lectura de noticias.
- Audiolibros y contenido hablado multilingue: Qwen3-TTS 1,7B cubre diez idiomas y clonacion de voz, lo que permite generar narraciones con una voz consistente en varios idiomas.
- Asistentes de voz moviles con huella de voz del usuario: la variante Qwen3-TTS 0,6B (0,82 GB) cabe en el almacenamiento de un telefono y permite clonar la voz del propio usuario para respuestas habladas.
- Transcripcion de reuniones y notas de voz: Qwen3-ASR 0,6B reconoce 30 idiomas y etiqueta el idioma detectado, util para diarios multilingues o subtitulado automatico en el dispositivo.
- Aplicaciones de privacidad estricta: al ejecutarse on-device en Core ML, el audio no sale del dispositivo, lo que encaja en entornos sanitarios, legales o corporativos con requisitos de confidencialidad.
- Distribucion reproducible en produccion movil: las apps fijan un commit y validan SHA-256, de modo que un equipo puede garantizar que la version del modelo desplegada es exactamente la auditada.
- Prototipado rapido de pipelines de voz en macOS: la coleccion permite montar un ciclo ASR + TTS local en un Mac con macOS 15 sin infraestructura de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de calidad de sintesis (MOS), tasas de error de reconocimiento (WER) ni latencias o throughput medidos.

## Requisitos de hardware

- Plataforma: iOS 18 o macOS 15 y posteriores (requisito explicito de las carpetas Core ML con pesos de 8 bits).
- Almacenamiento: 5,4 GB para el repositorio completo; por carpeta, entre 0,82 GB (Qwen3-TTS 0,6B) y 1,91 GB (Qwen3-TTS 1,7B).
- Memoria: no disponible; no se documenta la RAM o VRAM necesaria en tiempo de inferencia.
- GPU: no aplica en el sentido tradicional; la inferencia usa Core ML sobre Apple Silicon o el Neural Engine de los dispositivos Apple compatibles. No se mencionan A100, H100 ni RTX 4090.
- Cabe en dispositivos de consumo Apple: si, por diseno, al estar empaquetado para apps de iOS y macOS.
- Opciones de despliegue: Core ML como unica via documentada; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Contexto |
|---|---|---|---|---|---|
| negen-archive (Qwen3-TTS 1,7B, 8 bits) | 1,7B | 10 (TTS) | Core ML | Apache-2.0 | no disponible |
| negen-archive (Qwen3-TTS 0,6B, 8 bits) | 0,6B | 10 (TTS) | Core ML | Apache-2.0 | no disponible |
| negen-archive (Qwen3-ASR 0,6B, 8 bits) | 0,6B | 30 (ASR) | Core ML | Apache-2.0 | no disponible |
| negen-archive (Irodori-TTS v4.1 Small, 8 bits) | no disponible | 1 (japones) | Core ML | MIT y Apache-2.0 | no disponible |

No se dispone de datos de rendimiento para comparar con alternativas como Piper, Coqui TTS o Whisper, por lo que la comparacion se limita a parametros, idiomas, formato y licencia.

## Limitaciones y advertencias

- No es un modelo unico: es un repositorio de conversiones de terceros; cualquier evaluacion de calidad debe hacerse por carpeta.
- Sesgos: no documentados; al ser conversiones de modelos originales, heredan los sesgos de estos, pero no se detallan.
- Riesgo de alucinacion: no evaluado; en TTS puede manifestarse como prosodia o pronunciacion incorrecta, y en ASR como transcripciones erroneas, sin metricas publicadas.
- Cobertura idiomatica desigual: Irodori-TTS solo sintetiza japones; los metadatos globales listan ja, en, ko y zh, pero los diez idiomas de Qwen3-TTS y los 30 de Qwen3-ASR no se enumeran en la informacion disponible.
- Licencia por carpeta: no hay una licencia unica; es imprescindible revisar el README de cada carpeta antes de uso comercial. Las carpetas Qwen3 son Apache-2.0; Irodori combina componentes MIT y Apache-2.0.
- Sin afiliacion: el autor declara no tener vinculo ni respaldo de los autores originales de los modelos.
- Dependencia de plataforma: requiere iOS 18 o macOS 15 o posterior; no es portable a Linux, Windows o Android sin reconversion.
- Verificacion obligatoria: las apps deben fijar un commit y validar SHA-256; usar una revision no fijada rompe la garantia de reproducibilidad.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad, latencia ni consumo energetico.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/arata-ae/negen-archive
- Licencias del repositorio: https://huggingface.co/arata-ae/negen-archive/blob/main/README.md#licences
- Modelo base Irodori-TTS: https://huggingface.co/AILogDev/Irodori-TTS-v4.1-Small-MF-CoreML
- Modelo base Qwen3-ASR Core ML: https://huggingface.co/aufklarer/Qwen3-ASR-CoreML
- Modelo base Qwen3-TTS 0,6B: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-Base
- Modelo base Qwen3-TTS 1,7B: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base
- Sitio de Negen: https://negen.ai
