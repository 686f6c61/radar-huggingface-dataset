# Lucasgitguy-co/LvW-Dictate-1.5B-GGUF

## Resumen

LvW-Dictate-1.5B-GGUF es un paquete de inferencia en formato GGUF que encadena dos modelos complementarios para construir un sistema de dictado completo: Phonon-2.5 (0,6B), un modelo de reconocimiento automático del habla basado en la arquitectura Parakeet de NVIDIA, y LvW-Dictate-Cleanup-0.9B, un modelo de lenguaje que elimina muletillas, repeticiones, falsos arranques y autocorrecciones de las transcripciones en inglés. Lo publica el usuario Lucasgitguy-co y deriva de FermionResearch/Phonon-2.5 como modelo base, junto con el modelo de limpieza propio del autor.

El problema que resuelve es el de la transcripción de voz lista para usar: la salida cruda de un ASR contiene disfluencias que la hacen poco útil para documentos, notas o subtítulos, y normalmente se requiere un segundo paso de postproceso. Este repositorio empaqueta ambos modelos como ficheros GGUF cuantizados e incluye `dictate_gguf.py`, un script que usa solo la biblioteca estándar de Python y encadena transcribe.cpp (para el ASR) con llama.cpp (para la limpieza del texto), de modo que un único comando convierte un fichero de audio en una transcripción limpia.

Es relevante porque demuestra un patrón de despliegue práctico y ligero (menos de 2 GB en total con las cuantizaciones Q8_0 recomendadas) para dictado multilingüe en 25 idiomas, ejecutable en hardware de consumo como un MacBook Air M4, donde el pipeline completo procesa 19 minutos de audio en 48 segundos incluyendo la carga de modelos. La licencia es doble: CC-BY-4.0 para los ficheros de Phonon-2.5 y Apache-2.0 para el modelo de limpieza y el script.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida en dos etapas: Phonon-2.5 (Parakeet TDT, encoder-decoder de reconocimiento del habla) + LvW-Dictate-Cleanup-0.9B (transformer decoder para limpieza de texto) |
| Parametros totales | 1.078.285.824 (dato de safetensors del modelo base); Phonon-2.5 aporta 0,6B y el cleanup 0,9B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32, F16, BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M (variantes dyn con imatrix) |
| Idiomas soportados | 25: en, es, fr, de, it, pt, nl, pl, ru, uk, ro, cs, sk, bg, hr, sv, da, fi, et, lv, lt, hu, sl, mt, el (la limpieza solo opera sobre inglés) |
| Licencia | Doble: CC-BY-4.0 (ficheros Phonon-2.5, derivados de NVIDIA parakeet-tdt-0.6b-v3) y Apache-2.0 (ficheros LvW-Dictate-Cleanup y script) |
| Formato de pesos | GGUF (compatible con llama.cpp y transcribe.cpp) |

## Arquitectura y entrenamiento

El repositorio no entrena ningún modelo nuevo: es un trabajo de conversión y cuantización. Phonon-2.5 se convierte con el conversor Parakeet de transcribe.cpp (commit 5700f12, con un perfil específico para Phonon-2.5) que expande los pesos empaquetados de cinco valores en int6 del publicador a tensores densos antes de cuantizarlos. El modelo de limpieza se convierte con `convert_hf_to_gguf.py` de llama.cpp y se cuantiza con `llama-quantize`. La arquitectura subyacente combina un modelo ASR tipo Parakeet TDT (token-and-duration transducer) para la transcripción y un transformer decoder de 0,9B para el postproceso de texto.

Una innovación destacable son las cuantizaciones dinámicas (`*-dyn-*.gguf`), que usan una importance matrix generada a partir del propio conjunto de calibración del modelo y asignan más bits a los embeddings, la salida, la atención V, el FFN down y los bloques de borde. El resultado es una divergencia KL respecto a BF16 mucho menor que la de una cuantización plana del mismo tipo: por ejemplo, dyn-Q4_K_M logra KLD 0,022109 frente a 0,114362 de la versión plana, con solo 75 MiB adicionales. No se han publicado detalles sobre el dataset de entrenamiento original de Phonon-2.5 ni sobre el proceso de RLHF o DPO.

## Capacidades

