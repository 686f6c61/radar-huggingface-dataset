# Cis-Labs/prompt-compressor-bert-base-multilingual-cased

## Resumen

Prompt Compressor (mBERT) es un modelo de clasificación de tokens desarrollado por Cis-Labs que asigna a cada palabra de un prompt una probabilidad de "mantener" (keep probability), permitiendo eliminar las palabras menos informativas antes de enviar el contexto a un LLM. Se trata de un encoder BERT multilingüe de 177 millones de parámetros, afinado sobre `google-bert/bert-base-multilingual-cased`, que actúa como reemplazo directo (drop-in) de `microsoft/llmlingua-2-bert-base-multilingual-cased-meetingbank` con la misma arquitectura, velocidad y API de `llmlingua`, pero con datos de entrenamiento distintos.

La relevancia del modelo radica en su orientación a la reducción de costes en pipelines RAG y aplicaciones con contextos largos: comprime el contexto entre 2x y 3x antes de la llamada al LLM, lo que reduce el consumo de tokens de entrada. Frente al modelo de Microsoft, entrenado solo con transcripciones de reuniones en inglés, este cubre 18 idiomas y fuentes diversas (web, enciclopedia, reuniones, chat multi-turno), con licencia Apache-2.0 tanto en pesos como en datos de entrenamiento.

El modelo se posiciona como la variante pequeña de la familia: su hermano mayor `Cis-Labs/prompt-compressor-xlm-roberta-large` (560M parámetros) obtiene mejores resultados globales, mientras que esta versión de 178M está pensada para servir en CPU, exportación ONNX int8 de 178 MB y compresión en navegador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT (bert-base-multilingual-cased), cabeza de token-classification |
| Parametros totales | 177.341.186 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada de mBERT, típicamente 512 tokens por fragmento) |
| Tipos de cuantizacion | ONNX int8 (exportación de 178 MB); cuantizaciones adicionales no disponibles |
| Idiomas soportados | multilingual: en, fr, de, es, pt, it, nl, pl, ru, uk, tr, ar, hi, zh, ja, ko, vi, id |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un encoder BERT multilingüe base (12 capas, 768 de dimensión oculta, 177M de parámetros) con una cabeza de clasificación token a token que produce una probabilidad de mantener cada palabra del prompt. Sigue el protocolo de borrado de palabras de LLMLingua-2 con un presupuesto de longitud explícito: durante la inferencia se ordenan las palabras por probabilidad y se conservan las más informativas hasta alcanzar la tasa de compresión deseada.

Los datos de entrenamiento provienen del dataset `Cis-Labs/prompt-compression-labels-multilingual` y cubren 18 idiomas con texto de web, enciclopedia, reuniones y chat multi-turno. Las etiquetas (qué palabras conservar) las generó el modelo profesor `google/gemma-4-26B-A4B-it` (Apache-2.0, pesos AWQ de 4 bits) aplicando el protocolo de LLMLingua-2. Las fuentes de datos tienen licencias ODC-BY, CC-BY-SA, CC-BY, MIT, OGL y Apache-2.0, registradas fila a fila. No se documenta el número total de tokens de entrenamiento ni si hubo fases de RLHF o DPO (no aplica a un modelo de clasificación de tokens). Los datos de entrenamiento se descontaminaron contra todos los contextos de evaluación.

## Capacidades

- Puntuación de importancia por palabra en prompts multilingües (18 idiomas) para compresión de contexto.
- Compresión configurable mediante tasa (rate), con soporte de tokens forzados (`force_tokens`) para preservar saltos de línea, signos de interrogación, etc.
- API compatible con `llmlingua` (`PromptCompressor` con `use_llmlingua2=True`), lo que permite sustituir el modelo de Microsoft sin cambiar el código.
- Ejecución en CPU y exportación ONNX int8 para despliegue ligero y compresión en navegador.
- No genera texto, no razona, no soporta tool calling ni agentes: su función es exclusivamente la selección de tokens a conservar.
- Capacidades multilingües verificadas en 9 idiomas en la evaluación TyDi-RAG.

## Casos de uso

- Reducción de costes en pipelines RAG: antes de enviar los pasajes recuperados al LLM, el modelo puntúa cada palabra y elimina las menos informativas a una tasa de 0.5 o 0.33, recortando el gasto en tokens de entrada.
- Atención al cliente con contexto largo: en conversaciones multi-turno, comprime el historial acumulado para ajustarlo a la ventana del LLM sin perder las entidades y preguntas clave (se recomienda forzar la conservación de signos de interrogación).
- Compresión en el navegador: gracias a la exportación ONNX int8 de 178 MB y al Space de demostración, puede ejecutarse en cliente para preprocesar prompts antes de enviarlos a una API.
- Preprocesamiento en servidores sin GPU: al caber en CPU, se integra como paso previo en servicios de inferencia que no disponen de aceleradores.
- Evaluación y experimentación con LLMLingua-2: sirve como sustituto Apache-2.0 del modelo de Microsoft para investigación y comparación de métodos de compresión.
- Aplicaciones multilingües de resumen y QA sobre documentos: cubre idiomas europeos, árabe, hindi, chino, japonés, coreano, vietnamita e indonesio en una sola pasada.
- Reducción de latencia en despliegues con contexto de 6k palabras: la evaluación LongBench trunca a ese tamaño y muestra que la compresión a 2x mantiene buena parte de la calidad.

## Benchmarks y rendimiento

Evaluación con `Qwen/Qwen3.5-9B` como modelo respondedor (decodificación greedy, mayor es mejor). LongBench: 9 tareas, 60 muestras por tarea, truncado a 6k palabras. TyDi-RAG: TyDi QA GoldP en 9 idiomas, 50 preguntas por idioma, 7 pasajes distractores del mismo idioma.

