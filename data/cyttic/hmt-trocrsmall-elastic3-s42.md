# cyttic/hmt-trocrsmall-elastic3-s42

## Resumen

`cyttic/hmt-trocrsmall-elastic3-s42` es un modelo de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) entrenado con un cabezal CTC, publicado por el autor cyttic dentro de un estudio de aumento de datos (*augmentation study*) denominado `htr-metrics-transfer`. El checkpoint concreto corresponde a la variante de arquitectura `trocrsmall`, con la estrategia de aumento `elastic3` y la semilla 42, y está orientado exclusivamente al idioma hebreo (`he`).

El modelo se entrenó sobre el split de entrenamiento del conjunto `cyttic/hhd-optionb-split` excluyendo los escritores de validación, y se evaluó sobre el conjunto de test HHD Option-B con decodificación greedy y sin modelo de lenguaje: CER 0,1524 y WER 0,5829. No es un modelo de propósito general sino un artefacto de investigación reproducible pensado para comparar el efecto de distintas políticas de aumento de datos en métricas de HTR.

Su relevancia es acotada pero clara para la comunidad de HTR: ofrece un punto de referencia reproducible (semilla fija, datos fijos, métricas publicadas) para estudiar transferencia de métricas entre configuraciones de aumento, y su tamaño reducido (22,4 M de parámetros, repo de 0,1 GB) permite reentrenarlo e inferirlo en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal para HTR con cabezal CTC (tipo `trocrsmall`; detalle interno de capas no disponible) |
| Parametros totales | 22.421.004 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de reconocimiento de línea/imagen, no de texto autorregresivo) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se publican variantes GGUF ni cuantizadas) |
| Idiomas soportados | Hebreo (`he`) |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un reconocedor de texto manuscrito con salida CTC (*Connectionist Temporal Classification*), lo que implica que mapea directamente una secuencia visual a una secuencia de caracteres sin necesidad de un decodificador autorregresivo. La etiqueta `trocrsmall` indica una variante pequeña de la familia de arquitecturas empleada por el autor, pero la model card no detalla el número de capas, dimensiones ocultas, mecanismo de atención ni resolución de entrada. Tampoco se especifica si el backbone es convolucional, transformer o híbrido.

El entrenamiento se realizó sobre `cyttic/hhd-optionb-split` (split de entrenamiento) excluyendo los escritores reservados para desarrollo, con la política de aumento `elastic3` y semilla 42. No se documenta el número de tokens, el tamaño del dataset, la composición de escritores ni si hubo etapas de ajuste fino adicionales. La evaluación publicada usa decodificación greedy y ningún modelo de lenguaje, lo que sitúa el resultado en un régimen de referencia sin post-procesado léxico.

## Capacidades

- Reconocimiento de texto manuscrito en hebreo a partir de imágenes, con salida de secuencia de caracteres mediante CTC.
- Evaluación cuantitativa con CER y WER sobre el conjunto HHD Option-B.
- Reproducibilidad experimental: semilla fija (42) y configuración de aumento documentada (`elastic3`).
- No soporta tool calling ni function calling.
- No está diseñado para razonamiento multi-paso ni uso como agente.
- No dispone de modo de razonamiento (*thinking*) ni capacidades de visión general más allá de la lectura de texto manuscrito.
- Multilingüismo: únicamente hebreo.

## Casos de uso

- Digitalización de manuscritos hebreos históricos: el modelo puede transcribir líneas de texto manuscrito escaneado a caracteres hebreos, sirviendo como primer paso de pipelines de OCR/HTR para archivos y bibliotecas.
- Línea base reproducible para investigación en aumento de datos: al estar asociado a una semilla y a una política de aumento concretas (`elastic3`), permite comparar el efecto de otras políticas (`elastic1`, `elastic2`, etc.) sobre CER y WER con el mismo split.
- Estudio de transferencia de métricas (`htr-metrics-transfer`): útil para analizar si las mejoras observadas en un conjunto de desarrollo se trasladan al conjunto de test HHD Option-B.
- Prototipado académico de HTR en hebreo: su tamaño (22,4 M de parámetros) permite entrenar y evaluar variantes en una GPU de gama media, facilitando experimentos de ablación.
- Evaluación de decodificación greedy frente a decodificación con modelo de lenguaje: el checkpoint publica métricas sin LM, por lo que sirve como referencia para medir la ganancia que aportaría un LM o un corrector ortográfico posterior.
- Filtrado y control de calidad en la anotación manual: puede usarse para pre-anotar líneas manuscritas y que un humano revise y corrija, reduciendo el coste de transcripción en proyectos de corpus hebreos.
- Extracción de texto en formularios o documentos manuscritos hebreos: aplicable a tareas de indexación y búsqueda sobre documentación escaneada, siempre que el texto sea de una sola línea o segmentado previamente.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Notas |
|---|---|---|---|
| CER | 0,1524 | HHD Option-B test | Decodificación greedy, sin modelo de lenguaje |
| WER | 0,5829 | HHD Option-B test | Decodificación greedy, sin modelo de lenguaje |

