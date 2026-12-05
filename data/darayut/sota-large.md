# Darayut/sota-large

## Resumen
karna-large (publicado en Hugging Face como Darayut/sota-large) es un reconocedor de voz CTC de 217 millones de parámetros para jemer y inglés, desarrollado por Netra Lab. Se obtiene podando estructuradamente el modelo Omnilingual ASR `omniASR_CTC_1B` de Meta hasta una dispersión de aproximadamente el 80% en el codificador, conservando el extractor convolucional y la cabeza CTC. El resultado es un modelo que corre en ONNX Runtime sobre CPU, sin necesidad de PyTorch, con un coste computacional de 12,9 GMAC por segundo de audio frente a los 50,3 del modelo original.

La relevancia del modelo está en la relación entre precisión y eficiencia: en jemer iguala prácticamente a su profesor afinado (1,33% de CER en DDD frente a 1,22%) con menos de una cuarta parte de los parámetros, mientras que en inglés pierde bastante precisión (18,15% de WER en FLEURS-en frente a 12,01% del profesor). Es, por tanto, una elección orientada a despliegue ligero en jemer, no un sustituto generalista del modelo base.

La arquitectura es un codificador estilo wav2vec2 con 48 capas transformer de anchura 1.280, vocabulario de 9.812 caracteres que cubre escritura jemer y latina, y anchuras por capa no uniformes tras la poda. La licencia es Apache 2.0 y el repositorio ocupa 2,8 GB con pesos en safetensors y ONNX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador transformer CTC estilo wav2vec2 (48 capas, anchura 1.280, pre-LayerNorm) con extractor convolucional de 7 capas y cabeza CTC |
| Parametros totales | 217.181.897 (217M); codificador de 205M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de ASR; procesa audio en ventanas, un frame cada 20 ms) |
| Tipos de cuantizacion | No disponible de forma explícita; se distribuye en ONNX y safetensors, ejecutable en bf16 |
| Idiomas soportados | Jemer (km) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX y safetensors |

## Arquitectura y entrenamiento
El modelo parte de `omniASR_CTC_1B` de Meta, un codificador CTC con vocabulario de 9.812 caracteres. La entrada es audio a 16 kHz que pasa por un extractor de 7 capas convolucionales que produce un frame cada 20 ms; se suma un codificador posicional convolucional y le siguen 48 capas transformer de anchura 1.280 con pre-LayerNorm, una LayerNorm final y la cabeza CTC. Tras la poda, cada capa tiene su propia anchura: por ejemplo, la capa 12 conserva 11 de 16 cabezas de atención y 3.788 de 5.120 unidades FFN. El extractor convolucional y la capa de salida quedan intactos.

El procedimiento sigue la receta de "Fine-tune Before Structured Pruning" (arXiv 2505.24111) con el método de poda de DPHuBERT (arXiv 2305.17651): primero se afina el modelo de 1B con CTC durante 62.000 pasos (el profesor); después se poda durante 12.000 pasos con compuertas Hard Concrete L0 sobre cabezas y unidades FFN, con una restricción de Lagrange aumentada que eleva la dispersión objetivo al 80% en los primeros 6.000 pasos, destilando del profesor con pérdida L1 − coseno en las capas 12, 24, 36 y 48; se eliminan definitivamente las unidades podadas; se destila otros 5.000 pasos con la máscara congelada; y finalmente se recupera durante 24.000 pasos con CTC más divergencia KL a nivel de frame respecto a la distribución del profesor. La mezcla de entrenamiento es 50/50 por idioma: jemer (DDD train y FLEURS-km train) e inglés (FLEURS-en train y LibriSpeech).

## Capacidades
- Reconocimiento de voz a texto en jemer e inglés con decodificación CTC voraz, sin modelo de lenguaje.
- Transcripción de audio a 16 kHz con resolución temporal de 20 ms por frame.
- Ejecución en CPU mediante ONNX Runtime con el paquete `netra-karna`, sin dependencia de PyTorch.
- Salida a nivel de carácter sobre un vocabulario de 9.812 entradas que cubre escritura jemer y latina.
- No soporta tool calling, function calling, razonamiento multi-paso ni agentes: es un modelo puramente ASR.
- No dispone de modo thinking, visión ni audio generativo.
- Capacidad multilingüe limitada a los dos idiomas entrenados.

## Casos de uso
- Transcripción de audio jemer en producción: el modelo ofrece un CER de 1,33% en DDD con solo 12,9 GMAC por segundo de audio, lo que permite procesar horas de audio en CPU sin GPU dedicada.
- Subtitulado y archivado de contenido en jemer: su resolución de 20 ms por frame y su vocabulario de 9.812 caracteres permiten alinear transcripciones con marcas temporales para vídeo y audio largo.
- Despliegue en dispositivos sin acelerador: al ejecutarse en ONNX Runtime sobre CPU, encaja en servidores modestos, contenedores o entornos edge donde no se puede instalar PyTorch ni reservar VRAM.
- Procesamiento por lotes de corpus de voz: la reducción de coste computacional frente al modelo de 1B (12,9 frente a 50,3 GMAC/s) abarata la transcripción masiva de conjuntos de datos jemer.
- Reconocimiento de voz bilingüe jemer-inglés en aplicaciones de atención al cliente o asistentes de voz, siempre que el dominio sea similar al de entrenamiento.
- Investigación en poda estructurada: sirve como referencia reproducible de la receta fine-tune-prune-distil para estudiar el equilibrio entre dispersión y precisión en ASR.

