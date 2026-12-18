# mortenfc/cohere-transcribe-2-nordic

## Resumen

Cohere Transcribe 2.0 Nordic es un modelo de reconocimiento automático de habla (ASR) multilingüe desarrollado por el usuario independiente mortenfc a partir del modelo base CohereLabs/cohere-transcribe-2.0 de Cohere Labs. Su objetivo es extender las capacidades del modelo original —que cubre 14 idiomas nativos— a las cuatro lenguas nórdicas (danés, sueco, noruego bokmål y finés), manteniendo intacta la precisión del modelo base en los idiomas originales. Es especialmente relevante para aplicaciones de transcripción en condiciones acústicas adversas: el modelo se ha entrenado específicamente para habla ruidosa y de campo lejano (far-field), usando exclusivamente conjuntos de datos públicos con licencias compatibles con uso comercial.

La arquitectura es un sistema de doble decodificador con codificador compartido: un codificador FastConformer adaptado de 1,97B parámetros sirve a dos rutas de decodificación, una nativa (decodificador cross-attention de 151M de Cohere 2.0 para los 14 idiomas originales) y otra nórdica, que combina un puente Conformer-Lite de 51,6M parámetros con un decodificador LLM Qwen3 0,6B adaptado mediante LoRA. En total el repositorio pesa unos 11,6 GB (pesos completos de 2.147.302.279 parámetros según los metadatos del Hub). Con licencia Apache-2.0, se posiciona como una opción atractiva para transcripción comercial on-device en el mercado nórdico, donde ha logrado el primer puesto en un benchmark público de ASR para teléfonos en entornos ruidosos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Doble decodificador con codificador compartido (FastConformer adaptado + decodificador cross-attention + puente Conformer-Lite + decodificador LLM Qwen3) |
| Parametros totales | 2.147.302.279 (~4,9 GB en bfloat16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; decodificador Qwen3 0,6B, contexto no especificado) |
| Tipos de cuantizacion | q8_0 GGUF (usado en el benchmark on-device); pesos nativos en bfloat16 |
| Idiomas soportados | 19: danés (da), sueco (sv), noruego bokmål (nb/no), finés (fi), inglés (en), alemán (de), neerlandés (nl), francés (fr), español (es), italiano (it), portugués (pt), polaco (pl), árabe (ar), griego (el), japonés (ja), coreano (ko), vietnamita (vi), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compatible con transformers; también GGUF q8_0 en el benchmark) |

## Arquitectura y entrenamiento

El modelo empaqueta una arquitectura de doble decodificador con codificador compartido. El codificador es un FastConformer de 1,97B parámetros y 48 capas, adaptado desde CohereLabs/cohere-transcribe-2.0 mediante una mezcla 50/50 en el espacio de pesos (variante `unified_s6s8_a50`) de pesos LoRA lineales de dos etapas de entrenamiento: la etapa 6 (rango LoRA r=128) y la etapa 8 (sopa de modelos con r=256 y atención de ventana deslizante, SWA soup), fusionados limpiamente en bfloat16 a lo largo de las 480 capas lineales del codificador. El entrenamiento incorporó dos innovaciones destacables: un alineamiento de eliminación de ruido por pares (paired clean-to-noisy feature denoising) para robustez en habla ruidosa y de campo lejano, y un bloqueo de tomas nativas (native tap lock) en las capas L8, L24 y L48 para preservar el rendimiento en los 14 idiomas originales de Cohere.

La ruta nativa de 14 idiomas reutiliza sin modificaciones el decodificador cross-attention de 151M parámetros de Cohere 2.0 con su cabecera de alineación CTC+WB a 10 ms, funcionando directamente con `AutoModelForSpeechSeq2Seq` de Hugging Face transformers. La ruta nórdica lee las tres tomas del codificador (L8, L24, L48) a 12,5 Hz, las fusiona y remuestrea a 13,0 Hz mediante un puente Conformer-Lite de 51,6M parámetros y 4 capas, y decodifica con un decodificador ASR Qwen3 0,6B adaptado con LoRA (derivado de mortenfc/rumble-2-flash-farfield, del que se eliminó la torre de audio de 185M sin usar). Incluye además una cabecera CTC auxiliar a 13 Hz en bfloat16 para alineación forzada y marcas de tiempo por palabra en el habla nórdica. No se ha publicado información sobre el número de tokens o muestras de entrenamiento ni sobre el uso de RLHF/DPO.

## Capacidades

- Transcripción de habla en 19 idiomas: los 14 nativos de Cohere 2.0 (árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino) más danés, sueco, noruego bokmål y finés.
- Reconocimiento robusto de habla ruidosa y de campo lejano (far-field), gracias al entrenamiento con denoising por pares sobre datos comerciales seguros.
- Marcas de tiempo por palabra mediante alineación forzada: 10 ms con la cabecera CTC+WB de Cohere en inglés y 13 Hz con la cabecera CTC auxiliar en danés, sueco y noruego.
- Resistencia a la alucinación en silencio y ruido puro: 0,0 palabras falsas por minuto en las 9 pistas nórdicas de ruido puro evaluadas.
- Compatibilidad con la librería transformers de Hugging Face (`AutoModelForSpeechSeq2Seq`), con pesos en safetensors y endpoints compatibles.
- Ejecución on-device en CPU ARM64 con cuantización q8_0 GGUF, con paridad de resultados entre ARM64 y x86.
- No se ha documentado soporte de tool calling, agentes ni capacidades de visión o audio generativo más allá del ASR.

