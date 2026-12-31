# duplexSpeech/Fish-S2-Pro-Amharic-v10

## Resumen
Fish S2-Pro Amharic v10.0 es un modelo de texto a voz (TTS) bilingüe amárico-inglés con clonación de voz zero-shot, desarrollado por duplexSpeech como un fine-tune del modelo base `fishaudio/s2-pro` de Fish Audio. Destaca por su calidad nativa en amárico etíope a 44,1 kHz, con especial atención a la geminación consonántica, la normalización de números etíopes (números de teléfono, birr, horas del reloj etíope) y el control expresivo mediante etiquetas de emoción.
El modelo se construyó mediante un pipeline de tres etapas: un profesor RL calibrado culturalmente, destilación Dual-AR con LoRA (r=64 en las 36 capas) y post-entrenamiento RPO-DPO con mejores de 6 muestras. Con 4.561.852.416 parámetros y 358 tensores, el repo ocupa 11,0 GB.
Es relevante porque la mayoría de los modelos TTS de código abierto para amárico suenan robóticos o fallan en la geminación y los números etíopes, y los jueces MOS neuronales occidentales penalizan las grabaciones nativas etíopes en -2,1 MOS según el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `fish_qwen3_omni` (Dual-AR: Slow-AR + Fast-AR de 4 capas con decodificador acústico) |
| Parametros totales | 4.561.852.416 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en BF16 según benchmarks) |
| Idiomas soportados | am (amárico), en (inglés) |
| Licencia | fish-audio-research-license |
| Formato de pesos | safetensors (358 tensores) |

## Arquitectura y entrenamiento
El modelo parte de `fishaudio/s2-pro` y mantiene su arquitectura Dual-AR: un Slow-AR al que se añadió LoRA con rango 64 en las 36 capas, entrenado conjuntamente con el decodificador acústico Fast-AR de 4 capas sin congelar y los embeddings de codebook. El resultado es un checkpoint completamente fusionado y verificado como bit-exacto (`max_abs_diff = 0.000000`).

El entrenamiento siguió tres etapas: (1) un profesor RL de difusión a 24 kHz (OmniVoice Stage 3b, 1,44 % CER en Addis87) alineado con una recompensa de inteligibilidad CTC de amárico verificable y un juez de calidad nativo `Ethio-SQUIM`; (2) destilación Dual-AR del profesor (`v10_sft`) con datos de fonología etíope nativa, geminación, números y cadencia conversacional, junto con replay expresivo e inglés; (3) post-entrenamiento RPO-DPO con pares de mejor-de-6 en prosodia nativa y bilingüe (`v10_dpo`), que redujo el CER nativo de amárico del 14,92 % (v9.0) al 8,91 % (v10_sft) y finalmente al 6,17 %.

## Capacidades
- Síntesis de voz expresiva a 44,1 kHz en amárico etíope e inglés con calidad de estudio.
- Clonación de voz zero-shot a partir de muestras limpias de 4-8 segundos.
- 8 voces de estudio curadas con bloqueo de género verificado (0/40 inversiones de género en 8 voces × 5 emociones).
- Control expresivo y paralingüístico mediante etiquetas: `[warm]`, `[empathetic]`, `[sad]`, `[happy]`, `[angry]`, `[fearful]`, `[whispering]`, `[soft chuckle]`, `[sigh]`.
- Normalizador de texto amárico incluido (`amharic_tn.py`, sin dependencias): números de teléfono etíopes y OTP dígito a dígito, birr con céntimos, horas del reloj etíope y omisión automática de cláusulas en inglés.
- Code-switching amárico-inglés.
- Streaming en tiempo real con RTF de 0,287 (aproximadamente 3,5× más rápido que tiempo real con `torch.compile` en 1× B300 BF16).
- No se menciona soporte de tool calling, agentes ni visión en la información disponible.

## Casos de uso
- Atención al cliente en amárico: el modelo genera respuestas de voz naturales con etiquetas `[empathetic]` o `[warm]` y clona la voz de un agente concreto a partir de 4-8 segundos de audio, lo que resulta adecuado por su CER del 2,01 % en amárico de estudio y su bloqueo de género estable.
- Sistemas de megafonía y noticias broadcast: con normalización de horas etíopes y números birr mediante `amharic_tn.py`, puede leer anuncios de precios, horarios y cifras sin errores de lectura, apoyado en el CER del 6,17 % en el pack nativo retenido.
- Agentes de voz full-duplex en tiempo real: el RTF de 0,287 permite streaming por debajo del tiempo real y encaja en unos 12 GB de VRAM, lo que lo hace viable como boca de un agente conversacional con latencia baja.
- Servicios financieros y telecomunicaciones: lectura de OTP, números de teléfono etíopes y cantidades en birr dígito a dígito, un caso donde la mayoría de TTS fallan al interpretar las cifras como millones.
- Audiolibros y contenido educativo bilingüe: síntesis de material en amárico con inserción de cláusulas en inglés (code-switching) manteniendo los números en inglés cuando la cláusula es inglesa.
- Doblaje y locución expresiva: generación de locuciones con emociones etiquetadas y one-shots humanos (`[soft chuckle]`, `[sigh]`) para publicidad o vídeo, con 8 voces de estudio disponibles.
- Accesibilidad y lectura de pantalla: conversión de texto a voz en amárico para usuarios con discapacidad visual, con clonación de la voz del propio usuario a partir de una muestra corta.

