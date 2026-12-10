# arata-ae/negen-archive

## Resumen

negen-archive no es un modelo único, sino un repositorio agregado mantenido por arata-ae que empaqueta, en carpetas independientes, varios modelos de voz (reconocimiento automático del habla, síntesis de voz y proyección de actividad vocal) convertidos a formatos ejecutables en dispositivo: Core ML, ONNX y GGUF. El objetivo es que las aplicaciones de Negen puedan fijar un commit del repositorio y descargar cada carpeta verificando su digest SHA-256, de modo que el procesamiento de audio ocurra localmente en iPhone, iPad o Mac sin depender de servicios en la nube.

El contenido es heterogéneo: hay TTS japonés (Irodori-TTS v4.1 y v5), ASR multilingüe (Qwen3-ASR-0.6B y Cohere-Transcribe-2.0-Nano), TTS multilingüe con clonación de voz (Qwen3-TTS 0.6B y 1.7B) y un modelo ligero de predicción de turnos de conversación (MaAI-VAP). Los tamaños van desde 39 MB del modelo VAP hasta 1,91 GB del TTS de 1,7B. El dato de safetensors del repositorio (456.018.823 parámetros) corresponde a una de las carpetas, no al conjunto.

La relevancia actual está en la privacidad y la latencia: al ejecutar ASR y TTS en el propio dispositivo con pesos de 8 bits, se evita enviar audio a servidores externos y se reducen los tiempos de respuesta en aplicaciones de conversación por voz. La licencia no es única: cada carpeta declara la suya (MIT, Apache-2.0 o combinaciones), por lo que el uso comercial debe evaluarse carpeta a carpeta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (repositorio agregado; cada carpeta contiene un modelo distinto: TTS, ASR y VAP) |
| Parametros totales | 456.018.823 (dato de safetensors del repositorio; no representa el conjunto de carpetas) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits (paletizada o Q8_0) en la mayoria de carpetas; 32 bits en las carpetas MaAI-VAP; 8 bits encoder y 4 bits decoder en Cohere-Transcribe Metal |
| Idiomas soportados | ja, en, ko, zh, ar, de, el, es, fr, it, nl, pl, pt, vi (segun metadatos); el pipeline declara ja |
| Licencia | Por carpeta: MIT, Apache-2.0 o combinacion de ambas; licencia global "other" |
| Formato de pesos | Core ML, ONNX, GGUF, Metal |
| Tamano del repositorio | 7,2 GB |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna ni sobre los datos de entrenamiento de los modelos originales, ya que la model card del repositorio solo documenta el proceso de empaquetado y conversión. Lo que sí se detalla es el origen de cada carpeta: Irodori-TTS-v4.1-Small-MF-CoreML-8bit deriva de AILogDev/Irodori-TTS-v4.1-Small-MF-CoreML; Irodori-TTS-v5-Small-CoreML-8bit de Aratako/Irodori-TTS-v5-Small; Qwen3-ASR-0.6B-CoreML-8bit de aufklarer/Qwen3-ASR-CoreML; las dos carpetas Qwen3-TTS de Qwen/Qwen3-TTS-12Hz-0.6B-Base y 1.7B-Base; Cohere-Transcribe-2.0-Nano-Metal-8bit del export de cohere-metal a partir de CohereLabs/cohere-transcribe-2.0-nano; Cohere-Transcribe-2.0-Nano-GGUF-8bit de handy-computer/cohere-transcribe-2.0-nano-gguf; y las carpetas MaAI-VAP de maai-kyoto/vap_tri_kyoto y maai-kyoto/vap_bc_tri.

La innovación técnica del repositorio no está en el entrenamiento, sino en el despliegue: conversión a Core ML con pesos de 8 bits para iOS 18 o macOS 15 en adelante, exportación Metal con encoder de 8 bits y decoder de 4 bits para macOS 26, y versiones GGUF Q8_0 para transcribe.cpp en Windows. Cada carpeta incluye su propio README, licencias y avisos, y las apps verifican la integridad de cada archivo descargado mediante SHA-256.

## Capacidades

