# Maxkuo/Qwen3-ASR-1.7B-zh-TW

## Resumen

Qwen3-ASR-1.7B-zh-TW es un modelo de reconocimiento automatico del habla (ASR) especializado en mandarin de Taiwan y en habla con alternancia de codigos mandarin-ingles, desarrollado por el usuario Maxkuo como ajuste fino del modelo base Qwen/Qwen3-ASR-1.7B. El modelo conserva el mismo tamano, arquitectura y ruta de inferencia que el modelo base, por lo que funciona como sustituto directo en cualquier entorno donde se ejecute Qwen3-ASR-1.7B, como vLLM o el paquete qwen-asr.

El problema que resuelve es la elevada tasa de error del modelo base y de otros ASR genericos en variedades del chino habladas en Taiwan, especialmente en conversaciones con mezcla de ingles y mandarin. Segun los datos declarados por el autor, el modelo reduce la tasa de error a 3,17 % en Common Voice 19 zh-TW, 5,41 % en NTUML2021 y 8,34 % en ASCEND, ademas de evitar la generacion de frases inventadas en silencios reales.

Su relevancia actual radica en que permite transcribir audio en mandarin de Taiwan con un modelo de 1,7B de parametros que cabe en GPU de consumo y se distribuye en multiples formatos: pesos originales, cuantizacion de 4 bits, MLX de 8 bits para Apple Silicon y GGUF para transcribe.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de Qwen3-ASR-1.7B (arquitectura detallada no disponible en la informacion proporcionada) |
| Parametros totales | 1,7B (segun el nombre del modelo y su model card) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Original en fp16/bf16 (4,7 GB), W4 de 4 bits (2,8 GB), MLX q8 de 8 bits para Apple Silicon (2,2 GB), GGUF de 1,5 a 4,1 GB |
| Idiomas soportados | zh (mandarin de Taiwan, chino tradicional), en (cambio de codigo zh-en) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors; variantes GGUF y MLX disponibles en repositorios derivados |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-ASR-1.7B y se ajusta mediante LoRA (etiqueta lora declarada en la model card) para especializarlo en mandarin de Taiwan y alternancia de codigos mandarin-ingles. El autor indica que mantiene el mismo tamano, arquitectura y ruta de inferencia que el modelo base, por lo que no introduce cambios estructurales.

Los datos de entrenamiento y evaluacion declarados incluyen los conjuntos Maxkuo/Qwen3-ASR-zh-TW-train, JacobLinCool/common_voice_19_0_zh-TW, ky552/ML2021_ASR_ST, CAiRE/ASCEND, JacobLinCool/TaiMECS, urarik/common_voice_16-zh-CN y adi-gov-tw/Taiwan-Tongues-ASR-CE-dataset-en-sample. No se proporciona el numero total de tokens ni la composicion exacta del dataset de ajuste.

Una innovacion destacada es una correccion de silencios: segun el autor, en 153 silencios reales el modelo no genero ninguna frase inventada en su servidor con vLLM y fp8, frente a un 30,7 % en el modelo base en las mismas condiciones y un 17,6 % con el paquete oficial qwen-asr en BF16. Ademas, se publica un modelo borrador (Qwen3-ASR-1.7B-zh-TW-EchoDraft) orientado a decodificacion especulativa.

## Capacidades

- Reconocimiento automatico del habla (speech-to-text) en mandarin de Taiwan y chino tradicional.
- Transcripcion con alternancia de codigos mandarin-ingles, orientada a conversaciones reales.
- Funcionamiento como sustituto directo del modelo base Qwen3-ASR-1.7B en vLLM y en el paquete qwen-asr, con la misma interfaz de inferencia.
- Mitigacion de alucinaciones en silencios reales y ruido, segun los datos declarados por el autor.
- Decodificacion especulativa mediante el modelo borrador EchoDraft.
- Salidas que pueden incluir caracteres simplificados en algunas entradas, con conversion a chino tradicional mediante OpenCC (s2tw).
- No se declaran capacidades de vision, audio generativo, tool calling ni agentes.

## Casos de uso

- Transcripcion de reuniones y clases en mandarin de Taiwan: el modelo puede convertir grabaciones de reuniones o clases (como las evaluadas en NTUML2021) en texto con tasa de error declarada de 5,41 %, adecuado para generar actas o apuntes.
- Subtitulado de contenido audiovisual local: permite generar subtitulos en chino tradicional para videos hablados en Taiwan, con conversion OpenCC si aparecen caracteres simplificados.
- Atencion al cliente por telefono: transcribir llamadas de soporte en mandarin de Taiwan y con terminos en ingles, evitando frases inventadas durante silencios del interlocutor gracias a la correccion de silencios.
- Aplicaciones de dictado para desarrollo de software en Taiwan: el soporte de cambio de codigo mandarin-ingles facilita dictar documentacion o comentarios con identificadores y terminos tecnicos en ingles.
- Analisis de discurso parlamentario o judicial: transcribir sesiones del legislativo taiwanes para busqueda y archivado, aunque el autor advierte que Breeze-ASR-25 obtiene mejor resultado en discurso legislativo (5,50 % frente a 5,82 % en la metrica de sustitucion y eliminacion).
- Despliegue en portatil o Apple Silicon: usar las variantes MLX q8 de 8 bits (2,2 GB) o GGUF para transcribir de forma local y sin GPU dedicada.
- Sistemas embebidos o sin GPU: las variantes GGUF de 1,5 a 4,1 GB con transcribe.cpp permiten integracion en Windows, Linux o Mac con o sin GPU.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados). La metrica es la tasa de error en porcentaje (cer), menor es mejor, midiendo chino por caracteres e ingles por palabras.

