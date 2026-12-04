# cyttic/exp42-crnn-real-k3p

## Resumen

exp42-crnn-real-k3p es un modelo de reconocimiento óptico de caracteres manuscritos (OCR/HTR) desarrollado por cyttic, una red neuronal convolucional recurrente (CRNN) con decodificación CTC entrenada para leer líneas de texto de manuscritos hebreos históricos del corpus Pinkas. Se trata de un modelo de investigación de muy pequeño tamaño (5,3 millones de parámetros) cuyo objetivo es transcribir líneas manuscritas a nivel de carácter, no un modelo de lenguaje generativo.

El modelo forma parte de una serie de experimentos (exp42) y se ha entrenado desde cero con 83 líneas reales del corpus Pinkas, con semilla 42, sobre 3 páginas del conjunto de adaptación. Sus resultados en el conjunto de desarrollo son modestos: CER de 0,4184 y WER de 0,9271, lo que indica que se trata de un piloto de viabilidad más que de un sistema listo para producción.

Su relevancia es acotada: sirve como referencia para quienes trabajan en HTR de manuscritos hebreos y quieran reproducir o comparar arquitecturas CRNN+CTC sobre el corpus Pinkas. No es un modelo de propósito general ni soporta generación de texto, tool calling ni capacidades multilingües más allá del dominio específico de su entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de lineas de imagen, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dominio: manuscrito hebreo del corpus Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con salida CTC, un esquema clásico en reconocimiento de texto manuscrito: capas convolucionales que extraen características de la imagen de la línea, seguidas de capas recurrentes que modelan la secuencia y una cabeza de clasificación por carácter decodificada con CTC (greedy decoding en la evaluación reportada). El modelo se ha entrenado desde cero (finetune from scratch) con semilla 42.

El conjunto de entrenamiento son 83 líneas reales del corpus Pinkas, distribuidas en 3 páginas del conjunto de adaptación. El conjunto de desarrollo consta de 3 páginas con 108 líneas, preprocesadas con estiramiento de contraste y decodificadas en modo greedy. Los datos provienen del Pinkas Dataset de Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019, CC-BY-4.0). No se documenta el número de tokens ni composición detallada del dataset, ni fases de RLHF o DPO (no aplicables a este tipo de modelo).

## Capacidades

- Reconocimiento de texto manuscrito a nivel de línea sobre imágenes de manuscritos hebreos del corpus Pinkas.
- Transcripción carácter a carácter mediante decodificación CTC greedy.
- Preprocesamiento asociado: las predicciones reportadas se obtuvieron con imágenes de contraste estirado.
- No soporta generación de texto libre, razonamiento, código ni matemáticas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles; el modelo está acotado al dominio del corpus de entrenamiento.
- No dispone de modo thinking, visión general, audio ni otras capacidades especiales.

## Casos de uso

- Investigación en HTR de manuscritos hebreos: sirve como línea base reproducible (semilla 42, arquitectura CRNN+CTC) para comparar nuevas arquitecturas sobre el corpus Pinkas.
- Reproducción de experimentos: al incluir results.json, dev_predictions.tsv y el log de entrenamiento, permite verificar y replicar los resultados reportados.
- Análisis de viabilidad de transcripción automática: con CER 0,4184 en dev, es útil para dimensionar el esfuerzo de anotación adicional necesario antes de plantear un sistema de producción.
- Prototipado de pipelines de digitalización: puede integrarse como etapa de transcripción preliminar en flujos de archivística que luego requieran corrección humana.
- Estudio comparativo de preprocesamiento: el uso de estiramiento de contraste documentado permite evaluar el impacto de técnicas de mejora de imagen en HTR.
- Docencia y experimentación: su tamaño reducido (5,3 M de parámetros) facilita ejecutarlo y modificarlo en entornos con recursos limitados para prácticas de OCR/HTR.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER (greedy) | 0,4184 | Dev: 3 paginas, 108 lineas |
| WER (greedy) | 0,9271 | Dev: 3 paginas, 108 lineas |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 5,3 M de parámetros, el modelo cabe holgadamente en cualquier GPU consumer (incluso < 1 GB en FP32).
- GPU recomendadas: cualquier GPU moderna; no requiere A100 ni H100. Una RTX 4090 o incluso una GPU integrada es suficiente.
- Cabe en GPU consumer: sí, en todas las gamas actuales.
- Opciones de despliegue: no se documentan; al ser un modelo CRNN específico, requeriría un wrapper de inferencia propio (PyTorch) más que servidores LLM como vLLM, TGI o llama.cpp.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables en la información facilitada, y las alternativas habituales de HTR hebreo (por ejemplo, modelos sobre el propio Pinkas Dataset) no cuentan con datos de rendimiento en esta ficha.

## Limitaciones y advertencias

- Rendimiento bajo en dev: CER 0,4184 y WER 0,9271 indican una tasa de error elevada; no es apto para transcripción automática sin revisión humana.
- Entrenamiento muy limitado: solo 83 líneas reales de 3 páginas, lo que reduce la generalización a otras páginas, estilos o manuscritos.
- Dominio estrecho: acotado al corpus Pinkas y a manuscritos hebreos; no debe esperarse buen rendimiento fuera de ese dominio.
- Riesgo de sobreajuste y sesgo hacia las particularidades de las 3 páginas de adaptación.
- Evaluación sobre solo 3 páginas de dev (108 líneas), por lo que las métricas tienen alta varianza.
- Licencia MIT: permite uso comercial, pero los datos de entrenamiento (Pinkas Dataset) están bajo CC-BY-4.0, lo que exige atribución.
- No se documentan sesgos adicionales, idiomas soportados ni comportamiento fuera de distribución.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en 2026; no hay evidencia de uso o validación por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-k3p
- Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): no se proporciona URL directa en la información disponible.
