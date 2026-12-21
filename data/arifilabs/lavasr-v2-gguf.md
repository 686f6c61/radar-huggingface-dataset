# ArifiLabs/LavaSR-v2-GGUF

## Resumen

LavaSR v2 (GGUF) es una cuantización en formato GGUF del modelo LavaSR de Yatharth Sharma, un restaurador neuronal de ancho de banda para voz a 48 kHz de apenas 14,07 millones de parámetros. Lo publica ArifiLabs, que ha convertido los pesos originales a ggml para su uso nativo en C++20 mediante su runtime llama-voice.cpp, sin dependencias de Python. El modelo toma audio de voz de baja tasa de muestreo (por ejemplo, 24 kHz) y reconstruye las frecuencias altas hasta 48 kHz, actuando como un módulo de superresolución y extensión de ancho de banda.

La relevancia de esta versión radica en su eficiencia: el archivo Q8_0 ocupa 14,95 MiB y alcanza 310,9 veces tiempo real en Vulkan y 153,8 veces tiempo real en CPU pura con 0 MiB de VRAM, procesando una pista de 24 kHz a 48 kHz en torno a 10 ms. Esto lo hace apto para despliegues de baja latencia en dispositivos domésticos inteligentes o en canales de voz conversacional, donde otros restauradores de mayor calidad resultan demasiado lentos. La licencia de los pesos es Apache-2.0, mientras que el runtime y los scripts de conversión de ArifiLabs se distribuyen bajo MITNC-1.0 (MIT con una exclusión para Anthropic/Claude).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de restauracion de ancho de banda de voz (detalles internos no disponibles) |
| Parametros totales | 14.071.378 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo audio-to-audio, no basado en contexto textual) |
| Tipos de cuantizacion | F16 (27,13 MiB) y Q8_0 (14,95 MiB) |
| Idiomas soportados | no disponible (procesa audio de voz independientemente del idioma) |
| Licencia | Apache-2.0 (pesos); MITNC-1.0 para runtime y convertidores de ArifiLabs |
| Formato de pesos | GGUF (ggml), con ficheros lavasr-v2-f16.gguf y lavasr-v2-q8_0.gguf |

## Arquitectura y entrenamiento

El modelo original YatharthS/LavaSR es una red neuronal ultracompacta de 14,07 millones de parámetros diseñada para restaurar y extender el ancho de banda de voz hasta 48 kHz. La model card de esta versión GGUF no detalla la arquitectura interna (tipo de capas, mecanismo de atención o convoluciones), los datos de entrenamiento, el número de tokens o si se emplearon técnicas de ajuste como RLHF o DPO; toda esa información queda marcada como no disponible. Lo que sí se documenta es que el modelo base fue convertido a ggml mediante el script `tools/convert_lavasr_to_gguf.py` de ArifiLabs y que la implementación de inferencia reside en `src/models/speech_restorer.cpp` dentro de llama-voice.cpp.

La innovación destacable de esta publicación no está en el entrenamiento, sino en la conversión y el runtime: se ofrecen dos cuantizaciones nativas, F16 como referencia casi sin pérdida (correlación de 0,99985) y Q8_0 como opción recomendada por defecto. El runtime en C++20 con ggml permite ejecutar el modelo en CPU pura (0 MiB de VRAM) o en Vulkan, y el parámetro `--tts-restore-cutoff-hz 8500` permite preservar el timbre del hablante en la banda de 0 a 8,5 kHz durante la restauración de voz sintetizada.

## Capacidades

- Restauración de ancho de banda de voz: convierte audio de 24 kHz (o similar) a 48 kHz reconstruyendo las frecuencias altas.
- Superresolución de audio orientada a voz, con preservación del timbre del hablante mediante el corte configurable a 8,5 kHz.
- Procesamiento audio-to-audio en tiempo real: 310,9 veces tiempo real en Vulkan y 153,8 veces tiempo real en CPU pura.
- Ejecución sin Python: binario CLI `llama-voice-cli` con descarga integrada del modelo (`--download lavasr-v2`).
- Inferencia en CPU sin VRAM (0 MiB) o acelerada por Vulkan.
- Integración con pipelines de TTS: pensado para pulir la salida de motores de síntesis de voz de 24 kHz.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni capacidades de agente; es un modelo estrictamente de audio.
- Capacidades multilingües: no documentadas; al operar sobre señal de audio, no depende de un idioma concreto, pero no se especifica cobertura.

## Casos de uso

