# algerian-nlp/DZAIR-2

## Resumen

DZAIR-2 es un codificador bidireccional (encoder) de 171,9 millones de parámetros desarrollado por el colectivo Algerian NLP (autor principal: Abderahmane Ainouche) y entrenado desde cero para darija argelina (`arq`) en escritura árabe, arabizi latino y situaciones de code-switching con francés. No es un modelo generativo: su pipeline es `feature-extraction`, por lo que produce representaciones vectoriales y se usa como base para clasificación, recuperación de información y otras tareas de comprensión.

Su relevancia radica en atacar un hueco concreto: la mayoría de los modelos árabes están dominados por árabe estándar (MSA) y no cubren bien la mezcla de árabe dialectal, transliteración latina con dígitos (3, 5, 7, 9) y francés incrustado que caracteriza el texto argelino real en redes sociales. DZAIR-2 incorpora preentrenamiento bipartito con atención cruzada complementaria, enrutado de profundidad Block-AttnRes, atención multi-cabeza con compuertas y RoPE en dos etapas (512 a 2.048 tokens) sobre un corpus argelino deduplicado y descontaminado de 501,6 millones de tokens, con 12 épocas (unos 5,96 mil millones de tokens supervisados).

Con 16 capas de 768 dimensiones, 12 cabezas de atención, vocabulario de 64.000 piezas (tokenizador Unigram `dzair-tok-64k`) y licencia comunitaria propia, DZAIR-2 se posiciona como alternativa especializada frente a DziriBERT y a su propia versión anterior, con una media macro de 5 tareas de 76,75 % de accuracy y 72,38 % de Macro-F1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder bidireccional, 16 capas x 768, 12 cabezas MHA con compuertas (gated attention), QK-Norm, SwiGLU, RoPE en dos etapas, 8 bloques de profundidad Block-AttnRes |
| Parametros totales | 171.889.664 publicados (49.152.768 de embeddings atados + 122.736.896 de backbone); 202,57 M durante el preentrenamiento |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens maximo (curriculo 512 -> 2.048) |
| Tipos de cuantizacion | FP32 y FP16 en el repositorio; cuantizaciones adicionales (INT8, GGUF) no disponibles |
| Idiomas soportados | `arq` (darija argelina), `ar` (arabe), `fr` (frances); incluye arabizi latino y code-switching |
| Licencia | algerian-nlp-community-model-1.0 (licencia comunitaria propia; se aplican terminos upstream) |
| Formato de pesos | `model.safetensors` (FP32), `fp16/` (FP16), `onnx/model.onnx` (ONNX FP32) |
| Tokenizador | Unigram de 64.000 piezas (`dzair-tok-64k`) |
| Pooling recomendado | Mean pooling con mascara de atencion (`pooling_mode="mean"` en `Dzair2Config`) |
| Tamano del repositorio | 1,7 GB |

## Arquitectura y entrenamiento

DZAIR-2 es un encoder bidireccional de tipo transformer con 16 capas y dimension oculta 768, organizado en 8 bloques de profundidad mediante Block-AttnRes, un mecanismo de enrutado de profundidad que permite saltos residuales entre bloques. La atención es multi-cabeza completa (12 cabezas) con compuertas (gated full multi-head attention), normalización QK-Norm, activación SwiGLU y codificación posicional RoPE aplicada en dos etapas: primero con ventana de 512 tokens y después extendida a 2.048 tokens. El preentrenamiento es bipartito con atención cruzada complementaria: las entradas visibles del encoder no usan `[MASK]` y la supervisión es 100 % por token, lo que empuja la presión de reconstrucción hacia los tokens contextuales en lugar de concentrarla en el token `[CLS]`.

