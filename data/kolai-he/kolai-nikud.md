# kolai-he/KolAI-Nikud

## Resumen

KolAI-Nikud (nombre interno HebNikud v10c) es un modelo abierto de grapheme-to-phoneme (G2P) para hebreo que genera nikud (diacríticos vocálicos) y acento léxico. Lo desarrolla kolai-he y se distribuye en formato ONNX bajo licencia Apache-2.0. Resuelve un problema específico del procesado de texto hebreo: el hebreo escrito habitualmente omite las vocales, por lo que un sistema TTS necesita reconstruirlas antes de sintetizar voz. El modelo actúa como fonemizador previo a la síntesis.

Se trata de un modelo de pesos abiertos derivado de `notmax123/RenikudPlus` mediante fine-tuning por etapas, con un formato ONNX de cuatro entradas (`input_ids`, `attention_mask`, `speaker`, `target_speaker`) que lo hace intercambiable con RenikudPlus y con `showf/hebnikud-v9`. En producción alimenta la voz hebrea de ICALL y el stack público HebVoice. Su relevancia radica en que ofrece calidad cercana a modelos propietarios en MILIM-Bench (73,08 % exacto) con despliegue local en GPU o CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ONNX de tipo transformer, derivado de RenikudPlus; 404 tensores) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 (weight-only) e INT8 (dinamica) |
| Idiomas soportados | hebreo (he) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`kolai-nikud-v10c-fp16.onnx` ~619 MB; `kolai-nikud-v10c-int8.onnx` ~312 MB) |

## Arquitectura y entrenamiento

La arquitectura concreta no se detalla en la información disponible; el modelo se distribuye como grafo ONNX con 404 tensores y cuatro entradas (`input_ids`, `attention_mask`, `speaker`, `target_speaker`), compatible con el wrapper `renikud_onnx.py`. Parte de los pesos de `notmax123/RenikudPlus` y se somete a un fine-tuning en varias etapas: una etapa sobre texto público hebreo, una etapa corta con datos de telefonía y homógrafos (con pérdida duplicada en homógrafos) y una pasada final sobre frases públicas con homógrafos multi-palabra. Las etapas previas de la línea incluyeron promediado de checkpoints (weight soups, con mezcla de RenikudPlus); la etapa final es un único checkpoint seleccionado mediante una regla definida antes de las mediciones.

Los datos de entrenamiento combinan texto público hebreo (Sefaria, Wikipedia, corpus de hebreo hablado público, texto web HeDC4 y frases de homógrafos originales) con frases privadas de telefonía escritas para un sistema IVR, que no se publican. Todas las frases de benchmark se excluyen del entrenamiento mediante filtro de coincidencia exacta y de casi-duplicados por Jaccard. No se menciona RLHF ni DPO.

## Capacidades

- Generación de nikud (diacríticos vocálicos) y acento léxico sobre texto hebreo sin vocalizar.
- Fonemización (G2P) lista para alimentar pipelines de text-to-speech.
- Resolución de homógrafos en contexto (por ejemplo, distinguir sentidos de una misma palabra escrita).
- Manejo de texto multi-palabra y frases con varios homógrafos.
- Inferencia local en ONNX Runtime con ejecución en CUDA (GPU) o CPU.
- No dispone de tool calling, capacidades de agente, visión ni audio.

## Casos de uso

- Síntesis de voz hebrea (TTS): el modelo se sitúa como paso previo al sintetizador para reconstruir vocales y acento antes de generar audio; es el uso principal en producción (voz hebrea de ICALL y stack HebVoice).
- Sistemas de atención telefónica (IVR): el modelo se entrenó con frases de telefonía y reduce el WER en ese dominio (9,22 % frente a 12,45 % de v9 y 18,16 % de RenikudPlus), lo que lo hace adecuado para menús, números e instrucciones leídas por voz.
- Lectura accesible de textos hebreos: permite vocalizar textos sin nikud para usuarios con dificultades lectoras o para aprendizaje del idioma, generando la vocalización antes de la lectura por voz.
- Doblaje y locución automatizada: integrado en un pipeline TTS para producir narración en hebreo con pronunciación correcta de homógrafos frecuentes.
- Procesado de textos religiosos y legales (halakha): el modelo muestra buen rendimiento en el holdout de halakha, útil para lectura vocalizada de textos de Sefaria.
- Despliegue en entornos con recursos limitados: la variante INT8 (~312 MB) permite fonemizar en CPU, adecuada para servidores sin GPU o dispositivos embebidos.
- Reemplazo directo de RenikudPlus o hebnikud-v9: al compartir el formato ONNX de cuatro entradas, se puede sustituir el modelo en un pipeline existente sin cambiar el código de integración.

## Benchmarks y rendimiento

Evaluación con el mismo runtime (`renikud_onnx.py`, ONNX FP16 en CUDA) y los mismos scorers para todas las filas (RenikudPlus y v9 medidos en RTX 3090; v10c en RTX 4090).