No consta el detalle de `results.json` en la información disponible, por lo que no se pueden presentar comparativas numéricas frente a otras variantes de aumento o frente a modelos externos.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 22,4 M de parámetros en safetensors (repo de 0,1 GB), la inferencia en FP32 requiere aproximadamente 0,09 GB de pesos más activaciones y memoria de imagen; en la práctica es inferior a 1 GB en la mayoría de configuraciones.
- GPU recomendadas: no se especifican requisitos oficiales; por tamaño, el modelo cabe holgadamente en GPUs de consumo como RTX 3060, RTX 4060 o RTX 4090, y también en GPUs de datacenter (A100, H100) aunque resulta sobredimensionado para ellas.
- Cabe en GPU de consumo: sí, prácticamente en cualquier GPU con más de 1-2 GB de VRAM, e incluso en CPU para lotes pequeños.
- Opciones de despliegue: no se documentan integraciones con vLLM, Ollama, llama.cpp ni TGI (no es un modelo de texto autorregresivo y solo se publican safetensors). El despliegue requiere cargar los pesos con la librería de PyTorch o el framework de HTR usado por el autor, que no se detalla en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/hmt-trocrsmall-elastic3-s42 | 22,4 M | No aplica (HTR CTC) | CER 0,1524 / WER 0,5829 en HHD Option-B test | CC BY-NC-SA 4.0 | Hub de Hugging Face (cyttic) |
| Otras variantes `trocrsmall` del autor (otras políticas de aumento o semillas) | No disponible | No disponible | No disponible | No disponible | Referenciadas en el estudio `htr-metrics-transfer`, datos no incluidos |
| Modelos generales de OCR multilingüe | No disponible | No disponible | No disponible | Varía según modelo | No disponible en la información proporcionada |

No se han identificado en la información proporcionada modelos comparables concretos con datos cuantitativos; la alternativa más directa serían las demás variantes del estudio del mismo autor, cuyos valores no se han publicado en esta ficha.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohíbe el uso comercial y obliga a compartir bajo la misma licencia (ShareAlike) las obras derivadas, además de exigir atribución. No es apta para productos comerciales sin permiso del autor.
- Ámbito lingüístico restringido: solo hebreo; cualquier uso con otro idioma no está respaldado por el entrenamiento ni por las métricas.
- Métricas de referencia moderadas: WER 0,5829 con decodificación greedy y sin modelo de lenguaje implica que una parte sustancial de las palabras no se recupera exactamente; el uso en producción requeriría post-procesado léxico o revisión humana.
- Dependencia del dataset y de los escritores: entrenado sobre `hhd-optionb-split` excluyendo escritores de desarrollo, por lo que la generalización a manuscritos de otros dominios, épocas o estilos caligráficos no está evaluada.
- Riesgo de alucinación en sentido OCR: el cabezal CTC puede producir sustituciones, inserciones o elisiones de caracteres en imágenes de baja calidad, especialmente en escritura cursiva o con ruido.
- Artefacto de investigación: el modelo forma parte de un estudio de aumento (`elastic3`, semilla 42) y no está pensado ni documentado como modelo de producción; la model card no describe el código de inferencia ni los preprocesados requeridos.
- Sesgos: no se documenta ningún análisis de sesgo; al depender de un único corpus de escritores, puede presentar peor rendimiento en estilos subrepresentados.
- Datos de despliegue escasos: no se especifican requisitos de hardware, latencia ni formato de entrada esperado (resolución, normalización de imagen), lo que dificulta una integración directa.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/hmt-trocrsmall-elastic3-s42
- Dataset de entrenamiento referenciado: `cyttic/hhd-optionb-split` (no se proporciona URL en la información disponible)
- No se proporcionan enlaces a papers, blogs, repositorios ni demos en la información disponible.
