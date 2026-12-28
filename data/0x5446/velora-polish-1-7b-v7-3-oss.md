# 0x5446/Velora-Polish-1.7B-v7.3-OSS

## Resumen

Velora-Polish-1.7B-v7.3-OSS es un modelo de generacion de texto afinado por 0x5446 a partir de Velora-Polish-1.7B-v7.2-OSS, orientado a una tarea muy concreta: pulir transcripciones de voz dictadas, realizar traduccion en dos pasos y ejecutar comandos de voz en el cliente de escritorio Velora 2.2+ sobre Apple Silicon. No es un modelo generalista, sino un especialista quirurgico entrenado con un dataset de 970 filas (872 de entrenamiento y 98 de desarrollo), sin solapamiento, mediante un LoRA de rango 16 y alpha 32 fusionado en BF16.

El modelo se distribuye bajo licencia Apache 2.0 y esta pensado para el tramo de 8 a 16 GB de RAM en Apple Silicon (perfil Fast/Balanced). Su relevancia actual radica en que consigue, con 1.7B de parametros, metricas de formato y preservacion de contenido que el autor atribuye a su hermano mayor de 4B en la version anterior: WER de formato del 0.58% y exact match de preservacion del 96.3% en el benchmark Kanso-Dictation-Bench-v1.

La ficha se basa exclusivamente en la informacion publicada en la model card y en los metadatos de Hugging Face; los datos no disponibles se indican como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en Qwen3 (tag `qwen3`), ajustada mediante LoRA y fusionada en BF16 |
| Parametros totales | 1.7B (segun el nombre del modelo; recuento no verificado en la model card) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 en este repositorio; existe una variante MLX de 6 bits (~1.40 GB) en `0x5446/Velora-Polish-1.7B-v7.3-OSS-mlx-6bit` |
| Idiomas soportados | Ingles, chino, japones y coreano (segun metadatos); los benchmarks publicados cubren ingles y chino |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16); existe variante MLX 6-bit |

## Arquitectura y entrenamiento

El modelo parte de la familia Qwen3 y se obtiene mediante un ajuste LoRA sobre el checkpoint Velora-Polish-1.7B-v7.2-OSS, con rango 16, alpha 32, tasa de aprendizaje 6e-5 y 2 epocas. La fusion se realiza en CPU en BF16 sin perdida de precision, segun indica el autor. El dataset de entrenamiento es el mismo que el usado para el modelo hermano de 4B: 970 filas unicas, divididas en 872 de entrenamiento y 98 de desarrollo, con foco en tareas de limpieza de dictado (formato, autocorreccion, listas habladas, instrucciones entrecomilladas y preservacion de hechos).

No se documentan en la model card detalles sobre la composicion del dataset, el numero de tokens de entrenamiento, el uso de RLHF o DPO, ni innovaciones de atencion. El tag `speculative-decoding` sugiere que el modelo esta pensado para integrarse en pipelines con decodificacion especulativa dentro de Velora, pero no se aportan cifras de ganancia. La compatibilidad de formato se declara como `velora_format.txt = v7.2`, lo que lo hace intercambiable con Velora 2.2+.

## Capacidades

- Pulido de transcripciones de voz: corrige formato, puntuacion, autocorrecciones habladas y listas dictadas sin alterar el contenido factual.
- Traduccion en dos pasos, segun la descripcion del autor.
- Ejecucion de comandos de voz en el cliente Velora.
- Preservacion de hechos y de contenido original con metricas altas en los benchmarks publicados.
- Generacion de texto conversacional (pipeline `text-generation`).
- Integracion con decodificacion especulativa (tag `speculative-decoding`).
- Capacidades multilingues limitadas a ingles, chino, japones y coreano; los benchmarks solo cubren ingles y chino.
- Soporte de tool calling, agentes, razonamiento multi-paso, vision o audio: no disponible en la informacion publicada.

## Casos de uso

- Dictado por voz en Apple Silicon: el modelo limpia transcripciones en tiempo real en equipos de 8 a 16 GB de RAM, corrigiendo puntuacion y formato con un WER de formato del 0.58% en el benchmark Kanso-Dictation-Bench-v1.
- Autocorreccion de frases dictadas: en el split `self_correction` de EnviousWispr, el CER baja del 24.36% al 11.67% en ingles y del 34.45% al 15.24% en chino, lo que lo hace adecuado para usuarios que reformulan mientras dictan.
- Listas habladas: recall del 100% (114 de 114) en el split `spoken_list`, util para convertir enumeraciones dictadas en listas estructuradas.
- Comandos de voz en escritorio: el modelo esta disenado para el cliente Velora 2.2+, de modo que puede interpretar instrucciones dictadas y ejecutar acciones en la aplicacion.
- Traduccion en dos pasos en flujos de dictado: util para usuarios que dictan en un idioma y necesitan la salida en otro, con soporte declarado para ingles, chino, japones y coreano.
- Despliegue en portatiles Apple con MLX: la variante de 6 bits (~1.40 GB) permite ejecutar el modelo en equipos con 8 GB de RAM unificada, integrandolo en aplicaciones nativas de macOS.
- Preservacion de hechos en notas dictadas: con un exact match del 95.2% en el split de hechos, es adecuado para transcribir notas con cifras, nombres o referencias que no deben alterarse.

## Benchmarks y rendimiento

Resultados publicados por el autor (3,232 filas sin contaminacion, BF16, temperatura 0.0):

