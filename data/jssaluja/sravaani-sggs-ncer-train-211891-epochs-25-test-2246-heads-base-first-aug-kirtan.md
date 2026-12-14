# jssaluja/sravaani-sggs-ncer-train-211891-epochs-25-test-2246-heads-base-first-aug-kirtan

## Resumen

El modelo `jssaluja/sravaani-sggs-ncer-train-211891-epochs-25-test-2246-heads-base-first-aug-kirtan` es un sistema de reconocimiento automático del habla (ASR) especializado en grabaciones de *Gurbani* en panyabí. Se trata de un ajuste fino (fine-tune) con cabecera CTC sobre el codificador FastConformer preentrenado SraVaani-1.0 de ARTPARK-IISc, al que se le ha sustituido el vocabulario original por uno nuevo de 512 piezas SentencePiece (BPE) orientado al léxico del Gurbani, junto con una cabecera CTC específica. El autor es `jssaluja`, y el modelo se distribuye a través de Hugging Face con la librería NeMo.

El problema que aborda es la transcripción fiable de discursos religiosos sij: distingue entre *Paath* (recitación) y *Kirtan* (canto devocional con acompañamiento musical), dos dominios acústicamente muy distintos y con vocabulario especializado. El modelo final es el promedio de los pesos de las épocas 21 a 25, decodificado con CTC voraz (greedy), y alcanza un WER global de 0,1360 sobre un conjunto de prueba privado de 2246 clips.

Es relevante porque los modelos ASR generalistas rinden mal en este dominio: el vocabulario sánscrito-panyabí, la música de fondo del Kirtan y la pronunciación litúrgica degradan el reconocimiento. Este fine-tune demuestra que un ajuste con vocabulario específico y datos privados puede reducir el WER a la mitad en pocas épocas (de 0,55 en la época 1 a 0,13 en la época 24). No obstante, el modelo es de nicho, con cero descargas y sin licencia declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (encoder) con cabecera CTC; fine-tune de SraVaani-1.0 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ASR por segmentos; no se declara ventana de audio) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | panyabí (código `pan`) |
| Licencia | no disponible |
| Formato de pesos | no disponible (repositorio NeMo, 147,4 GB; probablemente `.nemo`/checkpoints, no confirmado) |

## Arquitectura y entrenamiento

El modelo parte del codificador FastConformer de SraVaani-1.0, una variante eficiente del Conformer con atención por chunks que reduce el coste computacional en secuencias de audio largas. Sobre ese codificador se ha añadido una cabecera CTC nueva y se ha reemplazado el vocabulario por uno de 512 piezas SentencePiece (BPE) entrenado específicamente sobre texto de Gurbani. El ajuste se realizó sobre un corpus privado de habla panyabí de Gurbani, separado en dos dominios: Paath (1569 clips de evaluación) y Kirtan (677 clips). El modelo entregado es la media aritmética de los pesos de las épocas 21 a 25, una técnica de *checkpoint averaging* que suaviza el ruido de las últimas iteraciones y mejora la generalización.

La innovación destacable no está en la arquitectura, sino en el diseño del vocabulario y en la evaluación por dominios: se reportan métricas separadas para Paath y Kirtan, además de una prueba de "música" (117 clips solo musicales en los que el modelo no debería escribir nada) y cabeceras auxiliares para letras base y primeras letras. No se documentan datos sobre número de tokens de entrenamiento, composición exacta del dataset, ni uso de RLHF/DPO (no aplica en ASR CTC). La decodificación es CTC voraz, sin modelo de lenguaje externo.

## Capacidades

- Reconocimiento automático del habla en panyabí, con especialización en registros litúrgicos (Paath y Kirtan).
- Transcripción con vocabulario Gurbani de 512 piezas BPE, adaptado a términos sánscrito-panyabíes.
- Discriminación entre recitación y canto: el modelo mantiene WER distintos por dominio (0,1297 en Paath frente a 0,1734 en Kirtan).
- Robustez frente a música de fondo: solo 1 de 117 clips exclusivamente musicales produjo texto (0,85 %).
- Cabeceras auxiliares para letras base y primeras letras, pensadas para alinear la salida con la estructura del texto litúrgico.
- Salida CTC a nivel de carácter/subpalabra; no soporta puntuación ni normalización avanzada más allá de lo aprendido.
- No soporta tool calling, function calling, agentes, visión, audio de entrada más allá del propio ASR, ni modo de razonamiento.

## Casos de uso