- Transcripción automática del habla en 25 idiomas europeos y de Europa del Este, con especial cobertura de lenguas eslavas y bálticas.
- Limpieza de disfluencias en inglés: elimina muletillas, repeticiones, falsos arranques y autocorrecciones de las transcripciones.
- Preservación de idioma: los clips en idiomas distintos del inglés se devuelven sin tocar (48/48 en las pruebas), ya que la limpieza solo se aplica a inglés.
- Entrada de audio en cualquier formato que ffmpeg pueda leer (m4a, wav, etc.), con conversión interna a 16 kHz mono.
- Salida opcional en JSON con el texto crudo y el texto limpio por fichero.
- Ejecución independiente de cada GGUF: Phonon-2.5 con transcribe-cli y el cleanup con llama-server.
- Modo de decodificación greedy para el modelo de limpieza, con formato de prompt específico.
- Añadido automático de 0,25 s de silencio inicial al audio, que mejora la transcripción de Phonon-2.5 cuando se usa solo.

## Casos de uso

- Dictado personal en escritorio: el pipeline convierte grabaciones de voz en notas limpias con un solo comando, eliminando muletillas y repeticiones; encaja en flujos de trabajo de periodistas, investigadores o estudiantes que graban ideas y necesitan texto legible sin postproceso manual.
- Generación de subtítulos y transcripciones para vídeo: con 25 idiomas soportados y salida JSON con texto crudo y limpio, se puede integrar en un pipeline de ffmpeg que extrae el audio y produce subtítulos listos para revisión.
- Actas de reuniones en inglés: la etapa de limpieza reduce la tasa de error de palabras frente a la transcripción limpia de referencia de 21,1 a 8,3 en el conjunto DisfluencySpeech, lo que hace viable pasar la salida directamente a un resumen automático.
- Aplicaciones de accesibilidad: el bajo requisito de hardware (menos de 2 GB con Q8_0) permite empaquetar el pipeline en un portátil o incluso en un equipo de gama media para usuarios con dificultades motoras que dependen del dictado.
- Transcripción multilingüe de archivos históricos o entrevistas: Phonon-2.5 cubre lenguas como checo, eslovaco, búlgaro, croata, esloveno, estonio, letón, lituano o maltés, poco frecuentes en modelos ASR comerciales, y los clips no ingleses se devuelven intactos.
- Prototipado e investigación en ASR: los ficheros cuantizados con métricas de divergencia KL publicadas permiten evaluar el impacto de la cuantización en la calidad de transcripción sin necesidad de GPU dedicada.
- Integración en herramientas de escritorio tipo handy: el script usa solo la biblioteca estándar de Python y depende de binarios de llama.cpp y transcribe.cpp, lo que facilita su inclusión en aplicaciones locales de dictado sin dependencias pesadas.

## Benchmarks y rendimiento

Phonon-2.5, medido sobre 118 clips (50 FLEURS en inglés, 2 por cada otro idioma y 20 de DisfluencySpeech), con WER en inglés sobre los 50 clips FLEURS y silencio inicial añadido:

| Fichero | Transcripción idéntica a la referencia de Transformers | WER inglés (FLEURS) |
|---|---:|---:|
| F32 | 117/118 (99,2%) | 7,43 |
| F16 | 118/118 | 7,43 |
| Q8_0 | 94,9% | 7,34 |
| Q6_K | 89,8% | 7,24 |
| Q5_K_M | 83,9% | 7,24 |
| Q4_K_M | 73,7% | 7,24 |

El motor propio de Fermion obtuvo 7,24 en los mismos 50 clips. El modelo de limpieza, evaluado sobre la suite completa del modelo principal (442 entradas de test):

| Fichero | Salida greedy idéntica a MLX | WER G1 DisfluencySpeech | WER G2 FLEURS / LibriSpeech | Prompts conservados | Puertas |
|---|---:|---:|---:|---:|---|
| BF16 | 98,4% | 7,14 | 6,50 / 1,91 | 99,0% | pass |
| Q8_0 | 98,6% | 7,16 | 6,50 / 1,93 | 99,0% | pass |
| Q6_K | 98,2% | 7,02 | 6,50 / 1,93 | 99,0% | pass |
| Q5_K_M | 98,0% | 7,12 | 6,50 / 1,93 | 99,0% | pass |
| Q4_K_M | 96,6% | 7,02 | 6,50 / 1,93 | 99,0% | pass |

Phonon-2.5 solo obtiene 16,49 en G1 y 6,49 / 1,79 en G2, lo que muestra la mejora que aporta la etapa de limpieza. El pipeline completo con ambos Q8_0 sobre los 118 clips (19 minutos de audio) da un WER de 21,1 a 8,3 en DisfluencySpeech (igual que el pipeline MLX), 7,34 en FLEURS inglés (frente a 7,24 de MLX), devuelve intactos 48/48 clips en otros idiomas y tarda 48 segundos en un MacBook Air M4 incluyendo la carga de modelos.