## Benchmarks y rendimiento
Decodificación CTC voraz, sin modelo de lenguaje. CER para jemer y WER para inglés, en porcentaje; menor es mejor.

| Modelo | Parametros | GMAC/s audio | DDD (km) | FLEURS-km | FLEURS-en | LibriSpeech test-clean | LibriSpeech test-other |
|---|---|---|---|---|---|---|---|
| `omniASR_CTC_1B` (original) | 975M | 50,3 | 5,95 | 11,26 | 12,38 | 4,40 | 8,87 |
| 1B afinado (profesor) | 975M | 50,3 | 1,22 | 7,77 | 12,01 | 3,54 | 7,96 |
| karna-large | 217M | 12,9 | 1,33 | 10,20 | 18,15 | 5,44 | 12,98 |

En jemer, karna-large queda a 0,11 puntos de su profesor sin podar en DDD y reduce el error a menos de la cuarta parte del modelo original. En inglés conserva mucha menos precisión, con entre 1,5 y 2 veces el WER del profesor y por detrás del modelo original. FLEURS-km y FLEURS-en son conjuntos dentro del dominio porque sus particiones de entrenamiento forman parte de la mezcla. La versión v2 mejora todos los conjuntos respecto a la primera publicación (204M; DDD 1,77, test-clean 6,07).

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita; con 217M parámetros, en bf16 los pesos ocupan aproximadamente 0,4 GB y en fp32 unos 0,9 GB, sin contar activaciones.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria es suficiente; A100, H100 y RTX 4090 quedan sobredimensionadas para este modelo.
- Cabe en GPU de consumo: sí, en cualquier RTX o GTX con memoria suficiente, e incluso en CPU.
- Opciones de despliegue: ONNX Runtime mediante el paquete `netra-karna` (vía recomendada), imagen Docker del proyecto, código PyTorch incluido en el repositorio. No es cargable con fairseq2 ni `omnilingual-asr` debido a las anchuras no uniformes por capa.
- Latencia y throughput: el modelo card incluye una gráfica de tiempo de inferencia para una locución de 60 s (batch 1, bf16, mediana de 20 ejecuciones) comparando 0% y 80% de dispersión, pero no se proporcionan cifras numéricas en el texto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/audio | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| karna-large | 217M | frames de 20 ms | DDD 1,33; FLEURS-en 18,15 | Apache 2.0 | Hugging Face, ONNX |
| `omniASR_CTC_1B` | 975M | frames de 20 ms | DDD 5,95; FLEURS-en 12,38 | No disponible | Hugging Face (Meta) |
| 1B afinado (profesor) | 975M | frames de 20 ms | DDD 1,22; FLEURS-en 12,01 | No disponible | Hugging Face |
| karna-base | No disponible | frames de 20 ms | No disponible | Apache 2.0 | Hugging Face (Netra-Lab) |

## Limitaciones y advertencias
- El rendimiento en inglés es claramente inferior al del modelo original y al del profesor; no es adecuado como ASR generalista en inglés.
- Solo cubre jemer e inglés; no hay soporte para otros idiomas pese al origen multilingüe del modelo base.
- No es cargable con fairseq2 ni con `omnilingual-asr` por las anchuras no uniformes; obliga a usar el paquete `karna` o el código PyTorch del repositorio.
- Riesgo de alucinación y errores en audio con ruido, acentos o dominios alejados de la mezcla de entrenamiento (DDD, FLEURS y LibriSpeech).
- Los conjuntos FLEURS-km y FLEURS-en son parcialmente dentro del dominio, lo que puede inflar las métricas reportadas.
- No se documentan sesgos específicos ni análisis de robustez por género, edad o dialecto.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base de Meta del que deriva.
- El repositorio tiene pocas descargas (181) y un solo like, por lo que la validación por la comunidad es escasa.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Darayut/sota-large
- Modelo base: https://huggingface.co/facebook/omniASR-CTC-1B
- Profesor afinado de la primera versión: https://huggingface.co/Darayut/omniASR-CTC-1B-km-en
- Modelo hermano: https://huggingface.co/Netra-Lab/karna-base
- Repositorio GitHub: https://github.com/netra-ai-lab/Karna
- Imagen Docker: https://github.com/netra-ai-lab/Karna/pkgs/container/karna
- Paquete PyPI: https://pypi.org/project/netra-karna/
- Paper de la receta de poda: https://arxiv.org/abs/2505.24111
- Paper del método de poda: https://arxiv.org/abs/2305.17651
- Dataset DDD: https://huggingface.co/datasets/Digital-Divide-Data/khmer-speech-dataset
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset LibriSpeech: https://huggingface.co/datasets/openslr/librispeech_asr
