# jburtoft/Qwen3-ASR-1.7B-DFlash

## Resumen

Qwen3-ASR-1.7B-DFlash es un modelo borrador (draft model) de decodificación especulativa por difusión de bloques, diseñado para acelerar la inferencia del modelo de reconocimiento automático del habla Qwen/Qwen3-ASR-1.7B. Lo desarrolla jimburtoft y se publica bajo licencia Apache 2.0. No es un modelo de ASR autónomo: es un componente auxiliar que propone tokens que el modelo objetivo verifica en decodificación greedy.

Su relevancia radica en que implementa el formato DFlash, una técnica de decodificación especulativa que propone 15 tokens por paso en un único forward pass, lo que reduce el número de llamadas al modelo objetivo y, por tanto, la latencia de transcripción. El checkpoint tiene 272,7 millones de parámetros en BF16 (545 MB) y se entrenó exclusivamente con datos de voz de licencia abierta sobre AWS Trainium2.

El modelo cubre 11 idiomas principales (inglés, alemán, francés, español, italiano, portugués, neerlandés, polaco, chino, japonés y ruso) más multilingüe, con tasas de aceptación que varían según la disponibilidad de datos de entrenamiento por idioma. Es una pieza de infraestructura para equipos que ya despliegan Qwen3-ASR y buscan mejorar el throughput sin cambiar el modelo de reconocimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con difusión de bloques (DFlash), 5 capas draft, hidden 2048, capas Qwen3 |
| Parametros totales | 272.655.616 (BF16, 545 MB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (único formato publicado) |
| Idiomas soportados | en, de, fr, es, it, pt, nl, pl, zh, ja, ru, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato DFlashDraftModel) |

## Arquitectura y entrenamiento

El modelo es un draft de decodificación especulativa basado en difusión de bloques. Propone 15 tokens por paso (block size 16, `num_speculative_tokens = 15`) en un solo forward pass, y el modelo objetivo Qwen3-ASR los verifica bajo decodificación greedy. Consta de 5 capas draft con dimensión oculta 2048. No incluye embeddings de tokens ni LM head propios: reutiliza los de Qwen3-ASR (tied). Utiliza RoPE propio con theta 1e6 y un token de máscara con id 151705 (la primera fila de embedding tras el tokenizador), distinto del 151669 que usan otros drafts DFlash públicos de Qwen3, que en Qwen3-ASR corresponde a `<|audio_start|>`.

El draft consume las salidas de las capas del decodificador de texto de Qwen3-ASR en los índices [1, 7, 13, 19, 25] (en HF, `hidden_states[l + 1]`; los servidores capturan las capas 2, 8, 14, 20 y 26). Se entrenó sobre AWS Trainium2 con datos de voz de licencia abierta: LibriSpeech, LibriTTS-R, MLS, Multilingual LibriSpeech, Common Voice 17, VoxPopuli, People's Speech y AMI. La adaptación a formato largo se realizó en una segunda etapa (stage 1 a release), mejorando la aceptación en AMI de 1,17 a 4,23 tokens por paso. El código de entrenamiento está disponible en el repositorio del autor.

## Capacidades

- Generación de tokens candidatos para decodificación especulativa sobre Qwen3-ASR-1.7B.
- Propuesta de 15 tokens por paso en un único forward pass.
- Verificación greedy por parte del modelo objetivo.
- Soporte multilingüe en 11 idiomas principales más multilingüe.
- Compatibilidad con vLLM (`qwen3_dflash.py`), vllm-neuron y el código de referencia `z-lab/dflash`.
- Adaptación a audio de formato largo (ventanas de 31 a 300 segundos).
- No realiza ASR de forma autónoma: depende siempre del modelo objetivo.
- No soporta tool calling ni razonamiento multi-paso (no es un modelo de propósito general).

## Casos de uso

- Aceleración de pipelines de transcripción en producción: integrado en vLLM junto a Qwen3-ASR-1.7B, reduce el número de forward passes del modelo objetivo al aceptar varios tokens por paso, lo que disminuye la latencia por minuto de audio.
- Subtitulado automático de vídeo a gran escala: con aceptación media de 6,89 tokens por paso en inglés, el coste computacional por hora de audio baja de forma significativa en comparación con decodificación autoregresiva estándar.
- Transcripción de reuniones largas: la adaptación a formato largo (aceptación de 4,23 en AMI con ventanas de 31 a 300 s) lo hace adecuado para actas y diarización sobre audio de decenas de minutos.
- Atención al cliente con voz: para sistemas que transcriben llamadas en varios idiomas (español, francés, alemán, italiano) con aceptación entre 3,7 y 4,7 tokens por paso, reduciendo el coste por minuto.
- Despliegue en infraestructura AWS Trainium: el draft se entrenó en Trainium2 y es compatible con vllm-neuron, por lo que encaja en clústeres de inferencia basados en Neuron.
- Investigación en decodificación especulativa: sirve como referencia reproducible para estudiar difusión de bloques y tasas de aceptación por idioma y conjunto de datos.
- Procesamiento de audio multilingüe en centros de contacto: cubre lenguas europeas y asiáticas con tasas de aceptación documentadas por conjunto, lo que permite priorizar idiomas según el rendimiento observado.

