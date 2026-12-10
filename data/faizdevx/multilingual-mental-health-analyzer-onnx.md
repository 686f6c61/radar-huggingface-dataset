# Faizdevx/multilingual-mental-health-analyzer-onnx

## Resumen

El Multilingual Mental-Health Analyzer es un modelo de clasificación de texto multitarrea derivado de `google/muril-base-cased`, exportado a ONNX con cuantización de pesos a int8. Lo publica el usuario Faizdevx como parte del proyecto de fin de carrera "Multilingual Mental-Health Risk & Sentiment Analyzer" (KIET), y su propósito es triple: análisis de sentimiento, clasificación de emociones en seis categorías y detección de lenguaje relacionado con estrés, todo ello orientado a texto en inglés, hindi y variantes code-mixed como hinglish.

El modelo se distribuye específicamente como artefacto para inferencia en navegador (build web), con pesos int8 y activaciones en fp32, lo que reduce el tamaño del repositorio a unos 0,2 GB. Sus entradas son `input_ids` y `attention_mask`, y expone tres salidas de logits: `sentiment`, `emotion` y `risk`. Es, por tanto, un componente de cribado (screening) de salud mental, no un sistema de diagnóstico clínico.

Su relevancia es acotada pero concreta: cubre el nicho de análisis de salud mental en texto code-mixed hindi-inglés, un escenario poco atendido por los modelos multilingües generalistas, y lo hace con un formato ONNX ligero apto para despliegue en cliente sin backend. No obstante, el modelo tiene cero descargas y cero likes en el momento de la consulta, y no publica resultados de benchmarks.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (MuRIL, base de `google/muril-base-cased`), multitarrea con tres cabezas |
| Parámetros totales | no disponible (base MuRIL-base, del orden de 236 M; el autor no lo especifica) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (la del tokenizador MuRIL base; el autor no la declara) |
| Tipos de cuantización | int8 weight-only (pesos int8, activaciones fp32) |
| Idiomas soportados | en, hi (y variantes code-mixed como hinglish, según los tags) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`muril_int8.onnx`) |

## Arquitectura y entrenamiento

El modelo parte de `google/muril-base-cased`, un encoder transformer BERT-like preentrenado por Google Research específicamente para lenguas indias y texto code-mixed. Sobre esa base, el autor añade tres cabezas de clasificación independientes que comparten el encoder: una de sentimiento, una de emoción con seis etiquetas y una de "risk" (lenguaje de estrés). El export a ONNX con cuantización weight-only int8 mantiene las activaciones en fp32, una estrategia conservadora que preserva la precisión numérica de las activaciones a costa de comprimir solo los pesos.

No se dispone de información sobre el dataset de ajuste fino: número de ejemplos, composición, proporción de cada idioma, proceso de anotación ni si se aplicó algún tipo de regularización o balanceo de clases. Tampoco se documenta si hubo entrenamiento multitarrea conjunto con pérdida ponderada o cabezas entrenadas por separado. El repositorio no incluye paper, blog ni informe técnico asociado, por lo que cualquier afirmación sobre calidad de entrenamiento queda fuera de lo verificable.

## Capacidades

- Clasificación de sentimiento sobre texto en inglés, hindi e hinglish.
- Clasificación de emociones en seis categorías (las etiquetas concretas no se detallan en la model card).
- Detección de lenguaje asociado a estrés o riesgo ("stress-language") mediante la salida `risk`.
- Procesamiento de texto code-mixed, mezcla de hindi e inglés en una misma frase, gracias al preentrenamiento de MuRIL.
- Inferencia en navegador mediante ONNX Runtime Web, sin necesidad de backend.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agéntico.
- No es un modelo generativo: no produce texto, solo logits de clasificación.
- No soporta visión ni audio.

## Casos de uso

