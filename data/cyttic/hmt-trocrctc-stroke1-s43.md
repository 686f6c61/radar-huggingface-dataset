# cyttic/hmt-trocrctc-stroke1-s43

## Resumen

`cyttic/hmt-trocrctc-stroke1-s43` es un modelo de reconocimiento de texto manuscrito (HTR, *Handwritten Text Recognition*) en hebreo, publicado por el usuario `cyttic` dentro de un estudio de aumento de datos denominado `htr-metrics-transfer`. El modelo emplea una arquitectura TrOCR con cabeza CTC (`trocrctc`) y decodificación voraz, orientada a transcribir lineas de escritura manuscrita en hebreo a texto digital con marcas de tiempo a nivel de carácter.

Forma parte de una serie de experimentos que varían la estrategia de aumento de datos (`stroke1`) y la semilla (`s43`), entrenados sobre el conjunto `cyttic/hhd-optionb-split` (partición Train de HHD Option-B, excluyendo los escritores de validación). Su relevancia es acotada pero concreta: documenta el efecto del aumento de datos sobre métricas HTR, con un CER de 0,1107 y un WER de 0,4539 en el test HHD Option-B sin modelo de lenguaje.

El modelo tiene 87,3 millones de parámetros, un peso de repositorio de 0,3 GB y capacidades únicamente de transcripción, sin generación de texto libre, tool calling ni propósito conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TrOCR con cabeza CTC (`trocrctc`) |
| Parametros totales | 87.279.756 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hebreo (`he`) |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue el patrón TrOCR con decodificación CTC: un codificador visual procesa la imagen de una línea manuscrita y una cabeza CTC produce la secuencia de caracteres sin necesidad de decodificador autoregresivo. La decodificación empleada en evaluación es voraz (*greedy*), sin modelo de lenguaje externo.

Se entrenó sobre la partición de entrenamiento de `cyttic/hhd-optionb-split`, excluyendo los escritores presentes en dev, y se evaluó sobre el conjunto de test HHD Option-B. La configuración experimental corresponde a una estrategia de aumento de datos `stroke1` y semilla `43`. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de ajuste adicionales como RLHF o DPO.

## Capacidades

- Transcripción de texto manuscrito en hebreo a nivel de línea.
- Salida a nivel de carácter con decodificación CTC voraz.
- No soporta generación de texto libre, razonamiento conversacional ni respuestas a instrucciones.
- No dispone de tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al hebreo.
- No dispone de modo de razonamiento (*thinking*), visión general ni audio.

## Casos de uso

- Digitalización de archivos manuscritos hebreos: transcribir líneas de documentos escaneados a texto plano para su indexación y búsqueda posterior.
- Procesamiento por lotes de colecciones históricas: aplicar el modelo línea a línea sobre imágenes segmentadas para generar transcripciones iniciales que después se revisan manualmente.
- Investigación en HTR sobre hebreo: usar el modelo como línea base experimental en comparaciones de técnicas de aumento de datos (`stroke1`) o semillas.
- Evaluación de métricas de transcripción: emplear el modelo para reproducir el CER (0,1107) y el WER (0,4539) reportados sobre HHD Option-B en experimentos controlados.
- Extracción de datos de formularios manuscritos: al procesar líneas aisladas, sirve como paso previo a pipelines de extracción estructurada.
- Corpus para entrenamiento de modelos posteriores: generar transcripciones automáticas de bajo coste que, tras corrección, alimenten otros sistemas de reconocimiento.

## Benchmarks y rendimiento

Evaluación reportada por el autor sobre HHD Option-B test, decodificación greedy, sin modelo de lenguaje:

| Metrica | Valor |
|---|---|
| CER | 0,1107 |
| WER | 0,4539 |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa: aproximadamente 350 MB para los 87,3 millones de parámetros en FP32 (0,3 GB de repositorio).
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el modelo cabe holgadamente en tarjetas consumer (RTX 3060, RTX 4090), así como en A100 o H100.
- También es viable la ejecución en CPU, dado el tamaño reducido del modelo.
- Opciones de despliegue: procesado directo con `transformers` y PyTorch; vLLM, llama.cpp u Ollama no están confirmados como soportados para esta arquitectura.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cyttic/hmt-trocrctc-stroke1-s43` | 87,3 M | no disponible | CER 0,1107; WER 0,4539 (HHD Option-B, sin LM) | CC BY-NC-SA 4.0 | Hugging Face (0 descargas, 0 likes) |
| Otros modelos HTR de la serie `cyttic` (otras semillas/aumentos) | no disponible | no disponible | no disponible | no disponible | no disponible |
| TrOCR original (microsoft) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No hay datos suficientes en la información proporcionada para comparar más allá de la serie experimental del propio autor.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: restringe el uso comercial y exige atribución y compartir igual.
- Solo hebreo: no debe emplearse con otros idiomas.
- Licencia incompatible con implementaciones que requieran deriva a otros modelos sin la misma licencia.
- El autor no documenta sesgos específicos, pero un modelo entrenado sobre un subconjunto de escritores puede generalizar peor ante otros escritores o estilos caligráficos.
- Riesgo de alucinación presente: la decodificación CTC puede producir caracteres incorrectos, especialmente con `WER` de 0,4539.
- Al ser una variante experimental de un estudio de aumento de datos y tener 0 descargas y 0 likes, no cuenta con validación comunitaria externa.
- No se documenta el preprocesado esperado de las imágenes ni la segmentación de línea; el uso en producción requiere procedimientos de entrada alineados con el entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/hmt-trocrctc-stroke1-s43
- No se han proporcionado otros enlaces relevantes (papers, blogs, repos o demos) en la información disponible.
