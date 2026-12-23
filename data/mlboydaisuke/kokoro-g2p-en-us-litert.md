# mlboydaisuke/Kokoro-G2P-en-US-LiteRT

## Resumen

Kokoro-G2P-en-US-LiteRT es una conversión al formato LiteRT (`.tflite`) del modelo DeepPhonemizer `en_us_cmudict_forward`, un pequeño Transformer no autorregresivo de tipo forward que realiza conversión grafema-fonema (G2P) para inglés estadounidense. Lo publica el usuario mlboydaisuke como pieza del front-end de un pipeline de síntesis de voz (TTS) Kokoro-82M pensado para ejecución en dispositivo (on-device), y actúa como fonemizador de respaldo cuando el fonemizador basado en diccionario no encuentra una palabra.

El modelo resuelve un problema concreto en TTS: las palabras fuera del diccionario (nombres propios, marcas, números) se omitían o se pronunciaban mal. Con este G2P neuronal, el texto libre se convierte en fonemas ARPABET/IPA sin palabras descartadas; el autor reporta una verificación de 12/12 frente al G2P de referencia en un Pixel 8a.

Es relevante porque demuestra un flujo de conversión reproducible (conversor oficial `litert_torch`) para llevar un modelo de fonemización a CPU en dispositivos móviles, aunque en estado de vista previa (preview) y con limitaciones de forma fija y ejecución solo en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer forward no autorregresivo (DeepPhonemizer `en_us_cmudict_forward`) |
| Parametros totales | no disponible (peso del artefacto ~51 MB en fp32) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de forma fija `1 x 96` IDs de carácter) |
| Tipos de cuantizacion | no disponible (artefacto en FP32; cuantización en hoja de ruta) |
| Idiomas soportados | inglés estadounidense (en-US) |
| Licencia | MIT |
| Formato de pesos | LiteRT / TFLite (`dp_g2p_litert.tflite`), FP32 |

## Arquitectura y entrenamiento

El modelo subyacente es un Transformer forward no autorregresivo de DeepPhonemizer, entrenado sobre el CMU Pronouncing Dictionary (CMUdict), un léxico público de aproximadamente 126.000 palabras comunes en inglés con sus pronunciaciones en ARPABET. Aprende exclusivamente la correspondencia grafema-fonema (deletreo a sonido). El artefacto LiteRT es una conversión de formato del checkpoint publicado y no introduce datos de entrenamiento adicionales.

La conversión se realizó con el conversor oficial `litert_torch` en modo de forma estática `[1, 96]`, con una máscara de padding integrada en el grafo, porque el export con longitud dinámica choca con una limitación del conversor (secuencias simbólicas de longitud dinámica). La ejecución es solo en CPU: el layout 5-D de la atención con QKV fusionado y las operaciones `EQUAL`/`SELECT_V2` de la máscara impiden usar el delegado GPU; descomponer la atención a 4-D o menos lo desbloquearía.

## Capacidades

- Conversión grafema-fonema para inglés estadounidense (texto a fonemas ARPABET/IPA).
- Fonemización de texto libre (nombres, marcas, números) como respaldo del diccionario.
- Salida por posición de logits de fonema, con máscara de padding para entradas de longitud fija 96.
- Ejecución en CPU mediante la API CompiledModel de LiteRT, orientada a dispositivos móviles.
- No dispone de generación de texto, razonamiento, código, visión ni tool calling.
- No dispone de capacidades multilingües más allá del inglés estadounidense.

## Casos de uso

- TTS on-device con Kokoro-82M: el modelo actúa como front-end G2P para convertir texto libre en fonemas antes de la síntesis, evitando palabras omitidas cuando el diccionario falla.
- Pronunciación de nombres propios y marcas: al ser un G2P neuronal, genera fonemas plausibles para términos fuera de CMUdict en asistentes de voz y lectores de pantalla.
- Lectura de números y acrónimos: convierte secuencias numéricas o siglas en fonemas pronunciables en aplicaciones de accesibilidad.
- Aplicaciones móviles sin conectividad: al ejecutarse en CPU con LiteRT, permite un pipeline de voz completo en dispositivo sin depender de la nube.
- Narración de contenido dinámico: en aplicaciones de lectura o noticias generadas, el G2P resuelve términos nuevos que no estaban en el diccionario.
- Prototipado de pipelines TTS: sirve como componente de referencia para validar la integración G2P + TTS en LiteRT antes de adoptar exportaciones dinámicas o cuantizadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor reporta únicamente una verificación cualitativa: 12/12 coincidencias frente al G2P de referencia en un Pixel 8a, sin palabras descartadas.

## Requisitos de hardware

- VRAM/RAM estimada: artefacto de ~51 MB en FP32, ejecutable en CPU; no requiere GPU.
- GPU recomendadas: no aplica; el delegado GPU está bloqueado por el layout 5-D de la atención y las operaciones de máscara.
- Dispositivos de referencia: verificado en Pixel 8a.
- Opciones de despliegue: LiteRT (API CompiledModel) en CPU; no se indica soporte para vLLM, llama.cpp, Ollama ni TGI (no es un modelo de lenguaje).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Ejecución | Licencia | Estado |
|---|---|---|---|---|---|
| Kokoro-G2P-en-US-LiteRT | G2P (DeepPhonemizer) | Fija `1 x 96` | LiteRT CPU | MIT | Preview |
| DeepPhonemizer `en_us_cmudict_forward` (referencia) | G2P | Dinámica | PyTorch/CPU o GPU | MIT | Publicado |
| Kokoro-82M-LiteRT | TTS | Texto/fonemas | LiteRT | MIT | Preview |

No se dispone de datos de rendimiento comparativos publicados en la información disponible.

## Limitaciones y advertencias

- Estado de vista previa (preview): no apto para producción sin validación adicional.
- Entrada de longitud fija 96 caracteres; textos más largos requieren troceado previo.
- Ejecución solo en CPU; sin aceleración GPU en esta versión.
- Solo inglés estadounidense; no cubre otros idiomas ni variantes.
- Sin cuantización disponible; el peso es FP32 (~51 MB).
- Riesgo de pronunciaciones incorrectas en términos muy alejados del dominio de CMUdict.
- Licencia MIT: uso comercial permitido, con atribución a DeepPhonemizer y al checkpoint `en_us_cmudict_forward`.
- No contiene información personal identificable; CMUdict es un léxico público.

## Enlaces

- Hugging Face: https://huggingface.co/mlboydaisuke/Kokoro-G2P-en-US-LiteRT
- Kokoro-82M-LiteRT: https://huggingface.co/mlboydaisuke/Kokoro-82M-LiteRT
- LiteRT: https://ai.google.dev/edge/litert
- Solicitudes de modelos on-device: https://github.com/john-rocky/on-device-requests
