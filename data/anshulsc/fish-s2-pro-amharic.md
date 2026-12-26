# anshulsc/Fish-S2-Pro-Amharic

## Resumen
Fish S2-Pro Amharic (denominado por el autor "v9.0 Max-Polish RPO-DPO") es un modelo de texto a voz (TTS) expresivo y bilingüe amárico/inglés desarrollado por el usuario anshulsc, obtenido mediante ajuste fino y post-entrenamiento DPO sobre el modelo base `fishaudio/s2-pro` de Fish Audio. El modelo va dirigido a la síntesis de voz de alta calidad en amárico con clonación de voz zero-shot, paralingüística expresiva y cambio de código (code-switching) con inglés, un hueco poco cubierto en TTS comercial.

Se distribuye como un modelo completamente fusionado de 4.561.852.416 parámetros de pesos (repo de 38,4 GB) en dos shards safetensors de 358 tensores con el esquema exacto de `fishaudio/s2-pro`, y genera audio a 44,1 kHz con un códec asociado (`codec.pth`). Su relevancia actual radica en que aplica un pipeline RPO/GRPO + DPO para corregir los problemas típicos del TTS zero-shot en amárico (inestabilidad de timbre, cambios de registro de género y prosodia entrecortada) y reporta métricas verificadas de CER y similitud de voz frente al modelo base.

La licencia es `fish-audio-research-license` (no comercial), por lo que su uso queda restringido a análisis e investigación salvo acuerdo adicional con Fish Audio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `fish_qwen3_omni` (familia Fish S2-Pro; no se detalla la composición interna en la informacion disponible) |
| Parametros totales | 4.561.852.416 (metadatos del Hub) |
| Parametros activos | no disponible (no se declara que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión completa) |
| Idiomas soportados | am (amárico), en (inglés), con cambio de código bilingüe |
| Licencia | fish-audio-research-license (`other`, ver `LICENSE.md`) |
| Formato de pesos | safetensors (`model-00001-of-00002.safetensors`, `model-00002-of-00002.safetensors`) + `codec.pth` |
| Frecuencia de salida | 44,1 kHz (PCM-16 en las voces de referencia) |
| Pipeline | text-to-speech |
| Tamaño del repositorio | 38,4 GB |
| Voces de estudio incluidas | 8 voces curadas con `voices.json` y muestras en `voice_samples/` |
| Modelo base | `fishaudio/s2-pro` |

## Arquitectura y entrenamiento
El modelo parte de `fishaudio/s2-pro` de Fish Audio, una arquitectura de TTS multimodal etiquetada en el Hub como `fish_qwen3_omni`, y se ha ajustado sobre datos propios en amárico. El autor indica que los pesos se han exportado en el esquema exacto de 358 tensores del modelo base, con paridad de recarga verificada (`max_abs_diff = 0.000000`), lo que permite reutilizar el pipeline de inferencia y el códec de Fish S2-Pro.

El post-entrenamiento combina varias fases: un ajuste supervisado inicial, seguido de refuerzo tipo GRPO (en versiones anteriores) y finalmente una fase DPO denominada "Max-Polish RPO-DPO" en v9.0, orientada a reducir la CER, el salto de tono entre enunciados y el arrastre de caudal al hablar. El corpus principal declarado es `anshulsc/Ethio-Duplex-PhoneCalls-15k`, un conjunto de conversaciones telefónicas estéreo de 246,5 h con licencia CC-BY-4.0. No se detalla en la model card el número exacto de tokens, ni la composición interna del dataset de entrenamiento, ni si existieron fases adicionales de RLHF.

Las innovaciones destacadas por el autor son la fijación de registro de género (0 flips de género en 40 clips: 8 voces × 5 emociones), la reducción del salto de tono medio entre enunciados a 0,59 semitonos y un control de paralingüística etiquetada tipo `[soft chuckle]`, `[sigh]` y `[whispering]` con contraste whisper→happy de 3,85×.

## Capacidades
- Síntesis de voz en amárico nativo y en inglés bilingüe, incluyendo cambio de código (code-switching) dentro de una misma frase.
- Clonación de voz zero-shot a partir de referencias de audio, con fijación de registro de género masculino/femenino.
- Control de paralingüística mediante etiquetas: `[soft chuckle]`, `[sigh]`, `[whispering]`, `[happy]` y `[empathetic]`.
- Prosodia conversacional calmada con control de pausas y velocidad (cps).
- Estabilidad de voz en conversaciones de múltiples turnos (5-turno documentado con similitud mínima 0,8432 y ajuste 0,8917).
- Salida de audio a 44,1 kHz con códec propio (`codec.pth`).
- Kit de 8 voces de estudio precalibradas (nivel RMS 0,075 / -22,5 dBFS, F0 verificado) con `voices.json` para selección automatizada.
- Integración en un agente de voz full-duplex (componente "Mouth" del repositorio companion `Ethio-Duplex-S2S-Amharic`).
- No se documentan capacidades de tool calling, razonamiento agéntico ni modelo generativo de texto: es un modelo TTS puro.