## Casos de uso

- Transcripción de llamadas de atención al cliente en el mercado nórdico: el modelo mantiene WER de 27,9% en simulación de cafetería a 3 dB y 12,9% en entorno doméstico a 6 dB, lo que lo hace adecuado para transcribir conversaciones telefónicas reales en danés, sueco, noruego y finés.
- Asistentes de voz on-device en móviles Android con Snapdragon 8 Elite: con 0,158 de RTF (6,35 veces más rápido que el tiempo real) en CPU y 4,76 GB de pico de RSS, puede ejecutarse localmente sin enviar audio a la nube, útil por privacidad y latencia.
- Diarización y atribución de hablante en reuniones multi-hablante: el benchmark reporta 80,0% de precisión de atribución de hablante con diarización ReDimNet2 fija, adecuado para actas de reuniones en oficinas ruidosas.
- Subtitulado y accesibilidad de contenido audiovisual nórdico: las marcas de tiempo por palabra a 13 Hz (CTC) permiten generar subtítulos sincronizados palabra a palabra en danés, sueco y noruego.
- Transcripción de grabaciones de campo lejano (domofonía, wearables, micrófonos MEMS): el entrenamiento con bandas de paso MEMS y respuestas al impulso MIT lo hace idóneo para dispositivos con micrófonos de baja calidad.
- Sistemas de dictado y notas de voz en aplicaciones empresariales con licencia Apache-2.0, sin restricciones de uso comercial ni dependencia de datos no comerciales.
- Procesamiento de audio multilingüe en flujos con mezcla de idiomas: los 14 idiomas nativos de Cohere 2.0 se conservan intactos gracias al tap lock, permitiendo un único despliegue para mercados nórdicos e internacionales.

## Benchmarks y rendimiento

### Benchmark on-device de ASR nórdico para teléfono (pistas far-field simuladas, CPU q8_0 GGUF, decodificación greedy)

| Modelo | WER medio 4 idiomas | EN | DA | SV | NB | Cafe | Pocket | Home | Atrib. hablante % | Noise WPM |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **Este modelo (q8_0 CrispASR CPU, greedy)** | **18,5%** | 13,7% | 19,5% | 26,2% | 14,8% | 27,9% | 14,7% | 12,9% | 80,0% | 3,2 (0,0 nórdico) |
| mortenfc/rumble-2-flash-farfield (q8_0 CPU) | 23,1% | 17,0% | 27,6% | 27,9% | 20,0% | 33,9% | 19,6% | 15,9% | 62,4% | 6,7 |
| Reson8/Rumble-2-Flash (q8_0 CPU) | 23,5% | 17,2% | 28,1% | 28,5% | 20,3% | 34,8% | 20,1% | 15,6% | 62,0% | 8,2 |
| TheStageAI/thewhisper-large-v3-turbo (q5_0 CPU) | 35,0% | 20,2% | 27,7% | 27,5% | 64,5% | 46,3% | 32,1% | 26,5% | 51,2% | 17,8 |
| CohereLabs/cohere-transcribe-2.0 (q8_0 CPU, ref. EN) | — | 12,9% | — | — | — | (EN: 23,7%) | (EN: 8,4%) | (EN: 6,5%) | (EN: 85,0%) | (EN: 12,7) |

Resultados destacados: puesto 1 de 15 en la clasificación general on-device de CPU (68,4/100), primero en precisión de 4 idiomas, atribución de hablante (80,0%) y temporización de palabras (96,0%), y el más rápido de los modelos de 4 idiomas en Snapdragon 8 Elite (0,158 RTF en café/inglés, 0,216 RTF en café/danés; pico de RSS de 4,76 GB; paridad ARM64/x86 con Δ = +0,00 pp).

### FLEURS nórdico (test, limpio y mezclas ruidosas far-field, beam=4)

| Split | Idioma | Rumble Far-Field | Este modelo (beam=4) | Delta |
|---|---|---:|---:|---:|
| FLEURS limpio | Danés (da) | 12,57% | 7,34% | −5,23 pts |
| FLEURS limpio | Sueco (sv) | 13,64% | 7,91% | −5,73 pts |
| FLEURS limpio | Noruego (nb) | 9,06% | 4,84% | −4,22 pts |
| FLEURS limpio | Finés (fi) | 9,98% | 10,18% | +0,20 pts |
| Media limpia | 4 nórdicos | 11,31% | 7,57% | −3,74 pts |
| FLEURS ruidoso | Danés (da) | 42,95% | 20,64% | −22,31 pts |
| FLEURS ruidoso | Sueco (sv) | 28,20% | 18,27% | −9,93 pts |

