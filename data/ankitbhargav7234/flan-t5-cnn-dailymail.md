# ankitbhargav7234/flan-t5-cnn-dailymail

## Resumen

FLAN-T5-Base fine-tuned on CNN/DailyMail es un modelo de resumen extractivo-generativo en inglés obtenido al ajustar `google/flan-t5-base` sobre el dataset `abisee/cnn_dailymail` (configuración 3.0.0). Lo publica el usuario `ankitbhargav7234` en Hugging Face bajo licencia Apache 2.0, con pipeline `summarization` y pesos en formato `safetensors`. El modelo cuenta con 247.577.856 parámetros totales (aproximadamente 248 millones) y hereda la arquitectura encoder-decoder T5 de la base.

El ajuste se realizó en una única época sobre un subconjunto reducido de 2000 ejemplos de entrenamiento, 100 de validación y 100 de test (semilla 42), con precisión FP32 en una Tesla T4, batch efectivo de 8 y tasa de aprendizaje 5e-05. La motivación es disponer de un modelo ligero y desplegable en hardware modesto para resumir artículos periodísticos en inglés.

Es relevante como ejemplo de ajuste reproducible y de bajo coste, pero conviene señalar que, según las métricas publicadas por el propio autor, el modelo ajustado obtiene ROUGE ligeramente inferior al baseline en el conjunto de test, por lo que su utilidad práctica está limitada y requiere validación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (T5) |
| Parametros totales | 247.577.856 (aproximadamente 248 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (límite estándar de T5; el autor indica que los artículos más largos se trocean en bloques independientes) |
| Tipos de cuantizacion | no disponible (el autor solo documenta entrenamiento e inferencia en FP32) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | google/flan-t5-base |
| Dataset de ajuste | abisee/cnn_dailymail, config 3.0.0 (rev 96df5e6) |
| Pipeline | summarization |
| Tamano del repositorio | 1.0 GB |

## Arquitectura y entrenamiento

El modelo parte de `google/flan-t5-base`, un transformer encoder-decoder con mecanismo de atención estándar y preentrenamiento multitarea de tipo instruction-tuning (FLAN). Sobre esa base se realizó un ajuste supervisado de una sola época con 2000 ejemplos de entrenamiento extraídos de CNN/DailyMail 3.0.0, 100 de validación y 100 de test, usando semilla 42. El entrenamiento se llevó a cabo en una Tesla T4 en precisión FP32, con batch size 2 y acumulación de gradientes de 4 (batch efectivo 8) y tasa de aprendizaje 5e-05.

El autor menciona el uso de "tokenización determinista por ventana aleatoria" (deterministic random-window tokenization) y entrenamiento en precisión mixta en la descripción, aunque la tabla de configuración indica FP32 como precisión. La decodificación recomendada en inferencia es `num_beams=4`, `no_repeat_ngram_size=3`, `repetition_penalty=1.2` y `max_new_tokens=128`. No se documenta uso de RLHF, DPO ni otras técnicas de alineación adicionales.

## Capacidades

- Generación de resúmenes en inglés a partir de artículos periodísticos de hasta 512 tokens por fragmento.
- Generación de texto condicionada a una instrucción o prefijo (herencia del ajuste instructivo de FLAN-T5).
- Resumen abstractivo con control de repeticiones mediante decodificación con haz y penalización de repetición.
- No dispone de soporte documentado de tool calling, function calling ni uso como agente.
- No dispone de capacidades multimodales (visión, audio) ni de modo de razonamiento extendido.
- Capacidad multilingüe limitada al inglés; no se documenta rendimiento en otros idiomas.

## Casos de uso

- Resumen de noticias en inglés para boletines internos: el modelo puede condensar artículos de hasta 512 tokens en resúmenes de hasta 128 tokens nuevos, adecuado para equipos que filtran prensa en inglés.
- Prototipado de pipelines de resumen en entornos con recursos limitados: al tener 248 M de parámetros, se puede ejecutar en una GPU consumer o incluso en CPU para pruebas de concepto.
- Generación de titulares o entradillas a partir de cuerpos de noticia en inglés, usando la decodificación con haz recomendada por el autor.
- Investigación educativa sobre ajuste fino de T5: el repositorio documenta configuración completa (dataset, semilla, hiperparámetros), lo que lo hace útil como caso de estudio reproducible.
- Filtrado y triaje de contenido en inglés en sistemas de monitorización de medios: resúmenes cortos para clasificación posterior por otro modelo.
- Evaluación comparativa de técnicas de resumen (baseline frente a ajustado): el autor publica métricas de ambos, útil para analizar el efecto del ajuste con pocos datos.
- No se recomienda su uso en producción sin revisión humana, dado que las métricas del modelo ajustado no superan al baseline en el conjunto de test.

## Benchmarks y rendimiento

Métricas publicadas por el autor en el conjunto de test (100 artículos):

| Metrica | Baseline (flan-t5-base) | Fine-Tuned |
|---|---:|---:|
| ROUGE-1 | 0.3802 | 0.3718 |
| ROUGE-2 | 0.1686 | 0.1635 |
| ROUGE-L | 0.2516 | 0.2457 |
| ROUGE-Lsum | 0.3183 | 0.3106 |
| Articulos con trigramas repetidos | 35 | 36 |
| Articulos con frases duplicadas | 0 | 0 |

El modelo ajustado obtiene valores de ROUGE ligeramente inferiores al baseline en todas las métricas reportadas, con un artículo más con trigramas repetidos. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 1 GB para los pesos (248 M de parámetros) más memoria para activaciones y buffers de decodificación; en la práctica, entre 1,5 y 3 GB según longitud de secuencia y tamaño de haz.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el autor entrenó en una Tesla T4. Funciona también en GPUs consumer como GTX 1650, RTX 3050, RTX 3060 o superiores.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas con 4 GB o más de VRAM; también es viable en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: `transformers` (PyTorch), `optimum` para exportación a ONNX, y conversión a GGUF para `llama.cpp` u `Ollama` (aunque el autor no documenta estas rutas). También es compatible con `vLLM` y `TGI` al ser un modelo T5 estándar, si bien no hay configuración publicada específica.
- Latencia y throughput estimados: no disponibles en la información proporcionada. La decodificación con `num_beams=4` multiplica el coste respecto a decodificación greedy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| flan-t5-cnn-dailymail (este) | 248 M | 512 tokens | Apache 2.0 | Ajuste con 2000 ejemplos; ROUGE inferior al baseline según el autor |
| google/flan-t5-base | 248 M | 512 tokens | Apache 2.0 | Baseline sin ajuste en CNN/DailyMail; ROUGE-1 0.3802, ROUGE-L 0.2516 en el test del autor |
| google/flan-t5-large | 780 M | 512 tokens | Apache 2.0 | Mayor capacidad; no evaluado en el repositorio |
| google/pegasus-cnn_dailymail | aproximadamente 568 M | 1024 tokens | Apache 2.0 | Modelo especializado en CNN/DailyMail con ROUGE más altos publicados por Google; no comparado directamente en este repositorio |

La comparativa directa con `google/pegasus-cnn_dailymail` o `facebook/bart-large-cnn` no está disponible en la información proporcionada; los únicos datos numéricos son los del baseline `flan-t5-base` frente al modelo ajustado.

## Limitaciones y advertencias

- El modelo ajustado obtiene ROUGE inferior al baseline en el conjunto de test publicado por el autor, lo que sugiere que el ajuste con 2000 ejemplos y una época no aporta mejoras medibles.
- Los artículos de más de 512 tokens se dividen en bloques independientes; los límites entre bloques pueden duplicar hechos o inducir alucinaciones en pasajes con poco contexto.
- ROUGE mide solapamiento léxico, no corrección factual; se requiere revisión humana antes de cualquier uso en producción o de alto riesgo.
- El modelo solo está entrenado y evaluado en inglés; no hay garantías de calidad en otros idiomas.
- El conjunto de evaluación es muy reducido (100 artículos), por lo que las métricas tienen alta varianza y no son concluyentes.
- Aunque la licencia Apache 2.0 permite uso comercial, la falta de validación factual y las métricas inferiores al baseline desaconsejan su uso directo en producción sin evaluación adicional.
- No hay documentación sobre sesgos específicos; al derivar de FLAN-T5 y de noticias en inglés, es previsible que herede sesgos de esos corpus, pero no se han medido.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso o validación por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/ankitbhargav7234/flan-t5-cnn-dailymail
- Modelo base: https://huggingface.co/google/flan-t5-base
- Dataset: https://huggingface.co/datasets/abisee/cnn_dailymail
- Paper de FLAN-T5 (referencia del modelo base): https://arxiv.org/abs/2210.11416
- Paper de T5 (arquitectura base): https://arxiv.org/abs/1910.10683
