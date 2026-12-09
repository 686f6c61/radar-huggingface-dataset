# maxwellziweiwei/Conformer-CTC-v1

## Resumen

Conformer-CTC-v1 es un modelo de reconocimiento automático del habla (ASR) para mandarín desarrollado por el usuario maxwellziweiwei y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un modelo acústico de 79,50 millones de parámetros que combina un encoder Conformer de 12 bloques con una cabeza de salida CTC a nivel de carácter, entrenado con el toolkit CAT (Cognitive AI Toolkit) del grupo THU-SPMI. Su resultado reportado en el conjunto de test de AISHELL-1 es un 5,21 % de tasa de error de carácter (CER) sin modelo de lenguaje externo.

El modelo resuelve la transcripción de voz a texto en mandarín sobre características acústicas de 80 dimensiones, y su relevancia radica en que ofrece una línea base reproducible y ligera (0,4 GB de repositorio) para experimentación en ASR en chino con un pipeline de entrenamiento y decodificación bien documentado. No es un export nativo de Transformers, sino un checkpoint de CAT, lo que condiciona su integración en producción.

La información disponible no incluye datos sobre licencia comercial más allá de la Apache 2.0 declarada, ni sobre rendimiento fuera del dominio de AISHELL-1. El modelo se publicó en noviembre de 2026 y cuenta con 33 descargas y 0 likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (encoder `ConformerNet`, 12 bloques) + cabeza CTC |
| Parametros totales | 79,50 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo acústico; sin ventana de contexto de texto declarada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | chino (mandarín) |
| Licencia | Apache 2.0 |
| Formato de pesos | checkpoint CAT (`.pt`), no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Conformer clásica: entrada de 80 dimensiones, dimensión oculta de 512, front end `vgg2l`, 4 cabezas de atención, kernel de convolución de 15 y dropout de 0,3 tanto en general como en atención. La salida CTC tiene 4.232 clases, alineadas con un tokenizador SentencePiece a nivel de carácter (vocabulario de 4.232, con `add_dummy_prefix=false` y `use_all_vocab=true`). El checkpoint publicado es una media de los 20 mejores checkpoints del entrenamiento.

El entrenamiento se realizó con el toolkit CAT sobre AISHELL-1, usando el split `train_3sp` (perturbación de velocidad en tres vías), filtro de muestras `10:2000`, batch de 128, precisión mixta automática, clipping de norma de gradiente de 2,0, optimizador Adam con `lr=3e-4`, betas `(0.9, 0.98)` y weight decay `1e-6`, y scheduler Noam con warmup de 25.000 pasos y parada en el paso 500.000. Se aplicó SpecAugment con 2 máscaras de frecuencia (rango 0,34) y 10 máscaras de tiempo (rango 0,05), sin time warping. Los metadatos del experimento listan cuatro GPU NVIDIA H800, aunque la configuración no especifica cuántos dispositivos se usaron realmente. No se reporta número total de tokens de entrenamiento ni uso de RLHF/DPO (no aplica a un modelo CTC).

## Capacidades

- Reconocimiento de voz a texto en mandarín sobre características acústicas de 80 dimensiones.
- Decodificación CTC con beam search (beam size 16 en la evaluación reportada).
- Salida a nivel de carácter mediante tokenizador SentencePiece de 4.232 unidades.
- Funcionamiento sin modelo de lenguaje externo (resultado reportado sin LM).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No soporta visión, audio más allá del ASR ni modo thinking.
- Capacidad multilingüe limitada al chino (mandarín).

## Casos de uso

