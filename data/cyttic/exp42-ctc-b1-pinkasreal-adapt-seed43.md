# cyttic/exp42-ctc-b1-pinkasreal-adapt-seed43

## Resumen

`exp42-ctc-b1-pinkasreal-adapt-seed43` es un modelo de reconocimiento óptico de caracteres (OCR) especializado en escritura manuscrita hebrea histórica, concretamente en el corpus Pinkas. Lo desarrolla el grupo cyttic y se distribuye con licencia MIT. Se trata de un lector CTC basado en un backbone tipo Vision Transformer (ViT) que se ha afinado desde cero (no por transferencia desde un checkpoint previo) sobre 564 líneas reales del dataset Pinkas correspondientes a 18 páginas del denominado "adapt".

El modelo resuelve la transcripción de texto manuscrito en documentos históricos hebreos, un dominio donde los OCR genéricos fallan por la variabilidad caligráfica, la presencia de abreviaturas y la baja calidad de digitalización. Con 87,3 millones de parámetros y un peso de repositorio de 0,3 GB, es un modelo compacto pensado para investigación en humanidades digitales más que para producción a gran escala.

Su relevancia actual es acotada: se trata de un experimento (exp42) con resultados de validación modestos (CER 0,3670 y WER 0,8907 en tres páginas de desarrollo), lo que lo sitúa como una prueba de concepto dentro de una línea de trabajo sobre OCR histórico, no como un modelo listo para uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT (Vision Transformer) con cabeza CTC para reconocimiento de texto |
| Parametros totales | 87.279.756 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el corpus de entrenamiento es hebreo histórico) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue un esquema de reconocimiento de texto con backbone ViT y decodificación CTC (Connectionist Temporal Classification). Se ha entrenado "from scratch" (finetune desde cero) con semilla 43, sobre 564 líneas reales del dataset Pinkas correspondientes a 18 páginas del conjunto "adapt". No se documenta en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO, algo esperable por otra parte en un modelo OCR.

El dataset de origen es *The Pinkas Dataset* de Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019, CC-BY-4.0). El repositorio incluye `results.json`, `dev_predictions.tsv` y el log de entrenamiento, lo que facilita la reproducibilidad del experimento. La innovación técnica destacable es la adaptación específica al dominio de escritura manuscrita histórica hebrea, con preprocesado de contraste estirado en las páginas de desarrollo.

## Capacidades

- Reconocimiento de texto manuscrito hebreo histórico (transcripción línea a línea).
- Decodificación CTC greedy sobre imágenes de líneas de texto.
- Salida de transcripciones evaluables mediante CER y WER.
- No soporta tool calling ni function calling.
- No está diseñado para razonamiento multi-paso ni para uso como agente.
- No dispone de capacidades multilingües documentadas más allá del hebreo histórico del corpus.
- No dispone de modo thinking, visión general, audio ni otras capacidades multimodales.

## Casos de uso

- Digitalización de archivos Pinkas: transcripción automática de registros manuscritos hebreos de comunidades históricas, con revisión humana posterior dado el CER de 0,3670.
- Investigación en humanidades digitales: generación de transcripciones preliminares para corpus históricos que después se corrigen manualmente, acelerando el proceso frente a la transcripción íntegramente manual.
- Entrenamiento de pipelines OCR en cadena: uso como componente de reconocimiento de línea dentro de un sistema que primero detecte líneas y después las transcriba con este modelo.
- Benchmarking de OCR histórico: comparación de arquitecturas ViT+CTC frente a alternativas sobre el mismo conjunto de validación, gracias a los artefactos de evaluación incluidos en el repositorio.
- Reproducción de experimentos: al incluir log de entrenamiento y predicciones de desarrollo, sirve como base para replicar y extender la línea exp42 con otras semillas o configuraciones.
- Filtrado y búsqueda en archivos digitalizados: transcripción aproximada para indexar documentos y permitir búsqueda por términos, asumiendo la tasa de error documentada.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los de validación del propio autor sobre 3 páginas de desarrollo (108 líneas, contraste estirado, decodificación greedy):

| Metrica | Valor |
|---|---|
| CER (dev) | 0,3670 |
| WER (dev) | 0,8907 |

No se han publicado resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 87,3 millones de parámetros en safetensors (0,3 GB), cabe holgadamente en cualquier GPU consumer con al menos 2-4 GB de VRAM libre para lotes pequeños.
- GPU recomendadas: RTX 3060, RTX 4090, A100 o H100 para procesamiento por lotes de muchas líneas; cualquier GPU con soporte CUDA es suficiente.
- Cabe en GPU consumer: sí, en prácticamente todas las GPU modernas, e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: PyTorch nativo con los pesos safetensors; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo generativo de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de OCR histórico hebreo con los que contrastar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Rendimiento limitado: CER de 0,3670 y WER de 0,8907 sobre solo 108 líneas de desarrollo indican una tasa de error alta; no es apto para transcripción sin revisión humana.
- Sesgo de dominio: entrenado exclusivamente sobre 564 líneas de 18 páginas del corpus Pinkas; su generalización a otras caligrafías, épocas o documentos es incierta.
- Sesgo de evaluación: la validación se realizó sobre únicamente 3 páginas, por lo que las métricas tienen alta varianza y no deben extrapolarse.
- Riesgo de alucinación de caracteres: como todo modelo CTC, puede producir secuencias plausibles pero incorrectas en zonas degradadas de la imagen.
- Idiomas: no hay soporte documentado fuera del hebreo histórico del corpus; no debe asumirse capacidad multilingüe.
- Licencia MIT: permite uso comercial, pero el dataset de origen (Pinkas, CC-BY-4.0) impone obligaciones de atribución que conviene respetar al redistribuir derivados.
- En producción: requiere pipeline previo de detección y recorte de líneas, y un paso de corrección humana; no se documentan garantías de robustez ante imágenes fuera de distribución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-ctc-b1-pinkasreal-adapt-seed43
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019): https://zenodo.org/records/3235757 (referencia citada en la model card; no se incluye URL exacta en la información disponible)
