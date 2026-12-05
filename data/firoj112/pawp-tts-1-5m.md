# Firoj112/pawp-tts-1.5m

## Resumen

PAWP-TTS 1.5M es un modelo de síntesis de voz (text-to-speech) neuronal, compacto y bilingüe, desarrollado por Firoj112 (Firoj Paudel). Resuelve un problema concreto: la síntesis de voz de alta calidad en inglés, nepalí y mezcla de código inglés-nepalí (code-mixing) dentro de un único checkpoint de tan solo 1,49 millones de parámetros (5,98 MB en FP32). Frente a los sistemas TTS basados en grandes modelos de lenguaje, que requieren hardware considerable y añaden latencia, este modelo sintetiza audio a 24 kHz de extremo a extremo, incluido el decodificador neuronal de forma de onda, sin necesidad de un LLM en inferencia.

La arquitectura combina un frontend lingüístico determinista (léxico nepalí de 105.868 palabras, 76 reglas de heterónimos dependientes del contexto y un inventario fonológico unificado de 128 tokens) con bloques causales ConvNeXt1D y un decodificador iSTFT, lo que habilita streaming con lookahead acotado y baja latencia hasta el primer audio. La versión publicada (EXP-015a, v3) se reentrenó sobre una caché de características y alineamiento forzado reconstruida, eliminando un error sistemático de conversión /b/→/w/ presente en la v2.

Es relevante ahora porque demuestra que un modelo de menos de 2 MB puede cubrir un caso lingüísticamente difícil (nepalí con contrastes laríngeos cuádruples, dentales frente a retroflejas y mezcla de escrituras Devanagari-Latina) con métricas de inteligibilidad próximas a las de grabaciones humanas bajo reconocedores independientes. El modelo se distribuye con licencia CC-BY-4.0 y formatos ONNX y safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt1D causal + decodificador neuronal iSTFT, con frontend lingüístico determinista |
| Parametros totales | 1.490.358 (1,49 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de contexto textual) |
| Tipos de cuantizacion | no disponible (se distribuye FP32, 5,98 MB; formato ONNX) |
| Idiomas soportados | inglés (en), nepalí (ne) y mezcla de código inglés-nepalí |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors y ONNX |
| Frecuencia de muestreo de audio | 24.000 Hz PCM |
| Tamano del checkpoint | 5,98 MB (FP32); repo 0,1 GB |
| Voz | voz única de un solo hablante |

## Arquitectura y entrenamiento

El modelo emplea bloques convolucionales causales ConvNeXt1D que permiten un lookahead acotado, seguidos de un decodificador neuronal de forma de onda basado en iSTFT que genera audio a 24 kHz de extremo a extremo. La innovación principal es el frontend lingüístico determinista: en lugar de aprender la pronunciación en los pesos neuronales, el sistema externaliza las reglas a un léxico nepalí de 105.868 palabras (aproximadamente el 99 % generadas por reglas y paradigmas), 76 reglas de heterónimos dependientes del contexto (152 lecturas) y un inventario fonológico unificado de 128 tokens. Esto reduce el tamaño del modelo y hace el comportamiento de pronunciación auditable y reproducible.

El entrenamiento se realizó sobre una caché de características y alineamiento forzado reconstruida en la versión v3, que corrige el desajuste del frontend de la v2 y elimina una clase de error /b/→/w/ en nepalí. La model card no detalla el número de tokens de audio ni la composición exacta del corpus de entrenamiento. El autor advierte que parte de las métricas de entrenamiento son circularmente dependientes (el reconocedor de fonemas también generó las duraciones de entrenamiento y el ASR filtró el corpus sintético), por lo que publica una reevaluación independiente con dos reconocedores ajenos al entrenamiento.

## Capacidades

- Síntesis de voz bilingüe en un único modelo: inglés puro, nepalí puro y mezcla de código intra-frase con escrituras Devanagari y Latina.
- Identidad de voz consistente de un solo hablante en los tres modos.
- Fonología nepalí precisa: contrastes laríngeos cuádruples en oclusivas, distinción dental frente a retrofleja, africadas alveolares (/ts, tsʰ, dz, dzʱ/), geminación consonántica y fusión de sibilantes alveolares (स/श/ष → /s/).
- Streaming con lookahead acotado y baja latencia hasta el primer audio (TTFA), tanto en CPU como en GPU.
- Salida de audio a 24 kHz PCM mediante decodificador neuronal (ConvNeXt1D + iSTFT).
- Ejecución sin LLM en inferencia, lo que reduce requisitos de memoria y latencia.
- Soporte de exportación ONNX para despliegue en entornos ligeros.
- No dispone de tool calling, razonamiento multi-paso ni capacidades de visión o audio de entrada; es exclusivamente un modelo TTS.

## Casos de uso

