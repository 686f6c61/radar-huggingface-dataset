# cyttic/optionb-kraken-hhdonly-s43

## Resumen

optionb-kraken-hhdonly-s43 es un modelo de reconocimiento de líneas de texto manuscrito (line recognizer) desarrollado por el usuario cyttic y construido sobre la versión 7.3 de Kraken, el motor open source de OCR para textos históricos y manuscritos. El modelo se ha entrenado desde cero con el comando `ketos train` empleando la red VGSL por defecto, con un tamaño de lote de 16, sobre el split HHD Option-B (conjunto `cyttic/hhd-optionb-split`): 3.872 líneas de entrenamiento, 949 líneas de desarrollo para early stopping (20 % de los escritores de train, semilla 42) y 955 líneas de test disjuntas por escritor y por párrafo.

El resultado principal es un CER de 0,0788 y un WER de 0,3259 medidos con jiwer sobre texto sin procesar en el conjunto de test. Se trata de un modelo de referencia interno ("baseline para el ítem de revisión #12") más que de un modelo de propósito general, por lo que su relevancia radica en servir como punto de comparación reproducible para experimentos de reconocimiento de escritura manual dentro de un flujo de trabajo con Kraken.

El repositorio tiene un tamaño de 0,0 GB, sin descargas ni likes en el momento de la consulta, y no incluye pipeline declarado ni idiomas especificados en los metadatos. La licencia es Creative Commons BY-NC-SA 4.0, lo que restringe el uso comercial.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red VGSL por defecto de Kraken (reconocimiento de líneas, CNN + capas recurrentes según la definición VGSL de Kraken 7.3) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de reconocimiento de líneas de imagen, no de texto) |
| Tipos de cuantizacion | no disponible (Kraken usa sus propios pesos de modelo, sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | no disponible (pesos nativos de Kraken/ketos, no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura por defecto de Kraken 7.3 para reconocimiento de líneas, especificada en formato VGSL (Variable-size Graph Specification Language). Es una red neuronal de visión configurada con `ketos train` y batch size 16, entrenada desde cero sobre imágenes de líneas de texto manuscrito con sus transcripciones. No se proporcionan detalles sobre el número de capas, canales, dimensiones de las capas recurrentes ni el total de parámetros.

El entrenamiento utilizó el split HHD Option-B: 3.872 líneas de entrenamiento, con parada temprana evaluada sobre 949 líneas de desarrollo (un 20 % de los escritores de entrenamiento, semilla 42). El mejor modelo se evaluó una única vez sobre 955 líneas de test, con separación estricta por escritor y por párrafo para evitar fuga de datos. No se menciona el uso de RLHF, DPO ni técnicas de aumento de datos o decodificación especulativa; se trata de un entrenamiento supervisado estándar de OCR con la métrica de parada temprana habitual de Kraken (normalmente CER en validación).

## Capacidades

- Reconocimiento de líneas de texto manuscrito a partir de imágenes, devolviendo transcripción textual.
- Evaluación reproducible sobre conjuntos disjuntos por escritor y párrafo (CER y WER calculados con jiwer sobre texto sin procesar).
- Integración con el ecosistema Kraken/ketos: puede cargarse con Kraken 7.3 y usarse en pipelines de OCR de documentos históricos.
- Soporte de segmentación y reconocimiento en flujos de Kraken (la segmentación depende del modelo de segmentación que se combine, no de este modelo).
- No dispone de tool calling, function calling, razonamiento multi-paso, agentes, visión general ni capacidades multilingües documentadas.
- No se documenta modo de pensamiento ni etiquetas think.

## Casos de uso

- Digitalización de manuscritos históricos: el modelo reconoce líneas de escritura manual y puede integrarse en pipelines de Kraken para transcribir fondos documentales, usando el CER de 0,0788 como referencia de calidad sobre el dominio HHD.
- Evaluación comparativa de modelos de OCR: al ser un baseline explícito para el ítem de revisión #12, permite medir el impacto de cambios en arquitectura, datos o hiperparámetros frente a un punto de partida documentado.
- Búsqueda de texto completo en archivos: combinado con un segmentador de líneas de Kraken, la transcripción resultante alimenta índices de búsqueda sobre documentos escaneados.
- Investigación en reconocimiento de escritura manuscrita: el split disjunto por escritor (955 líneas de test) sirve para validar la generalización a autores no vistos.
- Extracción de datos en proyectos de humanidades digitales: transcripción de cuadernos, registros y cartas para análisis de texto posterior, siempre que el uso sea no comercial por la licencia.
- Ensayos de reproducibilidad: las semillas (42 para el split, 43 para el entrenamiento), el tamaño de lote y el comando de entrenamiento están documentados, lo que facilita replicar el experimento en entornos de investigación.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0,0788 | Test: 955 líneas, disjuntas por escritor y párrafo |
| WER | 0,3259 | Test: 955 líneas, disjuntas por escritor y párrafo |

Las métricas se calcularon con jiwer sobre texto sin procesar. No se han publicado resultados de benchmarks adicionales ni comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser una red VGSL de Kraken 7.3 sin parámetros documentados, no puede estimarse con precisión. Por el tipo de modelo (reconocimiento de líneas, un modelo pequeño comparado con LLM), es probable que quepa en GPU de consumo, pero no se confirma en la información disponible.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: Kraken 7.3 (CLI `kraken` y API Python `kraken`), cargando el modelo de pesos de Kraken; el entrenamiento se realizó con `ketos train`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, ya que estos no soportan los pesos nativos de Kraken.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Datos de entrenamiento | CER (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| optionb-kraken-hhdonly-s43 | Reconocimiento de líneas Kraken 7.3 (VGSL) | HHD Option-B: 3.872 train / 949 dev / 955 test | 0,0788 (WER 0,3259) | CC-BY-NC-SA-4.0 | Hugging Face |
| Otros modelos Kraken/VGSL | Reconocimiento de líneas | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de modelos comparables publicados en la información proporcionada; la comparativa queda limitada a la referencia del propio autor como baseline interno.

## Limitaciones y advertencias

- Licencia CC-BY-NC-SA-4.0: prohíbe el uso comercial y obliga a compartir bajo la misma licencia cualquier obra derivada, además de exigir atribución.
- Alcance restringido al dominio HHD Option-B: el modelo se entrenó con 3.872 líneas de un conjunto concreto de escritores; su rendimiento fuera de ese dominio (otras manos, idiomas, formatos de documento) no está documentado.
- Idiomas no declarados en los metadatos: no puede asumirse que cubra un conjunto concreto de lenguas.
- Riesgo de alucinación en OCR: como todo modelo de reconocimiento, puede producir transcripciones plausibles pero incorrectas en líneas con ruido, caligrafía difícil o degradación de imagen; el WER de 0,3259 indica una tasa de error por palabra considerable.
- Repositorio de tamaño 0,0 GB: conviene verificar antes de usar que los pesos estén efectivamente publicados en el repositorio.
- Metadatos incompletos: sin pipeline, descargas ni likes, y sin documentación de parámetros, requisitos de hardware ni tipos de cuantización.
- No apto para tareas de generación de texto, razonamiento o agentes; es exclusivamente un reconocedor de líneas de imagen.

## Enlaces

- [Repositorio en Hugging Face](https://huggingface.co/cyttic/optionb-kraken-hhdonly-s43)
- [Conjunto de datos citado: cyttic/hhd-optionb-split](https://huggingface.co/datasets/cyttic/hhd-optionb-split)
