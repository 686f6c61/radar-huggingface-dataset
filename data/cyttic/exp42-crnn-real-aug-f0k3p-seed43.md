# cyttic/exp42-crnn-real-aug-f0k3p-seed43

## Resumen

exp42-crnn-real-aug-f0k3p-seed43 es un modelo de reconocimiento óptico de caracteres manuscritos (HTR, handwritten text recognition) desarrollado por cyttic en el marco del "Pinkas pilot (exp42)". Se trata de una red neuronal convolucional recurrente (CRNN) entrenada con la función de pérdida CTC para leer líneas de texto manuscrito del corpus Pinkas, un conjunto de documentos históricos hebreos anotados manualmente. El modelo se ha entrenado desde cero (finetune from scratch) con semilla 43 y aumentación de datos activada, sobre 108 líneas reales de 3 páginas del corpus.

El problema que aborda es la transcripción automática de manuscritos históricos, una tarea con alta variabilidad caligráfica y ruido de digitalización. Con 5.329.926 parámetros, es un modelo compacto orientado a una tarea muy específica de dominio, no a propósito general. Su relevancia es acotada: sirve como punto de partida reproducible para experimentos de HTR sobre el dataset Pinkas y para evaluar el efecto de la aumentación de datos en un lector CTC.

No es un modelo de lenguaje generativo ni un asistente conversacional; no dispone de ventana de contexto textual en el sentido habitual, sino de una entrada de imagen de línea de texto y una salida de secuencia de caracteres. La model card reporta un CER de 0,2413 y un WER de 0,6665 en el conjunto de desarrollo (3 páginas, 108 líneas, con estiramiento de contraste y decodificación greedy).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + recurrente) con CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de imagen de línea de texto, no contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dominio: manuscrito hebreo histórico del corpus Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un lector CRNN con CTC: una pila convolucional extrae características de la imagen de la línea manuscrita, una capa recurrente modela la secuencia temporal y una cabeza de clasificación con CTC produce la transcripción sin necesidad de alineación carácter a carácter. Se entrenó desde cero (no finetune desde un checkpoint previo, pese a la ambigüedad del término en la model card) con semilla 43 y aumentación de datos activada mediante el script `exp42_pinkas/pinkas_augment.py`.

Los datos de entrenamiento son 108 líneas reales de 3 páginas del corpus Pinkas, con una división de validación que retiene páginas concretas (Page 127_1, 122_2, 113_2, 121_1, 114_2 y 116_1) y un conjunto de desarrollo de 3 páginas y 108 líneas. La aumentación incluye una rotación A1 con fold 0. No se especifican en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables a un modelo CTC de HTR). La innovación destacable es el uso de aumentación geométrica sobre líneas manuscritas reales para mejorar la generalización con un volumen de datos muy reducido.

## Capacidades

- Reconocimiento de texto manuscrito en imágenes de líneas del corpus Pinkas (transcripción secuencia a secuencia).
- Decodificación CTC greedy sobre las predicciones del modelo.
- Entrenamiento y evaluación reproducibles con semilla fija (seed 43).
- Manejo de líneas con estiramiento de contraste como preprocesado de entrada.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingües declaradas.
- No dispone de modo thinking, visión general, audio ni otras capacidades especiales.

## Casos de uso

- Transcripción asistida de manuscritos históricos del corpus Pinkas: el modelo recibe imágenes de líneas y devuelve una hipótesis de transcripción que un paleógrafo puede corregir, reduciendo el coste de la transcripción manual en documentos hebreos históricos.
- Investigación en HTR con pocos datos: sirve como línea base reproducible (semilla 43, aumentación activada) para medir el impacto de nuevas técnicas de aumentación o arquitecturas sobre 108 líneas reales.
- Evaluación de pipelines de preprocesado: permite comparar el efecto del estiramiento de contraste y de la rotación A1 en el CER/WER del conjunto de desarrollo.
- Generación de datos sintéticos para aumento: las predicciones del modelo sobre páginas no vistas pueden usarse como pseudoetiquetas para ampliar el conjunto de entrenamiento en iteraciones posteriores.
- Docencia y experimentación en CTC: al ser un CRNN compacto de 5,3 M de parámetros, es adecuado para reproducir experimentos de HTR en entornos con recursos limitados.
- Integración en visores de archivo digital: el modelo puede conectarse a un visor que muestre la imagen de la línea junto a la transcripción propuesta para revisión humana.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0,2413 | Dev (3 páginas, 108 líneas, contraste estirado, greedy) |
| WER | 0,6665 | Dev (3 páginas, 108 líneas, contraste estirado, greedy) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no son aplicables a un modelo de HTR.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para 5,3 M de parámetros; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se requieren GPU dedicadas; una GPU integrada o CPU es suficiente para inferencia por línea.
- Cabe en GPU consumer: sí, en cualquier modelo (GTX 1050, RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: no se especifican en la información disponible; al ser safetensors, requiere cargar los pesos con la implementación del autor (no se documenta integración con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un CRNN).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (CRNN CTC para HTR sobre el corpus Pinkas) con parámetros, contexto, rendimiento y licencia documentados.

## Limitaciones y advertencias

- Entrenado sobre solo 108 líneas reales de 3 páginas del corpus Pinkas; la generalización a otras páginas, manuscritos o estilos caligráficos es muy limitada.
- CER de 0,2413 y WER de 0,6665 en desarrollo indican una tasa de error elevada; no es apto para transcripción sin revisión humana.
- Sesgos conocidos: no documentados, pero el dominio restringido implica sesgo hacia el estilo de escritura y la digitalización de las páginas de entrenamiento.
- Riesgo de alucinación: en un modelo CTC se manifiesta como sustituciones, inserciones y omisiones de caracteres, no como texto inventado libre.
- Limitaciones de idioma: no se declaran idiomas soportados; el dominio es manuscrito hebreo histórico del corpus Pinkas.
- Licencia MIT: permite uso comercial, pero el corpus Pinkas subyacente es CC-BY-4.0 y requiere atribución (Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019).
- Caveat para producción: el modelo está pensado como piloto de investigación (exp42), sin pipeline de despliegue documentado ni garantías de robustez fuera del conjunto de evaluación.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-aug-f0k3p-seed43
- Dataset Pinkas (Zenodo 2019, CC-BY-4.0): no disponible en la información proporcionada (referencia citada en la model card: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*)
- Repositorio del código de aumentación (`exp42_pinkas/pinkas_augment.py`): no disponible en la información proporcionada
- Paper, blog o demo: no disponible
