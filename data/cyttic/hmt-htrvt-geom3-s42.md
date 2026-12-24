# cyttic/hmt-htrvt-geom3-s42

## Resumen

cyttic/hmt-htrvt-geom3-s42 es un modelo de reconocimiento de texto manuscrito (HTR, Handwritten Text Recognition) entrenado con un cabezal CTC sobre un backbone denominado `htrvt`, desarrollado por el usuario cyttic en el marco de un estudio de aumento de datos llamado htr-metrics-transfer (oleada 1). El modelo concreto corresponde a la variante de aumento `geom3` con semilla 42, y su objetivo es transcribir líneas o regiones de texto manuscrito en hebreo (`he`).

El modelo se entrenó sobre el split de entrenamiento de `cyttic/hhd-optionb-split` excluyendo los escritores de desarrollo, y se evaluó sobre el conjunto de test HHD Option-B con decodificación greedy y sin modelo de lenguaje, obteniendo un CER de 0,0635 y un WER de 0,2828. Con 13.821.574 parámetros y un repositorio de aproximadamente 0,1 GB, es un modelo compacto orientado a investigación reproducible en HTR más que a uso generalista.

Su relevancia es acotada pero clara: sirve como punto de referencia reproducible para medir el efecto de aumentos geométricos sobre métricas de HTR y para experimentar con reconocimiento de manuscrito hebreo en entornos con recursos limitados. La licencia CC BY-NC-SA 4.0 restringe su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone `htrvt` con cabezal CTC (familia de reconocimiento de texto manuscrito; detalles internos no disponibles) |
| Parametros totales | 13.821.574 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el tamaño de entrada depende de la longitud de la línea o región de imagen; no se especifica) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | Hebreo (`he`) |
| Licencia | cc-by-nc-sa-4.0 (reconocimiento no comercial, compartir igual) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible indica que el modelo emplea un backbone identificado como `htrvt` y un cabezal de decodificación CTC (Connectionist Temporal Classification), el esquema habitual para mapear secuencias de tramas visuales a transcripciones sin alineamiento previo. No se documentan en la model card el número de capas, la dimensión de los estados ocultos, el mecanismo de atención ni las dimensiones de entrada, por lo que no es posible describir la arquitectura interna con precisión.

El entrenamiento se realizó sobre el conjunto `cyttic/hhd-optionb-split`, concretamente sobre el split de entrenamiento con exclusión de los escritores asignados a desarrollo, con el aumento de datos `geom3` (transformaciones geométricas) y semilla 42. La evaluación se hizo sobre el test HHD Option-B con decodificación greedy y sin modelo de lenguaje, lo que aísla la contribución del modelo acústico-visual. No se informa del número de tokens, epochs, función de pérdida detallada ni de si hubo etapas de ajuste adicionales.

## Capacidades

- Reconocimiento de texto manuscrito en hebreo a nivel de línea o región de imagen, mediante decodificación CTC.
- Salida de transcripción secuencial con decodificación greedy (sin modelo de lenguaje externo en los resultados reportados).
- Entrenamiento y evaluación reproducibles: la model card remite a un `results.json` con los detalles del experimento.
- Capacidad multilingüe: no, únicamente hebreo (`he`).
- Tool calling / function calling: no disponible; es un modelo de visión especializado, no un modelo de lenguaje generativo con interfaz de herramientas.
- Modo de razonamiento extendido: no disponible.
- Capacidades de visión general (VQA, descripción de imágenes): no disponibles; el modelo está restringido a HTR.

## Casos de uso

