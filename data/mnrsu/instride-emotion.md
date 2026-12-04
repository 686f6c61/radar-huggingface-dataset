# mnrsu/instride-emotion

## Resumen

Instride Emotion es un modelo de clasificación de texto en indonesio obtenido mediante fine-tuning de IndoBERT base (indobenchmark/indobert-base-p1) sobre el corpus EmoT del benchmark IndoNLU. Lo desarrolla el usuario mnrsu para la aplicación Instride, cuyo propósito es asignar etiquetas emocionales a entradas de diario de estudiantes universitarios. El modelo resuelve una tarea de clasificación multiclase con cinco categorías: tristeza, ira, miedo, alegría y amor.

Arquitectónicamente es un transformer encoder BERT base con 124.445.189 parámetros (aproximadamente 124,4 millones), vocabulario y tokenizador propios del modelo IndoBERT, y una cabeza de clasificación de cinco etiquetas. El contexto de entrenamiento se limita a 128 tokens, coherente con la naturaleza de tuits del corpus EmoT. Se distribuye en formato safetensors con un tamaño de repositorio de 0,5 GB.

Su relevancia es acotada: se trata de un modelo de nicho, con cero descargas y cero likes en el momento de la consulta, orientado a un dominio lingüístico (indonesio) y a una aplicación concreta (etiquetado emocional de diarios). Resulta útil como referencia de fine-tuning ligero sobre IndoBERT para clasificación emocional, pero no está pensado como modelo generativo ni como asistente conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (IndoBERT base p1) con cabeza de clasificación de secuencia |
| Parametros totales | 124.445.189 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (max length de entrenamiento) |
| Tipos de cuantizacion | no disponible (el autor no publica variantes cuantizadas; al ser safetensors, admite cuantización estándar a int8/fp16 mediante herramientas externas) |
| Idiomas soportados | Indonesio (id) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de IndoBERT base p1, un transformer encoder de la familia BERT con 12 capas, atención multi-cabeza bidireccional y alrededor de 124 millones de parámetros, preentrenado sobre corpus indonesios por el equipo de IndoBenchmark (Wilie et al., 2020). Sobre esa base se añade una cabeza de clasificación lineal para cinco clases emocionales y se realiza un fine-tuning supervisado sobre el split EmoT de IndoNLU (Saputri et al., 2018).

Los hiperparámetros declarados por el autor son: learning rate 2e-5, batch size 16, 3 épocas con selección de la mejor época según macro-F1 de validación, longitud máxima de 128 tokens, warmup del 10 % y weight decay de 0,01, siguiendo las recomendaciones de Devlin et al. (2019) y Wilie et al. (2020). No se documenta en la información disponible el uso de RLHF, DPO ni otras técnicas de alineación, algo esperable en un modelo discriminativo de clasificación. Tampoco se detalla el número exacto de ejemplos de entrenamiento ni la composición completa del dataset más allá de su procedencia (EmoT, tuits en indonesio).

## Capacidades

- Clasificación de texto en indonesio en cinco categorías emocionales: sadness, anger, fear, happy y love.
- Etiquetado de fragmentos cortos (hasta 128 tokens), adecuado para frases, tuits y entradas breves de diario.
- Salida de probabilidades por clase mediante la cabeza softmax estándar de transformers.
- No soporta generación de texto, razonamiento, código ni matemáticas: es un modelo exclusivamente discriminativo.
- No dispone de tool calling ni function calling.
- No está diseñado para razonamiento multi-paso ni para uso como agente.
- Capacidad multilingüe limitada al indonesio; no se declara soporte para otras lenguas.
- No incluye modo thinking, visión ni audio.

## Casos de uso

- Etiquetado emocional de diarios de estudiantes: es el caso de uso declarado por el autor; el modelo asigna una de las cinco emociones a cada entrada de journaling en la aplicación Instride, permitiendo agregaciones semanales o mensuales del estado emocional.
- Análisis de sentimiento fino en redes sociales en indonesio: al estar entrenado sobre tuits de EmoT, puede clasificar publicaciones cortas en las cinco categorías para estudios de opinión o monitorización de comunidades.
- Moderación y triaje de contenido: detección de mensajes con carga de ira o miedo para priorizar revisiones humanas en foros o plataformas de soporte en indonesio.
- Investigación en psicolingüística: uso como etiquetador automático de corpus en indonesio para estudiar distribución de emociones en textos breves, con la cautela de que no es una herramienta diagnóstica.
- Enriquecimiento de datasets: preetiquetado de grandes volúmenes de texto en indonesio antes de una revisión manual, reduciendo el coste de anotación.
- Chatbots de acompañamiento emocional en indonesio: el modelo puede actuar como clasificador auxiliar que detecte la emoción del usuario y module la respuesta de un sistema generativo separado.
- Análisis de reseñas o encuestas breves: clasificación de comentarios de clientes en indonesio por tono emocional para priorizar quejas asociadas a ira o miedo.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| EmoT (IndoNLU), split de test (440 tuits) | Accuracy | 0,750 |
| EmoT (IndoNLU), split de test (440 tuits) | Macro-F1 | 0,757 |