## Casos de uso
- Atención al cliente telefónica en amárico: las voces de estudio incluidas (`amh_female_selam`, `amh_female_mekdes`) mantienen tono estable y una cadencia de 8,61 cps durante llamadas largas, con similitud de voz sostenida de 0,84 en 5 turnos.
- Recepción y asistente bilingüe amárico/inglés: la voz `amh_female_selam` obtiene 0,0% WER en inglés y 2,17% CER en amárico, lo que permite llamadas con cambio de código sin degradación apreciable.
- Locución de audiolibros y podcasts: la voz `amh_male_bereket` (barítono 123 Hz, SIM 0,930) ofrece rango emocional amplio con pausas limpias, útil para narración de ficción en amárico.
- Asistente empático o companion conversacional: `amh_female_hanna` tiene un ritmo vivo de 10,5 cps y es la más expresiva en etiquetas `[empathetic]`, `[happy]` y `[whispering]`.
- Telefonía full-duplex dentro del agente `Ethio-Duplex-S2S-Amharic`: el modelo actúa como sintetizador del agente S2S, integrado con un componente de escucha (Ear) y un cerebro 35B-A3B.
- Educación y tutoría formal: `amh_female_mekdes` (SIM 0,920) por su dicción de locución, y `amh_male_yonas` para monotonía técnica en explicaciones paso a paso de código o matemáticas.
- Generación de contenido para creadores de habla amárica sin voz propia: la clonación zero-shot permite reproducir una voz de referencia con fijación de género estable (0/40 flips auditados).
- Anuncios y locución institucional con paralingüística ligera (suspiros, risa suave) en una sola pasada de inferencia sin edición posterior.

## Benchmarks y rendimiento

Resultados declarados por el autor en su benchmark de 5 partes (emoción sostenida, bloqueo de voz, llamada de 5 turnos y bilingüe):

| Modelo | Sust Amh CER ↓ | Whisper CER ↓ | Voice Lock (All / Min) ↑ | Salto de pitch entre utts ↓ | Whisper→Happy RMS ↑ | 5-Turn SimMin / Adj ↑ | 5-Turn dB / PaceStd ↓ | EN / XLing WER ↓ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Base `fishaudio/s2-pro` (zero-shot) | 66,49% | — | 0,8718 / — | — | — | — | — | 0,0% / — |
| Mouth v5 + GRPO v3 (Step 140) | 5,49% | — | 0,8732 / — | 1,20 st | — | 0,7854 / 0,8662 | 0,59 dB / — | 0,0% / 0,0% |
| Mouth v5.6 Clean Best | 3,97% | 10,26% | 0,8660 / 0,8284 | 2,03 st | 2,67× | 0,8099 / 0,8684 | 0,65 dB / 0,65 cps | 0,0% / 0,0% |
| Mouth v6.0 Expressive GRPO | 3,13% | 5,13% | 0,8803 / 0,8362 | 0,66 st | 3,03× | 0,8070 / 0,8644 | 0,60 dB / 0,51 cps | 0,0% / 0,0% |
| Mouth v7.0 Sesame-CSM DPO | 2,68% | 1,28% | 0,8704 / 0,8218 | 0,77 st | 3,15× | 0,8394 / 0,8750 | 0,26 dB / 0,70 cps | 0,0% / 0,0% |
| **Mouth v9.0 Max-Polish DPO (actual)** | **2,39%** | **1,28%** | **0,8851 / 0,8382** | **0,59 st** | **3,85×** | **0,8432 / 0,8917** | **0,33 dB / 0,33 cps** | **0,0% / 0,0%** |

Comparativa con voces de estudio (`Selam` femenino, `Dawit` masculino y referencia masculina ruidosa):

| Modelo + decodificación | SIM medio estudio ↑ | Pausas estudio % | Salto máx. pitch ↓ | SIM ref. ruidosa ↑ | Salto máx. ruidosa ↓ |
|---|---:|---:|---:|---:|---:|
| v5.6 (decodificación 0,50-0,55) | 0,8708 | 20,7% | 11,35 st | 0,8228 | 7,52 st |
| v5.6 (decodificación natural) | 0,8746 | 19,5% | 15,75 st | 0,8459 | 3,89 st |
| v7.0 Sesame-CSM DPO (natural) | 0,8863 | 17,2% | 9,21 st | 0,8743 | 4,13 st |
| **v9.0 Max-Polish DPO (natural)** | **0,8896** | **16,7%** | **4,38 st** | 0,8606 | **3,07 st** |

