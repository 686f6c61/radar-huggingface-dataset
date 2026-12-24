# cyttic/hmt-trocrctc-stroke1-s42

## Resumen

`cyttic/hmt-trocrctc-stroke1-s42` es un modelo de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) en hebreo, publicado por el usuario `cyttic` dentro de un estudio de aumento de datos denominado "htr-metrics-transfer, wave 1". El modelo combina la arquitectura TrOCR con un cabezal de entrenamiento CTC y se ha entrenado sobre la escisión `cyttic/hhd-optionb-split`, excluyendo los escritores del conjunto de desarrollo, con la variante de aumento de datos `stroke1` y la semilla 42. Sobre el conjunto de test HHD Option-B, con decodificación voraz y sin modelo de lenguaje, obtiene un CER de 0,1129 y un WER de 0,4659.

Con 87.279.756 parámetros y un repositorio de 0,3 GB en formato safetensors, se trata de una variante experimental de tamaño moderado orientada a la transcripción de líneas o regiones de manuscrito hebreo. Su relevancia es acotada: no es un lanzamiento de producción, sino un punto de comparación reutilizable para medir cómo distintas estrategias de aumento (en este caso `stroke1`) transfieren a las métricas de transcripción, y su publicación permite replicar y contrastar resultados con el archivo `results.json` mencionado en la model card.

La licencia `cc-by-nc-sa-4.0` restringe el uso comercial y obliga a compartir igual, por lo que su interés principal es académico y de investigación en HTR hebreo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TrOCR con cabezal CTC (según la denominación `trocrctc` y la etiqueta `ctc` de la model card) |
| Parametros totales | 87.279.756 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hebreo (`he`) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0,3 GB |
| Pipeline declarado en el Hub | no disponible |
| Etiquetas | htr, ctc |

## Arquitectura y entrenamiento

El modelo sigue el esquema TrOCR (encoder de imágenes tipo ViT y decoder transformer) con un cabezal de pérdida CTC, tal y como indica el identificador `trocrctc` y la etiqueta `ctc`. No se proporcionan en la información disponible detalles sobre el número de capas, dimensión oculta, tamaño de parche, resolución de entrada ni sobre el encoder visual concreto empleado; tampoco se indica si se partió de pesos preentrenados o se entrenó desde cero.

El entrenamiento se realizó sobre la escisión `cyttic/hhd-optionb-split`, excluyendo los escritores del conjunto de desarrollo para evitar fuga de identidad entre particiones. Se aplicó la estrategia de aumento `stroke1` y la semilla 42, en el marco del estudio "htr-metrics-transfer, wave 1". La evaluación se hizo sobre el test HHD Option-B con decodificación voraz y sin modelo de lenguaje, obteniendo CER 0,1129 y WER 0,4659. No consta información sobre número de tokens, épocas, datos de RLHF/DPO ni otras innovaciones técnicas.

## Capacidades

- Reconocimiento de texto manuscrito en hebreo (transcripción de imagen a secuencia de caracteres).
- Decodificación CTC con salida greedy, pensada para ser combinada o no con modelos de lenguaje externos.
- Entrenamiento específico para generalización en métricas de transcripción bajo un régimen de aumento concreto (`stroke1`).
- Evaluación reproducible mediante las métricas CER y WER reportadas en la model card.
- No se documenta soporte de generación libre de texto, visión general, tool calling, agentes, razonamiento multi-paso, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigación en HTR hebreo: servir como punto de referencia (ablation) para medir el efecto del aumento `stroke1` frente a otras variantes del mismo estudio, comparando CER y WER sobre el test HHD Option-B.
- Replicación de experimentos: con la semilla 42 fija y el repositorio de 0,3 GB en safetensors, permite reproducir el resultado CER 0,1129 / WER 0,4659 y validar pipelines de evaluación propios.
- Transcripción de líneas manuscritas hebreas en proyectos de digitalización de archivos, siempre que se acepte la restricción no comercial de la licencia.
- Evaluación de decodificación CTC: al publicarse las métricas sin modelo de lenguaje, es útil como línea base para estudiar cuánto mejora la salida al acoplar un modelo de lenguaje externo.
- Educación y prototipado: permite montar demostraciones de transcripción hebrea con modelos de tamaño moderado (87,3 M de parámetros) en entornos de laboratorio.
- Estudio de transferencia de métricas entre dominios o escritores: el diseño train/dev/test con escritores separados lo hace adecuado para analizar robustez frente a escritores no vistos.

## Benchmarks y rendimiento

| Conjunto | Decodificacion | CER | WER |
|---|---|---|---|
| HHD Option-B test | Greedy, sin LM | 0,1129 | 0,4659 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 87,3 M de parámetros, en precisión completa (fp32) los pesos ocupan aproximadamente 0,35 GB, por lo que la inferencia cabe holgadamente en tarjetas consumidoras; esta estimación se deriva del recuento de parámetros del Hub, no de datos del autor.
- GPU recomendadas: no disponibles en la información proporcionada.
- GPU de consumo: por tamaño, debería caber en cualquier GPU consumidora actual con al menos 2-4 GB de VRAM disponibles; no se confirma en la model card.
- Opciones de despliegue: el formato safetensors permite carga con la librería de transformers; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/hmt-trocrctc-stroke1-s42 | 87,3 M | no disponible | CER 0,1129 / WER 0,4659 (HHD Option-B, greedy, sin LM) | cc-by-nc-sa-4.0 | Hub de Hugging Face |
| Otras variantes del estudio htr-metrics-transfer | no disponible | no disponible | no disponible | no disponible | no disponible en la información dada |
| TrOCR estándar (base/large) | no disponible | no disponible | no disponible | no disponible | no disponible en la información dada |

No se dispone de datos suficientes para comparar con alternativas concretas de HTR hebreo; se indica "no disponible".

## Limitaciones y advertencias

- Licencia `cc-by-nc-sa-4.0`: prohíbe el uso comercial y exige compartir igual cualquier obra derivada, además de atribución.
- Ámbito lingüístico restringido al hebreo (`he`); no se documenta cobertura multilingüe.
- Métricas medidas únicamente con decodificación greedy y sin modelo de lenguaje; el rendimiento en producción con post-procesado o LM no está documentado.
- CER de 0,1129 y WER de 0,4659 indican un margen de error considerable, especialmente a nivel de palabra; no es apto para transcripción sin revisión humana en contextos críticos.
- Modelo experimental de un estudio de ablación (wave 1, semilla 42), sin pipeline declarado en el Hub ni descargas ni likes registrados en la información dada.
- No se especifican sesgos, datos de entrenamiento en detalle ni riesgos de alucinación propios de modelos generativos; al ser un modelo CTC de transcripción, el riesgo principal es la sustitución u omisión de caracteres.
- No se documentan requisitos de hardware, cuantizaciones soportadas ni latencia.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/hmt-trocrctc-stroke1-s42
- Dataset de entrenamiento referenciado: `cyttic/hhd-optionb-split` (no se proporciona URL directa en la información disponible)
- Archivo de resultados mencionado en la model card: `results.json` (no se proporciona URL directa)