- Digitalización de archivos históricos en hebreo: el modelo puede transcribir líneas manuscritas escaneadas y alimentar pipelines de preservación documental, con un CER de 0,0635 sobre el test HHD Option-B.
- Evaluación de aumentos de datos en HTR: permite reproducir el estudio htr-metrics-transfer comparando la variante `geom3` frente a otros aumentos y semillas, usando el mismo split y protocolo de evaluación.
- Investigación sobre degradación de métricas entre variantes: el WER de 0,2828 frente a un CER de 0,0635 informa de la sensibilidad del modelo a errores de segmentación de palabras, útil para estudiar transferencia de métricas.
- Prototipado en recursos limitados: con 13,8 M de parámetros y 0,1 GB de repo, puede ejecutarse en entornos de desarrollo modestos para pruebas de concepto de transcripción hebrea.
- Generación de datos etiquetados asistida: transcribir lotes de imágenes y usar la salida como pre-etiquetado a revisar manualmente, reduciendo el coste de anotación en corpus hebreos.
- Benchmark interno de referencia: como baseline ligero para comparar futuros modelos HTR en hebreo entrenados con el mismo protocolo (HHD Option-B, greedy, sin LM).

## Benchmarks y rendimiento

| Metrica | Valor | Protocolo |
|---|---|---|
| CER | 0,0635 | HHD Option-B test, decodificacion greedy, sin LM |
| WER | 0,2828 | HHD Option-B test, decodificacion greedy, sin LM |

No se han publicado resultados adicionales de benchmarks (MMLU, HumanEval, GSM8K y similares no son aplicables a un modelo HTR) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; con 13,8 M de parámetros en safetensors (precisión no especificada), la huella de pesos es del orden de decenas de MB, muy por debajo de 1 GB.
- GPU recomendadas: no se especifican; el tamaño permite ejecución en cualquier GPU consumer actual y, previsiblemente, en CPU.
- Cabe en GPU consumer: sí, por tamaño de parámetros; no se documenta un requisito concreto de modelo (RTX 4090, RTX 3060, etc.).
- Opciones de despliegue: no disponible; al ser un modelo de visión con cabezal CTC no es directamente compatible con servidores de LLM como vLLM, llama.cpp, Ollama o TGI, que no soportan este tipo de arquitecturas.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento HTR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/hmt-htrvt-geom3-s42 | 13.821.574 | No disponible | CER 0,0635 / WER 0,2828 (HHD Option-B, greedy, sin LM) | CC BY-NC-SA 4.0 | Hugging Face |
| Otras variantes del estudio htr-metrics-transfer | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de modelos comparables en la información proporcionada; la única referencia interna es el propio estudio htr-metrics-transfer, del que esta ficha solo cubre la variante `htrvt` con aumento `geom3` y semilla 42.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohíbe el uso comercial y exige compartir igual las obras derivadas; no apta para productos comerciales sin permiso adicional.
- Idioma único: entrenado y evaluado solo en hebreo (`he`); no hay evidencia de generalización a otros idiomas o alfabetos.
- Evaluación sin modelo de lenguaje: las métricas reportadas (CER 0,0635, WER 0,2828) corresponden a decodificación greedy sin LM; con LM los resultados podrían variar, pero no se documenta.
- Riesgo de alucinación en transcripción: como todo modelo CTC, puede insertar, omitir o sustituir caracteres, especialmente en manuscritos degradados o con escritores fuera de la distribución de entrenamiento.
- Sesgo de escritores: el entrenamiento excluye los escritores de desarrollo, pero no se informa de la diversidad de escritores del conjunto de entrenamiento ni de su cobertura demográfica.
- Sin documentación de arquitectura: la ausencia de detalles sobre el backbone `htrvt` dificulta la reproducibilidad completa y la integración en frameworks estándar.
- Sin soporte de herramientas ni de agentes: no es un modelo de lenguaje; no debe usarse para tareas de generación, razonamiento o tool calling.
- Cero descargas y cero likes en el Hub: no hay evidencia de uso en producción ni de validación por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/hmt-htrvt-geom3-s42
- Dataset de entrenamiento referenciado: cyttic/hhd-optionb-split (no se proporciona URL directa en la información disponible)
- Archivo de resultados referenciado en la model card: `results.json` (no se proporciona URL directa en la información disponible)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
