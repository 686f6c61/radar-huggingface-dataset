# anshulsc/Fish-S2-Pro-Amharic-v10

## Resumen

Fish S2-Pro Amharic v10.0 es un modelo de síntesis de voz (text-to-speech) bilingüe amárico-inglés con clonación de voz zero-shot, afinado por el autor anshulsc a partir del modelo base `fishaudio/s2-pro`. Está especializado en amárico etíope nativo, con atención particular a la geminación consonántica, la normalización de números, birrs, teléfonos y horas etíopes, y la conmutación de código entre amárico e inglés. Se distribuye como checkpoint fusionado de 4.561.852.416 parámetros de pesos en formato safetensors, con una arquitectura Dual-AR heredada del modelo base.

El modelo forma parte del proyecto DuplexLoop (agente de voz full-duplex) y se ha construido mediante un pipeline de destilación con un profesor de RL calibrado culturalmente, destilación de Dual-AR con LoRA en el Slow-AR y un decodificador acústico Fast-AR descongelado, y un ajuste por preferencias RPO-DPO sobre pares best-of-6. El resultado declarado por el autor es una tasa de error de caracteres (CER) del 2,01 % en amárico de estudio, 6,17 % en un conjunto nativo retenido, 0,00 % de CER en pares mínimos de geminación y 0,00 % de WER en inglés de estudio, con una velocidad de 0,287 RTF en una B300 en BF16.

Es relevante ahora porque la mayoría de los modelos TTS abiertos para amárico presentan voces planas, errores en geminación y lectura incorrecta de números etíopes; este checkpoint introduce además un normalizador de texto amárico (`amharic_tn.py`) y 8 voces de estudio a 44,1 kHz, con etiquetas de control expresivo y paralingüístico. El repositorio ocupa 11,0 GB y se publica bajo licencia de investigación de Fish Audio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dual-AR (Slow-AR + Fast-AR acústico) fish_qwen3_omni, derivada de fishaudio/s2-pro; 358 tensores, checkpoint fusionado |
| Parametros totales | 4.561.852.416 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no publica variantes GGUF u otras) |
| Idiomas soportados | am (amárico), en (inglés) |
| Licencia | fish-audio-research-license (other, enlazada en LICENSE.md) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Dual-AR de `fishaudio/s2-pro`: un componente autorregresivo lento (Slow-AR) que modela la secuencia de tokens semánticos y un decodificador acústico autorregresivo rápido (Fast-AR) de 4 capas con embeddings de codebook que convierte dichos tokens en audio a 44,1 kHz. El proceso de entrenamiento descrito por el autor consta de tres etapas. Primero se alineó un profesor de difusión a 24 kHz (`OmniVoice Stage 3b`, con 1,44 % de CER sobre Addis87) mediante una recompensa verificable de inteligibilidad CTC en amárico y un juez de calidad anclado en nativos denominado Ethio-SQUIM. Después se destiló ese profesor en `fishaudio/s2-pro` entrenando un LoRA de Slow-AR con rango 64 en las 36 capas, junto con el decodificador Fast-AR y los embeddings de codebook descongelados, añadiendo datos de replay expresivos y en inglés. Por último se aplicó un ajuste por preferencias RPO-DPO best-of-6 sobre pares de prosodia nativa y bilingües.

El autor documenta que los jueces neuronales MOS occidentales (UTMOS22, UTMOSv2, Audiobox Aesthetics) penalizan en -2,1 MOS las grabaciones nativas etíopes reales y que el RL con UTMOS22 degrada la similitud de hablante nativa (-0,039 SIM-o) y reduce 8,9 dB el calor vocal natural; de ahí la elección de un juez anclado en nativos. El repositorio incluye además el normalizador `amharic_tn.py`, sin dependencias, que expande números de teléfono y OTP dígito a dígito, convierte birrs con céntimos, transforma horas etíopes (por ejemplo, 3:30 ሰዓት en ሶስት ሰዓት ተኩል) y omite cláusulas íntegramente en inglés para no alterar sus números.

## Capacidades

