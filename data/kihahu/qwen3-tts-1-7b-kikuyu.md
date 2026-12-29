# kihahu/qwen3-tts-1.7b-kikuyu

## Resumen
`kihahu/qwen3-tts-1.7b-kikuyu` es un modelo de síntesis de voz (text-to-speech) en kikuyu (gĩkũyũ), idioma bantú hablado principalmente en Kenia, desarrollado por Samuel Kihahu. Se trata de un fine-tuning de `Qwen/Qwen3-TTS-12Hz-1.7B-Base` sobre 72,8 horas de audio en kikuyu (48.780 enunciados de 322 hablantes), con capacidad de clonación de voz zero-shot y salida a 24 kHz.

El modelo resuelve la falta de sistemas TTS de calidad y licencia permisiva para lenguas africanas de bajos recursos: frente al baseline oficial de Meta (`facebook/mms-tts-kik`, VITS de 36M y licencia CC-BY-NC-4.0), ofrece mayor fidelidad de pronunciación, normalización determinista de numerales en kikuyu y una licencia Apache-2.0 apta para uso comercial. Incluye un traductor compañero (`kihahu/qwen3-4b-en-kik-mt`) para pipelines EN/SW → kikuyu.

Su relevancia actual radica en que combina un modelo base moderno de 1.700 M de parámetros (1.928.677.440 pesos según metadatos del Hub) con un corpus específico de kikuyu y evaluación reproducible con ASR independiente, algo poco habitual en TTS de lenguas africanas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-TTS (text-to-speech), fine-tuning de `Qwen/Qwen3-TTS-12Hz-1.7B-Base` |
| Parametros totales | 1.928.677.440 (1,7 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/cuantizadas) |
| Idiomas soportados | kikuyu (código `ki`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería `qwen-tts`) |

## Arquitectura y entrenamiento
El modelo parte de `Qwen/Qwen3-TTS-12Hz-1.7B-Base`, un modelo text-to-speech de Qwen con representación de audio a 12 Hz y 1.700 M de parámetros, y se somete a fine-tuning para kikuyu. La salida sintetizada se entrega a 24 kHz y el modelo admite clonación de voz zero-shot (incluida la modalidad `x_vector_only` para evaluación con hablantes no vistos). No se documenta en la información disponible la arquitectura interna exacta del backbone ni si emplea decodificación especulativa u otras optimizaciones de inferencia.

El entrenamiento se realizó sobre 72,8 horas de voz en kikuyu (48.780 enunciados, 322 hablantes) procedentes de los datasets `karanjaxyz/kikuyu-tts-filtered` y `MCAA1-MSU/anv_data_ke`, con datos de origen CC-BY-4.0. El autor publica además un normalizador determinista de numerales en kikuyu (`scripts/kikuyu_numbers.py`) que convierte dígitos como `2026` en formas habladas (*"ngiri igĩrĩ na mĩrongo ĩĩrĩ na ithathatũ"*), y documenta el entrenamiento y los benchmarks en `github.com/kihahu/kikuyu-tts`. No se indica en la información disponible si hubo etapas de RLHF, DPO o preferencia humana.

## Capacidades
- Síntesis de voz en kikuyu a 24 kHz con calidad de estudio declarada en las muestras del autor.
- Clonación de voz zero-shot a partir de audio de referencia (incluye modo `x_vector_only`).
- Normalización determinista de numerales arábigos a kikuyu hablado mediante script auxiliar.
- Lectura de texto conversacional, literario/bíblico, preguntas, numerales y nombres propios.
- Evaluación reproducible con ASR independiente (MMS-1B) y benchmarks publicados en repositorio.
- Traducción complementaria EN/SW → kikuyu con el modelo compañero `kihahu/qwen3-4b-en-kik-mt` (no es parte de este repo).
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada distintos de la referencia de voz.