| Modelo | MILIM-Bench exact (1.653) ↑ | held-out PER / WER (250) ↓ | Telephony + halakha holdout (200) WER ↓ | Ear-trap homographs (48) WER ↓ | Critical phrases (10) ↑ |
|---|---:|---:|---:|---:|---:|
| `notmax123/RenikudPlus` | 71,63 % | 2,14 / 10,20 | 18,16 % | 12,92 % | 3 / 10 |
| `showf/hebnikud-v9` | 73,38 % | 2,09 / 9,97 | 12,45 % | 7,43 % | 10 / 10 |
| **KolAI-Nikud (v10c) FP16** | **73,08 %** | 2,19 / 10,51 | **9,22 %** | **4,42 %** | 9 / 10 |
| KolAI-Nikud (v10c) INT8 | 73,08 % | 2,25 / 10,63 | 9,10 % | 4,60 % | 9 / 10 |

En MILIM-Bench, con el re-ranking de las 12 columnas publicadas en `renikud/MILIM-Bench` usando la lógica oficial de `src/evaluate.py`, KolAI-Nikud (73,14 % en CPU, 73,08 % en CUDA) ocupa la 6.ª posición de 13. Por encima quedan `gemini-4-neon` (80,34 %), `gemini-4-argon` (77,31 %), `claude-fable-5.2` (76,65 %), `gemini-4-hydrogen` (76,53 %) y `conikud (preview)` (73,93 %). Por debajo quedan `gemini-3.1-pro` (72,05 %), `gpt-6-astra-medium` (71,20 %), `claude-fable-5-medium` (68,18 %), `gemini-3.7-flash-high-thinking` (66,42 %), `claude-opus-5-medium` (65,15 %), `renikud` (54,51 %) y `phonikud` (43,32 %).

Paridad FP16 frente a PyTorch: 2 frases distintas de 2.161 (ninguna entre las 10 frases críticas). INT8 es una opción para CPU, ligeramente menos precisa que FP16.

## Requisitos de hardware

- VRAM estimada: ~619 MB de pesos en FP16 (más overhead de runtime ONNX); ~312 MB en INT8.
- GPU recomendadas: cualquier GPU con soporte CUDA para `CUDAExecutionProvider`; el autor reporta ~9 ms por frase en RTX 4090.
- Cabe en GPU de consumo: sí, en cualquier GPU NVIDIA con CUDA (el modelo ocupa menos de 1 GB en FP16).
- Opciones de despliegue: ONNX Runtime con `CUDAExecutionProvider` (recomendado) o CPU; wrapper de referencia `renikud_onnx.py`; integración con BlueTTS y el servidor HebVoice.
- Latencia y throughput: ~9 ms por frase en FP16 sobre RTX 4090 (según el autor); no se publican cifras de throughput para CPU ni para INT8.

## Comparativa con modelos similares

| Modelo | Tipo | MILIM-Bench exact | Telephony/halakha WER | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| KolAI-Nikud (v10c) | G2P hebreo ONNX | 73,08 % | 9,22 % | Apache-2.0 | Pesos abiertos en HF |
| `showf/hebnikud-v9` | G2P hebreo ONNX | 73,38 % | 12,45 % | no disponible | Pesos abiertos en HF |
| `notmax123/RenikudPlus` | G2P hebreo ONNX | 71,63 % | 18,16 % | no disponible | Pesos abiertos en HF |
| `conikud (preview)` | G2P hebreo | 73,93 % | no disponible | no disponible | no disponible |
| `renikud` | G2P hebreo | 54,51 % | no disponible | no disponible | no disponible |
| `phonikud` | G2P hebreo | 43,32 % | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Una frase crítica deliberadamente ambigua (`ספר` leído como "barbero" en lugar de "libro" cuando ambos sentidos aparecen en la misma frase) sigue siendo incorrecta (9/10 en frases críticas).
- El conjunto held-out de frases generales empeora ligeramente respecto a v9 (10,51 % frente a 9,97 % WER): es un compromiso real, no oculto.
- Los conjuntos de evaluación de telefonía/halakha y ear-trap son privados y no se publican, por lo que no son reproducibles externamente.
- Los datos privados de telefonía usados en el entrenamiento no se liberan, lo que impide reproducir el entrenamiento completo.
- Solo soporta hebreo; no hay capacidades multilingües.
- La variante INT8 es ligeramente menos precisa que FP16.
- No se detallan sesgos conocidos ni riesgos de alucinación en la información disponible; al ser un modelo G2P, el riesgo principal es la vocalización incorrecta de homógrafos ambiguos.
- La licencia Apache-2.0 permite uso comercial de pesos y wrapper.

## Enlaces

- Hugging Face: https://huggingface.co/kolai-he/KolAI-Nikud
- Repositorio y evaluación: https://github.com/kolai-he/KolAI-Nikud
- Resultados MILIM-Bench re-rankeados: https://github.com/kolai-he/KolAI-Nikud/blob/main/results/milim/milim_all_columns_rescored.txt
- Modelo base: https://huggingface.co/notmax123/RenikudPlus
- Modelo precedente: https://huggingface.co/showf/hebnikud-v9
- HebVoice (stack TTS): https://github.com/showf68/hebvoice
- KolAI-STT: https://huggingface.co/kolai-he/KolAI-STT
- KolAI-Voice: https://huggingface.co/kolai-he/KolAI-Voice
- Portal del stack: https://showf68.github.io/
