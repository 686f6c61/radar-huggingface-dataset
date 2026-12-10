# ianblenke/qwen4-35b-a3b-ultravox-0.6

## Resumen

qwen4-35b-a3b-ultravox-0.6 es un adaptador de audio (projector) para el modelo de lenguaje Qwen4-35B-A3B, desarrollado por ianblenke siguiendo el diseno Ultravox v0.6 de Fixie AI. No es un modelo completo: se libera unicamente un projector de 46,1 millones de parametros que conecta un encoder de audio congelado (openai/whisper-large-v3-turbo) con el LLM base congelado. El objetivo es dotar a Qwen4-35B-A3B de capacidad de comprension de audio (reconocimiento de voz y tareas de transcripcion) sin reentrenar ni el encoder ni el modelo de lenguaje.

El repositorio incluye el projector en safetensors (bf16, 92 MB) y una conversion a GGUF (1,4 GB) que empaqueta el projector junto con el encoder Whisper para su uso en llama.cpp. El modelo base Qwen4-35B-A3B es un transformer MoE de 35 mil millones de parametros totales, aunque los pesos del LLM y del encoder no se distribuyen en este repositorio: el usuario debe descargarlos por separado.

La relevancia de esta ficha es doble: por un lado, demuestra el flujo de trabajo para anadir modalidad de audio a un LLM moderno mediante adaptadores ligeros; por otro, documenta con detalle los problemas practicos de integrar Ultravox en llama.cpp (parches necesarios, gestion del padding, conflicto de plantillas de chat) y las limitaciones reales del adaptador, con tasas de error de palabra medidas sobre LibriSpeech y Common Voice 17.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador Ultravox v0.6 (frame stacking, dos capas lineales con SwiGLU) sobre LLM Qwen4-35B-A3B (MoE) y encoder Whisper-large-v3-turbo congelado |
| Parametros totales | 683.118.592 (safetensors del repo, incluye projector y pesos auxiliares); projector entrenado: 46,1 M |
| Parametros activos | no disponible (el LLM base Qwen4-35B-A3B es MoE, pero no se distribuye en este repo) |
| Longitud de contexto | no disponible (depende del LLM base; el encoder de audio procesa ventanas de 30 s) |
| Tipos de cuantizacion | bf16 (safetensors); f16 (GGUF del projector + encoder); el LLM base admite IQ4_XS segun los resultados reportados |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (projector.safetensors) y GGUF (mmproj-...-f16.gguf) |

## Arquitectura y entrenamiento

El adaptador sigue el diseno Ultravox v0.6: el encoder Whisper-large-v3-turbo (congelado) extrae embeddings del audio, se aplica frame stacking (agrupacion de frames) y el resultado pasa por dos capas lineales con activacion SwiGLU que proyectan al espacio de embeddings del LLM Qwen4-35B-A3B (tambien congelado). Solo se entrena el projector. La salida del projector se multiplico por 0,0133 durante el entrenamiento y ese factor ya esta incorporado en `linear_2.weight`, de modo que en inferencia no se necesita codigo adicional. La longitud de salida del projector es de aproximadamente 3,6 posiciones, comparable al tamano de las entradas de imagen nativas de Qwen4, en lugar de las ~290 posiciones que producia el diseno inicial.

El entrenamiento se realizo en una unica RTX PRO 6000 (Colab G4), con batch de 8 y destilacion KL contra el modelo de texto (receta estandar de Ultravox), en 51.500 pasos repartidos en cinco etapas. La etapa 1 (37.500 pasos, LibriSpeech clean+other y Common Voice 17 ingles, lr 2e-3 coseno, prompt de razonamiento por defecto) se estanco con loss ~0,44 y WER superior al 100%, porque el modelo respondia o comentaba en lugar de repetir. La etapa 2 (2.000 pasos) anadio tareas de transcripcion, desactivo el razonamiento y aplico la escala de salida 0,0133, lo que redujo el WER de 199% a 7% en 96 clips. Las etapas 3 a 5 fueron tres segmentos de 4.000 pasos con lr 3e-4 y nuevas mezclas de datos. No funcionaron: un LoRA sobre el modelo de texto, un LoRA sobre el encoder Whisper ni reiniciar desde cero con projector en float32.

## Capacidades

- Reconocimiento de voz en ingles: transcripcion de audio a texto mediante instruccion de repeticion ("repeat the following text"), con WER medido sobre LibriSpeech y Common Voice.
- Comprension de audio integrada en un LLM: al conectar con Qwen4-35B-A3B, el modelo puede razonar sobre el contenido transcrito, no solo transcribir.
- Soporte de plantilla de chat con control de razonamiento: `apply_chat_template(..., reasoning_effort="off")` en transformers y `chat_template_kwargs: {"enable_thinking": false}` en llama.cpp.
- Inferencia en llama.cpp: el GGUF incluye projector y encoder Whisper, con tipo de projector `ultravox`.
- No incluye torre de vision ni capacidades multimodales adicionales.
- Capacidades de tool calling, agentes o multilingues: no disponibles en este adaptador (dependen del LLM base y no se documentan aqui).

## Casos de uso