| Benchmark / metrica | 1.7B-v7.2-OSS | 1.7B-v7.3-OSS | Delta |
|---|---:|---:|---:|
| Kanso-Dictation-Bench-v1: Formatting WER (1,200) | 1.54% | 0.58% | -62.3% rel |
| Kanso-Dictation-Bench-v1: Formatting EM (1,200) | 63.3% | 65.9% | +2.6 pp |
| Kanso-Dictation-Bench-v1: Formatting Added Rate | 0.22% | 0.06% | -72.7% rel |
| Kanso-Dictation-Bench-v1: Facts EM / WER (250) | 83.2% / 2.58% | 95.2% / 0.82% | +12.0 pp EM / -68.2% WER |
| Kanso-Dictation-Bench-v1: Preservation EM / WER (300) | 84.0% / 1.02% | 96.3% / 0.08% | +12.3 pp EM / -92.2% WER |
| EnviousWispr: EN Pooled CER (1,462) | 3.99% | 2.36% | -40.9% rel |
| EnviousWispr: EN Exact Match | 31.7% | 47.9% | +16.2 pp |
| EnviousWispr: EN `self_correction` CER (219) | 24.36% | 11.67% | -12.69 pp |
| EnviousWispr: EN `quoted_instruction` CER (30) | 7.03% | 3.05% | -3.98 pp |
| EnviousWispr: EN `spoken_list` Recall / Prec | 94.7% / 99.1% | 100.0% / 99.1% | 114/114 recall |
| EnviousWispr: ZH Pooled CER (270) | 6.53% | 3.87% | -40.7% rel |
| EnviousWispr: ZH `self_correction` CER (40) | 34.45% | 15.24% | -19.21 pp |
| EnviousWispr: ZH `spoken_list` CER (22) | 12.70% | 2.04% | -10.66 pp |
| Guard Triggers (EN+ZH) | 8 | 1 | -87.5% |
| Velora Anti-Regression Suite | 10/10 | 10/10 | 100% pass |

El autor declara que estos resultados se obtuvieron en una evaluacion independiente de terceros, pero no se enlaza el codigo de evaluacion. No se publican resultados de benchmarks generalistas como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM/RAM: el modelo esta orientado a Apple Silicon con 8 a 16 GB de RAM unificada (perfil Fast/Balanced). El repositorio ocupa 3.5 GB en BF16; la variante MLX de 6 bits ocupa aproximadamente 1.40 GB.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4 y variantes Pro/Max) por el enfoque MLX. No se documentan requisitos para GPU NVIDIA o AMD.
- GPU de consumo: cabe en equipos Apple de 8 GB de RAM unificada con la cuantizacion de 6 bits; en BF16 requiere mas memoria de la disponible en configuraciones de 8 GB.
- Opciones de despliegue: MLX para Apple Silicon; el formato safetensors permite otros runners, aunque no se documentan en la model card.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultados clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Velora-Polish-1.7B-v7.3-OSS | 1.7B | No disponible | Formatting WER 0.58%; Facts EM 95.2%; Preservation EM 96.3% | Apache 2.0 | Hugging Face (BF16 y MLX 6-bit) |
| Velora-Polish-1.7B-v7.2-OSS | 1.7B | No disponible | Formatting WER 1.54%; Facts EM 83.2%; Preservation EM 84.0% | Apache 2.0 | Hugging Face |
| Velora-Polish-4B-v7.3-OSS | 4B | No disponible | Pensado para equipos de 24 GB o mas; mismo dataset de entrenamiento | Apache 2.0 | Hugging Face |
| Velora-Polish-4B-v7.2-OSS | 4B | No disponible | Baseline citado: Formatting WER 1.54% | Apache 2.0 | No disponible en la informacion proporcionada |

No se han identificado en la informacion proporcionada modelos comparables de terceros para la tarea especifica de pulido de dictado.

## Limitaciones y advertencias

- Modelo especializado: su entrenamiento se limita a 970 filas orientadas a pulido de dictado, traduccion en dos pasos y comandos de voz; no hay evidencia de rendimiento en tareas generales de razonamiento, codigo o matematicas.
- Cobertura idiomatica: los metadatos declaran ingles, chino, japones y coreano, pero los benchmarks publicados solo cubren ingles y chino; el rendimiento en japones y coreano no esta verificado.
- Ausencia de datos de contexto: no se especifica la longitud de contexto soportada, lo que impide planificar usos con entradas largas.
- Resultados autoinformados: los benchmarks proceden del autor y no se enlaza el codigo de evaluacion ni el dataset, por lo que no son reproducibles de forma independiente.
- Riesgo de alucinacion: no hay datos especificos; dado el enfoque en preservacion de contenido, el riesgo deberia ser bajo en tareas de dictado, pero no se ha medido fuera de ese dominio.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, pero no se ofrece garantia ni soporte.
- Dependencia del ecosistema Velora: la compatibilidad declarada es con `velora_format.txt = v7.2`; fuera de ese cliente, el comportamiento no esta documentado.
- Recuento de parametros no verificado: el metadato de Hugging Face indica que el recuento no esta comprobado, por lo que el tamano de 1.7B procede del nombre del modelo.
- Sin datos de sesgo: no se documentan sesgos conocidos.

## Enlaces

- Hugging Face: https://huggingface.co/0x5446/Velora-Polish-1.7B-v7.3-OSS
- Modelo base: https://huggingface.co/0x5446/Velora-Polish-1.7B-v7.2-OSS
- Variante MLX 6-bit: https://huggingface.co/0x5446/Velora-Polish-1.7B-v7.3-OSS-mlx-6bit
- Hermano 4B: https://huggingface.co/0x5446/Velora-Polish-4B-v7.3-OSS
- Codigo fuente: https://github.com/0x5446/velora
- Sitio web: https://velora.novabox.ai
