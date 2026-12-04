# cyttic/optionb-crnn-hhdonly-s43

## Resumen

`cyttic/optionb-crnn-hhdonly-s43` es un modelo de reconocimiento óptico de caracteres manuscritos (HTR, *handwritten text recognition*) publicado por el usuario `cyttic` en Hugging Face. No es un modelo de lenguaje: se trata de una red neuronal convolucional recurrente (CRNN) con capa de salida CTC, diseñada para leer líneas completas de texto manuscrito y transcribirlas a texto digital. Su arquitectura sigue el estilo PyLaia, con cinco bloques convolucionales seguidos de una BiLSTM de tres capas.

El modelo se ha entrenado desde cero sobre el *split* "Option-B" del conjunto de datos HHD, publicado por el mismo autor como `cyttic/hhd-optionb-split`. El entrenamiento se realizó en dos fases: una primera con el 80 % de los escritores del conjunto de entrenamiento, seleccionando la mejor época (la 60) sobre el 20 % restante, y una segunda fase de 60 épocas sobre las 4821 líneas completas de entrenamiento. La semilla utilizada es la 43, de ahí el sufijo del nombre.

La relevancia de esta ficha es acotada: se trata de un modelo de nicho, con 5,3 millones de parámetros, cero descargas y cero *likes* en el momento de la consulta, y sin documentación más allá de la model card. Resulta útil como referencia para experimentos de HTR con arquitecturas CRNN+CTC sobre corpus pequeños, pero no es un modelo de propósito general ni compite con los grandes modelos multimodales actuales.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con CTC (5 bloques convolucionales + BiLSTM de 3 capas, estilo PyLaia) |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de líneas de imagen, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN clásica para HTR: cinco bloques convolucionales que extraen características de la imagen de la línea manuscrita, seguidos de una BiLSTM de tres capas que modela la secuencia temporal, y una capa de salida con decodificación CTC. Este esquema, popularizado por PyLaia, evita la necesidad de segmentar caracteres individuales y permite entrenar con transcripciones a nivel de línea.

El entrenamiento se realizó desde cero con semilla 43 sobre el *split* `cyttic/hhd-optionb-split`. La fase 1 usó el 80 % de los escritores del conjunto de entrenamiento y seleccionó la época 60 evaluando sobre el 20 % restante de escritores (validación por escritor, lo que mide mejor la generalización a manos no vistas). La fase 2 continuó durante 60 épocas sobre las 4821 líneas de entrenamiento completas. No se documentan detalles sobre número de tokens, composición del dataset, aumento de datos ni técnicas de regularización más allá de lo indicado. La entrada de test se describe como "contrast-stretched", es decir, con estiramiento de contraste aplicado antes de la inferencia.

## Capacidades

- Reconocimiento de texto manuscrito a nivel de línea completa (transcripción de imágenes a texto).
- Decodificación CTC codiciosa (*greedy*) documentada en la model card.
- Entrenamiento y evaluación sobre escritores no vistos (validación por escritor), lo que indica cierta capacidad de generalización a nuevas manos dentro del dominio HHD.
- No se documenta soporte de *tool calling*, agentes, razonamiento multi-paso, visión general, audio ni modo *thinking*.
- Capacidades multilingües: no disponibles; el modelo está entrenado sobre un corpus concreto y no se especifica el idioma.

## Casos de uso

- Digitalización de archivos manuscritos históricos: el modelo puede transcribir líneas segmentadas de documentos escaneados, siempre que el dominio se parezca al corpus HHD; su tamaño reducido (5,3 M de parámetros) permite ejecutarlo en CPU.
- Transcripción de formularios y notas manuscritas en *pipelines* de digitalización por lotes: al ser un CRNN+CTC, procesa líneas de forma independiente y se integra bien en flujos con segmentación previa de líneas.
- Investigación en HTR: sirve como *baseline* reproducible (semilla 43, dos fases de entrenamiento) para comparar arquitecturas CRNN frente a modelos basados en *transformers*.
- Evaluación de técnicas de preprocesado: la model card menciona entrada con estiramiento de contraste, por lo que es útil para estudiar el impacto del preprocesado en el CER.
- Prototipado educativo: por su tamaño y licencia MIT, es adecuado para demostraciones de reconocimiento de escritura en cursos o talleres.
- Despliegue en entornos con recursos limitados: con 5,3 M de parámetros cabe en dispositivos de borde o CPU, aunque no se publican latencias.

## Benchmarks y rendimiento

Los únicos datos publicados corresponden al conjunto de test del *split* Option-B (955 líneas, decodificación *greedy*, entrada con estiramiento de contraste):

| Metrica | Valor |
|---|---|
| CER (Character Error Rate) | 0,0660 |
| WER (Word Error Rate) | 0,2863 |
| Conjunto de test | 955 líneas |
| Decodificacion | greedy |
| Mejor epoca (fase 1) | 60 |

No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 5,3 M de parámetros los pesos ocupan del orden de decenas de MB en *float32*, por lo que cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no se especifican; cualquier GPU moderna (RTX 3060 o superior) es más que suficiente. El modelo no aprovecha GPUs de datacenter como A100 u H100 de forma significativa.
- Cabe en GPU consumer: sí, en cualquier modelo con al menos unos cientos de MB de VRAM libre.
- Opciones de despliegue: no se documentan; al ser un modelo PyLaia-style con safetensors, requeriría cargarlo con el *framework* correspondiente (PyLaia o una implementación propia). No hay variantes GGUF ni soporte documentado en vLLM, llama.cpp, Ollama o TGI, que además no están orientados a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia de categoría, cabría comparar con otros modelos HTR basados en CRNN+CTC (por ejemplo, los publicados en el ecosistema PyLaia) o con modelos Transformer para HTR (TrOCR), pero no se han encontrado datos de rendimiento de esos modelos en la información disponible para establecer una comparación rigurosa.

| Modelo | Parametros | Contexto | CER (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/optionb-crnn-hhdonly-s43 | 5,3 M | no aplica | 0,0660 | MIT | Hugging Face |
| Alternativas HTR | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de nicho: cero descargas y cero *likes* en el momento de la consulta; sin validación externa por parte de la comunidad.
- Dominio restringido: entrenado sobre el corpus HHD con un *split* concreto; el rendimiento fuera de ese dominio (otras manos, otros idiomas, otros estilos de escritura) no está documentado y probablemente sea peor.
- Idioma no especificado: la model card no indica qué idioma o idiomas contiene el corpus, lo que limita su uso fuera de ese contexto.
- Riesgo de alucinación: como todo modelo CTC, puede producir transcripciones plausibles pero incorrectas, especialmente en palabras ambiguas o con escritura degradada; el WER de 0,2863 indica que cerca del 29 % de las palabras del test contienen algún error.
- Requiere segmentación previa de líneas: no procesa páginas completas de forma autónoma.
- Licencia MIT: permite uso comercial y modificación, pero conviene verificar las condiciones del corpus HHD subyacente, que no se detallan en la información disponible.
- Sin datos de cuantización ni de despliegue estándar: la integración en producción requiere trabajo adicional de *tooling*.
- Fecha de creación futura (2026-12-02) en los metadatos: conviene tratar las marcas temporales con cautela.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/optionb-crnn-hhdonly-s43
- *Split* del corpus: https://huggingface.co/cyttic/hhd-optionb-split
- PyLaia (framework de referencia para la arquitectura): https://github.com/jpuigcerver/PyLaia
- No se han encontrado otros enlaces (papers, blogs, demos) en la información disponible.
