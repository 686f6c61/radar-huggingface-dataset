# cyttic/hmt-htrvt-geom2-s43

## Resumen

`cyttic/hmt-htrvt-geom2-s43` es un modelo de reconocimiento de texto manuscrito (HTR, *Handwritten Text Recognition*) entrenado con un cabezal CTC y publicado por el autor `cyttic` dentro de un estudio sistemático de aumento de datos denominado `htr-metrics-transfer`. Concretamente corresponde a la variante de arquitectura `htrvt` con el esquema de aumento `geom2` y la semilla 43, y está entrenado sobre la partición de entrenamiento de `cyttic/hhd-optionb-split` excluyendo los escritores de desarrollo.

El modelo resuelve la transcripción automática de líneas o palabras manuscritas en hebreo (`he`), un idioma con alfabeto no latino y escritura de derecha a izquierda que suele quedar fuera de los pipelines HTR más comunes. Cuenta con 13.821.574 parámetros en pesos completos y un repositorio de 0,1 GB, lo que lo sitúa en la categoría de modelos ligeros aptos para inferencia en hardware modesto.

Su relevancia es doble: por un lado, ofrece una referencia reproducible (semilla y configuración de aumento explícitas) para medir el efecto de aumentos geométricos en HTR; por otro, publica métricas concretas sobre el conjunto de test HHD Option-B con decodificación greedy y sin modelo de lenguaje (CER 0,0597 y WER 0,2737). La licencia CC BY-NC-SA 4.0 restringe su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; cabezal CTC sobre red neuronal (variante `htrvt`) |
| Parametros totales | 13.821.574 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponibles; pesos en safetensors |
| Idiomas soportados | Hebreo (`he`) |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un sistema HTR con decodificación CTC, según las etiquetas `htr` y `ctc` de la model card. La etiqueta de estudio `htrvt` identifica la variante de arquitectura dentro del experimento, pero no se detalla en la información disponible su configuración interna (número de capas, dimensión oculta, mecanismo de atención o si emplea componentes convolucionales o transformer).

El entrenamiento forma parte del estudio `htr-metrics-transfer`, que evalúa la transferencia de métricas bajo distintos esquemas de aumento. Esta versión usa el aumento `geom2` y la semilla 43, y se entrenó sobre la partición de train de `cyttic/hhd-optionb-split` una vez eliminados los escritores del conjunto de desarrollo. La evaluación se realizó sobre el test HHD Option-B con decodificación greedy y sin modelo de lenguaje, obteniendo CER 0,0597 y WER 0,2737; los detalles completos se remiten a un archivo `results.json` no incluido en la información proporcionada.

## Capacidades

- Reconocimiento de texto manuscrito en hebreo (transcripción a caracteres y palabras).
- Decodificación CTC greedy sin necesidad de modelo de lenguaje externo.
- Entrenamiento reproducible con semilla fijada (43) dentro de un barrido de aumentos y arquitecturas.
- Evaluación comparativa entre configuraciones del mismo estudio para analizar la transferencia de métricas.
- No se documentan capacidades de generación de texto libre, razonamiento, código, matemáticas, visión genérica, tool calling, agentes ni modo de pensamiento.
- No se documenta capacidad de conversación multi-turno ni de procesamiento de audio.

## Casos de uso

- Digitalización de archivos manuscritos en hebreo: el modelo transcribe líneas o palabras procedentes de escaneos de documentos y reduce el trabajo manual de revisión, aprovechando su entrenamiento específico sobre el corpus HHD Option-B.
- Evaluación de pipelines HTR en producción: sirve como punto de referencia de decodificación greedy sin LM para medir cuánto aporta un modelo de lenguaje posterior (rescoring o corrección) frente a CER 0,0597 y WER 0,2737.
- Investigación sobre aumento de datos: al contrastar `geom2` con otros esquemas del mismo estudio bajo semillas controladas, permite aislar el efecto de las transformaciones geométricas en la precisión.
- Integración en aplicaciones de preservación cultural: transcripción de manuscritos históricos en hebreo en entornos de bajo presupuesto, ya que el modelo cabe en 0,1 GB de pesos y no exige GPU de gran memoria.
- Desarrollo de sistemas de búsqueda sobre corpus manuscritos: las transcripciones generadas pueden indexarse para recuperación documental en bibliotecas y archivos.
- Análisis de error por escritor y conjunto: el diseño del split (exclusión de escritores de dev) facilita diagnosticar el comportamiento del modelo ante escritores no vistos, útil para elaborar protocolos de validación.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| CER | 0,0597 | Test HHD Option-B, decodificacion greedy, sin LM |
| WER | 0,2737 | Test HHD Option-B, decodificacion greedy, sin LM |

No se han publicado resultados de benchmarks comparativos adicionales (por ejemplo, contra modelos HTR de terceros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 13,8 millones de parámetros en safetensors, la huella de pesos es de decenas de megabytes y la memoria necesaria vendrá dominada por las activaciones y el tamaño de las imágenes de entrada.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU consumer con al menos unos pocos gigabytes de VRAM debería ser suficiente.
- Cabe en GPU consumer: sí, previsiblemente en tarjetas básicas y en CPU, aunque no se especifica el tiempo de inferencia.
- Opciones de despliegue: no se documentan; al publicarse en safetensors, sería necesario cargar los pesos con la librería del autor o con un framework HTR compatible, no con llama.cpp, Ollama o vLLM (pensados para LLM).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Metrica publicada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/hmt-htrvt-geom2-s43 | 13,8 M | No disponible | CER 0,0597 / WER 0,2737 en HHD Option-B | CC BY-NC-SA 4.0 | Hugging Face |
| Otras variantes del estudio `hmt-*` de `cyttic` | No disponible | No disponible | No disponible | No disponible | Referenciadas solo por el identificador del experimento |
| Modelos HTR generic de otros autores | No disponible | No disponible | No disponible | No disponible | No disponible |

No hay comparativa cuantitativa con terceros en la información disponible; el `results.json` citado por el autor y el resto de variantes del estudio serían las referencias naturales para comparar.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohibido el uso comercial y obligatoria la reutilización con la misma licencia, lo que impide integrarlo en productos propietarios.
- Especialización cerrada: entrenado y etiquetado únicamente para hebreo; no hay evidencia de transferencia a otros idiomas o alfabetos.
- Evaluación limitada a un único conjunto (HHD Option-B test) con decodificación greedy: el rendimiento en datos reales de producción con otras distribuciones de escritura puede diferir.
- Riesgo de errores de reconocimiento en manuscritos con escritores no vistos o baja calidad de escaneo; la WER de 0,2737 indica que la revisión humana sigue siendo necesaria.
- Ausencia de información sobre preprocesado, normalización del texto de salida y requisitos de entrada (resolución, recorte de línea o palabra), lo que complica su integración directa.
- No hay documentación sobre sesgos, ni descripción de la arquitectura interna, ni latencias medidas.
- El repositorio no incluye guía de uso; el archivo `results.json` referido en la model card no está en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/hmt-htrvt-geom2-s43
