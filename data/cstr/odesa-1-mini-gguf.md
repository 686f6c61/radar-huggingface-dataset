# cstr/odesa-1-mini-GGUF

## Resumen

Odesa-1 Mini GGUF es la conversión a formato GGUF del modelo de reconocimiento automático del habla (ASR) SperoAI/odesa-1-mini, desarrollado por PatientDesk AI / Spero Voice Lab. Se trata de un fine-tune de Qwen3-ASR-1.7B orientado a transcripción de audio en inglés, con un encoder de audio de 24 capas y un backbone LLM de 28 capas. La conversión la firma el usuario cstr y está pensada para su uso con el runtime CrispASR.

El modelo resuelve la tarea de speech-to-text en inglés con un pipeline estándar de ASR y un total de aproximadamente 2.349 millones de parámetros según los metadatos del Hub. Su relevancia radica en que ofrece una alternativa cuantizada (F16, Q8_0 y Q4_K) de un modelo ASR basado en arquitectura Qwen3-ASR, lo que permite desplegarlo en hardware más modesto manteniendo, según la validación del autor de la conversión, transcripciones idénticas al modelo original en los clips de prueba.

La ficha describe la conversión GGUF publicada en el Hub; los pesos no se reentrenan, solo se castean o cuantizan. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de audio (24 capas) + LLM (28 capas), fine-tune de Qwen3-ASR-1.7B |
| Parametros totales | 2.349.243.536 (aprox. 2,35 mil millones) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F16, Q8_0, Q4_K |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base SperoAI/odesa-1-mini es un fine-tune de Qwen3-ASR-1.7B con un encoder de audio de 24 capas y un LLM de 28 capas. La conversión GGUF mantiene la disposición de pesos del modelo base y se generó con el script `models/convert-qwen3-asr-to-gguf.py`; las variantes Q8_0 y Q4_K se produjeron con `crispasr-quantize` aplicando la receta por defecto de qwen3asr. En la versión Q4_K, el encoder de audio permanece en Q8_0, con `conv_out`, `proj1` y `proj2` en F16 y las capas `attn_v` y `ffn_down` del LLM en Q6_K.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el modelo base. La conversión no reentrena pesos: solo los castea o cuantiza. La validación publicada compara las salidas de CrispASR frente al paquete original `qwen_asr` en fp32 sobre dos clips en inglés (JFK de 11 s y un clip multihablante de 31 s), con coincidencia carácter a carácter en F16, Q8_0 y Q4_K cuando se fuerza el idioma a inglés.

## Capacidades

- Reconocimiento automático del habla (ASR) en inglés, con salida de texto a partir de audio.
- Detección automática de idioma opcional: sin `-l en`, el modelo escribe primero su propia cabecera de idioma.
- Transcripción de audio multihablante (validada en un clip de 31 s con varios hablantes).
- Ejecución mediante el runtime CrispASR con backend `qwen3` o `odesa-1-mini`.
- Cuantización a F16, Q8_0 y Q4_K para reducir huella de memoria.
- No se documentan capacidades de tool calling, agentes, visión ni audio generativo.

## Casos de uso

- Transcripción de reuniones y llamadas: el modelo puede convertir audio multihablante en texto en inglés, como demuestra la validación sobre un clip de 31 s con varios hablantes, lo que lo hace adecuado para actas y notas de reunión.
- Subtitulado y accesibilidad: generación de transcripciones en inglés para vídeos y contenido audiovisual, ejecutables en local con el runtime CrispASR.
- Atención al cliente con voz: integración en pipelines de speech-to-text para transcribir llamadas o mensajes de voz antes de pasarlos a un sistema de análisis o a un LLM.
- Procesamiento por lotes de archivos de audio: la variante Q4_K (1,61 GB) permite transcribir grandes volúmenes de audio en hardware con poca VRAM o incluso en CPU.
- Investigación en ASR: punto de partida cuantizado para reproducir y comparar resultados frente al modelo original en fp32, con métricas de validación publicadas (WER y CER).
- Despliegue en dispositivos con recursos limitados: la cuantización Q4_K reduce el peso a 1,61 GB, lo que facilita ejecutar transcripción en portátiles o equipos sin GPU dedicada.
- Pipelines de voz a texto para asistentes: transcripción previa a un LLM de texto en arquitecturas de asistente conversacional en inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que los números del benchmark upstream (Open ASR Leaderboard, etc.) pertenecen al modelo original medido por sus autores en BF16 y no se han vuelto a medir en esta conversión.

La validación publicada por el autor de la conversión ofrece estas métricas comparativas frente al paquete `qwen_asr` en fp32:

| Metrica | F16 | Q8_0 | Q4_K |
|---|---|---|---|
| WER JFK (auto-detect) | 0,000 | 0,000 | 0,000 |
| CER multihablante (palabras, sin puntuación) | 0,0000 | 0,0000 | 0,0000 |
| cos_min salida del encoder | — | 0,996 | 0,996 |
| cos logits primer paso | — | 0,9998 | 0,989 |

Con `-l en`, las transcripciones de F16, Q8_0 y Q4_K coinciden carácter a carácter con la referencia en ambos clips. Con detección automática, el clip JFK es idéntico en las tres variantes y el clip multihablante es idéntico a nivel de palabras.

## Requisitos de hardware

- VRAM estimada: aproximadamente el tamaño del archivo de pesos más unos cientos de MB para activaciones y KV cache. F16: 4,70 GB; Q8_0: 2,51 GB; Q4_K: 1,61 GB.
- GPU recomendadas: no disponibles en la información proporcionada; con el tamaño indicado, cualquier GPU con al menos 3-6 GB de VRAM debería poder ejecutar las variantes cuantizadas.
- Cabe en GPU de consumo: sí, al menos en las variantes Q8_0 y Q4_K; la F16 requiere aproximadamente 5 GB de VRAM.
- Opciones de despliegue: CrispASR (backend `qwen3` o `odesa-1-mini`), con descarga automática de la variante Q4_K mediante `-m auto`. No se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI para estos archivos GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Odesa-1 Mini GGUF (esta ficha) | 2,35 mil millones | No disponible | Inglés | Apache-2.0 | GGUF |
| SperoAI/odesa-1-mini (base) | 2,35 mil millones | No disponible | Inglés | Apache-2.0 | Safetensors (no disponible en la informacion) |
| Qwen3-ASR-1.7B (modelo del que deriva) | 1,7 mil millones | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo está orientado exclusivamente al inglés; no se documenta soporte multilingüe.
- Riesgo de alucinación y errores de transcripción: aunque la validación muestra WER y CER nulos en los clips de prueba, no hay datos sobre su comportamiento en audio ruidoso, acentos no estándar o dominios especializados.
- La detección automática de idioma puede introducir diferencias menores de puntuación respecto a forzar el idioma con `-l en`.
- Las cuantizaciones Q8_0 y Q4_K no cumplen los umbrales de la etapa F16 (cos_min 0,999); su cos_min más bajo en la salida del encoder es 0,996.
- Los pesos son conversiones sin reentrenar; cualquier limitación del modelo base SperoAI/odesa-1-mini se hereda.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y de Qwen3-ASR-1.7B.
- No se documentan requisitos de contexto, ventana de audio máxima ni latencia en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/cstr/odesa-1-mini-GGUF
- Modelo base: https://huggingface.co/SperoAI/odesa-1-mini
- Runtime CrispASR: https://github.com/CrispStrobe/CrispASR
- Ejecución de validación (GitHub Actions): https://github.com/CrispStrobe/CrispASR/actions/runs/49468541902