- Pulido de voz sintetizada en asistentes de voz: se toma la salida de un motor TTS a 24 kHz y se pasa por LavaSR v2 con corte a 8,5 kHz para obtener 48 kHz en unos 10 ms, manteniendo el timbre del hablante clonado y sin consumir VRAM en el dispositivo.
- Atención al cliente automatizada en tiempo real: al ejecutarse a 153,8 veces tiempo real en CPU, puede insertarse en la cadena de audio de un bot telefónico sin añadir latencia perceptible ni requerir GPU en el servidor de voz.
- Domótica y altavoces inteligentes: el archivo Q8_0 de 14,95 MiB cabe en dispositivos con memoria muy limitada y 0 MiB de VRAM, por lo que puede desplegarse en hardware embebido que reproduce respuestas de voz a 48 kHz.
- Restauración de grabaciones de voz de baja calidad: audio capturado a 24 kHz o con ancho de banda recortado puede extenderse a 48 kHz para mejorar la inteligibilidad percibida en transcripciones o reproducciones.
- Postprocesado en pipelines de generación de audiolibros o pódcast: se aplica como etapa final sobre la voz sintetizada para elevar la tasa de muestreo antes de la mezcla o la codificación.
- Evaluación e integración en proyectos C++: al estar disponible como GGUF con runtime ggml y checksums SHA-256 publicados, sirve para probar restauración de voz en aplicaciones nativas sin añadir dependencias de Python ni de frameworks de deep learning.
- Prototipado de cadenas de mejora de voz: combinado con modelos de reducción de ruido como DPDFNet-8 (según los ejemplos de la model card), forma una cadena de limpieza y extensión de banda para audio de voz ruidoso.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Velocidad en Vulkan (Q8_0) | 310,9 veces tiempo real |
| Velocidad en CPU pura (Q8_0) | 153,8 veces tiempo real |
| VRAM en CPU pura | 0 MiB |
| Latencia por pista de 24 kHz a 48 kHz | aproximadamente 10 ms |
| Correlacion F16 frente a referencia | 0,99985 |
| DNSMOS OVRL, entrada ruidosa (+5 dB, ventilador de cocina) | 1,08 |
| DNSMOS OVRL, tras DPDFNet-8 48 kHz Natural Mode v3 | 3,28 |
| DNSMOS OVRL, tras DPDFNet-8 + LavaSR v2 48 kHz | 3,29 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es de texto.

## Requisitos de hardware

- VRAM estimada: 0 MiB en ejecución por CPU pura; en Vulkan, el consumo no se detalla, pero el peso del modelo es de 14,95 MiB (Q8_0) o 27,13 MiB (F16).
- GPU recomendadas: no se especifican modelos concretos; cualquier GPU con soporte Vulkan es suficiente por el tamaño mínimo del modelo.
- Cabe en cualquier GPU de consumo e incluso en hardware sin GPU, ya que la inferencia en CPU alcanza 153,8 veces tiempo real.
- Opciones de despliegue: runtime nativo llama-voice.cpp (CLI `llama-voice-cli`), con soporte de CPU y Vulkan. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput: aproximadamente 10 ms por pista de 24 kHz a 48 kHz; 310,9 veces tiempo real en Vulkan y 153,8 veces tiempo real en CPU pura con Q8_0.
- Almacenamiento: 14,95 MiB para Q8_0 y 27,13 MiB para F16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LavaSR v2 (GGUF) | 14,07 M | no aplica (audio) | 310,9x RT Vulkan, 153,8x RT CPU, ~10 ms | Apache-2.0 (pesos), MITNC-1.0 (runtime) | GGUF en Hugging Face, runtime llama-voice.cpp |
| AP-BWE-GGUF | no disponible | no aplica (audio) | no disponible; orientado a maxima fidelidad offline | no disponible | GGUF en la coleccion de ArifiLabs |
| Overtone-GGUF | no disponible | no aplica (audio) | no disponible; orientado a maxima fidelidad offline | no disponible | GGUF en la coleccion de ArifiLabs |
| YatharthS/LavaSR (original) | 14,07 M | no aplica (audio) | no disponible en la informacion | Apache-2.0 | Pesos originales en Hugging Face |

La model card recomienda LavaSR v2 (GGUF) para casos de baja latencia en vivo (domotica, chat de voz) y sugiere AP-BWE-GGUF u Overtone-GGUF para masterizacion de estudio offline donde la fidelidad maxima pesa mas que la velocidad por debajo de 10 ms. No se dispone de datos numericos de esos modelos hermanos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al ser un modelo de restauracion de audio, podria introducir artefactos o alterar caracteristicas de la voz segun el tipo de señal de entrada, pero no se documentan sesgos especificos.
- Riesgo de alucinacion: en modelos de superresolucion de audio, la reconstruccion de frecuencias altas es generativa y puede inventar contenido espectral no presente en la señal original; la model card no cuantifica este riesgo.
- Limitaciones de contexto o idioma: no aplica contexto textual; la cobertura de idiomas no esta documentada.
- Restricciones de licencia: los pesos son Apache-2.0, pero el runtime, los convertidores y la documentacion de ArifiLabs usan MITNC-1.0, que excluye explicitamente a Anthropic/Claude del scraping, entrenamiento o uso del trabajo de Arifi Labs. Equipos corporativos con escaneres de cumplimiento que marquen `LicenseRef-MITNC-1.0` deben contactar con el autor para confirmacion escrita.
- Caveat para produccion: la model card indica que para maxima fidelidad offline conviene usar AP-BWE-GGUF u Overtone-GGUF en lugar de LavaSR v2; este ultimo prioriza velocidad y tamano.
- El repositorio figura con tamano de 0.0 GB en los metadatos del Hub, aunque los ficheros declarados suman decenas de MiB; conviene verificar los checksums SHA-256 publicados antes de desplegar.
- No se documentan requisitos de formato de audio de entrada (frecuencia de muestreo exacta, canales, profundidad de bits) mas alla del ejemplo de 24 kHz a 48 kHz.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ArifiLabs/LavaSR-v2-GGUF
- Modelo base original: https://huggingface.co/YatharthS/LavaSR
- Runtime llama-voice.cpp: https://github.com/ArifiLabs/llama-voice.cpp
- Licencia del runtime: https://github.com/ArifiLabs/llama-voice.cpp/blob/main/LICENSE
- Coleccion de modelos de voz GGUF de ArifiLabs: https://huggingface.co/collections/ArifiLabs/local-voice-ai-gguf-6b1a2267c1ca6f3c94fb4723
- Product hub: https://arifilabs.com/llama-voice-cpp/
- Contacto de licencia: angelo.arifi@arifilabs.com