El corpus de preentrenamiento es un conjunto argelino deduplicado y descontaminado de 501,6 millones de tokens, compuesto por 971.415 documentos empalmados, con 496,65 millones de tokens de entrenamiento por época. Se entrenó durante 12 épocas y 75.408 pasos, lo que suma aproximadamente 5,96 mil millones de tokens supervisados. El tokenizador Unigram `dzair-tok-64k` (64.000 piezas) está diseñado para preservar los dígitos del arabizi (3, 5, 7, 9) y manejar la mezcla de escrituras árabe, latina y francesa. El modelo se distribuye con su código de arquitectura (`modeling_dzair2.py`), por lo que requiere `trust_remote_code=True`.

## Capacidades

- Extracción de características y generación de embeddings de frase o de token para texto en darija argelina, árabe y francés.
- Representación robusta de arabizi latino con dígitos numéricos preservados (por ejemplo, `wesh rak khoya, 5la3touni...`).
- Manejo de code-switching darija-francés dentro de una misma frase.
- Clasificación de texto por transferencia (sentimiento, temas, etc.) con fine-tuning sobre las representaciones del encoder.
- Búsqueda semántica y recuperación de información en corpus argelinos, usando mean pooling sobre tokens no relleno.
- Agrupamiento y análisis exploratorio de textos dialectales.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso: es un modelo exclusivamente de codificación.
- No dispone de modo de razonamiento (thinking) ni capacidades de visión o audio.

## Casos de uso

- Moderación de comentarios en redes sociales argelinas: el encoder clasifica toxicidad y sentimiento en publicaciones que mezclan árabe dialectal, arabizi y francés, un escenario donde los modelos entrenados en MSA fallan por falta de cobertura léxica.
- Análisis de opinión de marca en Twitter y foros: con fine-tuning sobre las representaciones de DZAIR-2 se pueden construir clasificadores de 3 y 4 clases; el autor reporta 81,00 % de accuracy en Twifil y 79,06 % en DarijaDz, lo que lo hace utilizable para paneles de sentimiento en tiempo casi real.
- Búsqueda semántica en catálogos o bases de conocimiento locales: generando embeddings con mean pooling sobre la ventana de 2.048 tokens, se pueden indexar documentos y consultas en darija para recuperación vectorial sin depender de traductores intermedios.
- Enrutamiento de tickets de atención al cliente: el modelo puede clasificar el tema y la urgencia de mensajes de usuarios argelinos escritos en arabizi o con code-switching francés, alimentando un sistema de triaje previo a un agente humano.
- Detección de temas en encuestas abiertas: con el benchmark de clasificación de temas en arabizi (5 clases) como referencia, se pueden agrupar respuestas de texto libre de cuestionarios en dialecto para informes de investigación de mercado o sociológica.
- Sistemas de recomendación basados en contenido: los embeddings de publicaciones o descripciones de productos en darija permiten calcular similitud entre ítems y usuarios sin necesidad de traducción previa al árabe estándar.
- Análisis de discurso político o mediático en redes norteafricanas: la combinación de árabe, arabizi y francés en un único espacio de representación facilita estudios comparativos de polarización y encuadre.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente), con protocolo compartido de 10 semillas y 42.848 ejemplos de entrenamiento y 7.849 de test en total:

| Tarea | Dataset (test) | Accuracy | Macro-F1 | Configuracion |
|---|---|---|---|---|
| Sentimiento darija (4 clases) | DarijaDz (4.746 filas) | 0,7906 | 0,6835 | 10 semillas, bs=64 |
| Sentimiento Twitter darija (3 clases) | Twifil (2.360 filas) | 0,8100 | 0,8035 | 10 semillas, bs=64 |
| Sentimiento foro árabe (3 clases) | Ranim (300 filas) | 0,9637 | 0,9599 | 10 semillas, bs=8 |
| Sentimiento arabizi latino (3 clases) | Narabizi (143 filas) | 0,6657 | 0,6083 | 10 semillas, bs=8 |
| Clasificación de temas arabizi (5 clases) | Narabizi topic (143 filas) | 0,6077 | 0,5641 | 10 semillas, bs=8 |
| Media macro de 5 tareas | - | 76,75 % | 72,38 % | - |