## Casos de uso
- **Lectura de noticias y boletines en kikuyu**: el modelo convierte texto escrito en audio natural con voces coherentes, útil para radios comunitarias y medios kenianos que necesitan producción de audio sin locutores disponibles.
- **Audiolibros y narración de cuentos**: la capacidad de voz clonada y la calidad de estudio permiten narrar cuentos tradicionales (como los ejemplos *Ngũrũ na Mbũkũ*) manteniendo una voz consistente en horas de audio.
- **Accesibilidad para hablantes de kikuyu**: lectura de textos administrativos, sanitarios o educativos para personas con discapacidad visual o baja alfabetización, con pronunciación correcta de cifras y fechas gracias al normalizador de numerales.
- **Contenido educativo y aprendizaje de idiomas**: generación de materiales de pronunciación para escuelas y aplicaciones de aprendizaje de kikuyu, aprovechando la fidelidad de numerales y nombres propios.
- **Pipelines de traducción y doblaje**: integración con el traductor compañero `qwen3-4b-en-kik-mt` para doblar contenido EN/SW al kikuyu de forma automatizada en vídeo o e-learning.
- **Atención telefónica y avisos automatizados**: mensajes pregrabados dinámicos (recordatorios, avisos agrícolas o de salud) generados bajo demanda en kikuyu con licencia Apache-2.0 que permite uso comercial.
- **Locución publicitaria y promociones**: creación de cuñas con voces masculinas o femeninas consistentes sin necesidad de contratar locutores en cada pieza.

## Benchmarks y rendimiento
Resultados declarados por el autor (no verificados de forma independiente; `verified: false` en el model-index). Evaluación con ASR independiente `facebook/mms-1b-all` (`target_lang="kik"`).

Suite de 12 prompts (`ex-p10 / All`):

| Modelo | Arquitectura | Frecuencia | Licencia | WER ↓ | CER ↓ | EOS Proxy ↑ | Duración media | Ritmo (Ch/s) |
|---|---|---|---|---|---|---|---|---|
| `facebook/mms-tts-kik` (baseline Meta) | VITS (36 M) | 16 kHz | CC-BY-NC-4.0 | 37,47 % | 6,35 % | 100 % | 4,23 s | 12,1 |
| Ours (`checkpoint-step-1000`, ref cruda) | Qwen3-TTS 1,7 B | 24 kHz | Apache-2.0 | 30,32 % | 4,72 % | 100 % | 6,18 s | 8,2 |
| Ours (`checkpoint-step-1000`, ref limpia + numnorm + click-strip) | Qwen3-TTS 1,7 B | 24 kHz | Apache-2.0 | 28,38 % | 6,36 % | 100 % | 3,85 s | 13,7 |

Benchmark ampliado con hablantes no vistos (`N = 200`, 51 hablantes, `x_vector_only`):

| Modelo | WER global ↓ (IC 95 %) | CER global ↓ (IC 95 %) | EOS Proxy ↑ | Similitud de hablante ↑ |
|---|---|---|---|---|
| `Qwen/Qwen3-TTS-12Hz-1.7B-Base` (zero-shot) | 86,82 % [84,3; 89,2] | 28,52 % [27,5; 29,5] | 100,0 % | 0,980 |
| `facebook/mms-tts-kik` (VITS 1 hablante) | 40,62 % [38,2; 43,0] | 8,23 % [7,5; 8,9] | 100,0 % | 0,930 |
| Ours (`v1`, `checkpoint-step-1000`, `x_vector_only`) | 41,05 % [38,2; 44,0] | 8,60 % [7,7; 9,6] | 100,0 % | 0,980 |

Métricas adicionales del model-index: WER round-trip con MMS-1B `28,38`; CER round-trip `6,36`; CER con referencia cruda `4,72`. El autor indica que falta un estudio formal de escucha ITU-T P.800 / MUSHRA.