**Compresión 2x (rate 0.5)**

| Método | LongBench EN (7 tareas) | LongBench ZH (2 tareas) | TyDi-RAG, 9 idiomas (F1) | TyDi-RAG hit-rate |
|---|---|---|---|---|
| Sin compresión (referencia) | 54.0 | 49.1 | 76.4 | 78.9 |
| Borrado aleatorio de palabras | 42.4 | 43.0 | 41.4 | 28.9 |
| LLMLingua-2 mBERT (Microsoft) | 50.0 | 41.7 | 65.2 | 58.0 |
| LLMLingua-2 XLM-R-large (Microsoft) | 51.3 | 37.3 | 69.3 | 61.3 |
| Este modelo | 49.6 | 43.5 | 61.8 | 56.0 |
| prompt-compressor-xlm-roberta-large | 51.1 | 42.9 | 67.3 | 60.9 |

**Compresión 3x (rate 0.33)**

| Método | LongBench EN (7 tareas) | LongBench ZH (2 tareas) | TyDi-RAG, 9 idiomas (F1) | TyDi-RAG hit-rate |
|---|---|---|---|---|
| Sin compresión (referencia) | 54.0 | 49.1 | 76.4 | 78.9 |
| Borrado aleatorio de palabras | 40.0 | 38.6 | 28.6 | 16.0 |
| LLMLingua-2 mBERT (Microsoft) | 46.5 | 36.9 | 53.2 | 45.8 |
| LLMLingua-2 XLM-R-large (Microsoft) | 47.4 | 32.9 | 55.9 | 45.6 |
| Este modelo | 43.2 | 37.9 | 51.6 | 44.2 |
| prompt-compressor-xlm-roberta-large | 46.1 | 40.1 | 59.1 | 52.7 |

El autor indica que el modelo queda cerca del LLMLingua-2 mBERT de Microsoft pero no lo supera de forma global: mejora en chino (43.5 vs 41.7 a 2x; 37.9 vs 36.9 a 3x) y queda por debajo en inglés y en TyDi-RAG multilingüe.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 (177M parámetros), aproximadamente 178 MB en la exportación ONNX int8.
- GPU recomendadas: no requiere GPU; cualquier GPU consumer moderna (RTX 3060 o superior) lo ejecuta con holgura.
- Cabe en cualquier GPU consumer e incluso en CPU y en el navegador.
- Opciones de despliegue: `llmlingua` (API `PromptCompressor`), `transformers` con pipeline de token-classification, ONNX Runtime y el Space de Hugging Face.
- Latencia y throughput estimados: no disponibles en la información proporcionada; el autor destaca velocidad equivalente a LLMLingua-2 mBERT.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas de entrenamiento | Licencia | LongBench EN @0.5 | TyDi-RAG F1 @0.5 |
|---|---|---|---|---|---|
| Este modelo (Cis-Labs mBERT) | 177M | 18 | Apache-2.0 | 49.6 | 61.8 |
| LLMLingua-2 mBERT (Microsoft) | 178M | inglés (MeetingBank) | Apache-2.0 (pesos) | 50.0 | 65.2 |
| LLMLingua-2 XLM-R-large (Microsoft) | 560M | inglés (MeetingBank) | Apache-2.0 (pesos) | 51.3 | 69.3 |
| prompt-compressor-xlm-roberta-large (Cis-Labs) | 560M | 18 | Apache-2.0 | 51.1 | 67.3 |

El modelo de Microsoft se entrena con datos de licencia `cc-by-nc-sa-4.0` (MeetingBank-LLMCompressed), mientras que este modelo declara licencias permisivas por fila en sus datos de entrenamiento.

## Limitaciones y advertencias

- Inferior al LLMLingua-2 mBERT de Microsoft en inglés y en la evaluación multilingüe TyDi-RAG; solo mejora en chino.
- El rendimiento cae de forma apreciable a 3x de compresión: LongBench EN baja de 49.6 a 43.2 y TyDi-RAG F1 de 61.8 a 51.6.
- La compresión puede eliminar información relevante para la pregunta; se recomienda usar `force_tokens` para preservar delimitadores y signos de interrogación.
- No es un modelo generativo: no produce respuestas, solo puntuaciones de conservación por palabra.
- La longitud de contexto efectiva por fragmento no se documenta explícitamente; hereda las limitaciones de mBERT.
- La API de `llmlingua` (≤0.2.2) selecciona su regla de fusión de palabras según el nombre del modelo, por lo que el repo id debe contener `bert-base-multilingual-cased`.
- Los benchmarks usan un único modelo respondedor (Qwen3.5-9B) y un protocolo concreto; los resultados pueden no trasladarse a otros LLM o dominios.
- Riesgo de sesgo heredado de los datos de entrenamiento multilingües, que no se documenta en detalle.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Cis-Labs/prompt-compressor-bert-base-multilingual-cased
- Modelo hermano XLM-R large: https://huggingface.co/Cis-Labs/prompt-compressor-xlm-roberta-large
- Space de demostración (compresión en navegador): https://huggingface.co/spaces/Cis-Labs/prompt-compressor
- Dataset de etiquetas: https://huggingface.co/datasets/Cis-Labs/prompt-compression-labels-multilingual
- Modelo base: https://huggingface.co/google-bert/bert-base-multilingual-cased
- Modelo de referencia LLMLingua-2: https://huggingface.co/microsoft/llmlingua-2-bert-base-multilingual-cased-meetingbank
- Paper LLMLingua-2 (arXiv:2403.12968): https://arxiv.org/abs/2403.12968
- Repositorio LLMLingua: https://github.com/microsoft/LLMLingua
