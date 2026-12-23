# Lucasgitguy-co/LvW-Dictate-1.5B-GGUF

## Resumen

LvW-Dictate-1.5B-GGUF es un paquete de cuantizaciones GGUF para un pipeline de dictado en dos etapas: un modelo de reconocimiento automático del habla (ASR) basado en Phonon-2.5 (0,6B, derivado de NVIDIA parakeet-tdt-0.6b-v3) que transcribe audio en 25 idiomas, y un modelo de limpieza de transcripciones, LvW-Dictate-Cleanup-0.9B, que elimina muletillas, repeticiones, arranques falsos y autocorrecciones de transcripciones en inglés. El autor es Lucasgitguy-co y el modelo base es FermionResearch/Phonon-2.5.

El repositorio incluye ambos GGUFs y el script `dictate_gguf.py`, que encadena uno con otro usando solo la biblioteca estándar de Python. No pueden fusionarse en un único GGUF porque ningún runtime ejecuta a la vez un modelo Parakeet de voz y un modelo de lenguaje. La relevancia práctica es que permite dictado local con corrección de disfluencias en hardware de consumo: el pipeline completo con ambos ficheros Q8_0 procesó 118 clips (19 minutos de audio) en 48 segundos en un MacBook Air M4, incluyendo la carga de modelos.

Los metadatos del Hub indican 1.078.285.824 parámetros de pesos completos para el conjunto, con un tamaño de repositorio de 11,5 GB que incluye todas las variantes de cuantización. La licencia es dual: CC-BY-4.0 para los ficheros de Phonon-2.5 y Apache-2.0 para los de limpieza y el script.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de dos modelos: Phonon-2.5 (Parakeet TDT, ASR) + LvW-Dictate-Cleanup-0.9B (modelo de lenguaje para limpieza de texto) |
| Parametros totales | 1.078.285.824 (metadatos del Hub); desglose: 0,6B (Phonon-2.5) + 0,9B (Cleanup) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32, F16, BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M; variantes dinamicas con imatrix: dyn-Q3_K_M, dyn-Q4_K_M, dyn-Q5_K_M |
| Idiomas soportados | 25: en, es, fr, de, it, pt, nl, pl, ru, uk, ro, cs, sk, bg, hr, sv, da, fi, et, lv, lt, hu, sl, mt, el (la limpieza de disfluencias solo en ingles) |
| Licencia | cc-by-4.0-and-apache-2.0 (Phonon-2.5: CC-BY-4.0; Cleanup y script: Apache-2.0) |
| Formato de pesos | GGUF (llama.cpp y transcribe.cpp) |

## Arquitectura y entrenamiento

El sistema combina dos modelos secuenciales. Phonon-2.5 es un modelo Parakeet TDT de 0,6B parámetros para reconocimiento automático del habla, derivado de NVIDIA parakeet-tdt-0.6b-v3 y publicado por Fermion Research. Sus pesos originales empaquetados en int6 de cinco valores se expandieron a tensores densos mediante el conversor de Parakeet de transcribe.cpp (commit 5700f12, con un perfil específico para Phonon-2.5) y después se cuantizaron; no se entrenó ningún peso nuevo. LvW-Dictate-Cleanup-0.9B es un modelo de lenguaje de 0,9B que recibe la transcripción y elimina disfluencias; se convirtió con `convert_hf_to_gguf.py` de llama.cpp y se cuantizó con `llama-quantize`.

Los datasets citados en la model card son Lucasgitguy-co/lvw-dictate-cleanup y amaai-lab/DisfluencySpeech. No se detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. Como innovación destacable, el repositorio incluye cuantizaciones dinámicas con matriz de importancia (imatrix.gguf) calculada sobre el propio conjunto de calibración del modelo, que asignan más bits a embeddings, salida, atención V, FFN down y bloques de borde. La divergencia KL frente a BF16 en texto retenido no visto por la imatrix baja de 0,272138 a 0,10662 en Q3_K_M, de 0,114362 a 0,022109 en Q4_K_M y de 0,029725 a 0,0067 en Q5_K_M, frente a cuantizaciones planas del mismo tipo.

## Capacidades