- Reconocimiento automático del habla en 30 idiomas con Qwen3-ASR, incluyendo la identificación del idioma detectado.
- Reconocimiento del habla en 14 idiomas con Cohere-Transcribe-2.0-Nano, en variantes Metal y GGUF.
- Síntesis de voz en japonés con Irodori-TTS v4.1.
- Síntesis de voz en japonés e inglés con clonación de voz con Irodori-TTS v5-Small.
- Síntesis de voz en diez idiomas con clonación de voz con Qwen3-TTS, en versiones de 0,6B y 1,7B.
- Proyección de actividad vocal (VAP): predicción de cuándo llega el turno del oyente y cuándo este asentiría o emitiría un "mm-hm", a partir de dos voces simultáneas.
- Ejecución en dispositivo en Core ML, ONNX Runtime, Metal y GGUF.
- Verificación de integridad de los archivos descargados mediante SHA-256.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Transcripción local de reuniones y notas de voz en iPhone o Mac: la carpeta Qwen3-ASR-0.6B-CoreML-8bit (0,90 GB) permite transcribir audio en 30 idiomas sin salir del dispositivo, lo que elimina el envío de grabaciones a servidores externos.
- Dictado en Windows: la carpeta Cohere-Transcribe-2.0-Nano-GGUF-8bit (0,53 GB, Q8_0) se integra con transcribe.cpp para transcribir en 14 idiomas en equipos con GPU o CPU convencionales.
- Lectura por voz de contenido en japonés: Irodori-TTS-v4.1-Small-MF-CoreML-8bit (1,80 GB) genera voz japonesa en iOS 18 o macOS 15, adecuado para aplicaciones de accesibilidad o lectura de artículos.
- Asistentes conversacionales con voz clonada en diez idiomas: Qwen3-TTS-12Hz-0.6B (0,82 GB, para el teléfono) y 1.7B (1,91 GB, para equipos con más recursos) permiten respuestas habladas con una voz personalizada.
- Turnos de conversación naturales en agentes de voz: MaAI-VAP-10Hz (39 MB en Core ML, 41 MB en ONNX) predice cuándo el usuario va a terminar de hablar y cuándo asentiría, lo que permite interrumpir y responder con una latencia percibida menor.
- Traducción o doblaje de voz en el dispositivo: combinando Qwen3-ASR para transcribir y Qwen3-TTS para sintetizar, se puede construir un pipeline de voz a voz en diez idiomas sin salir del terminal.
- Aplicaciones de privacidad reforzada: cualquier escenario en el que el audio no pueda abandonar el dispositivo (sanidad, legal, menores) se beneficia de que todos los modelos se ejecuten localmente con pesos de 8 bits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: entre 39 MB (MaAI-VAP) y 1,91 GB (Qwen3-TTS 1.7B) de pesos; el consumo real en ejecución es mayor y no está documentado.
- Dispositivos Apple: iPhone o iPad con iOS 18 o macOS 15 en adelante para las carpetas Core ML de TTS y ASR; iOS 17 o macOS 14 para MaAI-VAP; macOS 26 para Cohere-Transcribe Metal.
- Windows: Cohere-Transcribe-2.0-Nano-GGUF-8bit con transcribe.cpp.
- GPUs dedicadas: no se especifican modelos concretos (A100, H100, RTX 4090); el enfoque del repositorio es la ejecución en dispositivo, no el servidor.
- Cabe en hardware de consumo: sí, en iPhone, iPad y Mac recientes; el modelo VAP de 39 MB cabe en cualquier dispositivo compatible.
- Opciones de despliegue: Core ML, ONNX Runtime, Metal y transcribe.cpp con GGUF; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Idiomas | Formato | Licencia |
|---|---|---|---|---|---|
| negen-archive (Qwen3-TTS 1.7B) | TTS con clonacion | 1,7B | 10 | Core ML 8 bits | Apache-2.0 |
| negen-archive (Qwen3-ASR 0.6B) | ASR | 0,6B | 30 | Core ML 8 bits | Apache-2.0 |
| negen-archive (Cohere-Transcribe Nano) | ASR | No disponible | 14 | Metal, GGUF | Apache-2.0 |
| Qwen/Qwen3-TTS-12Hz-1.7B-Base | TTS con clonacion | 1,7B | 10 | Safetensors | Apache-2.0 |
| CohereLabs/cohere-transcribe-2.0-nano | ASR | No disponible | 14 | Safetensors | Apache-2.0 |

La comparación más directa es con los modelos originales de los que derivan las carpetas: los pesos son los mismos, pero las versiones de negen-archive están cuantizadas a 8 bits y empaquetadas para Core ML, Metal o GGUF, lo que sacrifica algo de precisión a cambio de ejecución local. No se dispone de datos de rendimiento comparativo entre ambas variantes.

## Limitaciones y advertencias

- No es un modelo único: evaluar licencias, idiomas y requisitos de hardware carpeta a carpeta antes de integrarlo.
- La licencia global es "other" con esquema "per-folder"; algunas carpetas combinan MIT y Apache-2.0, por lo que el uso comercial debe verificarse en cada README.
- Los modelos son copias o conversiones de trabajo de terceros; no existe afiliación ni respaldo de los autores originales.
- La cuantización a 8 bits (y a 4 bits en el decoder de Cohere-Transcribe Metal) puede degradar la calidad de transcripción o síntesis respecto a los pesos originales; no se documenta el impacto.
- Dependencia de versiones concretas de sistema operativo (iOS 18, macOS 15, macOS 26), lo que limita el parque de dispositivos compatibles.
- No se documentan sesgos, tasas de alucinación ni comportamiento en idiomas distintos de los declarados.
- El repositorio se actualiza con nuevas carpetas y las apps fijan un commit concreto; usar una revisión distinta puede romper la verificación SHA-256.
- No hay información sobre latencia, throughput ni consumo energético en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/arata-ae/negen-archive
- Sitio de Negen: https://negen.ai
- Modelo base Irodori-TTS v4.1: https://huggingface.co/AILogDev/Irodori-TTS-v4.1-Small-MF-CoreML
- Modelo base Irodori-TTS v5-Small: https://huggingface.co/Aratako/Irodori-TTS-v5-Small
- Modelo base Qwen3-ASR-CoreML: https://huggingface.co/aufklarer/Qwen3-ASR-CoreML
- Modelo base Qwen3-TTS 0.6B: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-Base
- Modelo base Qwen3-TTS 1.7B: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base
- Modelo base Cohere-Transcribe-2.0-Nano: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Export GGUF de Cohere-Transcribe: https://huggingface.co/handy-computer/cohere-transcribe-2.0-nano-gguf
- Modelo base MaAI-VAP (tri_kyoto): https://huggingface.co/maai-kyoto/vap_tri_kyoto
- Modelo base MaAI-VAP (bc_tri): https://huggingface.co/maai-kyoto/vap_bc_tri