## Requisitos de hardware
- **VRAM estimada para inferencia**: no disponible en la información proporcionada. Con 1.928.677.440 parámetros en safetensors (float16/bfloat16), el peso bruto ronda ~3,9 GB, más overhead de activaciones, codificador de referencia y buffers de audio; se recomienda GPU con al menos 8-12 GB como orientación general, aunque no hay cifras oficiales del autor.
- **GPU recomendadas**: no disponible de forma explícita; por tamaño, encajan GPUs de 16-24 GB (RTX 4090, A10, L4) y, para lotes grandes, A100/H100.
- **Cabe en consumer GPU**: previsiblemente sí en GPUs de 12-24 GB, aunque el autor no publica requisitos oficiales.
- **Opciones de despliegue**: librería `qwen-tts` (indicada en el Hub); no se documentan conversiones oficiales a vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Frecuencia | Licencia | WER `ex-p10` | CER `ex-p10` | Similitud de hablante | Clonación de voz |
|---|---|---|---|---|---|---|---|
| `kihahu/qwen3-tts-1.7b-kikuyu` | 1,7 B | 24 kHz | Apache-2.0 | 28,38 % | 6,36 % (4,72 % ref cruda) | 0,980 | Sí (zero-shot) |
| `facebook/mms-tts-kik` | 36 M (VITS) | 16 kHz | CC-BY-NC-4.0 | 37,47 % | 6,35 % | 0,930 | No (1 hablante) |
| `Qwen/Qwen3-TTS-12Hz-1.7B-Base` (zero-shot) | 1,7 B | 12 Hz backbone / 24 kHz output | no disponible en la información | 86,82 % (N=200) | 28,52 % (N=200) | 0,980 | Sí |

El modelo mejora claramente al baseline oficial de Meta en WER sobre `ex-p10` (28,38 % frente a 37,47 %) y en similitud de hablante en el benchmark ampliado (0,980 frente a 0,930), pero en el benchmark de hablantes no vistos `N=200` su WER (41,05 %) es ligeramente peor que el de MMS (40,62 %), lo que conviene tener en cuenta. La licencia Apache-2.0 elimina la restricción no comercial de MMS.

## Limitaciones y advertencias
- Evaluación con ASR round-trip y métricas no verificadas (`verified: false`); falta validación formal con escucha humana ITU-T P.800 / MUSHRA.
- En el benchmark `N=200` de hablantes no vistos, el WER (41,05 %) no supera al baseline de Meta (40,62 %) en WER global, aunque sí en similitud de hablante.
- Los datos de entrenamiento son de origen CC-BY-4.0; su uso comercial requiere atribución a los datasets originales (`karanjaxyz/kikuyu-tts-filtered`, `MCAA1-MSU/anv_data_ke`).
- Las muestras de demo de la model card se sintetizaron con referencias de `google/WaxalNLP` (CC-BY-SA-4.0); los pesos son Apache-2.0, pero la reutilización de esos audios debe respetar su licencia.
- Restringido al idioma kikuyu (`ki`); no está documentado su comportamiento en otros idiomas ni la calidad en code-switching inglés/kikuyu.
- No se documentan sesgos de voz, cobertura de acentos/dialectos del kikuyu ni limitaciones de longitud de texto.
- Sin requisitos de hardware oficiales ni variantes cuantizadas publicadas; la latencia en producción no está medida.
- La normalización de numerales depende de un script auxiliar externo (`kikuyu_numbers.py`): sin él, la pronunciación de dígitos puede degradarse.

## Enlaces
- Hugging Face: https://huggingface.co/kihahu/qwen3-tts-1.7b-kikuyu
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base
- Traductor compañero: https://huggingface.co/kihahu/qwen3-4b-en-kik-mt
- Repositorio de código y benchmarks: https://github.com/kihahu/kikuyu-tts
- Preprint (Zenodo): https://zenodo.org/records/25572146
- Perfil GitHub del autor: https://github.com/kihahu
- Baseline Meta: `facebook/mms-tts-kik` (no se proporciona URL directa en la información disponible)
- Datasets: `karanjaxyz/kikuyu-tts-filtered`, `MCAA1-MSU/anv_data_ke` (no se proporcionan URL directas en la información disponible)