Auditoría adicional: 0 de 40 flips de género en 8 voces × 5 emociones; 8/8 PASS en comprobación E2E amárico+inglés con SIM amárico 0,880, SIM inglés 0,825 y error máximo de F0 de 1,81 semitonos.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la model card; con 4.561.852.416 parámetros de pesos en safetensors de precisión completa, el repo ocupa 38,4 GB, por lo que el despliegue en GPU requiere al menos un acelerador con capacidad para ese peso más el códec y búferes de audio.
- GPU recomendadas: no disponible; por tamaño de pesos y pipeline TTS de 44,1 kHz, el autor no indica GPU objetivo.
- Compatibilidad con GPU de consumo: no confirmada. Con pesos de ~4,56B en safetensors de precisión completa no cabe en 24 GB sin conversión a formatos compactos; no se han publicado cuantizaciones GGUF ni int8/int4 en la información disponible.
- Opciones de despliegue: no se documentan en la model card integraciones con vLLM, llama.cpp, Ollama ni TGI; el repositorio incluye `codec.pth` y el esquema exacto de `fishaudio/s2-pro`, lo que sugiere usar el pipeline de Fish Audio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas de rendimiento | Disponibilidad |
|---|---|---|---|---|---|
| Fish S2-Pro Amharic (v9.0 Max-Polish DPO) | 4,56B (pesos) | no disponible | fish-audio-research-license | CER sust. amárico 2,39%; SIM estudio 0,8896; 0,0% WER en inglés | HF `anshulsc/Fish-S2-Pro-Amharic` |
| `fishaudio/s2-pro` (base zero-shot) | no disponible | no disponible | licencia Fish Audio | CER sust. amárico 66,49% (base); 0,0% WER EN/XLing | HF `fishaudio/s2-pro` |
| Versión previa Mouth v5.6 Clean Best | mismo esquema de pesos | no disponible | fish-audio-research-license | CER 3,97%; SIM estudio 0,8746; salto pitch 2,03 st | versión anterior en HF |
| Versión previa Mouth v7.0 Sesame-CSM DPO | mismo esquema de pesos | no disponible | fish-audio-research-license | CER 2,68%; SIM estudio 0,8863; 0,26 dB | versión anterior en HF |

## Limitaciones y advertencias
- La licencia `fish-audio-research-license` restringe el uso comercial; antes de producción es obligatorio revisar `LICENSE.md` y negociar con Fish Audio si el escenario lo requiere.
- El modelo es un sintetizador TTS, no un LLM: no hace razonamiento, tool calling ni generación de texto.
- Las métricas son autoconsolidadas por el autor en su propio benchmark; no hay validación por terceros ni comparativas públicas con otros TTS en amárico (MMLU, HumanEval u otros no aplican).
- El WER en inglés de 0,0% corresponde a las pruebas del autor; el modelo no está entrenado para inglés como idioma principal, por lo que la calidad fuera de amárico y del cambio de código puede degradarse.
- El clonado zero-shot y las etiquetas paralingüísticas dependen de la calidad de la referencia de audio; con referencias ruidosas la similitud baja a 0,8606.
- No se publican cuantizaciones ni recetas de despliegue, lo que dificulta el uso en GPU de consumo.
- Riesgo de uso indebido de la clonación de voz: la licencia de investigación no elimina obligaciones éticas ni regulatorias sobre personas clonadas.
- Riesgo de alucinación léxica (sustitución de fonemas o palabras) residual; la CER sustancial en amárico es 2,39%, no cero.
- No se documentan datos de sesgo auditados ni composición demográfica del dataset `Ethio-Duplex-PhoneCalls-15k`; la representatividad dialectal del amárico no está verificada.

## Enlaces
- Hugging Face (modelo): https://huggingface.co/anshulsc/Fish-S2-Pro-Amharic
- Modelo base: https://huggingface.co/fishaudio/s2-pro
- Dataset de entrenamiento: https://huggingface.co/datasets/anshulsc/Ethio-Duplex-PhoneCalls-15k
- Repositorio companion (agente S2S): https://huggingface.co/anshulsc/Ethio-Duplex-S2S-Amharic
- Licencia: `LICENSE.md` en el repositorio del modelo
- Guía de voces: `voice_samples/voices.json` en el repositorio del modelo