En ruido puro: 0,0 WPM en las 9 pistas nórdicas sin habla (café, bolsillo, hogar × da/sv/nb) y 0,0 WPM en 80 clips adicionales de ESC-50 fold-5 y ruido sintético; 13,0 WPM en ruido puro en inglés, en línea con el Cohere 2.0 original (12,7 WPM). No se han publicado resultados en benchmarks estándar como MMLU, HumanEval o GSM8K por tratarse de un modelo de ASR.

## Requisitos de hardware

- Pesos completos en bfloat16: ~4,9 GB, por lo que el modelo puede ejecutarse sin GPU dedicada en CPU con suficiente RAM.
- Inferencia on-device cuantizada (q8_0 GGUF): pico de RSS de 4,76 GB en CPU móvil; viable en smartphones de gama alta (benchmark en Snapdragon 8 Elite) con RTF de 0,158–0,216 (4,63–6,35 veces más rápido que el tiempo real).
- GPU: no se han publicado requisitos de VRAM específicos; con ~4,9 GB en bfloat16, una GPU de consumo como una RTX 3060 de 12 GB o superior sería suficiente en principio para inferencia en bfloat16, aunque no hay datos oficiales.
- Paridad de resultados entre ARM64 y x86 (9,18% WER en ambos, Δ = +0,00 pp), lo que permite desplegar indistintamente en servidores x86 o dispositivos ARM.
- Despliegue: transformers de Hugging Face (`AutoModelForSpeechSeq2Seq.from_pretrained("mortenfc/cohere-transcribe-2-nordic")`) para la ruta nativa de 14 idiomas; CrispASR con GGUF q8_0 para ejecución on-device. No se menciona soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia: no disponible en servidores; en CPU móvil, 6,35× tiempo real (café/inglés) y 4,63× tiempo real (café/danés).

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas nórdicos | WER 4 idiomas (ruido, CPU) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mortenfc/cohere-transcribe-2-nordic | ~2,15B | da, sv, nb, fi | 18,5% | Apache-2.0 | HF, safetensors, endpoints compatibles |
| CohereLabs/cohere-transcribe-2.0 | ~2,15B (base) | No (14 idiomas nativos, sin nórdicos) | — (EN: 12,9% en el mismo benchmark) | Apache-2.0 (según su model card) | HF |
| mortenfc/rumble-2-flash-farfield | no disponible | da, sv, nb, fi | 23,1% | no disponible | HF |
| TheStageAI/thewhisper-large-v3-turbo | no disponible | Parcial (nb: 64,5% WER) | 35,0% | no disponible | HF |

El modelo se diferencia de su base (Cohere 2.0) en que añade las cuatro lenguas nórdicas sin degradar los idiomas originales, y supera a Rumble-2-Flash y a thewhisper-large-v3-turbo en WER bajo ruido, atribución de hablante y resistencia a la alucinación en ruido puro.

## Limitaciones y advertencias

- El finés no muestra mejora significativa respecto al modelo del que deriva (10,18% frente a 9,98% WER en FLEURS limpio, +0,20 pts), por lo que su rendimiento en finés es el más débil de los cuatro idiomas nórdicos.
- El WER en sueco bajo ruido en el benchmark on-device (26,2%) es notablemente superior al de los otros idiomas nórdicos, lo que indica menor robustez en ese idioma en condiciones adversas.
- En ruido puro en inglés el modelo genera 13,0 palabras falsas por minuto (heredado del Cohere 2.0 base, 12,7 WPM), un riesgo de alucinación relevante para pipelines de diarización o VAD en silencio con audio en inglés; en nórdico el valor es 0,0 WPM.
- Los benchmarks provienen del propio autor del modelo y se basan en mezclas simuladas de ruido (DEMAND + IRs de MIT + bandas MEMS), no en datos reales independientes; conviene validar en el dominio de audio concreto de cada aplicación.
- La ruta nórdica requiere los ficheros del directorio `nordic_decoder/` y no funciona con la carga estándar de `AutoModelForSpeechSeq2Seq`, que solo cubre la ruta nativa de 14 idiomas.
- La diarización de hablante en el benchmark usa un pipeline fijo (ReDimNet2); el modelo en sí no realiza diarización, por lo que la precisión de atribución depende de componentes externos.
- La licencia Apache-2.0 no impone restricciones al uso comercial, pero el modelo es un fine-tune de terceros (mortenfc), no un producto oficial de Cohere Labs; conviene verificar el soporte y mantenimiento a largo plazo (79 descargas y 1 like en el momento de la ficha).
- No se ha publicado información sobre sesgos demográficos del modelo ni sobre su rendimiento con acentos no estándar.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/mortenfc/cohere-transcribe-2-nordic
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Modelo derivado del decodificador nórdico: https://huggingface.co/mortenfc/rumble-2-flash-farfield
- Space del benchmark on-device: https://huggingface.co/spaces/mortenfc/phone-asr-bench
- Clasificación web del benchmark: https://autorecordmoments.com/benchmark/