## Benchmarks y rendimiento

Suite 1 — Emociones de estudio y bilingüe (Selam + Dawit, 11 prompts expresivos × 2 voces):

| Modelo | Amh CER ↓ | Amh SIM ↑ | Amh F0 IQR (st) | Amh ΔF0 ↓ | EN WER/CER ↓ | EN SIM ↑ |
|---|---:|---:|---:|---:|---:|---:|
| Fish S2-Pro Amharic v9.0 DPO | 2,80 % | 0,8964 | 2,46 st | 1,53 st | 0,00 % | 0,8306 |
| Fish S2-Pro Amharic v10.0 DPO (este repo) | 2,01 % | 0,9055 | 2,16 st | 0,81 st | 0,00 % | 0,8062 |

Suite 2 — Auditoría de bloqueo de género en 8 voces de estudio × 5 emociones (40 clips, v10.0 DPO):
- Inversiones de género: 0/40
- Amárico (sin susurro): CER = 2,26 %, SIM WavLM = 0,8992, F0 IQR = 2,10 st, ΔF0 = 0,63 st
- Inglés (sin susurro): CER/WER = 0,19 %, SIM WavLM = 0,8774

Suite 3 — Pack retenido de 20 prompts nativos de amárico y code-switching: la model card proporcionada se corta al inicio de la tabla, por lo que solo se dispone del CER agregado de 6,17 % citado en el texto (frente al 14,92 % de v9.0, una reducción relativa del 59 %) y del CER de 0,00 % en pares mínimos de geminación.

## Requisitos de hardware
- VRAM estimada: unos 12 GB en BF16, según el autor.
- GPU recomendadas: el benchmark de velocidad se realizó en 1× B300 BF16; no se especifican otras GPU en la información disponible.
- GPU de consumo: con ~12 GB de VRAM en BF16, encaja en tarjetas de gama alta con 12 GB o más (el autor no confirma modelos concretos de consumo).
- Opciones de despliegue: no disponible (el repo incluye `amharic_tn.py` y pesos safetensors; no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: RTF de 0,287 (aproximadamente 3,5× más rápido que tiempo real con `torch.compile` en 1× B300 BF16).

## Comparativa con modelos similares

| Modelo | Base | Idiomas | CER amárico | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fish S2-Pro Amharic v10.0 | fishaudio/s2-pro | am, en | 2,01 % (estudio), 6,17 % (nativo retenido) | fish-audio-research-license | Hugging Face (duplexSpeech) |
| Fish S2-Pro Amharic v9.0 | fishaudio/s2-pro | am, en | 2,80 % (estudio), 14,92 % (nativo) | fish-audio-research-license | Hugging Face (versión previa del autor) |
| OmniVoice Stage 3b (profesor RL) | no disponible | no disponible | 1,44 % (Addis87) | no disponible | no disponible |
| fishaudio/s2-pro (base) | — | no disponible en la info | no disponible | no disponible en la info | Hugging Face (fishaudio) |

## Limitaciones y advertencias
- La licencia `fish-audio-research-license` es de investigación: el uso comercial puede requerir autorización expresa de Fish Audio; consultar `LICENSE.md` antes de desplegar en producción.
- Solo soporta dos idiomas (amárico e inglés); no hay datos de otros idiomas.
- Las métricas provienen del propio autor y de conjuntos de evaluación propios; no hay una evaluación independiente publicada en la información disponible.
- La model card está truncada en la Suite 3, por lo que faltan los desgloses por categoría (geminación, números, chat/noticias, code-switching, inglés) que se mencionan en el texto.
- Al ser un modelo TTS, existe riesgo de clonación no consentida de voces; el autor no detalla mecanismos de mitigación.
- La normalización de números y horas depende del script externo `amharic_tn.py` incluido en el repo; si no se aplica, el modelo podría leer cifras incorrectamente.
- No se especifican sesgos conocidos ni tasas de alucinación más allá de los CER reportados; en TTS, los errores se manifiestan como prosodia o pronunciación incorrecta, no como texto inventado.

## Enlaces
- Hugging Face: https://huggingface.co/duplexSpeech/Fish-S2-Pro-Amharic-v10
- Modelo base: https://huggingface.co/fishaudio/s2-pro
- Licencia: `LICENSE.md` en el repositorio de Hugging Face
