# cyttic/hmt-trocrscratch-elastic4-s42

## Resumen

`cyttic/hmt-trocrscratch-elastic4-s42` es un modelo de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) entrenado por el usuario cyttic como parte de un estudio de aumentación de datos denominado `htr-metrics-transfer`. El modelo parte de una inicialización tipo TrOCR (*TrOCR scratch*, es decir, sin pesos preentrenados de un modelo de visión-lenguaje) y se ha afinado con una estrategia de aumentación concreta (`elastic4`) y una semilla fija (42), lo que lo convierte en una réplica reproducible dentro de una matriz de experimentos.

El problema que aborda es la transcripción automática de manuscrito en hebreo (`he`), tarea en la que los modelos genéricos de OCR suelen degradarse por la escasez de datos anotados y la variabilidad caligráfica. La relevancia de esta ficha es acotada: no es un modelo de propósito general, sino un punto de control experimental cuyo valor está en servir de referencia para comparar el efecto de distintas aumentaciones sobre métricas de error a nivel de carácter (CER) y de palabra (WER).

Cuenta con 22.421.004 parámetros (aproximadamente 22,4 M), un repositorio de 0,1 GB en formato safetensors y una licencia CC BY-NC-SA 4.0, que restringe el uso comercial. La model card reporta un CER de 0,2013 y un WER de 0,7041 sobre el conjunto de test HHD Option-B con decodificación greedy y sin modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TrOCR desde cero (encoder de visión + decoder transformer para decodificación de texto); no se detalla la configuración interna |
| Parametros totales | 22.421.004 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se publican versiones GGUF ni cuantizadas) |
| Idiomas soportados | hebreo (`he`) |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue el paradigma TrOCR: un encoder visual procesa la imagen de la línea o región manuscrita y un decoder autorregresivo genera la secuencia de caracteres. La denominación `trocrscratch` indica que se entrenó desde inicialización aleatoria en lugar de partir de un checkpoint preentrenado, lo que explica el tamaño reducido (22,4 M de parámetros) y el enfoque en una única lengua.

El entrenamiento se realizó sobre el split de entrenamiento del dataset `cyttic/hhd-optionb-split`, excluyendo los escritores que componen el conjunto de desarrollo, con el fin de evitar fuga de información entre autores. La aumentación aplicada es `elastic4`, una variante de deformación elástica de las imágenes de entrada, y la semilla es 42. La decodificación empleada en la evaluación es greedy, sin modelo de lenguaje externo, lo que hace que las métricas reportadas reflejen la capacidad bruta del modelo. No se dispone de información sobre el número de tokens de texto, la composición completa del dataset ni el uso de técnicas de RLHF o DPO, que en una tarea HTR serían poco habituales.

## Capacidades

- Reconocimiento de texto manuscrito en hebreo a partir de imágenes, con salida de secuencia de caracteres.
- Entrenamiento y evaluación con decodificación CTC/greedy (el tag `ctc` aparece en los metadatos del repositorio).
- Evaluación reproducible mediante métricas CER y WER.
- Capacidad multilingüe: no disponible; el modelo está declarado únicamente para hebreo.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de razonamiento explícito (*thinking*): no disponible.
- Visión más allá de la lectura de manuscrito (descripción de imágenes, VQA): no disponible.

## Casos de uso

- Digitalización de archivos manuscritos en hebreo: el modelo puede transcribir líneas de documentos históricos o administrativos escaneados, y su CER de 0,2013 permite priorizar qué páginas requieren revisión humana.
- Investigación en aumentación de datos para HTR: al estar etiquetado con la variante `elastic4` y la semilla 42, sirve como punto de comparación controlado frente a otras aumentaciones del mismo estudio (`htr-metrics-transfer`).
- Reproducibilidad de experimentos académicos: el tamaño de 0,1 GB y los 22,4 M de parámetros permiten reentrenar y evaluar el modelo en un único equipo, facilitando la verificación de resultados.
- Prototipado de pipelines de OCR en hebreo: integrable como paso de reconocimiento en flujos que segmentan líneas y posteriormente aplican un modelo de lenguaje para corregir el WER elevado.
- Generación de datos sintéticos supervisados: las transcripciones del modelo pueden usarse como etiquetas preliminares en corpus no anotados, filtrando por confianza.
- Evaluación comparativa de decodificadores: al publicarse resultados sin LM, es una línea base útil para cuantificar la mejora que aporta añadir un modelo de lenguaje o un decodificador con haz de búsqueda.

## Benchmarks y rendimiento

| Conjunto | Decodificación | CER | WER |
|---|---|---|---|
| HHD Option-B test | Greedy, sin LM | 0,2013 | 0,7041 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible; estos no son aplicables a un modelo HTR.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (22,4 M de parámetros, aproximadamente 90 MB en fp32 y 45 MB en fp16); el cuello de botella real es la memoria del encoder visual durante el procesamiento por lotes.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; RTX 3060, RTX 4090, A100 o H100 funcionan sin problema.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer, e incluso en CPU para documentos de pocas páginas.
- Opciones de despliegue: inferencia con la librería `transformers` y `torch`; no se han publicado versiones GGUF, por lo que `llama.cpp` u Ollama no son aplicables directamente sin conversión previa.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/hmt-trocrscratch-elastic4-s42 | 22,4 M | no disponible | CER 0,2013 / WER 0,7041 en HHD Option-B test | CC BY-NC-SA 4.0 | Hugging Face |
| Otros checkpoints del estudio `htr-metrics-transfer` | no disponible | no disponible | no disponible | presumiblemente CC BY-NC-SA 4.0 | Hugging Face (cuenta cyttic) |
| TrOCR base preentrenado (Microsoft) | no disponible en esta ficha | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos suficientes para una comparativa numérica fiable con alternativas; la comparación más pertinente es frente al resto de variantes del mismo estudio de aumentación.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohíbe el uso comercial y exige compartir derivados con la misma licencia; cualquier aplicación en producción comercial requiere permiso del autor.
- WER de 0,7041: la tasa de error a nivel de palabra es muy elevada, por lo que la salida necesita corrección humana o un modelo de lenguaje posterior antes de considerarse utilizable.
- Entrenado sin LM y evaluado con decodificación greedy: las métricas pueden mejorar sustancialmente con haz de búsqueda o un LM, pero esos resultados no se han publicado.
- Sesgos conocidos: no disponibles; al entrenarse sobre un dataset concreto (`hhd-optionb-split`) y excluir los escritores de desarrollo, la generalización a caligrafías o dominios distintos no está garantizada.
- Ámbito lingüístico restringido al hebreo (`he`); no se ha validado en otras lenguas ni en texto impreso.
- Riesgo de alucinación: en HTR se traduce en sustituciones y omisiones de caracteres, especialmente en escritura cursiva o con solapamientos; el CER de 0,2013 implica una de cada cinco posiciones errónea.
- Modelo experimental sin usuario ni descargas en el Hub (`0` descargas, `0` likes): no hay evidencia de uso en producción ni soporte del autor.
- No se publican ni la longitud de contexto del decoder ni el número de épocas o tokens de entrenamiento, lo que limita la reproducibilidad completa del experimento.

## Enlaces

- [Hugging Face: cyttic/hmt-trocrscratch-elastic4-s42](https://huggingface.co/cyttic/hmt-trocrscratch-elastic4-s42)
- Dataset referenciado: `cyttic/hhd-optionb-split` (no se ha facilitado URL directa en la información disponible)
