# arata-ae/negen-archive

## Resumen

negen-archive es un repositorio agregador publicado por el usuario arata-ae que reúne, en una sola colección organizada por carpetas, ocho modelos de voz ya existentes, convertidos o empaquetados para su ejecución en dispositivo (on-device) dentro de las aplicaciones de Negen. No es un modelo único ni un entrenamiento original: cada carpeta contiene una conversión (Core ML, GGUF, ONNX o Metal) de un modelo de terceros, con sus propios pesos, licencias y avisos. El repositorio está pensado para que las apps fijen un commit concreto y verifiquen cada archivo descargado contra su digest SHA-256.

La colección cubre tres familias funcionales: síntesis de voz (Irodori-TTS-v5-Small-MF en Core ML y GGUF, y Qwen3-TTS-12Hz en variantes de 0,6B y 1,7B), reconocimiento automático de voz (Qwen3-ASR-0.6B y Cohere-Transcribe-2.0-Nano en Metal y GGUF) y proyección de actividad de voz (MaAI-VAP-10Hz en Core ML y ONNX), que estima cuándo llega el turno del oyente y cuándo este asentiría o emitiría una interjección de confirmación.

El dato de parámetros totales registrado en safetensors para el repositorio es de 456.018.823, correspondiente a los pesos consolidados disponibles en ese formato, no al conjunto completo de las ocho carpetas. El tamaño total del repositorio es de 7,8 GB y la licencia es por carpeta (per-folder), sin una licencia única para el conjunto. Es relevante ahora porque ejemplifica el patrón de distribución de modelos de voz pequeños y cuantizados para inferencia local en Apple Silicon y Windows, con formatos Core ML, GGUF y ONNX.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (colección heterogénea: transformer de difusión para TTS, modelos ASR y modelo VAP; cada carpeta tiene la suya) |
| Parámetros totales | 456.018.823 (pesos consolidados en safetensors del repositorio); por carpeta: 0,6B y 1,7B en Qwen3-TTS, 0,6B en Qwen3-ASR, nano en Cohere-Transcribe |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 16-bit (difusión y decoder de Irodori Core ML), 8-bit (resto de Irodori Core ML, Qwen3-ASR Core ML palettized, Qwen3-TTS Core ML, GGUF Q8_0, encoder Cohere Metal), 4-bit (decoder Cohere Metal), 32-bit (MaAI-VAP Core ML y ONNX) |
| Idiomas soportados | ja, en, ko, zh, ar, de, el, es, fr, it, nl, pl, pt, vi (metadatos del repositorio); por modelo: Irodori solo japonés, Qwen3-TTS diez idiomas, Qwen3-ASR treinta idiomas, Cohere-Transcribe catorce idiomas |
| Licencia | per-folder: MIT y Apache-2.0 según carpeta (Irodori MIT + Apache-2.0, Qwen3 Apache-2.0, Cohere Apache-2.0 + MIT del exportador, MaAI-VAP MIT) |
| Formato de pesos | Core ML, GGUF (Q8_0), ONNX, export Metal; safetensors para los pesos consolidados del repo |

## Arquitectura y entrenamiento

El repositorio no entrena ningún modelo: agrupa conversiones y copias de pesos de terceros. La carpeta Irodori-TTS-v5-Small-MF-CoreML emplea un transformer de difusión de 16 bits junto con un decoder también de 16 bits y el resto de pesos en 8 bits, con generación de voz en cuatro pasos y clonación de voz, para macOS 15 o posterior. La misma familia aparece en GGUF de 8 bits (Q8_0) para speech.cpp en Windows, como copia sin modificar del trabajo de sakasegawa. Las carpetas Qwen3-TTS-12Hz-0.6B y 1.7B son conversiones Core ML de 8 bits para iOS 18 o macOS 15 y posteriores, con TTS en diez idiomas y clonación de voz.

