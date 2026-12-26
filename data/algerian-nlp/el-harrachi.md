# algerian-nlp/EL-HARRACHI

## Resumen

EL-HARRACHI (الحراشي) es un modelo de síntesis de voz (text-to-speech) y clonación de voz zero-shot para darija argelina (`arq`), desarrollado por Kamel Touati y el Algerian NLP Collective bajo el identificador `algerian-nlp/EL-HARRACHI`. Se basa en la arquitectura F5-TTS, un Diffusion Transformer (DiT) con flow-matching, y se ha ajustado fino durante 48.574 pasos sobre 69.066 enunciados argelinos filtrados (aproximadamente 399 horas) procedentes de pódcast conversacionales, relatos expresivos y folclore oral.

El modelo parte del checkpoint árabe `IbrahimSalah/Arabic-F5-TTS-v2` (547.500 pasos) y adapta el sistema al dialecto argelino, un registro escasamente cubierto por los sistemas TTS comerciales. Genera audio WAV mono a 24 kHz con un vocoder Vocos y un vocabulario de 2.580 tokens de carácter.

Su relevancia actual reside en que cubre una variante dialectal del árabe con poca oferta abierta: pocos modelos públicos abordan la darija argelina con clonación de voz zero-shot. No obstante, el propio autor advierte de que la evaluación formal de calidad (MOS, inteligibilidad por round-trip ASR y similitud de hablante) aún no se ha realizado, por lo que debe tratarse como un checkpoint de investigación y no como un sistema validado en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | F5-TTS: Diffusion Transformer (DiT) con flow-matching + vocoder Vocos |
| Parametros totales | No disponible de forma explícita (DiT: dim 1.024, depth 22, 18 cabezas, `ff_mult=2`, 8 capas convolucionales; tamaño del repositorio 3,5 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (enunciados de entrenamiento filtrados a 2,0-12,0 s) |
| Tipos de cuantizacion | No disponible (checkpoint `model_last.pt` en precisión de entrenamiento; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | Darija argelina (`arq`); préstamos franceses en alfabeto latino |
| Licencia | Algerian NLP Community Model License 1.0 (`license: other`), con términos upstream aplicables |
| Formato de pesos | PyTorch (`.pt`, `model_last.pt`); vocabulario en `vocab.txt` (2.580 tokens de carácter) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura F5-TTS, un Diffusion Transformer con flow-matching que condiciona la generación de mel-espectrogramas en texto mediante `text_dim=512` y `text_mask_padding=False`. La configuración concreta es dim 1.024, depth 22, 18 cabezas de atención, `ff_mult=2`, 8 capas convolucionales, `pe_attn_head=1` y `text_num_embeds` igual al tamaño del vocabulario (2.580). El frontend de audio usa `n_fft=1024`, `hop_length=256`, `win_length=1024`, 100 canales mel, frecuencia de muestreo objetivo de 24.000 Hz y vocoder de tipo Vocos. La salida es WAV mono a 24 kHz.

El ajuste fino se realizó durante 48.574 pasos sobre 69.066 enunciados retenidos de 77.150 brutos (89,5 % de retención), procedentes de un corpus de voz argelina multidominio (pódcast conversacionales, relatos expresivos y folclore oral), remuestreado al vuelo a 24.000 Hz mono float32 y filtrado a 2,0-12,0 s de duración y 1,0-25,0 caracteres por segundo. Antes del ajuste se eliminaron los contadores de pasos y el estado del optimizador del checkpoint árabe de partida, y se activó gradient checkpointing para encajar en 16 GB de VRAM. El objetivo fue el ajuste completo de todos los parámetros del DiT con flow-matching; no se documenta RLHF, DPO ni etapas de alineación por preferencias.

## Capacidades

- Síntesis de voz (text-to-speech) para darija argelina a 24 kHz mono.
- Clonación de voz zero-shot a partir de un clip de referencia de 5-12 s con transcripción precisa.
- Manejo de code-switching con francés: los préstamos franceses se mantienen en alfabeto latino y se normalizan con el normalizador de texto del autor.
- Ampliación del vocabulario a 2.580 tokens de carácter para cubrir el inventario de la darija escrita.
- Compatible con la librería `f5-tts` (carga en Python y CLI `f5-tts_infer-cli`).
- Punto de partida para ajuste fino de voces argelinas personalizadas.
- No soporta reconocimiento de voz, traducción, visión, ni tool calling: es exclusivamente un modelo TTS.

## Casos de uso

- Narración y audiolibros en darija: el modelo genera locución a 24 kHz con control de timbre mediante el clip de referencia, adecuado para contenido de pódcast, relatos y divulgación en dialecto argelino, donde la oferta TTS abierta es muy limitada.
- Dobaje de vídeo y contenido corto: con clonación zero-shot se puede mantener una voz consistente entre segmentos usando el mismo clip de referencia de 5-12 s, útil para doblar piezas de creadores argelinos.
- Respuesta de asistentes de voz regionales: integrado en un pipeline de ASR y LLM, el TTS puede verbalizar respuestas en darija para asistentes o líneas de atención orientadas a usuarios argelinos.
- Accesibilidad y lectura de textos: conversión de artículos, avisos o comunicados escritos en darija a audio para lectores con discapacidad visual o de baja alfabetización en árabe estándar.
- Prototipado de productos de voz para el norte de África: punto de partida para equipos que necesitan un checkpoint abierto de partir y ajustar a dominios específicos (noticias, educación, atención al cliente) antes de validar calidad con MOS propio.
- Investigación en dialectología y TTS de bajo recurso: base para experimentos de modelado de variantes dialectales argelinas y comparación con sistemas MSA, dado que el checkpoint deriva de un modelo árabe estándar y facilita el estudio de transferencia entre registros.
- Generación de material educativo: locuciones de ejercicios de idioma o contenidos escolares en darija con voces de referencia seleccionadas por el equipo docente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card indica explícitamente que la evaluación formal (MOS, inteligibilidad mediante ASR round-trip y similitud de hablante) no se ha medido, que no existe partición de test reservada ni comparación con líneas base, y que la cifra `0.4950` registrada en los detalles de entrenamiento es una pérdida de un único batch de entrenamiento, no una métrica de evaluación. También aclara que `DZ-Eval`, `DZ-MMLU` y `MADAR` son suites solo de texto y no evalúan síntesis de voz.

## Requisitos de hardware

- El ajuste fino se realizó con gradient checkpointing para encajar en 16 GB de VRAM.
- Para inferencia, el checkpoint `model_last.pt` y el vocoder Vocos requieren pesos en precisión de entrenamiento; el tamaño del repositorio es de 3,5 GB, por lo que se estima un consumo en torno a 4-8 GB de VRAM en GPU, aunque no se publica una cifra exacta de memoria de inferencia.
- Cabe en GPU de consumo con 16 GB o más (por ejemplo, RTX 4080/4090); con 8 GB no hay confirmación publicada.
- Opciones de despliegue: la librería `f5-tts` con su CLI `f5-tts_infer-cli` y carga directa en Python mediante `huggingface_hub`; no se documentan recetas para vLLM, TGI, llama.cpp ni Ollama (al ser un modelo DiT para audio, no aplica GGUF).
- Latencia y throughput: no disponibles. Existe una demo interactiva (Streamlit) para pruebas cualitativas.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto / duración de entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EL-HARRACHI (`algerian-nlp/EL-HARRACHI`) | F5-TTS DiT flow-matching + Vocos | No disponible (repo 3,5 GB) | Enunciados 2,0-12,0 s; salida 24 kHz | Community Model License 1.0 (`other`) | Hugging Face |
| IbrahimSalah/Arabic-F5-TTS-v2 | F5-TTS DiT | No disponible | Árabe estándar (MSA) | No disponible | Hugging Face (checkpoint base de EL-HARRACHI) |
| F5-TTS original (SWivid) | F5-TTS DiT flow-matching + Vocos | No disponible | Multidioma genérico (no darija) | No disponible en la información | Hugging Face |
| XTTS-v2 (Coqui) | No disponible en la información | No disponible | Multilingüe; no cubre darija argelina de forma específica | No disponible en la información | Hugging Face |

No se dispone de cifras de rendimiento comparadas (MOS, similitud de hablante ni WER) para EL-HARRACHI, por lo que la comparativa cuantitativa con alternativas no está disponible. La diferencia principal frente a los sistemas multilingües genéricos es la cobertura específica del dialecto `arq` y el fine-tuning sobre 69.066 enunciados argelinos.

## Limitaciones y advertencias

- Calidad no evaluada: MOS, inteligibilidad por ASR round-trip y similitud de hablante están sin medir; no hay partición de test ni líneas base. No debe asumirse calidad de producción.
- Sesgos, toxicidad y factualidad no evaluados según el autor.
- Solo cubre darija argelina (`arq`); fuera de ese dialecto y de ese idioma no es aplicable.
- El code-switching con francés funciona mejor con palabras francesas en alfabeto latino; la transliteración al árabe degrada el resultado.
- Requiere clip de referencia limpio de 5-12 s a 24.000 Hz mono float32 con transcripción precisa para la clonación.
- Licencia Community Model License 1.0 con términos upstream aplicables: es necesario revisar `LICENSE-MODEL` y las condiciones del checkpoint base antes de uso comercial.
- Uso fuera de alcance: clonar o suplantar voces sin consentimiento explícito, decisiones automatizadas sobre personas, reconocimiento de voz o traducción.
- Además del texto de entrada, el modelo depende de audio de referencia: las salidas no son deterministas si cambia el clip de referencia.
- No hay variantes cuantizadas documentadas; el despliegue en entornos con menos de 16 GB de VRAM no está validado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/algerian-nlp/EL-HARRACHI
- Licencia del modelo: https://huggingface.co/algerian-nlp/EL-HARRACHI/resolve/main/LICENSE-MODEL
- Licencia (vista en el repo): https://huggingface.co/algerian-nlp/EL-HARRACHI/blob/main/LICENSE-MODEL
- Demo interactiva: https://f5tts-algerian-darja-demo.streamlit.app/
- Checkpoint base árabe: https://huggingface.co/IbrahimSalah/Arabic-F5-TTS-v2