- Síntesis de voz expresiva a 44,1 kHz en amárico e inglés, con claridad nativa en amárico etíope y control de geminación consonántica.
- Clonación de voz zero-shot a partir de muestras limpias de 4 a 8 segundos, con bloqueo de tono y género (0/40 cambios de género en la auditoría del autor).
- Control expresivo mediante etiquetas: `[warm]`, `[empathetic]`, `[sad]`, `[happy]`, `[angry]`, `[fearful]`, `[whispering]`, además de locuciones paralingüísticas como `[soft chuckle]` y `[sigh]`; por defecto genera habla calmada sin etiquetas.
- Conmutación de código (code-switching) amárico-inglés y síntesis en inglés con 0,00 % de WER de estudio.
- Normalización de texto para números de teléfono etíopes, OTP, birrs y céntimos, millones y horas etíopes mediante `amharic_tn.py`.
- 8 voces de estudio curadas a 44,1 kHz y 16 muestras de audio de demostración incluidas en el repositorio.
- Streaming en tiempo real: 0,287 RTF (unas 3,5 veces más rápido que tiempo real con `torch.compile` en una B300 en BF16).
- No se documentan tool calling, capacidades de agente ni visión; el modelo es exclusivamente TTS.

## Casos de uso

- Atención al cliente en amárico: atención telefónica automatizada con síntesis natural y clonación de una voz corporativa concreta, donde el normalizador evita que los números de cuenta o teléfono se lean como millones.
- Anuncios y locuciones de radio o televisión etíope: generación de cuñas con control emocional mediante etiquetas y calidad de estudio a 44,1 kHz, adecuada para emisión.
- Sistemas de megafonía y avisos públicos: lectura correcta de horas etíopes y cifras en birrs en anuncios de transporte, banca o administración, con la expansión automática de `amharic_tn.py`.
- Agentes de voz full-duplex: integración como componente de salida (Mouth) en el proyecto DuplexLoop del autor, aprovechando el RTF de 0,287 para streaming en tiempo real en conversaciones por turnos.
- Audiolibros y contenido educativo bilingüe: narración de materiales en amárico con cláusulas en inglés respetadas tal cual, manteniendo la pronunciación inglesa correcta.
- Clonación de voz para accesibilidad: réplica de la voz de un familiar o locutor a partir de 4-8 segundos de audio para generar mensajes personalizados.
- Doblaje y localización de vídeo: generación de pistas de voz en amárico con control de emoción para contenidos originalmente en inglés, con conmutación de código en términos técnicos.
- Automatización bancaria y de telecomunicaciones: lectura de OTP dígito a dígito y de importes con céntimos en notificaciones de voz entrantes.

## Benchmarks y rendimiento

El autor publica resultados propios comparando v10.0 con v9.0 en el conjunto de estudio (Suite 1, 11 prompts expresivos × 2 voces):

| Modelo | CER amárico ↓ | SIM amárico ↑ | F0 IQR (st) | ΔF0 ↓ | WER/CER inglés ↓ | SIM inglés ↑ |
|---|---|---|---|---|---|---|
| Fish S2-Pro Amharic v9.0 DPO | 2,80 % | 0,8964 | 2,46 | 1,53 | 0,00 % | 0,8306 |
| Fish S2-Pro Amharic v10.0 DPO (este repo) | 2,01 % | 0,9055 | 2,16 | 0,81 | 0,00 % | 0,8062 |

Auditoría de género (Suite 2, 8 voces × 5 emociones, 40 clips): 0/40 cambios de género; amárico (sin susurro) CER 2,26 %, WavLM SIM 0,8992, F0 IQR 2,10 st, ΔF0 0,63 st; inglés (sin susurro) CER/WER 0,19 %, WavLM SIM 0,8774.

Conjunto nativo retenido (Suite 3, 20 prompts sin solapamiento con entrenamiento), resultados citados en la model card: 6,17 % de CER en el paquete nativo difícil (frente a 14,92 % en v9.0, reducción relativa del 59 %), 0,00 % de CER en pares mínimos de geminación (ገና *todavía* frente a *Navidad*, አለ *dijo* frente a *hay*, ዋና *principal* frente a *natación*). La tabla completa de la Suite 3 aparece truncada en la información disponible, por lo que no se reproducen el resto de columnas. No hay benchmarks públicos independientes (MMLU, HumanEval, GSM8K) por tratarse de un modelo TTS.

## Requisitos de hardware

