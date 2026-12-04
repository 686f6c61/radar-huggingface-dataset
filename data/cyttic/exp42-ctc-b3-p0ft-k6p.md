# cyttic/exp42-ctc-b3-p0ft-k6p

## Resumen

exp42-ctc-b3-p0ft-k6p es un modelo de reconocimiento óptico de escritura manuscrita (HTR, *handwritten text recognition*) desarrollado por el usuario cyttic dentro de una serie de experimentos denominada exp42. Se trata de un lector CTC basado en un backbone de tipo Vision Transformer (ViT) que ha sido afinado a partir del modelo `cyttic/exp39-ctc-human10bi-hhdgeom-llmgen-50k`, con semilla 42, sobre 136 líneas reales del corpus Pinkas correspondientes a 6 páginas adaptadas.

El modelo resuelve el problema de transcribir texto manuscrito histórico en hebreo (el corpus Pinkas recoge registros de comunidades judías) mediante una cabeza CTC sobre representaciones visuales. Su relevancia es acotada: es un checkpoint de investigación con métricas de validación modestas (CER 0,4119 y WER 0,9095 sobre 3 páginas de desarrollo), pensado para iterar dentro de una línea experimental más que para uso en producción.

Con 87,3 millones de parámetros y un repositorio de 0,3 GB, el modelo es ligero y desplegable en hardware modesto. La licencia MIT y el formato safetensors facilitan su reutilización, aunque la información pública sobre arquitectura detallada, datos de entrenamiento y benchmarks es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT con cabeza CTC (lector de escritura manuscrita) |
| Parametros totales | 87.279.756 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (corpus Pinkas, presumiblemente hebreo) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue un esquema de lector CTC (*Connectionist Temporal Classification*) con un backbone de tipo Vision Transformer, según se deduce de la model card ("vit CTC reader"). La cabeza CTC permite alinear secuencias de caracteres con la imagen de la línea de texto sin necesidad de segmentación explícita a nivel de carácter, lo que es habitual en HTR de documentos históricos.

El entrenamiento consistió en un ajuste fino (*finetune*) desde el checkpoint `cyttic/exp39-ctc-human10bi-hhdgeom-llmgen-50k`, con semilla 42 y sobre 136 líneas reales del corpus Pinkas distribuidas en 6 páginas adaptadas. No se especifican en la información disponible el número total de tokens de entrenamiento, la composición completa del dataset ni si se aplicaron técnicas de RLHF o DPO (poco probables en un modelo de reconocimiento). Tampoco se detalla si se empleó decodificación especulativa u otras innovaciones de inferencia.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) sobre imágenes de líneas de documentos históricos.
- Transcripción alineada a nivel de carácter mediante decodificación CTC (greedy en la evaluación reportada).
- Especialización en el corpus Pinkas (registros históricos de comunidades judías).
- No se documentan capacidades de generación de texto libre, razonamiento, código, matemáticas o visión general.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles; el entrenamiento se circunscribe al corpus Pinkas.
- No se documentan modos especiales (thinking, audio, etc.).

## Casos de uso

- Digitalización de archivos históricos: el modelo puede transcribir líneas manuscritas de documentos tipo Pinkas para alimentar repositorios digitales, aprovechando su especialización en ese corpus concreto.
- Investigación en HTR: sirve como punto de partida para experimentos de ajuste fino sobre otros corpus manuscritos, dado su tamaño reducido y licencia permisiva.
- Prototipado de pipelines de transcripción: al ser un checkpoint ligero (0,3 GB), permite iterar rápidamente en entornos de desarrollo sin grandes recursos de GPU.
- Evaluación comparativa de arquitecturas CTC: útil para contrastar variantes de backbone ViT y estrategias de adaptación de páginas en tareas de reconocimiento de escritura.
- Reproducción de experimentos: la inclusión de `results.json`, `dev_predictions.tsv` y el log de entrenamiento facilita la verificación de resultados por parte de otros investigadores.
- Análisis de documentos de comunidades históricas: apoyo a historiadores para extraer texto de registros manuscritos, siempre con revisión humana dada la tasa de error reportada.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son las métricas de validación sobre 3 páginas de desarrollo (108 líneas, con estiramiento de contraste, decodificación greedy):

| Metrica | Valor |
|---|---|
| CER (Character Error Rate) | 0,4119 |
| WER (Word Error Rate) | 0,9095 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, lo cual es esperable al tratarse de un modelo de reconocimiento visual y no de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (87,3 M de parámetros), aproximadamente 0,35 GB en fp32 y menos de 0,2 GB en fp16.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; no se requiere hardware de datacenter.
- Cabe en GPU de consumo: sí, en modelos como GTX 1650, RTX 3060, RTX 4090 o incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: al ser un modelo de visión con pesos safetensors, requiere un runtime compatible con la arquitectura ViT+CTC (por ejemplo, PyTorch o Transformers si la arquitectura está soportada); no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI, orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (HTR sobre corpus Pinkas) ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- Tasa de error elevada: CER de 0,4119 y WER de 0,9095 sobre el conjunto de desarrollo indican que la transcripción no es fiable sin revisión humana.
- Entrenamiento muy limitado: solo 136 líneas reales de 6 páginas, lo que reduce la generalización a otros documentos o estilos de escritura.
- Sesgos conocidos: no documentados, pero al entrenarse exclusivamente sobre el corpus Pinkas puede estar sesgado hacia ese tipo de manuscritos y caligrafías.
- Riesgo de alucinación: en modelos CTC el riesgo se manifiesta como sustituciones o inserciones de caracteres, no como texto inventado libre; aun así, la salida debe validarse.
- Limitaciones de contexto o idioma: no se documentan idiomas soportados; el uso fuera del dominio Pinkas es incierto.
- Restricciones de licencia: licencia MIT, que permite uso comercial y modificación, aunque el corpus de origen (Pinkas Dataset, Zenodo 2019) está bajo CC-BY-4.0 y requiere atribución.
- Caveat para producción: es un checkpoint experimental (exp42, run b3_k6_s42) sin pipeline declarado en Hugging Face; no se recomienda su uso en producción sin evaluación adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-ctc-b3-p0ft-k6p
- Modelo base: https://huggingface.co/cyttic/exp39-ctc-human10bi-hhdgeom-llmgen-50k
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): no se proporciona URL directa en la información disponible.