## Requisitos de hardware

- VRAM estimada: con Q8_0 recomendado, aproximadamente 0,74 GB para Phonon-2.5 y 1,15 GB para el cleanup, unos 1,9 GB en total; con Q4_K_M, unos 1,16 GB en total.
- GPU recomendadas: cualquier GPU con al menos 2-3 GB de VRAM libre; el pipeline es viable en RTX 3060, RTX 4060, RTX 4090, A100 o H100, aunque el hardware de referencia probado es un Apple Silicon M4.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna de consumo con 4 GB o más; también funciona en CPU.
- Opciones de despliegue: transcribe-cli (transcribe.cpp) para el ASR, llama-server o llama.cpp para el cleanup, y `dictate_gguf.py` como orquestador; requiere ffmpeg para la conversión de audio.
- Latencia y throughput: 19 minutos de audio procesados en 48 segundos en un MacBook Air M4 con ambos Q8_0, incluyendo carga de modelos; no se han publicado cifras para GPU dedicada.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LvW-Dictate-1.5B-GGUF | 1,5B (0,6B + 0,9B) | 25 | CC-BY-4.0 + Apache-2.0 | GGUF | Pipeline ASR + limpieza integrado, ejecutable en CPU y hardware de consumo |
| Phonon-2.5 (solo ASR) | 0,6B | 25 | CC-BY-4.0 | safetensors / GGUF | Mismo ASR sin etapa de limpieza; WER 16,49 en DisfluencySpeech frente a 8,3 del pipeline |
| Whisper large-v3 | 1,55B | ~99 | MIT | safetensors, GGUF | Cobertura de idiomas mucho mayor y ecosistema maduro, pero sin limpieza de disfluencias integrada |
| NVIDIA parakeet-tdt-0.6b-v3 | 0,6B | 25 | CC-BY-4.0 | safetensors | Modelo original del que deriva Phonon-2.5; requiere runtime NeMo en lugar de llama.cpp |

No se dispone de comparaciones directas de WER entre LvW-Dictate y Whisper o parakeet en la información proporcionada; los datos de la tabla de benchmarks solo comparan las cuantizaciones entre sí y con el motor de Fermion.

## Limitaciones y advertencias

- La etapa de limpieza solo funciona en inglés: las transcripciones en los otros 24 idiomas se devuelven sin modificar, de modo que las disfluencias persisten en esos idiomas.
- La cuantización Q4_K_M de Phonon-2.5 solo reproduce el 73,7% de las transcripciones de referencia y presenta mayor deriva; el autor recomienda Q8_0.
- El modelo de limpieza puede alterar el contenido en casos límite: conserva los prompts en el 99,0% de los casos, lo que implica un 1% de pérdida potencial de información.
- La licencia es doble y con nombre "other": es necesario revisar el fichero NOTICE para conocer las condiciones exactas de uso comercial, especialmente por la dependencia de la licencia CC-BY-4.0 de Fermion y de la licencia original de NVIDIA parakeet.
- No se han publicado detalles sobre sesgos del modelo base ni sobre su comportamiento con acentos, ruido de fondo o audio de baja calidad.
- No se dispone de información sobre la longitud máxima de audio procesable ni sobre el contexto del modelo de limpieza.
- La calidad del pipeline depende de la versión concreta de transcribe.cpp (commit 5700f12); cambios en esa herramienta pueden alterar el comportamiento.
- El modelo de limpieza requiere decodificación greedy y un formato de prompt específico; usarlo de otra forma puede degradar los resultados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Lucasgitguy-co/LvW-Dictate-1.5B-GGUF
- Model card principal: https://huggingface.co/Lucasgitguy-co/LvW-Dictate-1.5B
- Modelo base Phonon-2.5: https://huggingface.co/FermionResearch/Phonon-2.5
- Fichero NOTICE con detalles de licencia: https://huggingface.co/Lucasgitguy-co/LvW-Dictate-1.5B-GGUF/blob/main/NOTICE
- Conjunto de calibración: https://huggingface.co/Lucasgitguy-co/LvW-Dictate-1.5B/calibration
- Repositorio transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Modelo original NVIDIA parakeet-tdt-0.6b-v3: no disponible como enlace directo en la información proporcionada