- Transcripción de recitaciones de Paath: el modelo está entrenado con 1569 clips de este dominio y logra un WER de 0,1297, adecuado para digitalizar grabaciones de recitación con fines de archivo o accesibilidad.
- Subtitulado de sesiones de Kirtan: pese al acompañamiento musical, el WER de 0,1734 permite generar subtítulos aproximados en directo o en diferido para retransmisiones de congregaciones.
- Búsqueda sobre archivos de audio religiosos: transcribir un corpus histórico de grabaciones y construir un índice de texto para búsqueda por fragmentos; el vocabulario Gurbani reduce los errores en términos clave.
- Verificación de citas litúrgicas: al disponer de cabeceras de primeras letras y letras base, se puede alinear la transcripción con el texto canónico para validar que una recitación coincide con el pasaje esperado.
- Filtrado de contenido musical en pipelines de audio: la baja tasa de falsos positivos en clips musicales (0,85 %) permite usar el modelo como discriminador para separar voz de música en archivos mixtos.
- Investigación lingüística y fonética: las métricas desglosadas por dominio y por tipo de letra permiten estudiar patrones de error en panyabí litúrgico y comparar variantes de pronunciación.
- Prototipado de asistentes devocionales: integrar el modelo en una aplicación que transcriba la recitación del usuario y recupere el pasaje correspondiente, usando la salida CTC como entrada a un sistema de búsqueda.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto de prueba privado (2246 clips). Menor es mejor.

| Split | Clips | WER | CER | NCER | CCER | Clips musicales con texto |
|:--|--:|--:|--:|--:|--:|--:|
| Global | 2246 | 0,1360 | 0,0438 | 0,0297 | 0,0501 | - |
| Paath | 1569 | 0,1297 | 0,0392 | 0,0228 | 0,0451 | - |
| Kirtan | 677 | 0,1734 | 0,0708 | 0,0705 | 0,0797 | - |
| Música | 117 | - | - | - | - | 1 (0,85 %) |

Evolución del WER global por época (selección): época 1: 0,5500; época 5: 0,2542; época 10: 0,2354; época 15: 0,1643; época 20: 0,1509; época 24: 0,1351; época 25: 0,1421. El mejor resultado individual se obtiene en la época 24 (WER 0,1351), ligeramente mejor que la media de las épocas 21-25 (0,1360).

Cabeceras auxiliares (CER de letras):

| Split | CER letras base | Mismo, desde salida principal | CER primeras letras | Mismo, desde salida principal |
|:--|--:|--:|--:|--:|
| Global | 0,0274 | 0,0297 | 0,0282 | 0,0277 |
| Paath | 0,0198 | 0,0228 | 0,0212 | 0,0219 |
| Kirtan | 0,0720 | 0,0705 | 0,0702 | 0,0624 |

No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 147,4 GB, lo que sugiere checkpoints completos de entrenamiento; el modelo final probablemente sea mucho menor, pero no se declara.
- GPU recomendadas: no disponible. Por la arquitectura FastConformer y el tamaño típico de SraVaani, se espera que quepa en GPUs de gama media-alta, pero no hay confirmación.
- ¿Cabe en GPU de consumo? no disponible.
- Opciones de despliegue: NeMo (librería declarada); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a ASR).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. El modelo base SraVaani-1.0 (ARTPARK-IISc) es el único punto de referencia directo, pero no se incluyen sus métricas en esta ficha.

| Modelo | Parámetros | Contexto | WER (global) | Licencia | Disponibilidad |
|:--|:--|:--|:--|:--|:--|
| Este modelo | no disponible | no disponible | 0,1360 | no disponible | Hugging Face |
| SraVaani-1.0 (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia no declarada: no se puede confirmar el uso comercial; contactar con el autor antes de integrarlo en producción.
- Entrenado exclusivamente con datos privados de Gurbani: el rendimiento fuera de ese dominio (panyabí general, otros registros) es desconocido y probablemente peor.
- Sesgo de dominio: el vocabulario de 512 piezas BPE está sesgado hacia el léxico litúrgico; palabras coloquiales pueden tokenizarse mal y aumentar el WER.
- Riesgo de alucinación en audio musical: aunque bajo (1 de 117 clips), el modelo puede generar texto donde no hay voz.
- Métricas sobre conjunto de prueba privado no reproducible: los resultados no son verificables de forma independiente.
- Sin modelo de lenguaje externo en la decodificación: la salida CTC voraz puede contener errores ortográficos que un LM corregiría.
- Repositorio de 147,4 GB: la descarga y el almacenamiento son costosos; conviene verificar qué checkpoints son necesarios.
- Cero descargas y cero likes: no hay evidencia de uso en producción ni de validación por la comunidad.
- No soporta otros idiomas ni tareas más allá del ASR en panyabí.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jssaluja/sravaani-sggs-ncer-train-211891-epochs-25-test-2246-heads-base-first-aug-kirtan
- Modelo base SraVaani-1.0: https://huggingface.co/ARTPARK-IISc/SraVaani-1.0
- Librería NeMo (NVIDIA): no se incluye enlace en la información disponible
- Paper o blog del autor: no disponible
- Repositorio de código: no disponible
- Demo: no disponible