En reconocimiento de voz, Qwen3-ASR-0.6B-CoreML-8bit usa pesos palettizados de 8 bits y detecta el idioma de la señal entre treinta lenguas. Cohere-Transcribe-2.0-Nano-Metal-8bit es un export de cohere-metal con encoder de 8 bits y decoder de 4 bits para macOS 26 o posterior, mientras que Cohere-Transcribe-2.0-Nano-GGUF-8bit es una copia Q8_0 para transcribe.cpp en Windows. MaAI-VAP-10Hz, en Core ML y ONNX a 32 bits, procesa dos voces simultáneas para predecir el turno de palabra y las respuestas de confirmación del oyente. No se detallan en la información disponible el número de tokens de entrenamiento, la composición de los datasets ni el uso de RLHF o DPO para ninguno de los modelos.

## Capacidades

- Síntesis de voz en japonés con clonación de voz en cuatro pasos (Irodori-TTS-v5-Small-MF, Core ML y GGUF).
- Síntesis de voz en diez idiomas con clonación de voz, en variantes de 0,6B para móvil y 1,7B (Qwen3-TTS-12Hz).
- Reconocimiento automático de voz en treinta idiomas con identificación del idioma detectado (Qwen3-ASR-0.6B).
- Reconocimiento automático de voz en catorce idiomas (Cohere-Transcribe-2.0-Nano).
- Proyección de actividad de voz: estimación del turno del oyente y de asentimientos o interjecciones de confirmación a partir de dos voces (MaAI-VAP-10Hz).
- Ejecución en dispositivo: Core ML en iOS, macOS y Apple Silicon; GGUF para speech.cpp y transcribe.cpp en Windows; ONNX Runtime para VAP.
- Verificación de integridad de descargas mediante SHA-256 por archivo y fijación de commits por parte de las apps.
- No se documentan en la información disponible capacidades de tool calling, razonamiento multi-paso ni agentes.

## Casos de uso

- Lectura por voz en aplicaciones iOS y macOS: la variante Qwen3-TTS de 0,6B en Core ML ocupa 0,82 GB y está pensada para el teléfono, de modo que puede sintetizar texto en diez idiomas sin conexión y con latencia local.
- Clonación de voz para accesibilidad: Irodori-TTS-v5-Small-MF-CoreML genera voz japonesa en cuatro pasos a partir de una muestra, lo que permite construir voces personalizadas para usuarios con dificultades del habla dentro de macOS 15 o posterior.
- Subtitulado y dictado local en Windows: Cohere-Transcribe-2.0-Nano-GGUF-8bit, con 0,53 GB en Q8_0, se integra en transcribe.cpp para transcribir audio en catorce idiomas sin enviar datos a la nube.
- Transcripción multilingüe con detección de idioma: Qwen3-ASR-0.6B-CoreML-8bit nombra el idioma que escucha entre treinta lenguas, útil en aplicaciones de reuniones o notas de voz donde el usuario alterna idiomas.
- Gestión de turnos en asistentes conversacionales: MaAI-VAP-10Hz detecta cuándo el interlocutor va a tomar la palabra y cuándo asentiría, lo que permite que un agente de voz espere su turno en lugar de interrumpir.
- Doblaje y preproducción de audio en Mac: Qwen3-TTS-12Hz-1.7B-Base-CoreML-8bit (1,91 GB) permite generar locuciones con voz clonada en diez idiomas sobre Apple Silicon, con el modelo mayor para calidad y el de 0,6B para borradores rápidos.
- Distribución verificable de modelos en una app: el patrón de commit fijo más comprobación SHA-256 sirve de referencia para equipos que empaquetan modelos de voz de terceros y necesitan garantizar la integridad de lo que descargan los usuarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM y memoria: las carpetas oscilan entre 39 MB (MaAI-VAP Core ML) y 1,91 GB (Qwen3-TTS-1.7B Core ML); el conjunto del repositorio ocupa 7,8 GB, pero solo se descarga la carpeta necesaria.
- Apple Silicon: Core ML requiere macOS 15 o posterior para Irodori y Qwen3-TTS, iOS 18 para Qwen3-TTS, iOS 17 o macOS 14 para MaAI-VAP y macOS 26 para Cohere-Transcribe en Metal. Los modelos de 0,49 a 0,90 GB caben con holgura en iPhone y iPad recientes.
- Windows: las variantes GGUF (Irodori 1,65 GB, Cohere-Transcribe 0,53 GB) están pensadas para speech.cpp y transcribe.cpp, ejecutables en CPU sin GPU dedicada.
- GPU recomendadas: no disponible; el diseño es on-device y no se documentan requisitos de A100, H100 o RTX 4090.
- Despliegue: Core ML, GGUF mediante speech.cpp y transcribe.cpp, ONNX Runtime y el export Metal de cohere-metal. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| negen-archive (Qwen3-TTS-12Hz-1.7B) | 1,7B | 10 | Core ML 8-bit | Apache-2.0 | Hugging Face, 2.403 descargas del repo |
| negen-archive (Qwen3-TTS-12Hz-0.6B) | 0,6B | 10 | Core ML 8-bit | Apache-2.0 | Hugging Face |
| negen-archive (Irodori-TTS-v5-Small-MF) | no disponible | ja | Core ML y GGUF | MIT + Apache-2.0 | Hugging Face |
| negen-archive (Cohere-Transcribe-2.0-Nano) | nano (no disponible) | 14 | Metal 8/4-bit, GGUF Q8_0 | Apache-2.0 + MIT | Hugging Face |