- Transcripción de voz a texto en 25 idiomas mediante Phonon-2.5, con 0,25 s de silencio inicial recomendado para mejores resultados cuando se usa solo.
- Limpieza de transcripciones en inglés: eliminación de muletillas, repeticiones, arranques falsos y autocorrecciones mediante LvW-Dictate-Cleanup-0.9B.
- Encadenamiento de ambas etapas con `dictate_gguf.py`, que acepta cualquier audio legible por ffmpeg y añade automáticamente el relleno de silencio inicial.
- Modo de salida JSON por fichero con texto crudo y texto limpio (`--json`), y selección independiente de ficheros con `--asr` y `--cleanup`.
- Ejecución independiente de cada GGUF: `transcribe-cli` para Phonon-2.5 y `llama-server` para el modelo de limpieza (formato de prompt del script, decodificación greedy).
- Deja intactos los clips en idiomas distintos del inglés en el pipeline completo (48/48 en la evaluación).
- No se documentan soporte de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Dictado local en escritorio: el pipeline completo transcribe grabaciones y elimina disfluencias sin salida a la nube, procesando 19 minutos de audio en 48 segundos en un MacBook Air M4 con ambos ficheros Q8_0.
- Limpieza de transcripciones de reuniones en inglés: el modelo de limpieza reduce la tasa de error de palabra frente a la transcripción limpia de referencia de 21,1 a 8,3 en DisfluencySpeech, eliminando muletillas y autocorrecciones antes de archivar actas.
- Subtitulado y transcripción multilingüe: Phonon-2.5 cubre 25 idiomas europeos, útil para generar subtítulos o notas de voz en español, francés, alemán, etc., dejando los clips no ingleses sin tocar en la etapa de limpieza.
- Integración en editores de texto o herramientas de productividad: `dictate_gguf.py` solo requiere la biblioteca estándar de Python, por lo que puede embeberse en flujos de dictado por lotes o en scripts de escritorio con ffmpeg.
- Despliegue en hardware de consumo: las variantes Q4_K_M (0,49 GB para ASR y 0,67 GB para limpieza) permiten ejecutar ambas etapas en equipos con poca VRAM o incluso en CPU.
- Evaluación de calidad de cuantizaciones: los ficheros `*-dyn-*.gguf` con imatrix ofrecen una alternativa de menor divergencia KL para entornos con restricciones de memoria (dyn-Q4_K_M: 710,7 MiB, KLD 0,022109).
- Servidor de transcripción con `llama-server`: el modelo de limpieza puede exponerse como endpoint compatible con OpenAI para limpiar texto dictado desde aplicaciones cliente.

## Benchmarks y rendimiento

Phonon-2.5, medido en 118 clips (50 FLEURS inglés, 2 por cada otro idioma, 20 DisfluencySpeech):

| Fichero | Transcripción idéntica a la referencia de Transformers | WER inglés (50 clips FLEURS, con relleno inicial) |
|---|---:|---:|
| F32 | 117/118 (99,2%) | 7,43 |
| F16 | 118/118 | 7,43 |
| Q8_0 | 94,9% | 7,34 |
| Q6_K | 89,8% | 7,24 |
| Q5_K_M | 83,9% | 7,24 |
| Q4_K_M | 73,7% | 7,24 |

El motor propio de Fermion obtuvo 7,24 en los mismos 50 clips y coincidió exactamente con las transcripciones F16 en el 89% de los 118 clips; Fermion aplica además una pequeña penalización de repetición.

Modelo de limpieza, ejecutado sobre la suite completa del modelo principal:

| Fichero | Salida greedy idéntica a MLX (442 entradas) | WER G1 DisfluencySpeech | WER G2 FLEURS / LibriSpeech | Prompts conservados G3 | Gates |
|---|---:|---:|---:|---:|---|
| BF16 | 98,4% | 7,14 | 6,50 / 1,91 | 99,0% | pass |
| Q8_0 | 98,6% | 7,16 | 6,50 / 1,93 | 99,0% | pass |
| Q6_K | 98,2% | 7,02 | 6,50 / 1,93 | 99,0% | pass |
| Q5_K_M | 98,0% | 7,12 | 6,50 / 1,93 | 99,0% | pass |
| Q4_K_M | 96,6% | 7,02 | 6,50 / 1,93 | 99,0% | pass |

Como referencia, Phonon-2.5 solo obtiene 16,49 en G1 y 6,49 / 1,79 en G2.

Pipeline completo con ambos Q8_0 sobre los mismos 118 clips (19 minutos de audio):

| Métrica | Resultado |
|---|---|
| WER DisfluencySpeech frente a transcripción limpia | 21,1 → 8,3 (el pipeline MLX también obtiene 8,3) |
| WER FLEURS inglés | 7,34 (pipeline MLX: 7,24) |
| Clips en otros idiomas devueltos sin tocar | 48/48 |
| Tiempo en MacBook Air M4, incluyendo carga de modelos | 48 s |

Cuantizaciones dinámicas, divergencia KL frente a BF16 en texto retenido no visto por la imatrix:

| Fichero | MiB | KLD | MiB cuantización plana | KLD plana |
|---|---:|---:|---:|---:|
| LvW-Dictate-1.5B-dyn-Q3_K_M.gguf | 574,8 | 0,10662 | 524,5 | 0,272138 |
| LvW-Dictate-1.5B-dyn-Q4_K_M.gguf | 710,7 | 0,022109 | 635,3 | 0,114362 |
| LvW-Dictate-1.5B-dyn-Q5_K_M.gguf | 856,1 | 0,0067 | 737,7 | 0,029725 |

## Requisitos de hardware

- VRAM estimada: los ficheros recomendados Q8_0 ocupan 0,74 GB (Phonon-2.5) y 1,15 GB (Cleanup), en torno a 2 GB en total más el overhead de runtime; las variantes Q4_K_M suman 0,49 + 0,67 GB.
- GPU recomendadas: no se especifican en la información disponible; el pipeline completo se midió en un MacBook Air M4 (Apple Silicon) con 48 s para 19 minutos de audio.
- Cabe en GPU de consumo: sí, dado que el conjunto Q8_0 ronda los 2 GB; las variantes Q4_K_M caben en tarjetas con 2-4 GB de VRAM o incluso en CPU.
- Opciones de despliegue: transcribe.cpp (`transcribe-cli`) para Phonon-2.5, llama.cpp (`llama-server`) para el modelo de limpieza y `dictate_gguf.py` (solo biblioteca estándar de Python más ffmpeg) para el pipeline conjunto.
- Latencia y throughput: 48 s para 118 clips (19 minutos de audio) en MacBook Air M4 incluyendo carga de modelos; no hay más datos de latencia o throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ASR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LvW-Dictate-1.5B-GGUF (este) | 0,6B ASR + 0,9B limpieza | no disponible | WER inglés 7,34 (pipeline Q8_0); WER DisfluencySpeech 8,3 tras limpieza | CC-BY-4.0 + Apache-2.0 | Hugging Face, GGUF |
| Phonon-2.5 (solo ASR) | 0,6B | no disponible | WER inglés 7,24; WER DisfluencySpeech 16,49 sin limpieza | CC-BY-4.0 | Hugging Face |
| NVIDIA parakeet-tdt-0.6b-v3 | 0,6B | no disponible | no disponible | no disponible | base de Phonon-2.5 |

No se dispone de datos de benchmarks de parakeet-tdt-0.6b-v3 ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- La limpieza de disfluencias solo está entrenada y evaluada para inglés; en el pipeline completo los clips en otros idiomas se devuelven sin tocar (48/48), por lo que no se corrige el dictado en los otros 24 idiomas.
- Phonon-2.5 usado por separado requiere 0,25 s de silencio inicial para mejores resultados; `dictate_gguf.py` lo añade, pero otras integraciones deben replicarlo.
- La cuantización Q4_K_M de Phonon-2.5 presenta más deriva de transcripción: solo el 73,7% de los clips coinciden con la referencia F32, frente al 94,9% de Q8_0; se recomienda Q8_0.
- El modelo de limpieza debe ejecutarse con decodificación greedy y el formato de prompt del script; desviarse puede alterar la salida.
- Riesgo de alucinación y sesgos: no se documentan en la información disponible; al ser un modelo ASR, los errores se manifiestan como transcripciones incorrectas, y el modelo de limpieza podría eliminar contenido legítimo (los gates de conservación de prompts marcan 99,0% en G3).
- Restricciones de licencia: los ficheros de Phonon-2.5 son CC-BY-4.0 (requieren atribución a Fermion Research y a NVIDIA parakeet-tdt-0.6b-v3); los de limpieza y el script son Apache-2.0; el fichero NOTICE contiene los detalles.
- No hay datos sobre longitud de contexto, sesgos conocidos ni comportamiento fuera de los 25 idiomas listados.

## Enlaces

- Hugging Face: https://huggingface.co/Lucasgitguy-co/LvW-Dictate-1.5B-GGUF
- Model card principal: https://huggingface.co/Lucasgitguy-co/LvW-Dictate-1.5B
- Modelo base Phonon-2.5: https://huggingface.co/FermionResearch/Phonon-2.5
- Dataset de limpieza: https://huggingface.co/datasets/Lucasgitguy-co/lvw-dictate-cleanup
- Dataset DisfluencySpeech: https://huggingface.co/datasets/amaai-lab/DisfluencySpeech
- Repositorio transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Fichero NOTICE (licencias): https://huggingface.co/Lucasgitguy-co/LvW-Dictate-1.5B-GGUF/blob/main/NOTICE