- Cribado de bienestar en aplicaciones de chat de apoyo emocional: el modelo puede clasificar cada mensaje del usuario en sentimiento, emoción y nivel de estrés, y activar protocolos de escalado cuando la salida `risk` supera un umbral. Es adecuado por su tamaño reducido y su formato ONNX, que permite ejecutarlo en el cliente.
- Análisis de foros y comunidades en hinglish: permite monitorizar hilos de discusión en comunidades del sur de Asia donde los modelos solo-inglés fallan por la mezcla de lenguas, etiquetando el tono emocional agregado por hilo.
- Moderación asistida de contenido: clasificación previa de mensajes con posible carga de angustia para priorizar la revisión humana, sin sustituirla.
- Investigación en psicolingüística computacional: obtención de etiquetas de emoción y estrés sobre corpus code-mixed para estudios exploratorios, con la advertencia de que el modelo no está validado clínicamente.
- Demo educativa y prototipado rápido: al ser un ONNX de 0,2 GB, se integra en notebooks y aplicaciones web de demostración sin infraestructura GPU.
- Preetiquetado en pipelines de anotación: generar etiquetas iniciales de sentimiento y emoción que los anotadores humanos corrigen, reduciendo el coste de anotación en corpus hindi-inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para un encoder base de ~236 M de parámetros; con pesos int8, en torno a 250-300 MB de pesos más activaciones fp32.
- GPU recomendadas: no requiere GPU; cualquier GPU consumer (GTX 1650, RTX 3060, RTX 4090) lo ejecuta con holgura. En CPU es viable para inferencia individual.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 2 GB de memoria; también en CPU y en navegador vía ONNX Runtime Web / WebAssembly.
- Opciones de despliegue: ONNX Runtime (Python, C++, Web), ONNX Runtime Web para navegador, y servidores de inferencia compatibles con ONNX. No se distribuyen pesos en formato GGUF ni safetensors, por lo que llama.cpp y Ollama no son aplicables directamente.
- Latencia y throughput estimados: no disponibles; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| Multilingual Mental-Health Analyzer (este) | no disponible (~236 M, base MuRIL) | no disponible | Multitarrea: sentimiento, emoción, estrés; en/hi/hinglish | Apache 2.0 | ONNX int8 |
| `google/muril-base-cased` | ~236 M | 512 tokens (estándar BERT) | Masked LM / encoder base | Apache 2.0 | safetensors, PyTorch |
| `j-hartmann/emotion-english-distilroberta-base` | ~82 M | 512 tokens | Emoción (7 clases), solo inglés | MIT | safetensors, PyTorch |
| `cardiffnlp/twitter-roberta-base-sentiment-latest` | ~125 M | 512 tokens | Sentimiento (3 clases), inglés | MIT | safetensors, PyTorch |

La comparativa es aproximada: los dos modelos alternativos de emoción y sentimiento son solo-inglés y monotarea, mientras que este modelo cubre tres tareas y texto code-mixed hindi-inglés, pero carece de benchmarks publicados que permitan comparar calidad. La licencia Apache 2.0 es permisiva para uso comercial, igual que las alternativas citadas.

## Limitaciones y advertencias

- El propio autor advierte que es un modelo de investigación y cribado, no una herramienta de diagnóstico médico, y que no debe usarse para tomar decisiones clínicas.
- No hay benchmarks publicados: se desconoce su precisión real en sentimiento, emoción y detección de estrés, así como su comportamiento frente a clases desbalanceadas.
- No se documenta el dataset de entrenamiento, lo que impide evaluar sesgos demográficos, culturales o de género.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos positivos y falsos negativos en la detección de riesgo, con consecuencias potencialmente graves si se usa sin supervisión humana.
- Cobertura lingüística limitada a inglés e hindi; el rendimiento en otras lenguas indias o en code-mixing con otras lenguas no está documentado.
- La cuantización int8 weight-only puede degradar ligeramente la calibración de los logits; no se publica comparación fp32 vs int8.
- El repositorio tiene cero descargas y cero likes, sin historial de uso ni validación por la comunidad.
- Aunque la licencia Apache 2.0 permite uso comercial, el contexto de salud mental exige revisión regulatoria y ética adicional en cualquier producto real.
- No se proporcionan pesos en safetensors ni GGUF, lo que limita la integración con ecosistemas como Transformers, vLLM o llama.cpp.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Faizdevx/multilingual-mental-health-analyzer-onnx
- Repositorio del proyecto: https://github.com/faizdevx/Multilingual-Mental-Health-Risk-
- Modelo base: https://huggingface.co/google/muril-base-cased