Según la model card, esa media macro supera a DziriBERT (75,40 % / 70,36 %) y a DZAIR v1 (73,68 % / 67,63 %), y DZAIR-2 gana en todas las tareas de sentimiento en escritura árabe y con code-switching (DarijaDz, Twifil, Ranim). Los resultados en arabizi latino son notablemente más bajos, lo que refleja la menor disponibilidad de datos en ese registro.

## Requisitos de hardware

- VRAM estimada: el modelo tiene 171,9 M de parámetros; en FP32 ocupa aproximadamente 0,69 GB de pesos y en FP16 unos 0,34 GB. Con activaciones y lotes moderados, la inferencia cabe holgadamente en 1-2 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente. Una RTX 3060, RTX 4060 o RTX 4090 ejecuta el modelo sin problemas; para entrenamiento con lotes grandes se recomienda A100, H100 o L40S.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con más de 2 GB de VRAM, e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (es la vía oficial), ONNX Runtime usando `onnx/model.onnx` para despliegue sin PyTorch, y exportación a otros formatos (no se distribuyen pesos GGUF ni integración oficial con Ollama, vLLM o TGI).
- Latencia y throughput: no disponibles en la información proporcionada. Al tratarse de un encoder de 172 M de parámetros con contexto máximo de 2.048 tokens, se espera un throughput alto en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento (media macro 5 tareas) | Disponibilidad |
|---|---|---|---|---|---|
| DZAIR-2 | 171,9 M | 2.048 | algerian-nlp-community-model-1.0 | 76,75 % Acc / 72,38 % F1 | Hugging Face (safetensors, FP16, ONNX) |
| DZAIR v1 | No disponible | No disponible | No disponible | 73,68 % Acc / 67,63 % F1 | Hugging Face (según la model card) |
| DziriBERT | No disponible | No disponible | No disponible | 75,40 % Acc / 70,36 % F1 | Hugging Face (según la model card) |
| Otros encoders multilingues (mBERT, XLM-R) | No disponible en la información | No disponible | No disponible | No disponible | No disponible |

La comparación se limita a los datos que la model card cita explícitamente; no hay cifras publicadas para alternativas multilingües genéricas en estos mismos benchmarks.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al entrenarse sobre texto de redes sociales y foros argelinos, es probable que herede sesgos de esas fuentes.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí existe riesgo de clasificaciones erróneas en registros poco representados, especialmente arabizi latino (accuracy de 66,57 % en sentimiento y 60,77 % en temas).
- Limitaciones de contexto e idioma: la ventana máxima es de 2.048 tokens; el modelo está especializado en darija argelina y no cubre otros dialectos del Magreb ni árabe estándar con la misma calidad.
- Restricciones de licencia: la licencia `algerian-nlp-community-model-1.0` es propia y no equivale a Apache 2.0 ni MIT; es necesario revisar el archivo `LICENSE-MODEL` antes de uso comercial y comprobar los términos upstream aplicables.
- Caveats para producción: requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio; se recomienda auditar `modeling_dzair2.py` antes de desplegar. Además, el pooling recomendado es mean pooling con máscara, no el token `[CLS]`, porque el preentrenamiento bipartito concentra la información en tokens contextuales (effective rank de 233,55 en tokens frente a 15,85 en `[CLS]`).
- Los resultados de benchmarks están declarados por el autor y marcados como no verificados (`verified: false`); conviene reproducirlos antes de tomar decisiones de producción.
- El texto latino debe pasarse en minúsculas conservando los dígitos del arabizi (3, 5, 7, 9) para un rendimiento óptimo, según las instrucciones de la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/algerian-nlp/DZAIR-2
- Licencia del modelo: https://huggingface.co/algerian-nlp/DZAIR-2/resolve/main/LICENSE-MODEL
- Página del archivo de licencia en el repositorio: https://huggingface.co/algerian-nlp/DZAIR-2/blob/main/LICENSE-MODEL
- Repositorio de código de arquitectura: `modeling_dzair2.py` incluido en el propio repositorio de Hugging Face (no se ha encontrado un repositorio externo en la información disponible)
- Paper, blog o demo: no disponibles en la información proporcionada
