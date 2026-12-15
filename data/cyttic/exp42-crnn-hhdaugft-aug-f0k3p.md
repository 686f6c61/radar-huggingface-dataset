# cyttic/exp42-crnn-hhdaugft-aug-f0k3p

## Resumen

`cyttic/exp42-crnn-hhdaugft-aug-f0k3p` es un modelo de reconocimiento óptico de caracteres manuscritos (HWR) basado en una arquitectura CRNN (red neuronal convolucional recurrente) con decodificación CTC, desarrollado por el usuario `cyttic` dentro de su serie de experimentos «Pinkas pilot» (exp42). El modelo está especializado en la lectura de líneas manuscritas del conjunto de datos Pinkas, un corpus de manuscritos históricos hebreos publicado en Zenodo en 2019.

Se trata de un ajuste fino (*finetune*) del checkpoint `cyttic/optionb-crnn-hhdonly-aug-s42` con semilla 42, entrenado sobre 108 líneas reales de tres páginas de adaptación, con aumento de datos activado en tiempo de entrenamiento (rotación A1, pliegue 0). El modelo tiene 5.329.926 parámetros y se distribuye en formato `safetensors` bajo licencia MIT.

Su relevancia es acotada: no es un modelo de lenguaje generalista, sino un componente especializado de un pipeline de transcripción documental histórica. Resulta útil para investigadores que trabajen en reconocimiento de escritura manuscrita hebrea y quieran reproducir o comparar el experimento exp42 con métricas de referencia (CER 0,1682 y WER 0,5082 en el conjunto de desarrollo).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision/línea, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre manuscritos hebreos del dataset Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura CRNN clásica para reconocimiento de texto en imágenes: capas convolucionales para extraer características visuales de la línea de texto, seguidas de capas recurrentes que modelan la secuencia y una cabeza de salida con decodificación CTC (Connectionist Temporal Classification) para alinear la predicción con la transcripción sin necesidad de segmentación por carácter.

El entrenamiento parte del checkpoint `cyttic/optionb-crnn-hhdonly-aug-s42` y realiza un ajuste fino con semilla 42 sobre 108 líneas reales procedentes de tres páginas de adaptación del corpus Pinkas. Se aplicó aumento de datos en tiempo de entrenamiento mediante el script `exp42_pinkas/pinkas_augment.py`, con rotación del pliegue A1. Las páginas reservadas para evaluación (*held-out*) fueron pinkas:Page 127_1, 122_2, 113_2, 121_1, 114_2 y 116_1. No se dispone de información sobre el número total de tokens, la composición completa del dataset ni el uso de técnicas de RLHF o DPO, que no aplican a este tipo de modelo.

## Capacidades

- Reconocimiento de texto manuscrito en líneas de imagen (transcripción *line-level*) mediante decodificación CTC.
- Especialización en manuscritos históricos hebreos del corpus Pinkas.
- Salida de transcripción alineada con la secuencia de entrada sin segmentación explícita.
- No dispone de generación de texto libre, razonamiento, código, matemáticas ni visión generalista.
- No soporta *tool calling* ni *function calling*.
- No soporta comportamiento de agente ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles; el entrenamiento se circunscribe al corpus Pinkas.
- No dispone de modo *thinking*, audio ni otras modalidades.

## Casos de uso

- Transcripción automatizada de manuscritos históricos hebreos: el modelo procesa líneas segmentadas del corpus Pinkas y devuelve la transcripción mediante CTC, adecuado para proyectos de digitalización de archivos comunitarios.
- Investigación en reconocimiento de escritura manuscrita (HWR): sirve como línea base reproducible del experimento exp42 para comparar variantes de aumento de datos y ajuste fino.
- Evaluación comparativa de arquitecturas CRNN: al publicar CER y WER en páginas reservadas, permite medir el impacto de la rotación A1 y del ajuste fino sobre el checkpoint base `optionb-crnn-hhdonly-aug-s42`.
- Pipeline de humanidades digitales: integrable como etapa de lectura de líneas dentro de un flujo mayor de segmentación de página y corrección posterior.
- Prototipado de sistemas de consulta documental: las transcripciones generadas pueden indexarse para búsqueda en archivos históricos.
- Validación de técnicas de aumento de datos: el modelo documenta explícitamente el uso de `pinkas_augment.py` y el pliegue de rotación, lo que facilita reproducir el efecto de la aumentación sobre el error de carácter.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0,1682 | Dev (3 páginas, 108 líneas, contraste estirado, decodificación greedy) |
| WER | 0,5082 | Dev (3 páginas, 108 líneas, contraste estirado, decodificación greedy) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible; no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 5,3 millones de parámetros el modelo es muy ligero y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU con al menos unos pocos GB de VRAM es suficiente.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU consumer moderna (el dato exacto no está en la información).
- Opciones de despliegue: no disponibles; el repo incluye `model.safetensors`, `results.json`, `dev_predictions.tsv` y el log de entrenamiento, pero no se documenta un runtime concreto (vLLM, llama.cpp, Ollama o TGI no aplican a un CRNN CTC).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cyttic/exp42-crnn-hhdaugft-aug-f0k3p` | 5.329.926 | no disponible | CER 0,1682 / WER 0,5082 (dev) | MIT | Hugging Face |
| `cyttic/optionb-crnn-hhdonly-aug-s42` (checkpoint base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Otros modelos HWR para Pinkas | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el entrenamiento se limita a 108 líneas de tres páginas, lo que implica un dominio muy estrecho y riesgo de sobreajuste a esas páginas.
- Riesgo de alucinación: en un modelo CTC no aplica la generación libre, pero sí puede producir transcripciones incorrectas o caracteres espurios en líneas fuera de distribución.
- Limitaciones de contexto o idioma: no es un modelo de lenguaje; no procesa texto como entrada ni mantiene contexto conversacional. El alcance lingüístico se restringe al corpus Pinkas.
- Restricciones de licencia: MIT permite uso comercial, pero el corpus Pinkas subyacente está bajo CC-BY-4.0 y requiere atribución (Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019).
- Caveats para producción: el rendimiento reportado (CER 0,1682, WER 0,5082) corresponde a un conjunto de desarrollo de solo tres páginas con preprocesado de contraste estirado y decodificación greedy; no hay garantía de generalización a otras páginas o condiciones de captura.
- No se documentan tipos de cuantización ni runtimes de despliegue, lo que dificulta su integración directa en producción sin trabajo adicional.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-hhdaugft-aug-f0k3p
- Checkpoint base: https://huggingface.co/cyttic/optionb-crnn-hhdonly-aug-s42
- Dataset Pinkas (Zenodo 2019, CC-BY-4.0): no disponible en la información proporcionada (referencia bibliográfica: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*)