- Transcripcion de voz a texto en ingles para audiolibros y corpus de lectura: el adaptador alcanza 3,14% de WER en LibriSpeech clean con el LLM en IQ4_XS y llama.cpp, lo que lo hace adecuado para digitalizar grabaciones de lectura clara.
- Pipeline de subtitulado de contenido educativo o podcasts en ingles: con 4,97% de WER en test-clean (bf16, transformers) y 11,24% en test-other, sirve para generar subtitulos con revision humana posterior.
- Prototipado de asistentes de voz sobre Qwen4: al integrarse en el mismo LLM que procesa el texto, permite construir un asistente que recibe audio y responde con razonamiento en un solo modelo.
- Evaluacion de adaptadores Ultravox en llama.cpp: el repo documenta dos parches necesarios (padding no potencia de dos y recorte de padding de audio), utiles para equipos que integren modelos Ultravox con encoder Whisper-large.
- Investigacion sobre destilacion KL para adaptadores de audio: la receta de cinco etapas, con `loss.csv` y `wer.md`, sirve como referencia reproducible para entrenar projectors sobre LLMs congelados.
- Generacion de datasets de voz etiquetados: transcripcion masiva de clips de LibriSpeech o corpus similares de habla leida en ingles para construir pares audio-texto.
- No recomendado para audio conversacional, telefonico o con microfonos variados: en Common Voice 17 el WER bruto es 28,79%, por lo que no es apto para atencion al cliente ni transcripcion de reuniones.

## Benchmarks y rendimiento

WER de una peticion "repeat the following text", decodificacion greedy, respuestas en bruto puntuadas (minusculas, letras, digitos y apostrofes), razonamiento desactivado. Primeros 100 clips de validacion de cada subconjunto de LibriSpeech:

| Ruta | clean (2.038 palabras) | other (1.820 palabras) |
|---|---|---|
| Qwen4-35B-A3B IQ4_XS GGUF, llama.cpp CPU, ambos parches | 3,14% | 5,38% |
| bf16, transformers | 3,43% | 6,54% |
| (comparacion) qwen3.8-27b-ultravox-0.6, llama.cpp | 3,97% | 8,35% |

Conjuntos de test retenidos, bf16 transformers:

| Conjunto | Clips | Palabras | WER | WER con errores topados por clip | Clips exactos | Respuestas que se alargan o rechazan |
|---|---|---|---|---|---|---|
| LibriSpeech test-clean | 2.611 | 51.902 | 4,97% | 3,83% | 1.611 | 20 |
| LibriSpeech test-other | 2.932 | 51.736 | 11,24% | 8,38% | 1.205 | 48 |
| Common Voice 17 English test (primeros 1.000) | 1.000 | 9.217 | 28,79% | 17,21% | 474 | 35 |

Con el normalizador de texto ingles de Whisper, test-clean es 4,66% y test-other 10,97%. Sin las respuestas que se alargan, test-clean baja a 3,58% y test-other a 7,75%; cerca del 30% de los errores provienen de rechazos del modelo base ante frases que suenan confrontacionales o sensibles.

## Requisitos de hardware

- El adaptador en si es minimo: projector safetensors de 92 MB (bf16) o GGUF de 1,4 GB que incluye el encoder Whisper.
- El LLM base Qwen4-35B-A3B debe descargarse aparte; en IQ4_XS cabe en GPUs consumer de 24 GB (RTX 4090) con margen ajustado, y en bf16 requiere multiples A100/H100.
- El entrenamiento documentado se hizo en una RTX PRO 6000 (Colab G4) con batch 8.
- Despliegue soportado: transformers (bf16) y llama.cpp (GGUF, con los dos parches del repo). vLLM, TGI u Ollama no estan documentados para este adaptador.
- Latencia y throughput: no disponibles; los benchmarks se ejecutaron en CPU con llama.cpp y en bf16 con transformers, sin cifras de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER LibriSpeech clean/other | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen4-35b-a3b-ultravox-0.6 | 46,1 M (projector) + LLM base | no disponible | 3,14% / 5,38% (llama.cpp IQ4_XS) | apache-2.0 | Hugging Face |
| qwen3.8-27b-ultravox-0.6 | no disponible | no disponible | 3,97% / 8,35% (llama.cpp) | no disponible | Hugging Face |
| Ultravox v0.6 (referencia Fixie) | no disponible | no disponible | no disponible | no disponible | GitHub |

## Limitaciones y advertencias

- Solo ingles y solo habla leida: el rendimiento cae drasticamente en audio conversacional o con microfonos variados (28,79% de WER en Common Voice 17).
- Los rechazos del LLM base son la mayor fuente de error: ante frases que suenan sensibles o como instrucciones, Qwen4 responde en lugar de repetir, lo que infla el WER.
- Requiere desactivar el razonamiento: con el esfuerzo por defecto (alto), el WER en validacion sube del 3% al 22%. En llama.cpp hay que enviar `enable_thinking: false`, porque `reasoning_effort: "off"` por si solo provoca un error de conflicto en la plantilla.
- llama.cpp necesita dos parches no incluidos en upstream: uno para padding no potencia de dos y otro para recortar el padding de audio. Sin ellos, llama.cpp aborta o el projector recibe embeddings mal alineados.
- Asume un solo elemento de audio por peticion.
- Riesgo de alucinacion y de respuestas que comentan el texto en lugar de transcribirlo, especialmente en clips cortos.
- La licencia apache-2.0 cubre el adaptador, pero el uso comercial depende tambien de las licencias del LLM base (Qwen4-35B-A3B) y del encoder Whisper, que no se distribuyen en este repo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; no hay validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/ianblenke/qwen4-35b-a3b-ultravox-0.6
- Repositorio de codigo, parches y scripts de evaluacion: https://github.com/ianblenke/qwen4-35b-a3b-ultravox-0.6
- Ultravox (Fixie AI): https://github.com/fixie-ai/ultravox
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Encoder: https://huggingface.co/openai/whisper-large-v3-turbo
- Dataset LibriSpeech: https://huggingface.co/datasets/openslr/librispeech_asr
- Dataset Common Voice 17: https://huggingface.co/datasets/mozilla-foundation/common_voice_17_0
