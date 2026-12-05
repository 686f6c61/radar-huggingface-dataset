# manasrpandya/cnndm-summ-gold8k

## Resumen

cnndm-summ-gold8k es un modelo de resumen abstractivo en inglés obtenido mediante ajuste fino de facebook/bart-base sobre el corpus CNN/DailyMail. Lo desarrolla manasrpandya como parte de un experimento de laboratorio de NLP (proyecto 03-summarization) y su función es servir de línea base de control frente a otro modelo del mismo autor, cnndm-summ-kd8k, que se entrena con resúmenes destilados en lugar de los resúmenes humanos originales. La comparación entre ambos permite aislar el efecto de la destilación en la calidad del resumen.

Técnicamente es un transformer encoder-decoder de tipo BART con 139.470.681 parámetros (aproximadamente 139,5 M), equivalente a la configuración base de BART, sin mecanismos de mezcla de expertos ni atención lineal. El ajuste se realiza sobre los resúmenes de referencia (human highlights) de 8.000 artículos del dataset CNN/DailyMail, de ahí el sufijo "gold8k" del nombre.

Su relevancia es acotada: no es un modelo de propósito general ni compite con los LLM actuales, sino un artefacto reproducible para estudiar metodologías de destilación y control experimental en resumen extractivo-abstractivo. Resulta útil para investigadores que quieran replicar el experimento o disponer de un BART-base afinado con un protocolo de evaluación fijo (2.000 artículos de test aleatorios con beam search de tamaño 4).

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (BART-base) |
| Parametros totales | 139.470.681 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (BART-base admite hasta 1.024 tokens de entrada; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de facebook/bart-base, un transformer encoder-decoder con atención bidireccional en el encoder y autorregresiva en el decoder, preentrenado con un objetivo de denoising. El ajuste fino se realiza sobre el subconjunto de 8.000 artículos de CNN/DailyMail cuyos resúmenes de referencia son los highlights humanos originales (de ahí "gold"), lo que lo convierte en el control frente a la variante entrenada con resúmenes destilados (kd8k).

No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset más allá de la referencia a abisee/cnn_dailymail, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones arquitectónicas adicionales: se trata de un ajuste fino estándar de un modelo preentrenado, sin decodificación especulativa ni mecanismos de atención alternativos.

## Capacidades

- Generación de resúmenes abstractivos en inglés a partir de artículos de noticias.
- Comprensión de documentos de entrada de longitud moderada (hasta el límite de contexto de BART-base).
- Generación de texto condicionada a la entrada, con control mediante parámetros de decodificación (beam search, length penalty, etc.).
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés; no se ha entrenado ni evaluado en otros idiomas.
- No dispone de modo de razonamiento explícito, visión ni audio.

## Casos de uso

- Resumen automático de noticias: el modelo recibe un artículo de CNN/DailyMail y devuelve un resumen de una a tres frases, adecuado para generar titulares o sinopsis en agregadores de prensa.
- Línea base de investigación en destilación: sirve como referencia de control para comparar la calidad de resúmenes generados por modelos entrenados con datos destilados, aislando el efecto de la destilación.
- Evaluación reproducible de pipelines de resumen: al fijar 2.000 artículos de test con beam 4, permite comparar métricas ROUGE de forma consistente entre experimentos.
- Generación de resúmenes para boletines internos: con documentos de estructura similar a noticias (comunicados, notas de prensa), puede producir resúmenes breves en inglés.
- Prototipado rápido de sistemas de summarization: al ser un modelo pequeño (139 M de parámetros) y con licencia Apache 2.0, es fácil de desplegar en entornos con recursos limitados para validar una idea antes de escalar a modelos mayores.
- Docencia y experimentación en NLP: útil en cursos o laboratorios para ilustrar el ajuste fino de BART en tareas de generación condicionada.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 2.000 artículos de test aleatorios fijos con beam search de tamaño 4:

| Metrica | Valor |
|---|---|
| ROUGE-1 | 40,7 |
| ROUGE-2 | 18,1 |
| ROUGE-Lsum | 37,4 |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,6 GB de pesos, más overhead de activaciones; en la práctica cabe en GPUs con 2-4 GB.
- VRAM estimada en fp16/bf16: alrededor de 0,3 GB de pesos; apto para GPUs consumer muy modestas.
- GPU recomendadas: cualquier GPU consumer moderna (GTX 1060 6 GB, RTX 3060, RTX 4090) e incluso CPU para volúmenes bajos.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 2 GB de VRAM.
- Opciones de despliegue: transformers (PyTorch), vLLM (soporte de encoder-decoder limitado), TGI, llama.cpp (conversión a GGUF no documentada), Ollama (no documentado).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ROUGE-1 (CNN/DM) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cnndm-summ-gold8k | 139,5 M | no disponible | 40,7 | Apache 2.0 | Hugging Face |
| facebook/bart-base (sin ajuste) | 139,5 M | 1.024 tokens | no disponible | MIT | Hugging Face |
| facebook/bart-large-cnn | 406 M | 1.024 tokens | ~44,2 (referencia publicada) | MIT | Hugging Face |
| pegasus-cnn_dailymail | 568 M | 1.024 tokens | ~43,9 (referencia publicada) | Apache 2.0 | Hugging Face |

Los valores de ROUGE de bart-large-cnn y pegasus son referencias publicadas en sus respectivas model cards; no se han verificado en el mismo protocolo de evaluación que el modelo descrito.

## Limitaciones y advertencias

- Entrenado exclusivamente en inglés; no se ha evaluado su comportamiento en otros idiomas.
- Riesgo de alucinación: como todo modelo generativo, puede introducir información no presente en el artículo original, especialmente con entradas fuera de distribución.
- Sesgos: al entrenarse sobre CNN/DailyMail, hereda los sesgos editoriales y de cobertura de ese corpus (predominio de noticias en inglés, sesgo geográfico y temático).
- Contexto limitado: BART-base tiene una ventana de aproximadamente 1.024 tokens; artículos más largos requieren truncamiento o segmentación.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte.
- Modelo de laboratorio: no está pensado para producción a gran escala; no hay documentación sobre robustez, evaluación de sesgos ni pruebas de seguridad.
- No se documentan cuantizaciones oficiales ni formatos alternativos a safetensors.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/manasrpandya/cnndm-summ-gold8k
- Repositorio del proyecto de laboratorio: https://github.com/manasrpandya/NLP_CV_Lab/tree/main/projects/03-summarization
- Dataset CNN/DailyMail: https://huggingface.co/datasets/abisee/cnn_dailymail
- Modelo base: https://huggingface.co/facebook/bart-base