No se han publicado en la información disponible resultados comparativos con otros modelos en MMLU, HumanEval, GSM8K ni en otros benchmarks estándar, algo coherente con la naturaleza discriminativa y de nicho del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 0,5 GB de pesos más overhead de activaciones; cabe holgadamente en cualquier GPU consumer.
- VRAM estimada en fp16: aproximadamente 0,25 GB de pesos; puede ejecutarse incluso en CPU con latencias aceptables para lotes pequeños.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1650, RTX 3050, RTX 4090, A100, H100). Para despliegues de alto throughput, A100 o H100 con vLLM o TGI no aplican de forma nativa a clasificación BERT, pero sí frameworks como Text Embeddings Inference o batched inference en PyTorch.
- Cabe en GPU consumer sin problema, incluidas integradas con suficiente memoria compartida para lotes pequeños.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime, TorchScript, FastAPI con batch dinámico, o exportación a GGUF para llama.cpp aunque con soporte limitado para clasificación BERT.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño (124 M de parámetros) se espera un throughput de miles de secuencias por segundo en A100 con batch grande, pero no hay medición publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mnrsu/instride-emotion | 124,4 M | 128 tokens | Clasificación emocional (5 clases) en indonesio | CC BY-SA 4.0 | Hugging Face |
| indobenchmark/indobert-base-p1 | ~124 M | 512 tokens | Modelo base enmascarado (no clasificador) | no disponible en la información | Hugging Face |
| indobenchmark/indobert-lite-base-p1 | ~124 M (lite) | 512 tokens | Modelo base enmascarado | no disponible en la información | Hugging Face |
| Modelos de emoción multilingües (p. ej. xlm-roberta-base fine-tuned) | ~278 M | 512 tokens | Clasificación emocional multilingüe | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada; la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- El propio autor advierte que EmoT contiene tuits, no entradas de diario, por lo que el rendimiento en el dominio objetivo (journaling de estudiantes) puede diferir del 0,750 de accuracy reportado.
- El modelo no es una herramienta de diagnóstico psicológico ni debe usarse para decisiones clínicas.
- Ventana de contexto de solo 128 tokens: textos más largos deben truncarse o dividirse, lo que puede perder información emocional.
- Entrenado exclusivamente en indonesio; su uso en otras lenguas producirá resultados no fiables.
- Riesgo de sesgo derivado del corpus EmoT (tuits de una época y comunidad concretas) y de la anotación subjetiva de emociones.
- Posible alucinación no aplica en sentido generativo, pero sí puede producir clasificaciones erróneas con alta confianza en textos ambiguos o irónicos.
- Licencia CC BY-SA 4.0: permite uso comercial con atribución y obliga a compartir bajo la misma licencia las obras derivadas; conviene revisar las implicaciones para productos propietarios.
- Modelo con cero descargas y cero likes en el momento de la consulta: no hay validación externa ni comunidad que reporte incidencias.
- No se documentan sesgos específicos ni evaluaciones de robustez más allá del split de test de EmoT.

## Enlaces

- Hugging Face: https://huggingface.co/mnrsu/instride-emotion
- Modelo base IndoBERT: https://huggingface.co/indobenchmark/indobert-base-p1
- Dataset IndoNLU (incluye EmoT): https://huggingface.co/datasets/indonlp/indonlu
- Repositorio IndoNLU: https://github.com/indobenchmark/indonlu
- Paper IndoNLU (Wilie et al., 2020): https://arxiv.org/abs/2009.05332
- Paper EmoT (Saputri et al., 2018): no disponible en la información proporcionada
- Paper BERT (Devlin et al., 2019): https://arxiv.org/abs/1810.04805
