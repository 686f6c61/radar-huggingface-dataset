# injaneity/cohere-transcribe-2.0-sg

## Resumen

cohere-transcribe-2.0-sg es un ajuste fino (fine-tune) del modelo de reconocimiento automático del habla CohereLabs/cohere-transcribe-2.0, desarrollado por el usuario injaneity. Está especializado en inglés de Singapur, singlish y cambio de código (code-switching) multilingüe entre inglés, mandarín, malayo y tamil. El modelo parte de una base de 2.147 millones de parámetros (aproximadamente 2B) bajo licencia Apache 2.0 y se distribuye en formato safetensors BF16 con un tamaño de repositorio de 4,3 GB.

El problema que aborda es la baja precisión de los sistemas ASR genéricos ante el habla real de Singapur: entidades locales, préstamos lingüísticos, cambio de código intra-frase y acentos diversos. Según la model card, sobre un benchmark congelado de 582 clips y 8 particiones, el modelo alcanza un MER verbatim global del 16,42 % (16,37 % con léxico de entidades) y un MER híbrido del 15,61 %, superando al modelo MERaLiON-2-10B-ASR (16,73 % verbatim / 16,43 % híbrido) con cinco veces menos parámetros.

Es relevante ahora porque demuestra que un ajuste fino bien auditado sobre un modelo base abierto de 2B puede igualar o superar a alternativas de 10B en un dominio lingüístico concreto, manteniendo las capacidades nativas del modelo base: modos clean y verbatim, detección automática de idioma y marcas de tiempo a nivel de palabra.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base CohereLabs/cohere-transcribe-2.0, pipeline automatic-speech-recognition) |
| Parametros totales | 2.147.268.983 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | en, zh, ms, ta (con cambio de código entre ellos) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16, model.safetensors de 4,0 GiB) |

## Arquitectura y entrenamiento

La arquitectura concreta no se detalla en la información disponible; el modelo se presenta como un fine-tune del modelo base CohereLabs/cohere-transcribe-2.0, cargable mediante AutoModelForSpeechSeq2Seq y AutoProcessor de la librería transformers, con un tokenizador de alineación específico (alignment_tokenizer) para marcas de tiempo a nivel de palabra. El pipeline es automatic-speech-recognition y el modelo base pertenece a la familia cohere_asr_v2.

El entrenamiento se realizó sobre 76.927 registros auditados del corpus IMDA NSC (Multitask-National-Speech-Corpus-v1), con una partición declarada de cero solapamiento con el conjunto de evaluación: 45.000 registros de la parte 2 con diversidad de entidades, 10.000 de la parte 3, 9.600 de la parte 4, 5.000 de la parte 6, 2.000 de la parte 1 y 1.000 de la parte 5. Se añadieron 4.004 recortes de frases en-zh de menos de 4 segundos forzadamente alineados de ASR-PART4-Train, 3.200 anclas de autodestilación con puntuación en modo clean del modelo base 2B (con doble peso en la etapa final) y 300 anclas de silencio EOS. Cada clip de entrenamiento fue auditado contra los 582 clips de evaluación mediante comparación a 16 kHz. No se mencionan etapas de RLHF o DPO.

## Capacidades

- Transcripción de voz a texto en inglés de Singapur, singlish y habla multilingüe con cambio de código entre inglés, mandarín, malayo y tamil.
- Dos modos de transcripción nativos: clean (con puntuación) y verbatim (transcripción literal).
- Detección automática de idioma cuando se invoca con language=None.
- Marcas de tiempo a nivel de palabra mediante el tokenizador de alineación incluido.
- Decodificación por haces (beam search) con parámetros de control como num_beams, max_new_tokens y no_repeat_ngram_size.
- Reranking opcional de N-best sin LLM mediante un léxico de entidades de Singapur (sg_gazetteer.json, 68.161 entradas) con un coste declarado de aproximadamente 1,7 ms por clip.
- Guardia de 8-gramas ciega incluida en el paquete cohere-transcribe-sg para reducir repeticiones.
- Integración directa con transformers y con el paquete propio SingaporeTranscriber.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción de pódcasts y medios de Singapur: el modelo mantiene el modo clean con puntuación y marcas de tiempo, lo que permite generar subtítulos y transcripciones editables de contenido real; en la partición sg_real_media obtiene un MER verbatim del 31,31 %, mejor que el modelo base (28,16 % en clean) y que MERaLiON-2-10B (31,89 %).
- Subtitulado de vídeo en YouTube y redes: con 92 clips reales de medios de Singapur evaluados y un MER híbrido del 15,61 % global, es adecuado para pipelines de subtitulado automático que requieran manejar singlish y préstamos del mandarín y el malayo.
- Atención al cliente y centros de contacto: la detección automática de idioma y el cambio de código permiten transcribir conversaciones donde el cliente alterna inglés, mandarín y malayo dentro de la misma frase, algo frecuente en el mercado singapurense.
- Actas y notas de reuniones multilingües: el modo verbatim captura el habla literal, útil para documentación legal o auditoría interna donde la fidelidad textual prima sobre la legibilidad.
- Investigación lingüística y sociolingüística: el modelo facilita el análisis de fenómenos de code-switching y partículas del singlish, con marcas de tiempo por palabra que permiten alinear el texto con el audio para estudios de corpus.
- Despliegue en entornos con recursos limitados: con 2B parámetros en BF16 (4,0 GB) y un hermano de 450M (cohere-transcribe-2.0-nano-sg), puede ejecutarse en infraestructura modesta frente a alternativas de 10B, manteniendo un MER competitivo.
- Procesamiento de audio ruidoso: en la partición sg_noisy_5db (50 clips con ruido a 5 dB) obtiene un MER del 8,08 %, frente al 17,41 % del modelo base, lo que lo hace apto para grabaciones de campo o entornos con ruido de fondo.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el benchmark congelado de 582 clips y 8 particiones (MER %, menor es mejor; decodificación ciega a 3 haces, no_repeat_ngram_size=8, max_new_tokens=1024):

