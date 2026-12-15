# cyttic/exp42-crnn-hhdaugft-aug-k12p-seed43

## Resumen

`exp42-crnn-hhdaugft-aug-k12p-seed43` es un modelo de reconocimiento óptico de caracteres manuscritos (OCR/HWR) basado en una red convolucional recurrente (CRNN) con decodificación CTC, desarrollado por el usuario `cyttic`. Se trata de un ajuste fino (finetune) del modelo `cyttic/optionb-crnn-hhdonly-aug-s42` con semilla 43, entrenado sobre 326 líneas reales del dataset Pinkas (manuscritos hebreos históricos) procedentes de 12 páginas adaptadas.

El modelo resuelve la transcripción de texto manuscrito en documentos históricos del dataset Pinkas, un corpus de registros comunitarios judíos. Con 5.329.926 parámetros, es un modelo compacto orientado a lectura de líneas de texto, no a generación de lenguaje. Su relevancia radica en que demuestra un flujo de ajuste fino reproducible (semilla, augmentación, partición de datos) para un dominio muy específico y de bajo recurso, con métricas de evaluación publicadas (CER 0.1175, WER 0.3832 en el conjunto de desarrollo).

El repositorio incluye los pesos en formato `safetensors`, el fichero `results.json`, las predicciones de desarrollo (`dev_predictions.tsv`) y el registro de entrenamiento. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de lectura de lineas, no de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el dataset Pinkas es de manuscritos hebreos historicos) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura CRNN con cabeza CTC, un diseño clásico para reconocimiento de texto en imágenes: capas convolucionales para extraer características visuales de la línea de texto, seguidas de capas recurrentes que modelan la secuencia y una salida CTC que evita la necesidad de alineamiento carácter a carácter. No es un transformer ni un modelo de lenguaje; no genera texto libre, sino que transcribe imágenes de líneas manuscritas.

El entrenamiento parte de un checkpoint previo (`cyttic/optionb-crnn-hhdonly-aug-s42`) y aplica un ajuste fino con semilla 43 sobre 326 líneas reales de Pinkas extraídas de 12 páginas adaptadas. Se activó augmentación en tiempo de entrenamiento mediante el script `exp42_pinkas/pinkas_augment.py`. Los datos provienen del dataset Pinkas de Rabaev, Kurar Barakat y El-Sana (Zenodo 2019, CC-BY-4.0). No se dispone de información sobre el número total de tokens, la composición completa del dataset ni el uso de RLHF/DPO (no aplica a este tipo de modelo).

## Capacidades

- Reconocimiento de texto manuscrito en líneas de documentos históricos (transcripción de imagen a secuencia de caracteres).
- Decodificación CTC con estrategia greedy (según la model card, las métricas de desarrollo se calcularon con decodificación greedy).
- Ajuste específico al dominio Pinkas (manuscritos hebreos históricos).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo de razonamiento (thinking) ni capacidades de visión general más allá de la lectura de líneas.
- Capacidades multilingües: no disponibles; el entrenamiento se limita al dominio Pinkas.

## Casos de uso

- Digitalización de archivos históricos comunitarios: el modelo transcribe líneas manuscritas del dataset Pinkas, adecuado para proyectos de preservación documental con manuscritos hebreos históricos.
- Extracción de texto en pipelines de OCR especializado: puede integrarse como lector de líneas dentro de un flujo que primero detecte y recorte líneas de página y luego las pase al CRNN para transcripción.
- Investigación en reconocimiento de escritura histórica: sirve como punto de partida (checkpoint base) para ajustes finos con semillas y augmentación reproducibles, dado que el repositorio documenta semilla, datos y métricas.
- Evaluación comparativa de estrategias de augmentación: al estar entrenado con augmentación explícita y publicar `results.json` y `dev_predictions.tsv`, permite comparar el efecto de la augmentación frente a otros runs.
- Anotación asistida de corpus: las predicciones del modelo pueden servir como preanotaciones para revisión humana en la transcripción de nuevas páginas Pinkas.
- Prototipado de bajo coste: con ~5,3 millones de parámetros, es viable ejecutarlo en hardware modesto para pruebas de concepto de transcripción de líneas manuscritas.

## Benchmarks y rendimiento

Los únicos resultados publicados en la información disponible son los del conjunto de desarrollo (3 páginas, 108 líneas, con contraste estirado y decodificación greedy):

| Metrica | Valor |
|---|---|
| CER (Character Error Rate) | 0.1175 |
| WER (Word Error Rate) | 0.3832 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que no aplican a un modelo CRNN de OCR.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 5.329.926 parámetros en safetensors, el modelo es muy pequeño y cabe holgadamente en cualquier GPU consumer (estimación cualitativa, no dato publicado).
- GPU recomendadas: no disponible; por tamaño, cualquier GPU con unos pocos GB de VRAM sería suficiente.
- Cabe en GPU consumer: sí, por el tamaño reducido del modelo (no se especifica el modelo concreto de GPU).
- Opciones de despliegue: no disponible; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a modelos de lenguaje, no a CRNN de OCR).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. El modelo es un CRNN especializado en OCR de manuscritos Pinkas; no se han encontrado en los datos alternativas de la misma categoría con las que establecer una comparativa cuantitativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-hhdaugft-aug-k12p-seed43 | 5.329.926 | no disponible | CER 0.1175 / WER 0.3832 (dev) | MIT | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el modelo está entrenado exclusivamente con datos Pinkas, por lo que su comportamiento fuera de ese dominio es incierto.
- Riesgo de alucinación: en OCR, el riesgo se manifiesta como errores de transcripción (CER 0.1175 y WER 0.3832 en desarrollo indican una tasa de error no despreciable, especialmente a nivel de palabra).
- Limitaciones de contexto o idioma: no hay información sobre idiomas soportados; el entrenamiento se limita a manuscritos hebreos históricos del dataset Pinkas.
- Restricciones de licencia: el modelo es MIT, pero los datos de entrenamiento (Pinkas Dataset) son CC-BY-4.0, lo que exige atribución al usar derivados basados en esos datos.
- Caveats para producción: el conjunto de desarrollo es muy pequeño (3 páginas, 108 líneas), por lo que las métricas tienen alta incertidumbre; el modelo está ajustado sobre solo 326 líneas reales, lo que limita su generalización; no se documentan cuantizaciones ni herramientas de despliegue estándar para OCR.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-hhdaugft-aug-k12p-seed43
- Checkpoint base: https://huggingface.co/cyttic/optionb-crnn-hhdonly-aug-s42
- Dataset Pinkas (Zenodo 2019): no se proporciona URL directa en la información disponible; referencia: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0).
