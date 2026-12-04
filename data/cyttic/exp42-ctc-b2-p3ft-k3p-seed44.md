# cyttic/exp42-ctc-b2-p3ft-k3p-seed44

## Resumen

`exp42-ctc-b2-p3ft-k3p-seed44` es un modelo de reconocimiento óptico de escritura manuscrita (HTR, *handwritten text recognition*) desarrollado por el usuario `cyttic` dentro de la serie experimental "exp42". Se trata de un lector CTC basado en un codificador ViT (*Vision Transformer*) y afinado a partir del checkpoint `cyttic/exp42-ctc-p3-pinkasglyph-k3p-llmgen-50k`, con semilla 44 y sobre 83 líneas reales del corpus Pinkas repartidas en 3 páginas de adaptación.

El modelo resuelve la transcripción automática de manuscritos históricos hebreos del corpus Pinkas (registros comunitarios judíos), un dominio especialmente difícil por la variabilidad caligráfica, la presencia de abreviaturas y la baja disponibilidad de datos anotados. Su relevancia radica en que es un ejemplo de ajuste fino de bajo coste sobre un modelo base sintético, orientado a la adaptación a dominio con muy pocas muestras reales.

Con 87.279.756 parámetros (unos 87,3 M) y un repositorio de 0,3 GB, es un modelo compacto que puede ejecutarse en hardware modesto. La model card reporta sobre las páginas de desarrollo (3 páginas, 108 líneas, con contraste estirado y decodificación voraz) un CER de 0,3557 y un WER de 0,8800, métricas que reflejan la dificultad del corpus y el carácter exploratorio del experimento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT (Vision Transformer) con cabecera CTC para reconocimiento de texto manuscrito |
| Parametros totales | 87.279.756 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF u otras) |
| Idiomas soportados | no disponible (el corpus Pinkas es manuscrito hebreo, pero la model card no declara idiomas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un lector CTC con codificador ViT: la imagen de la línea manuscrita se procesa con un transformer visual y la secuencia resultante se decodifica mediante una capa CTC, sin mecanismo de atención autoregresivo en la salida. El modelo parte del checkpoint `cyttic/exp42-ctc-p3-pinkasglyph-k3p-llmgen-50k`, que actúa como base preentrenada, y se afina con 83 líneas reales del corpus Pinkas correspondientes a 3 páginas de adaptación.

El entrenamiento se identifica como la ejecución `b2_k3_s44` de la serie exp42, con semilla 44. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables en un modelo CTC de reconocimiento). Los datos proceden del *Pinkas Dataset* de Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019, licencia CC-BY-4.0). El repositorio incluye además `results.json`, `dev_predictions.tsv` y el registro de entrenamiento, lo que facilita la reproducibilidad del experimento.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) sobre imágenes de líneas de manuscritos históricos.
- Transcripción de documentos del corpus Pinkas (registros comunitarios judíos en hebreo manuscrito).
- Decodificación CTC voraz (*greedy*) sobre secuencias de caracteres.
- Adaptación a dominio mediante ajuste fino con pocas muestras reales.
- No se documentan capacidades de generación de texto libre, razonamiento, código, matemáticas, visión general, tool calling, agentes ni multimodalidad más allá del reconocimiento de imagen a texto.
- No se documentan capacidades multilingües declaradas.

## Casos de uso

- Digitalización de archivos históricos judíos: el modelo transcribe líneas manuscritas del corpus Pinkas, lo que permite indexar y buscar contenido en colecciones digitalizadas que de otro modo requerirían transcripción manual.
- Investigación en humanidades digitales: sirve como base para experimentos de HTR sobre manuscritos hebreos, comparando variantes de ajuste fino y semillas dentro de la serie exp42.
- Prototipado de pipelines de transcripción: al ser un modelo compacto (87 M de parámetros, 0,3 GB), puede integrarse en flujos de preprocesado de imágenes, segmentación de líneas y decodificación CTC sin infraestructura pesada.
- Generación de datos de entrenamiento: las predicciones sobre páginas de desarrollo (`dev_predictions.tsv`) pueden usarse para analizar errores y guiar la anotación de nuevas líneas reales.
- Evaluación comparativa de modelos HTR: las métricas CER/WER reportadas permiten situar variantes de la serie exp42 frente a otros lectores CTC en el mismo corpus.
- Reproducibilidad de experimentos: la inclusión de `results.json` y del registro de entrenamiento facilita replicar el ajuste fino con la semilla 44 y comparar con otras ejecuciones.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre las páginas de desarrollo (3 páginas, 108 líneas, contraste estirado, decodificación voraz):

| Metrica | Valor |
|---|---|
| CER (Character Error Rate) | 0,3557 |
| WER (Word Error Rate) | 0,8800 |
| Lineas de desarrollo | 108 |
| Paginas de desarrollo | 3 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 87,3 M de parámetros en precisión completa (fp32) los pesos ocupan aproximadamente 0,35 GB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; tarjetas como RTX 3060, RTX 4090, A100 o H100 no son necesarias pero funcionan sin problema.
- Cabe en GPU consumer: sí, en prácticamente todas las GPU modernas e incluso en CPU para volúmenes pequeños.
- Opciones de despliegue: no se documentan integraciones específicas (vLLM, llama.cpp, Ollama, TGI); al ser un modelo ViT+CTC en safetensors, requeriría un *wrapper* propio basado en PyTorch o Transformers.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. La serie exp42 del mismo autor (`cyttic/exp42-ctc-p3-pinkasglyph-k3p-llmgen-50k` como base) sería el punto de comparación natural, pero no se han publicado métricas de esa variante en esta ficha.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| exp42-ctc-b2-p3ft-k3p-seed44 | 87,3 M | no disponible | MIT | Hugging Face |
| Modelos alternativos | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El CER de 0,3557 y el WER de 0,8800 indican un rendimiento limitado: aproximadamente una de cada tres letras y casi nueve de cada diez palabras presentan errores en las páginas de desarrollo.
- El ajuste fino se realizó con solo 83 líneas reales de 3 páginas, lo que limita la generalización a otras páginas, escribas o estilos caligráficos.
- El modelo está especializado en el corpus Pinkas (hebreo manuscrito histórico); no se declara soporte para otros idiomas ni para texto impreso.
- Riesgo de alucinación en la decodificación CTC: el modelo puede producir secuencias plausibles pero incorrectas en líneas con baja calidad de imagen o caligrafía atípica.
- La evaluación se realizó con contraste estirado y decodificación voraz; no se documentan resultados con otras estrategias de decodificación ni con imágenes sin preprocesar.
- Licencia MIT: permite uso comercial, pero el corpus de entrenamiento (Pinkas Dataset) está bajo CC-BY-4.0, por lo que deben respetarse las condiciones de atribución de los datos originales.
- No se documentan sesgos específicos, pero al tratarse de un corpus histórico y religioso concreto, las transcripciones pueden reflejar particularidades léxicas y ortográficas de ese dominio.
- Es un modelo experimental (serie "exp42"), no un producto validado para producción; su uso en entornos reales requeriría validación adicional.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-ctc-b2-p3ft-k3p-seed44
- Modelo base: https://huggingface.co/cyttic/exp42-ctc-p3-pinkasglyph-k3p-llmgen-50k
- Pinkas Dataset (Zenodo, 2019): https://zenodo.org/records/3234345 (referencia citada en la model card; URL exacta no verificada en la información disponible)