| Particion (n) | Cohere 2B base | 2B SG | 2B SG + Method A | MERaLiON-2-10B |
|---|---:|---:|---:|---:|
| sg_read_phonetic (100) | 4,98 | 4,27 | 4,27 | 3,63 |
| sg_local_entities (100) | 32,86 | 7,71 | 7,35 | 4,27 |
| sg_conversational (60) | 21,63 | 17,64 | 17,64 | 18,85 |
| sg_code_switching (60) | 32,94 | 21,91 | 21,86 | 23,68 |
| ↳ Mandarin (22) | 33,22 | 15,19 | 15,19 | 19,04 |
| ↳ Malayo / proxy hokkien (30) | no disponible | 23,91 | 23,91 | 24,68 |
| ↳ Tamil (8) | no disponible | 35,31 | 34,82 | 34,49 |
| sg_noisy_5db (50) | 17,41 | 8,08 | 8,08 | 6,46 |
| seame_sg_cs (60) | 34,39 | 25,41 | 25,41 | 25,41 |
| ↳ SEAME <4s (25) | 40,64 | 20,09 | 20,09 | 21,00 |
| sg_real_media (92, verbatim) | 28,16 | 31,31 | 31,31 | 31,89 |
| edacc_anchor (60) | 15,30 | 15,00 | 15,07 | 19,67 |
| NSC-4 Macro MER | 23,10 | 12,88 | 12,78 | 12,61 |
| All-8 Verbatim MER | 23,46 | 16,42 | 16,37 | 16,73 |
| All-8 Hybrid MER | no disponible | 15,61 | 15,56 | 16,43 |
| Clean-4 Real SG Media | 11,46 | 12,05 | 12,05 | 16,88 |
| Tasa de alucinacion (582 clips) | 0,69 % | 0,17 % | 0,17 % | 0,52 % |

La comparación pareada frente a MERaLiON-2-10B en el MER híbrido presenta un intervalo de confianza del 95 % de [−1,48, −0,12] con p < 0,05.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,3 GB en BF16 para los pesos (4,0 GiB de safetensors), más memoria para activaciones y caché; se recomienda al menos 8 GB de VRAM para inferencia cómoda.
- GPU recomendadas: A100, H100 o L40S para despliegues de producción; RTX 4090, RTX 3090 o RTX 4080 para desarrollo y pruebas.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM en BF16; con cuantización adicional (no documentada) podría reducirse más.
- Opciones de despliegue: transformers con AutoModelForSpeechSeq2Seq y AutoProcessor; el paquete propio cohere-transcribe-sg (SingaporeTranscriber); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se indica un coste de aproximadamente 1,7 ms por clip al usar el léxico de entidades opcional.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-8 Verbatim MER | All-8 Hybrid MER | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| cohere-transcribe-2.0-sg | 2,147B | no disponible | 16,42 % | 15,61 % | Apache 2.0 | Hugging Face |
| CohereLabs/cohere-transcribe-2.0 (base) | 2B | no disponible | 23,46 % | no disponible | Apache 2.0 | Hugging Face |
| MERaLiON-2-10B-ASR | 10B | no disponible | 16,73 % | 16,43 % | no comercial | Hugging Face |
| cohere-transcribe-2.0-nano-sg | 450M | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |

El fine-tune supera al modelo base en todas las particiones salvo sg_real_media, donde el base obtiene 28,16 % frente a 31,31 %, y reduce la tasa de alucinación del 0,69 % al 0,17 %. Frente a MERaLiON-2-10B, gana en la mayoría de particiones con cinco veces menos parámetros, aunque pierde en sg_read_phonetic, sg_local_entities, sg_noisy_5db y Tamil.

## Limitaciones y advertencias

- El modelo está especializado en el contexto de Singapur; su rendimiento fuera de ese dominio lingüístico no está documentado y probablemente sea inferior al de modelos ASR generalistas.
- El tamil presenta un MER elevado (35,31 % verbatim, 34,82 % con léxico), ligeramente peor que MERaLiON-2-10B (34,49 %), por lo que no es fiable para producción en ese idioma.
- En sg_real_media el fine-tune empeora respecto al modelo base (31,31 % frente a 28,16 %), lo que sugiere una posible regresión en medios reales no cubiertos por el entrenamiento.
- La tasa de alucinación, aunque baja (0,17 %), no es nula; en producciones críticas conviene aplicar validación posterior.
- No se documentan sesgos específicos, pero al entrenarse sobre un corpus de Singapur puede heredar sesgos demográficos y de acento de dicho corpus.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los datasets de origen pueden tener condiciones adicionales que conviene revisar.
- El rendimiento declarado depende de una configuración de decodificación concreta (3 haces, no_repeat_ngram_size=8, max_new_tokens=1024); otras configuraciones pueden dar resultados distintos.
- No se dispone de información sobre longitud máxima de audio soportada, contexto ni cuantizaciones validadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/injaneity/cohere-transcribe-2.0-sg
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Hermano de 450M: https://huggingface.co/injaneity/cohere-transcribe-2.0-nano-sg
- Codigo, CLI y suite de evaluacion: https://github.com/injaneity/cohere-transcribe-2-sg
- Modelo comparable MERaLiON-2-10B-ASR: https://huggingface.co/MERaLiON/MERaLiON-2-10B-ASR
- Dataset de entrenamiento: https://huggingface.co/datasets/MERaLiON/Multitask-National-Speech-Corpus-v1