## Benchmarks y rendimiento

Los resultados publicados miden aceptación (tau = tokens aceptados medios por paso draft, incluido el token bonus del objetivo) sobre conjuntos held-out con decodificación greedy. No se publican métricas WER ni MMLU/HumanEval/GSM8K, que no aplican a un draft de ASR.

| Conjunto held-out | Release (s2b 16k) | Stage 1 (200k) |
|---|---|---|
| Inglés (6 conjuntos) | 6,89 | 7,15 |
| 80 conjuntos cortos | 2,95 | 3,05 |
| AMI formato largo (31-300 s) | 4,23 | 1,17 |
| LibriSpeech test.clean | 7,57 | 7,82 |
| VoxPopuli en test | 7,18 | 7,47 |
| LibriSpeech test.other | 7,00 | 7,35 |
| FLEURS en_us test | 6,79 | 7,12 |
| AMI ihm test | 6,20 | 6,40 |
| Common Voice 17 en test | 5,73 | 5,77 |
| VoxPopuli es test | 4,67 | 4,89 |
| MLS spanish test | 4,43 | 4,65 |
| FLEURS es_419 test | 4,35 | 4,50 |
| Common Voice 17 es test | 4,33 | 4,46 |
| VoxPopuli fr test | 4,31 | 4,41 |
| VoxPopuli de test | 4,07 | 4,21 |
| Common Voice 17 nl test | 4,06 | 4,23 |
| MLS german test | 3,99 | 4,17 |
| Common Voice 17 zh-CN test | 3,96 | 4,10 |
| VoxPopuli it test | 3,89 | 4,09 |
| FLEURS de_de test | 3,75 | 3,89 |
| FLEURS fr_fr test | 3,73 | 3,84 |
| Common Voice 17 pt test | 3,64 | 3,74 |
| Common Voice 17 pl test | 3,27 | 3,40 |
| Common Voice 17 ru test | 3,20 | 3,26 |
| Common Voice 17 ja test | 2,78 | 2,87 |
| Common Voice 17 ar test | 2,67 | 2,79 |
| Common Voice 17 ko test | 1,17 | 1,18 |

La aceptación sigue la distribución de datos de entrenamiento: el inglés es el idioma con mayor tasa; los idiomas con decenas de horas de audio (es, fr, de, it, nl, zh-CN, th) alcanzan entre 2,9 y 4,7 según el conjunto; los presentes solo en evaluación (ko, vi) quedan por debajo de 1,5.

## Requisitos de hardware

- VRAM para el draft: aproximadamente 545 MB en BF16, más el coste del modelo objetivo Qwen3-ASR-1.7B (no incluido).
- El draft por sí solo cabe en cualquier GPU consumer con más de 1 GB de VRAM libre.
- El despliegue conjunto requiere memoria para el modelo objetivo; una RTX 4090 (24 GB) es suficiente para el par completo en BF16.
- GPU recomendadas para producción: A100, H100 o instancias Trainium2 (compatible con vllm-neuron).
- Opciones de despliegue: vLLM (con `qwen3_dflash.py`), vllm-neuron y el código de referencia `z-lab/dflash`.
- No se han publicado cifras de latencia o throughput absolutos en la información disponible; la mejora se expresa como tokens aceptados por paso.
- La ganancia de velocidad depende de la tasa de aceptación del idioma y del conjunto; en coreano o vietnamita la aceleración es marginal.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Función | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-ASR-1.7B-DFlash (este) | 272,7 M (draft) | no disponible | Draft de decodificación especulativa para Qwen3-ASR | Apache 2.0 | Hugging Face |
| Drafts DFlash públicos de Qwen3 | no disponible | no disponible | Draft de decodificación especulativa para modelos Qwen3 de texto | no disponible | Hugging Face |
| Qwen3-ASR-1.7B (objetivo) | 1.700 M aprox. | no disponible | ASR multilingüe | no disponible en la información | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros drafts de ASR en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de ASR autónomo: requiere Qwen3-ASR-1.7B como verificador.
- Los embeddings y el LM head no se incluyen; deben tomarse del modelo objetivo.
- El token de máscara es 151705, no 151669; usar el valor de otros drafts Qwen3 rompe la inferencia.
- La aceptación es muy desigual por idioma: coreano y vietnamita rondan 1,2 tokens por paso, lo que anula la ventaja de velocidad.
- Riesgo de alucinación heredado del modelo objetivo; el draft no corrige errores del verificador.
- Solo se publica en BF16; no hay cuantizaciones GGUF ni versiones para llama.cpp u Ollama.
- El rendimiento en audio de más de 300 segundos no está documentado más allá de las ventanas de AMI.
- Aunque la licencia es Apache 2.0, el uso comercial depende también de la licencia y condiciones del modelo objetivo Qwen3-ASR.
- El repositorio tiene pocas descargas (155) y ningún like en el momento de la consulta; no hay validación independiente publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jburtoft/Qwen3-ASR-1.7B-DFlash
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Paper DFlash: https://arxiv.org/abs/2602.06036
- Código de entrenamiento: https://github.com/jimburtoft/qwen3-asr-dflash
- Código de referencia DFlash: https://github.com/z-lab/dflash
