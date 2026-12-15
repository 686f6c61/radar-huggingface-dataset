# AltLogix/subline-models

## Resumen

AltLogix/subline-models es un repositorio espejo (mirror) sin modificaciones de tres modelos Whisper de OpenAI en formato ggml, extraidos del proyecto ggerganov/whisper.cpp en la revision `5359861c739e955e79d9a303bcbc70fb988958b1`. No se trata de un modelo nuevo ni de un entrenamiento propio: el autor declara explicitamente que los ficheros son identicos byte a byte a los originales y que los hashes SHA-256 coinciden con los hashes LFS de origen.

El proposito del repositorio es servir como copia de referencia de modelos de reconocimiento automatico del habla (ASR) listos para ejecutarse con whisper.cpp, la implementacion en C/C++ de Whisper optimizada para CPU y GPU de consumo. Los modelos Whisper originales de OpenAI usan una arquitectura transformer encoder-decoder entrenada para transcripcion y traduccion de audio.

Su relevancia practica radica en que permite desplegar ASR local sin dependencias de Python ni de frameworks pesados, aunque al ser un espejo con 0 descargas y 0 likes la informacion publicada en el repositorio es minima: no se detalla que tres variantes concretas de Whisper (tiny, base, small, medium, large) incluye el paquete de 1,8 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper de OpenAI), convertido a ggml |
| Parametros totales | no disponible (el repositorio agrupa tres variantes; no se especifica cuales) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 segundos por segmento, propia de Whisper) |
| Tipos de cuantizacion | no disponible (formato ggml; el repo no detalla niveles de cuantizacion de los ficheros) |
| Idiomas soportados | no disponible en la ficha; Whisper original soporta multilingue, pero el repo no declara la lista |
| Licencia | MIT |
| Formato de pesos | ggml (compatible con whisper.cpp) |

## Arquitectura y entrenamiento

Los modelos son los Whisper originales de OpenAI, una arquitectura transformer encoder-decoder disenada para reconocimiento automatico del habla. El audio se procesa como espectrograma log-Mel y se pasa por el encoder; el decoder genera tokens de texto de forma autorregresiva, incluyendo tokens especiales para idioma, transcripcion y marcas de tiempo. La conversion a ggml la realiza el proyecto whisper.cpp y no altera los pesos, solo su representacion para inferencia eficiente en C/C++.

No hay informacion en el repositorio sobre datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de RLHF o DPO, ya que el autor no entrena nada: solo replica los artefactos de ggerganov/whisper.cpp. La innovacion tecnica relevante es la propia conversion ggml, que habilita ejecucion en CPU con cuantizacion y aceleracion opcional por GPU (CUDA, Metal, Vulkan) dentro de whisper.cpp.

## Capacidades

- Transcripcion de audio a texto (speech-to-text) en el formato esperado por whisper.cpp.
- Traduccion de audio a texto en ingles (capacidad heredada de Whisper, aunque no se detalla en el repo).
- Generacion de marcas de tiempo a nivel de segmento (comportamiento estandar de Whisper).
- Ejecucion local sin Python mediante el binario de whisper.cpp.
- Soporte multilingue: no disponible en la informacion del repositorio; depende de las variantes incluidas.
- Tool calling, agentes, vision, audio generativo: no aplica; es un modelo exclusivamente ASR.
- Modo thinking: no aplica.

## Casos de uso

- Transcripcion de reuniones y entrevistas en local: los ficheros ggml se cargan directamente en whisper.cpp y permiten procesar audio sin enviar datos a servicios en la nube, lo que resulta adecuado para entornos con requisitos de privacidad.
- Subtitulado automatico de video: Whisper genera marcas de tiempo por segmento, de modo que el pipeline puede convertir la salida en ficheros SRT o VTT para plataformas internas.
- Integracion en aplicaciones de escritorio o moviles: al compilar whisper.cpp como libreria, el modelo puede embeberse en apps nativas sin runtime de Python, con huella de memoria reducida gracias a ggml.
- Procesamiento por lotes en servidores sin GPU: la version ggml esta optimizada para CPU, por lo que es viable transcribir grandes volumenes de audio en maquinas convencionales.
- Sistemas de accesibilidad: dictado por voz o generacion de transcripciones en tiempo casi real en equipos de usuario final con GPU de consumo.
- Verificacion de integridad de artefactos: al ser un espejo con hashes SHA-256 coincidentes con el upstream, sirve como copia de respaldo reproducible en pipelines de CI que descargan modelos de whisper.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta; depende de las tres variantes incluidas. Como referencia general de Whisper en ggml, las variantes pequenas (tiny/base/small) caben en menos de 1-2 GB de VRAM o incluso en CPU, mientras que medium y large requieren del orden de 2-6 GB segun cuantizacion.
- GPU recomendadas: no especificadas en el repositorio. whisper.cpp soporta CUDA (NVIDIA), Metal (Apple Silicon) y Vulkan.
- GPU de consumo: previsiblemente compatible con RTX 3060/4060 y superiores para variantes pequenas y medianas; no confirmado en la ficha.
- Opciones de despliegue: whisper.cpp (formato nativo), con bindings de terceros para Python, Node, Rust, etc. No es compatible directamente con vLLM, TGI ni Ollama, que no consumen ggml de Whisper.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| AltLogix/subline-models | no disponible (3 variantes) | 30 s por segmento (Whisper) | MIT | ggml | Espejo en HF, 0 descargas |
| ggerganov/whisper.cpp | mismas variantes que upstream | 30 s por segmento | MIT | ggml | Repositorio oficial, ampliamente usado |
| openai/whisper-large-v3 | 1.550 M | 30 s por segmento | MIT | safetensors / PyTorch | Oficial de OpenAI en HF |
| faster-whisper (CTranslate2) | segun variante | 30 s por segmento | MIT | CTranslate2 | Implementacion optimizada en Python |

La diferencia principal frente a los originales de OpenAI y frente a faster-whisper es el formato: este repositorio solo distribuye ggml para whisper.cpp, sin pesos PyTorch ni safetensors. Frente a ggerganov/whisper.cpp no aporta nada nuevo salvo ser un espejo con hashes verificados.

## Limitaciones y advertencias

- Es un espejo sin modificaciones: no hay mejoras, fine-tuning ni soporte del autor; cualquier incidencia debe reportarse al proyecto whisper.cpp.
- No se especifica que tres variantes de Whisper contiene el repositorio, lo que dificulta estimar requisitos de memoria y calidad de transcripcion.
- La lista de idiomas soportados no esta declarada en la ficha; depende de las variantes incluidas.
- Riesgo de alucinacion: Whisper puede inventar texto en segmentos de silencio o audio ruidoso, comportamiento conocido del modelo original.
- Licencia MIT: permite uso comercial, pero conviene conservar el aviso de copyright y verificar la licencia de los artefactos upstream.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia de uso en produccion ni mantenimiento continuado.
- No apto para tareas fuera de ASR: no soporta generacion de texto general, codigo ni tool calling.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AltLogix/subline-models
- Upstream de los modelos ggml: https://huggingface.co/ggerganov/whisper.cpp
- Proyecto whisper.cpp: https://github.com/ggerganov/whisper.cpp
- Modelos originales de OpenAI Whisper: https://github.com/openai/whisper