- Lectura de noticias y artículos en nepalí: el modelo convierte texto en audio a 24 kHz con pronunciación controlada por léxico, adecuado para portales de noticias que necesitan locución automatizada sin un hablante profesional.
- Asistentes de voz para el mercado nepalí: al soportar streaming con baja latencia, puede integrarse en interfaces conversacionales que requieren respuesta hablada rápida en CPU.
- Síntesis de code-mixing inglés-nepalí: útil en aplicaciones educativas o de atención al cliente donde los usuarios mezclan ambos idiomas en una misma frase, escenario que los TTS monolingües no cubren.
- Sistemas de accesibilidad en dispositivos de bajo recursos: con 5,98 MB en FP32 y exportación ONNX, puede ejecutarse en hardware embebido o móvil para lectura de pantalla.
- Audiolibros y contenido educativo en nepalí: la voz única y consistente permite generar narraciones largas con pronunciación estable gracias al frontend determinista.
- Pruebas de integración en pipelines de CI/CD para TTS: el tamaño reducido y los formatos ONNX/safetensors facilitan tests automatizados de regresión de pronunciación y latencia.
- Prototipado rápido de demos de voz: el espacio de demostración en Hugging Face permite evaluar la calidad sin infraestructura propia.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (conjunto de evaluación bilingüe propio, métricas no verificadas):

| Metrica | Valor |
|---|---|
| Nepali ASR WER | 12,35 |
| Nepali ASR CER | 1,75 |
| Code-Mixed ASR WER | 12,32 |
| Code-Mixed ASR CER | 5,32 |
| English ASR WER | 4,02 |
| English ASR CER | 1,50 |

Reevaluación independiente publicada en la model card (reconocedores ajenos al entrenamiento):

| Sistema | EN CER (n=30) | NE CER (n=30) | EN PER (n=300) | NE PER (n=300) | Code-Mix WER / CER (n=160) |
|---|---|---|---|---|---|
| Grabaciones humanas | 0,68 % | 22,65 % | 13,44 % | 34,12 % | — |
| PAWP-1.5M v3 | 2,35 % | 19,46 % | 15,14 % | 38,10 % | 18,13 % / 8,80 % |

El autor señala que bajo reconocedores independientes el modelo se aproxima, pero no supera, al habla humana, y que los reconocedores son débiles en nepalí, por lo que los valores absolutos en ese idioma deben tomarse como aproximados. El grafo de code-mixing cuesta un 29 % más por fragmento (1,24 ms frente a 0,96 ms por fragmento de 60 ms en 4 hilos de CPU).

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en FP32 (checkpoint de 5,98 MB más buffers de inferencia); no disponible una cifra oficial de VRAM pico.
- GPU recomendadas: cualquier GPU moderna sirve; el modelo está pensado para CPU y GPU de gama baja. No requiere A100 ni H100.
- Cabe en cualquier GPU de consumo (RTX 4090, RTX 3060, GTX 1650) e incluso en hardware embebido por su tamaño.
- Despliegue: ONNX Runtime y safetensors como formatos principales; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un TTS convolucional).
- Latencia: 0,96 ms por fragmento de 60 ms en 4 hilos de CPU en modo monolingüe; 1,24 ms en modo code-mixing (+29 %). Throughput absoluto no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| PAWP-TTS 1.5M | 1,49 M | en, ne, code-mix | CC-BY-4.0 | safetensors, ONNX | Voz única, streaming, 24 kHz |
| PAWP-TTS 300K (companion del mismo autor) | ~0,3 M (1,12 MB) | en, ne | no disponible en la informacion | no disponible | Versión ultraligera del mismo proyecto |
| PAWP-TTS 1.5M WSP (variante del mismo autor) | 1,49 M | en, ne | no disponible en la informacion | no disponible | Variante preliminar con weight-space programming |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que no se puede establecer una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- Sesgos: al entrenarse con una voz única, no cubre diversidad de hablantes, género ni acentos; la voz de referencia condiciona todo el output.
- Riesgo de alucinación acústica: como todo TTS neuronal, puede producir artefactos o pronunciaciones erróneas en palabras fuera del léxico o en neologismos.
- Limitaciones de idioma: solo inglés y nepalí; el code-mixing se limita a la combinación de ambos. Otras lenguas no están soportadas.
- Métricas de entrenamiento parcialmente circulares: el autor reconoce que las cifras de la tabla de entrenamiento no son una comparación de naturalidad ni de calidad, sino un proxy de inteligibilidad.
- Reconocedores independientes débiles en nepalí: los números absolutos en nepalí son aproximados y no deben compararse directamente con los de otros sistemas evaluados con reconocedores distintos.
- Licencia CC-BY-4.0: permite uso comercial con atribución; es necesario citar al autor y conservar la licencia en redistribuciones.
- Estado de madurez: proyecto de autor individual con 130 descargas y 1 like; no hay evidencia de validación externa ni de soporte a largo plazo.
- Sin datos publicados sobre cuantización, contexto textual ni throughput absoluto; para producción conviene medir latencia y calidad en el hardware objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Firoj112/pawp-tts-1.5m
- Repositorio de código y arquitectura: https://github.com/Firojpaudel/PAWP_TTS
- Demo de audio (Space): https://huggingface.co/spaces/Firoj112/pawp-tts-demo
- Compañero ultraligero 300K: https://huggingface.co/Firoj112/pawp-tts-300k
- Variante WSP preliminar: https://huggingface.co/Firoj112/pawp-tts-1.5m-wsp
- Reconocedor de fonemas independiente: https://huggingface.co/facebook/wav2vec2-xlsr-53-espeak-cv-ft