| Conjunto de prueba | Este modelo | TEA-ASR-1.1 | Breeze-ASR-25 |
|---|---|---|---|
| Common Voice 19 zh-TW (5.013 enunciados) | 3,17 | 3,62 | 7,09 |
| NTUML2021 (subconjunto, 2.000 enunciados) | 5,41 | 6,42 | 8,66 |
| ASCEND (subconjunto, 439 enunciados) | 8,34 | 9,57 | 17,17 |
| GigaSpeechBench Mandarin (12 dominios) | 3,93 | 4,97 | 10,72 |
| Legislative Yuan IVOD (solo sustitucion y eliminacion) | 5,82 | 6,69 | 5,50 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,7 GB en pesos originales (fp16/bf16 declarado por el tamano de archivo), 2,8 GB en la variante W4 de 4 bits y 1,5 a 4,1 GB en GGUF segun cuantizacion.
- GPU recomendadas por el autor: NVIDIA habilitada para vLLM (sin modelos concretos citados) y Apple Silicon mediante mlx-qwen3-asr; no se especifican A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, al tratarse de un modelo de 1,7B; las variantes W4 (2,8 GB) y MLX q8 (2,2 GB) reducen aun mas el requisito de memoria. El autor no detalla modelos de consumidor concretos.
- Opciones de despliegue: vLLM (compilacion con soporte para Qwen3-ASR), qwen-asr, mlx-qwen3-asr en Apple Silicon y transcribe.cpp con GGUF en Windows, Linux o Mac.
- Latencia y throughput estimados: no disponibles.
- Modelo borrador EchoDraft disponible para acelerar la decodificacion especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-ASR-1.7B-zh-TW | 1,7B | No disponible | 3,17 / 5,41 / 8,34 (CV19, NTUML2021, ASCEND) | cc-by-sa-4.0 | Hugging Face, variantes W4, MLX y GGUF |
| TEA-ASR-1.1 | No disponible | No disponible | 3,62 / 6,42 / 9,57 (mismos conjuntos) | No disponible | No disponible |
| Breeze-ASR-25 | No disponible | No disponible | 7,09 / 8,66 / 17,17 (mismos conjuntos) | No disponible | No disponible |
| Qwen3-ASR-1.7B (base) | 1,7B | No disponible | No disponible en la informacion proporcionada | No disponible | Hugging Face |

## Limitaciones y advertencias

- Riesgo de caracteres simplificados: el autor advierte que el modelo puede emitir chino simplificado en algunas entradas y recomienda convertir con OpenCC (s2tw).
- Alucinacion en audio no verificado: la correccion de silencios se declara solo para 153 silencios reales; no se probaron musica, television ni voces de fondo, segun el autor.
- Discurso legislativo: Breeze-ASR-25 supera a este modelo en Legislative Yuan IVOD (5,50 % frente a 5,82 % en sustitucion y eliminacion).
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Cobertura idiomatica: el modelo esta orientado a zh (mandarin de Taiwan) y en; no se declara soporte de otros idiomas o acentos.
- Licencia cc-by-sa-4.0: impone atribucion y compartir bajo la misma licencia, lo que puede condicionar el uso comercial de derivados.
- Resultados no verificados: todos los benchmarks declarados tienen el campo verified en false.
- Alcance del recuento de parametros sin verificar: no se debe inferir el tamano de los pesos ni la VRAM a partir de ese campo; los tamanos citados son los indicados por el autor.
- El repositorio principal ocupa 9,4 GB, por lo que conviene elegir la variante (W4, MLX o GGUF) segun el entorno de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-zh-TW
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Demo de comparacion: https://huggingface.co/spaces/Maxkuo/taiwan-mandarin-asr-comparison
- Como se ajusto: https://huggingface.co/spaces/Maxkuo/qwen3-asr-zh-tw
- Modelo borrador EchoDraft: https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-zh-TW-EchoDraft
- Codigo en GitHub: https://github.com/maxkuo-gc/qwen3-asr-zh-tw
- Variante 0.6B: https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-zh-TW
- Variante W4: https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-zh-TW-W4
- Variante MLX q8: https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-zh-TW-mlx-q8
- Variante GGUF: https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-zh-TW-GGUF
- Paquete qwen-asr: https://github.com/QwenLM/Qwen3-ASR
- transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Discusiones y feedback: https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-zh-TW/discussions