La comparación con alternativas externas de la misma categoría no está disponible en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo único: mezcla TTS, ASR y VAP con arquitecturas, licencias y requisitos de sistema distintos; evaluar el repositorio como un todo induce a error.
- Licencia por carpeta: el uso comercial exige revisar la licencia de cada carpeta (MIT, Apache-2.0 o combinaciones) y los avisos incluidos; no hay licencia global.
- Restricciones de plataforma: varias carpetas exigen versiones mínimas concretas (macOS 15, iOS 18, macOS 26), lo que limita el parque de dispositivos compatibles.
- Idiomas: los metadatos listan catorce idiomas, pero Irodori solo cubre japonés y Cohere-Transcribe catorce; no debe asumirse cobertura multilingüe uniforme.
- Riesgo de alucinación y errores: no se documentan tasas de error de ASR ni de inteligibilidad de TTS, ni evaluaciones de sesgo; en clonación de voz existe riesgo de uso indebido y de suplantación.
- Procedencia: son copias o conversiones de trabajo ajeno, sin afiliación ni respaldo de los autores originales; las actualizaciones dependen del mantenedor del repositorio.
- Integridad: las apps deben fijar un commit y verificar SHA-256, ya que los archivos pueden cambiar entre revisiones.
- Sin datos de benchmarks, latencia ni throughput: no es posible comparar su rendimiento con alternativas sin medirlo en el dispositivo objetivo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/arata-ae/negen-archive
- Sitio de Negen: https://negen.ai
- Licencias del repositorio: https://huggingface.co/arata-ae/negen-archive/blob/main/README.md#licences
- Modelo base Irodori-TTS-v5-Small-MF: https://huggingface.co/Aratako/Irodori-TTS-v5-Small-MF
- GGUF de Irodori-TTS-v5-Small-MF: https://huggingface.co/sakasegawa/Irodori-TTS-v5-Small-MF-GGUF
- Qwen3-ASR-CoreML: https://huggingface.co/aufklarer/Qwen3-ASR-CoreML
- Qwen3-TTS-12Hz-0.6B-Base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-Base
- Qwen3-TTS-12Hz-1.7B-Base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base
- Cohere-Transcribe-2.0-Nano: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- GGUF de Cohere-Transcribe-2.0-Nano: https://huggingface.co/handy-computer/cohere-transcribe-2.0-nano-gguf
- VAP tri Kyoto: https://huggingface.co/maai-kyoto/vap_tri_kyoto
- VAP bc tri: https://huggingface.co/maai-kyoto/vap_bc_tri
