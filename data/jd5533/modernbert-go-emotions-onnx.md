# jd5533/modernbert-go-emotions-onnx

## Resumen

`jd5533/modernbert-go-emotions-onnx` es una exportación a ONNX del modelo `cirimus/modernbert-base-go-emotions`, un clasificador multi-etiqueta de emociones sobre texto en inglés basado en la arquitectura ModernBERT. Lo publica el usuario jd5533 como artefacto auxiliar del prototipo de investigación Senti-Bridge, con el objetivo de ejecutar la clasificación directamente en el navegador mediante Transformers.js. Los pesos son idénticos a los del modelo base; no hay reentrenamiento ni ajuste adicional, solo conversión de formato y cuantización.

El modelo resuelve una tarea concreta: dado un texto corto (comentarios, reseñas, mensajes), devuelve 28 logits correspondientes a las etiquetas del corpus GoEmotions (admiración, ira, gratitud, neutral, etc.). Al ser multi-etiqueta, cada salida se interpreta de forma independiente mediante una sigmoide, no con softmax. Esto lo hace útil para análisis de sentimiento granular en aplicaciones web sin backend.

La relevancia actual del artefacto es práctica más que científica: demuestra un flujo completo de exportación de ModernBERT a ONNX con tres variantes de precisión (fp32, fp16, int8) y validación de paridad numérica frente a PyTorch. El repositorio ocupa 1,1 GB e incluye ficheros de calibración con umbrales por etiqueta. La licencia MIT del modelo base se mantiene en esta exportación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder, base) |
| Parametros totales | no disponible (el modelo base es una variante "base"; el autor no publica el recuento exacto) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (ModernBERT base admite contextos largos, pero el autor no lo especifica) |
| Tipos de cuantizacion | fp32, fp16 e int8 por cuantizacion dinamica (dtype `q8` en Transformers.js) |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 17): `model.onnx` (599,1 MB), `model_fp16.onnx` (299,9 MB), `model_quantized.onnx` (151,3 MB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es ModernBERT, un encoder transformer con las optimizaciones introducidas por ese linaje (rotary positional embeddings, atención con FlashAttention, capas normalizadas y vocabulario revisado). El modelo base `cirimus/modernbert-base-go-emotions` fue ajustado para clasificación multi-etiqueta sobre el corpus GoEmotions, que contiene comentarios de Reddit anotados con 27 emociones más la categoría neutral. La exportación no modifica los pesos: solo convierte el grafo a ONNX con `optimum-onnx` 0.1.0, `torch` 2.15.0 y `transformers` 4.57.6, en Python 3.13.5.

La innovación técnica del artefacto es la validación de paridad numérica frente al modelo PyTorch original sobre 20 frases fijas. El autor reporta una diferencia máxima de logits de 1,34e-05 en fp32, 7,14e-03 en fp16 y 2,65e-01 en int8, con una concordancia de decisión (mismo lado de 0,5) del 100 % en fp32 y fp16 y del 99,8 % en q8. Además, `calib.json` incluye umbrales por etiqueta tomados de la tabla "Optimal Results" de la model card del modelo base, ajustados sobre F1 en el conjunto de entrenamiento según esa fuente, junto con temperatura 1.

## Capacidades

- Clasificación multi-etiqueta de emociones en inglés: 28 salidas independientes (27 emociones de GoEmotions más neutral), interpretadas con sigmoide por etiqueta.
- Inferencia en navegador mediante Transformers.js, sin necesidad de backend ni GPU dedicada en servidor.
- Tres variantes de precisión seleccionables según el compromiso entre tamaño y fidelidad numérica.
- Umbrales por etiqueta precalculados en `calib.json`, lo que permite obtener predicciones binarias directamente sin calibrar manualmente.
- No soporta generación de texto, tool calling, agentes, visión ni audio: es exclusivamente un clasificador.
- Capacidad multilingüe limitada al inglés; no se documentan otros idiomas.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Moderación de comentarios en el navegador: el modelo puede clasificar en tiempo real el tono emocional de mensajes escritos por usuarios (ira, desprecio, amenaza) directamente en el cliente, sin enviar el texto a un servidor, lo que reduce latencia y mejora la privacidad.
- Análisis de sentimiento granular en paneles web: una aplicación puede cargar la variante int8 (151,3 MB) y mostrar desglose por emoción de reseñas o encuestas sin infraestructura backend.
- Investigación en interacción humano-computador: el prototipo Senti-Bridge lo usa como componente de detección emocional; otros equipos pueden reutilizar el flujo de exportación documentado.
- Enriquecimiento de datasets en pipelines de anotación: clasificar grandes volúmenes de texto inglés con la variante fp16 en servidores con ONNX Runtime, usando los umbrales de `calib.json` para obtener etiquetas binarias consistentes.
- Filtrado de feedback de producto: detectar automáticamente emociones negativas (frustración, decepción) en comentarios de usuarios para priorizar tickets de soporte.
- Demostraciones educativas de NLP en el navegador: servir como ejemplo reproducible de exportación de ModernBERT a ONNX y de clasificación multi-etiqueta con Transformers.js en un curso o taller.
- Preprocesado para sistemas de recomendación: etiquetar emociones de reseñas y usar esas señales como features adicionales en un ranker posterior.

## Benchmarks y rendimiento

El autor no publica resultados de benchmarks de precisión o F1 sobre el conjunto de test de GoEmotions; indica explícitamente que la exactitud en el split de test "se mide en el navegador" y no la reporta en la model card. Lo único que se documenta es la paridad numérica frente a PyTorch:

| Variante | Diferencia maxima de logits | Diferencia maxima de probabilidad | Concordancia de decision |
|---|---|---|---|
| fp32 | 1.34e-05 | 0.0000 | 1.000 |
| fp16 | 7.14e-03 | 0.0006 | 1.000 |
| q8 | 2.65e-01 | 0.0317 | 0.998 |

No se han publicado resultados de benchmarks (MMLU, F1, precisión por etiqueta) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU dedicada en el escenario principal (navegador con Transformers.js y WebGPU/WASM). En servidor, la variante int8 ocupa 151,3 MB de pesos, la fp16 299,9 MB y la fp32 599,1 MB; el consumo de memoria en ejecución es del orden de esas cifras más el overhead del runtime.
- GPU recomendadas: cualquier GPU consumer reciente (RTX 3060 en adelante) es suficiente; en navegador, WebGPU en GPUs integradas modernas puede ejecutar la variante int8 con latencia baja.
- Cabe en GPU consumer sin problema, incluso en iGPU y en dispositivos móviles con la variante cuantizada.
- Opciones de despliegue: Transformers.js (objetivo principal), ONNX Runtime (Python/C++/JS), y cualquier runtime compatible con ONNX opset 17. No se documenta integración con vLLM, TGI o llama.cpp, que no aplican a un encoder de clasificación.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Al tratarse de un encoder base con entradas cortas, la latencia por frase debería ser de pocos milisegundos en GPU y decenas de milisegundos en CPU, pero el autor no aporta mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| jd5533/modernbert-go-emotions-onnx | no disponible (base) | no disponible | Clasificacion multi-etiqueta GoEmotions | MIT | ONNX |
| cirimus/modernbert-base-go-emotions | no disponible (base) | no disponible | Clasificacion multi-etiqueta GoEmotions | MIT | safetensors (PyTorch) |
| roberta-base-go_emotions (SamLowe) | ~125 M | 512 tokens | Clasificacion multi-etiqueta GoEmotions | MIT | safetensors, ONNX en variantes de la comunidad |

La comparación cuantitativa de rendimiento entre estos modelos no está disponible en la información proporcionada. La diferencia principal frente al modelo base es el formato (ONNX frente a PyTorch) y la inclusión de variantes cuantizadas; frente a alternativas RoBERTa, la ventaja declarada es la arquitectura ModernBERT, aunque el autor no aporta métricas comparativas.

## Limitaciones y advertencias

- Solo admite inglés; textos en otros idiomas producirán predicciones sin garantía de validez.
- Es un clasificador multi-etiqueta: usar softmax en lugar de sigmoide por etiqueta daría resultados incorrectos.
- Los umbrales de `calib.json` provienen de la model card del modelo base y, según esa fuente, se ajustaron sobre F1 en el conjunto de entrenamiento, no en validación o test; pueden estar sobreajustados y no generalizar bien.
- No se reportan métricas de exactitud, F1 ni análisis de sesgos en esta exportación; el autor delega esa evaluación al navegador.
- La cuantización int8 introduce una diferencia máxima de logits de 2,65e-01 y una concordancia de decisión del 99,8 %, por lo que puede alterar predicciones en casos límite.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos positivos o negativos en etiquetas con umbrales mal calibrados.
- El repositorio tiene muy poca tracción (35 descargas, 0 likes) y un único mantenedor; no hay garantía de mantenimiento ni de soporte.
- Aunque la licencia es MIT y permite uso comercial, conviene verificar la procedencia del corpus GoEmotions y las condiciones de uso de los datos originales si se redistribuye el modelo en un producto.
- El tamaño del repositorio (1,1 GB) incluye las tres variantes; para despliegues ligeros conviene descargar solo `model_quantized.onnx`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jd5533/modernbert-go-emotions-onnx
- Modelo base: https://huggingface.co/cirimus/modernbert-base-go-emotions
- Repositorio del proyecto Senti-Bridge (referenciado en la model card, ruta del script `scripts/export-modernbert.py`): no disponible como URL directa en la información proporcionada
- Paper de ModernBERT: no disponible en la información proporcionada
- Documentación de Transformers.js: no disponible en la información proporcionada