- VRAM estimada: aproximadamente 12 GB en BF16 según el autor (4.561.852.416 parámetros de pesos); con cuantización menor el consumo podría reducirse, aunque el autor no publica variantes cuantizadas ni cifras concretas.
- GPU recomendadas: el autor mide 0,287 RTF con `torch.compile` en 1× B300 en BF16. Para las 12 GB estimadas son suficientes tarjetas como RTX 4090 (24 GB) o RTX 3090 (24 GB); en GPU de 16 GB el margen es ajustado; no hay datos publicados para A100 o H100.
- Cabe en GPU de consumo: sí, en tarjetas de 16 GB o más en BF16, sujeto a confirmación empírica no publicada.
- Opciones de despliegue: no se documentan integraciones explícitas con vLLM, llama.cpp, Ollama o TGI; al ser un checkpoint safetensors de `fishaudio/s2-pro`, la vía natural es el runtime de Fish Audio con soporte de `torch.compile`.
- Latencia y throughput: 0,287 RTF en B300 BF16, es decir, unas 3,5 veces más rápido que tiempo real. Repositorio de 11,0 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fish S2-Pro Amharic v10.0 (este repo) | 4,56 B | no disponible | CER amárico nativo 6,17 %; CER estudio 2,01 %; WER inglés estudio 0,00 % | fish-audio-research-license | Hugging Face, 0 descargas, 0 likes en la fecha de la ficha |
| Fish S2-Pro Amharic v9.0 | no disponible (misma base) | no disponible | CER amárico nativo 14,92 %; CER estudio 2,80 % | no disponible | no disponible |
| fishaudio/s2-pro (modelo base) | no disponible | no disponible | no disponible | licencia Fish Audio | Hugging Face |
| OmniVoice Stage 3b (profesor 24 kHz) | no disponible | no disponible | CER Addis87 1,44 % | no disponible | no disponible |

Las alternativas de la misma categoría (TTS abierto para amárico) no aparecen en la información proporcionada; no se dispone de comparación con modelos como MMS-TTS u otros.

## Limitaciones y advertencias

- Licencia: fish-audio-research-license; por su nombre y su remisión a LICENSE.md, se orienta a investigación. Antes de cualquier uso comercial es imprescindible revisar el texto completo de la licencia, que no se incluye en la información disponible.
- Advertencia de calidad nativa: el propio autor documenta que los jueces MOS occidentales (UTMOS22, UTMOSv2, Audiobox Aesthetics) penalizan -2,1 MOS las voces nativas etíopes; los rankings basados en esos jueces no son fiables para este modelo.
- Riesgo de alucinación acústica y errores de pronunciación fuera de la distribución nativa: los números, la geminación y las horas requieren pasar por `amharic_tn.py`; sin el normalizador el modelo puede leer cifras de forma incorrecta.
- Clonación de voz: solo se documenta con muestras limpias de 4-8 segundos; el bloqueo de género se validó en las 8 voces de estudio, no en hablantes arbitrarios.
- Idiomas: únicamente amárico e inglés; no hay soporte documentado para otras lenguas etíopes (tigriña, oromo) ni para otros idiomas.
- La SIM de hablante en inglés en la Suite 1 baja de 0,8306 en v9.0 a 0,8062 en v10.0, por lo que la mejora en amárico conlleva una ligera pérdida en la similitud de hablante inglesa.
- El modelo se publica como checkpoint fusionado de 11,0 GB sin variantes cuantizadas: el despliegue en hardware pequeño no está documentado.
- En la fecha de la ficha el repositorio tiene 0 descargas y 0 likes, por lo que el soporte de la comunidad es inexistente y la validación externa no disponible.
- Algunos datos (contexto, cuantizaciones, parámetros activos, opciones de despliegue) no están disponibles en la información publicada.

## Enlaces

- [Modelo en Hugging Face: anshulsc/Fish-S2-Pro-Amharic-v10](https://huggingface.co/anshulsc/Fish-S2-Pro-Amharic-v10)
- [Modelo base: fishaudio/s2-pro](https://huggingface.co/fishaudio/s2-pro)
- Licencia: LICENSE.md dentro del repositorio del modelo (enlace no disponible en la información proporcionada)
- Paper "Culturally-Calibrated Speech RL and Stereo Bootstrapping for Low-Resource Full-Duplex Voice Agents": no se incluye enlace en la información proporcionada
- Demos: 16 muestras de audio incluidas en el propio repositorio (sin enlace independiente)