- Transcripción de reuniones y notas de voz en mandarín: el modelo convierte audio en texto carácter a carácter con un CER del 5,21 % en AISHELL-1, adecuado para actas y resúmenes posteriores en entornos de habla limpia.
- Subtitulado automático de vídeo en chino: al ser un modelo ligero (79,50 M de parámetros, 0,4 GB), puede ejecutarse en pipelines de postproducción para generar subtítulos con revisión humana.
- Línea base para investigación en ASR: sirve como punto de partida reproducible para experimentar con mejoras de arquitectura, aumentación de datos o decodificación, dado que el recetario CAT está documentado.
- Transcripción de comandos de voz en dispositivos con recursos limitados: su tamaño reducido permite desplegarlo en entornos edge o en GPU de gama media para dictado en mandarín.
- Generación de corpus etiquetados: se puede usar para pre-etiquetar audio en mandarín y acelerar la anotación manual en proyectos de datos.
- Evaluación comparativa de decodificadores CTC: el checkpoint permite medir el impacto de distintos beam sizes y estrategias de decodificación sin LM sobre un conjunto de referencia conocido.

## Benchmarks y rendimiento

| Dataset | CER | SER | Errores / caracteres de referencia | Inserciones | Borrados | Sustituciones |
|---|---:|---:|---:|---:|---:|---:|
| AISHELL-1 `test` | 5,21 % | 39,62 % | 5.462 / 104.765 | 88 | 125 | 5.249 |

El resultado se obtuvo con decodificación en GPU, beam CTC de 16 y media de los 20 mejores checkpoints, sin modelo de lenguaje externo. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K no aplican a un modelo ASR) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 79,50 M de parámetros, el checkpoint en FP32 ocupa aproximadamente 0,32 GB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer moderna.
- GPU recomendadas: el entrenamiento se realizó con NVIDIA H800; para inferencia basta una GPU consumer como RTX 3060 o superior.
- Cabe en GPU consumer: sí, con amplio margen.
- Opciones de despliegue: decodificación mediante `cat.ctc.decode` del toolkit CAT; no es un export de Transformers, por lo que no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | CER AISHELL-1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Conformer-CTC-v1 | 79,50 M | no disponible | 5,21 % (sin LM) | Apache 2.0 | Hugging Face (checkpoint CAT) |
| Otros modelos ASR en mandarín | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada, por lo que la comparativa cuantitativa no está disponible.

## Limitaciones y advertencias

- El rendimiento reportado corresponde únicamente al split de test de AISHELL-1; no se ha evaluado en habla conversacional, con ruido o fuera de dominio.
- El SER del 39,62 % indica que casi cuatro de cada diez enunciados contienen al menos un error, lo que exige revisión humana en aplicaciones críticas.
- No es un export nativo de Transformers: requiere el toolkit CAT y la preparación de características de 80 dimensiones según la receta de AISHELL.
- La receta publicada fija `CUDA_VISIBLE_DEVICES=7`, un selector local de dispositivo que debe ajustarse al entorno del usuario.
- El tokenizador es un modelo de carácter SentencePiece serializado de CAT, no un tokenizador estándar de Hugging Face.
- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: no aplica en el sentido de generación libre, pero sí puede producir sustituciones, borrados e inserciones (5.249, 125 y 88 respectivamente en el test reportado).
- Licencia Apache 2.0 permite uso comercial, pero no se documentan restricciones adicionales del toolkit CAT ni de los datos de AISHELL-1.
- El modelo solo cubre mandarín; no soporta otros idiomas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/maxwellziweiwei/Conformer-CTC-v1
- Checkpoint: https://huggingface.co/maxwellziweiwei/Conformer-CTC-v1/blob/main/best-20.pt
- Configuración: https://huggingface.co/maxwellziweiwei/Conformer-CTC-v1/blob/main/config.json
- Hiperparámetros: https://huggingface.co/maxwellziweiwei/Conformer-CTC-v1/blob/main/hyper-p.json
- Tokenizador: https://huggingface.co/maxwellziweiwei/Conformer-CTC-v1/blob/main/tokenizer.tknz
- Toolkit CAT: https://github.com/thu-spmi/CAT
- Receta AISHELL de CAT: https://github.com/thu-spmi/CAT/tree/master/egs/aishell
