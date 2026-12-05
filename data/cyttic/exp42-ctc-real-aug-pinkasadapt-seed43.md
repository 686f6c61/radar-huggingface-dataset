# cyttic/exp42-ctc-real-aug-pinkasadapt-seed43

## Resumen

exp42-ctc-real-aug-pinkasadapt-seed43 es un modelo de reconocimiento óptico de escritura manuscrita (HTR, por sus siglas en inglés) desarrollado por cyttic dentro de la línea experimental "Pinkas pilot" (experimento 42, ejecución `vit_real_aug_k18_s43`). Se trata de un lector CTC basado en Vision Transformer entrenado desde cero para transcribir líneas de texto manuscrito hebreo procedentes del dataset Pinkas, un corpus histórico de registros comunitarios judíos. El modelo resuelve el problema de la transcripción automática de manuscritos históricos, una tarea crítica para la digitalización y preservación de archivos documentales.

El modelo tiene 87.279.756 parámetros y se distribuye en formato safetensors con un tamaño de repositorio de 0,3 GB. La arquitectura combina un backbone ViT con una cabeza de decodificación CTC (Connectionist Temporal Classification), lo que permite alinear secuencias de imagen y texto sin necesidad de segmentación previa a nivel de carácter. El entrenamiento se realizó sobre 564 líneas reales del dataset Pinkas, correspondientes a 18 páginas adaptadas, con aumento de datos activado en tiempo de entrenamiento.

La relevancia de este modelo radica en su enfoque especializado: no es un modelo de propósito general, sino un artefacto de investigación orientado a un dominio muy concreto (manuscrito hebreo histórico). Su licencia MIT facilita la reutilización, aunque su rendimiento actual (CER de 0,1910 y WER de 0,5597 en el conjunto de desarrollo) indica que se encuentra en una fase temprana de desarrollo experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con cabeza de decodificacion CTC |
| Parametros totales | 87.279.756 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre manuscrito hebreo historico) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de Vision Transformer adaptada a reconocimiento de texto manuscrito linea a linea, con una cabeza de decodificacion CTC que permite mapear la secuencia visual directamente a la secuencia de caracteres sin necesidad de alineamiento explicito. El entrenamiento se realizó desde cero ("finetune from scratch") con semilla 43, sobre 564 líneas reales del dataset Pinkas distribuidas en 18 páginas adaptadas. Se aplicó aumento de datos en tiempo de entrenamiento mediante el script `exp42_pinkas/pinkas_augment.py`, lo que sugiere transformaciones geométricas y de contraste para mejorar la robustez frente a variaciones en la escritura.

El dataset Pinkas proviene de Rabaev, Kurar Barakat y El-Sana, publicado en Zenodo en 2019 bajo licencia CC-BY-4.0. No se especifica el número total de tokens de entrenamiento (no aplica en HTR), la composición exacta del corpus más allá de las 564 líneas mencionadas, ni si se emplearon técnicas de RLHF o DPO (poco habituales en HTR). La innovación técnica destacable es el uso de un ViT con CTC para un dominio de manuscrito histórico hebreo, un ámbito con escasez de modelos públicos especializados.

## Capacidades

- Transcripción de líneas de texto manuscrito hebreo histórico procedente del dataset Pinkas.
- Reconocimiento de escritura manuscrita a nivel de línea con alineamiento CTC (sin segmentación previa por caracteres).
- Robustez parcial frente a variaciones de contraste y transformaciones geométricas gracias al aumento de datos en entrenamiento.
- Salida de secuencia de caracteres directamente desde la imagen de la línea.
- No se ha documentado soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multimodales más allá de la entrada de imagen.
- No se ha documentado soporte multilingüe; el modelo está especializado en el dominio del manuscrito hebreo del corpus Pinkas.
- No dispone de modo "thinking" ni capacidades de audio o visión general.

## Casos de uso

- Digitalización de archivos históricos judíos: el modelo puede transcribir líneas de registros comunitarios (Pinkas) para alimentar bases de datos documentales, aprovechando su entrenamiento específico sobre este corpus.
- Investigación en humanidades digitales: permite a historiadores obtener transcripciones preliminares de manuscritos hebreos para su posterior revisión y anotación manual, reduciendo el esfuerzo de transcripción inicial.
- Preservación y accesibilidad: facilita la creación de versiones texto buscables de documentos históricos, mejorando el acceso para investigadores y público general.
- Entrenamiento de pipelines HTR: sirve como componente base o punto de partida para experimentos de reconocimiento de escritura manuscrita en otros corpus hebreos, dado su carácter experimental y licencia MIT.
- Evaluación comparativa de arquitecturas ViT+CTC: útil como referencia en estudios académicos que comparen enfoques de HTR sobre manuscritos históricos.
- Prototipado de sistemas de transcripción asistida: integrable en herramientas de edición que sugieran transcripciones automáticas a paleógrafos, que validarían y corregirían la salida.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0,1910 | Dev (3 paginas, 108 lineas, contraste estirado, greedy) |
| WER | 0,5597 | Dev (3 paginas, 108 lineas, contraste estirado, greedy) |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 87,3 M de parámetros, en fp32 ocuparía aproximadamente 0,35 GB de pesos, y en fp16 alrededor de 0,17 GB, más el coste de activaciones y del backbone ViT.
- GPU recomendadas: no disponible; por tamaño, cabría en GPUs de consumo como RTX 3060, RTX 4060 o superiores, así como en A100/H100 para lotes grandes.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 4-6 GB de VRAM, aunque no se ha confirmado oficialmente.
- Opciones de despliegue: no disponible; al ser un modelo ViT+CTC, requeriría un runtime personalizado (PyTorch, posiblemente ONNX Runtime) y no es directamente compatible con vLLM, llama.cpp u Ollama, orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de HTR especializados en manuscrito hebreo histórico con arquitectura ViT+CTC y licencia MIT.

## Limitaciones y advertencias

- Rendimiento limitado: CER de 0,1910 y WER de 0,5597 en el conjunto de desarrollo indican una tasa de error considerable, especialmente a nivel de palabra, lo que limita su uso en producción sin revisión humana.
- Entrenamiento sobre un corpus muy reducido (564 líneas), lo que aumenta el riesgo de sobreajuste y reduce la generalización a otros manuscritos o estilos de escritura.
- Dominio muy restringido: especializado en el corpus Pinkas; no se garantiza su funcionamiento en otros documentos hebreos, otras lenguas o escritura impresa.
- Sesgos conocidos: no documentados, pero al entrenarse sobre un corpus histórico concreto puede heredar sesgos de estilo, época y caligrafía de ese material.
- Riesgo de alucinación: en HTR, el modelo puede generar caracteres o palabras plausibles pero incorrectos, especialmente en zonas degradadas o con bajo contraste.
- Restricciones de licencia: licencia MIT, que permite uso comercial y modificación, pero el dataset Pinkas subyacente está bajo CC-BY-4.0, por lo que debe respetarse la atribución correspondiente.
- Caveat para producción: modelo experimental (0 descargas, 0 likes), sin documentación de estabilidad, sin pipeline declarado y sin garantías de mantenimiento; no recomendado para despliegues críticos sin validación adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-ctc-real-aug-pinkasadapt-seed43
- Dataset Pinkas (Zenodo 2019, Rabaev, Kurar Barakat, El-Sana): no se proporciona URL directa en la información disponible.
