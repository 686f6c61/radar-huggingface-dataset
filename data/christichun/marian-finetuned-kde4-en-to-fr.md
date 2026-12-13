# christichun/marian-finetuned-kde4-en-to-fr

## Resumen
marian-finetuned-kde4-en-to-fr es un modelo de traducción automática inglés-francés obtenido mediante ajuste fino de Helsinki-NLP/opus-mt-en-fr, un modelo MarianMT de la familia OPUS-MT. Lo desarrolla el usuario christichun y se distribuye con licencia Apache 2.0 a través de Hugging Face. El modelo resuelve la tarea de traducción unidireccional en→fr dentro del ecosistema Transformers, con un pipeline de text2text-generation.

Se trata de un ajuste fino ligero: el autor parte de los pesos de OPUS-MT en→fr y los entrena durante 3 épocas con un learning rate de 2e-05, batch de 32 y precisión mixta nativa AMP. El conjunto de datos de entrenamiento no está especificado en la model card (figura como "unknown dataset"), aunque el nombre del repositorio sugiere el uso del corpus KDE4 de OPUS para el par inglés-francés.

Con 74.669.178 parámetros y un tamaño de repositorio de 0,9 GB, es un modelo compacto orientado a despliegue en entornos con recursos limitados. Su relevancia es acotada: se trata de un artefacto de ajuste fino con cero descargas y cero likes en el momento de la consulta, y sin resultados de benchmarks publicados en el model-index.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (MarianMT) |
| Parametros totales | 74.669.178 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | inglés y francés (par en→fr) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura MarianMT de OPUS-MT: un transformer encoder-decoder con atención multi-cabeza estándar, diseñado específicamente para traducción automática neuronal. El modelo base Helsinki-NLP/opus-mt-en-fr fue entrenado originalmente por el grupo Language Technology de la Universidad de Helsinki sobre corpus OPUS.

El ajuste fino se realizó con los siguientes hiperparámetros declarados en la model card: learning rate 2e-05, train_batch_size 32, eval_batch_size 64, semilla 42, optimizador AdamW (variante fused, betas 0.9/0.999, epsilon 1e-08), scheduler lineal, 3 épocas y precisión mixta nativa AMP. Las versiones de framework empleadas fueron Transformers 5.24.1, PyTorch 2.14.1+cu130, Datasets 5.0.1 y Tokenizers 0.23.3. No se documenta el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO; la model card indica explícitamente "unknown dataset" y "More information needed" en las secciones de descripción, usos previstos y datos de entrenamiento.

## Capacidades
- Traducción automática unidireccional de inglés a francés.
- Generación de texto condicionada a la tarea de traducción (pipeline text2text-generation).
- Compatible con la API de transformers y con endpoints_compatible.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso.
- Capacidad multilingüe limitada al par en→fr; no se documentan otros idiomas.
- No se documentan modos especiales como thinking mode, visión o audio.

## Casos de uso
- Traducción de documentación técnica: el modelo puede traducir manuales y guías de inglés a francés en pipelines por lotes, aprovechando su tamaño compacto para procesar grandes volúmenes con coste reducido.
- Localización de interfaces de software: integrado en un pipeline de CI/CD, permite generar cadenas traducidas en→fr para ficheros de recursos de aplicaciones.
- Traducción de correo y comunicaciones internas: adecuado para entornos empresariales que necesiten traducir mensajes en→fr de forma automática y con baja latencia.
- Preprocesamiento de corpus multilingües: útil para generar versiones en francés de datasets en inglés destinados a entrenamiento de otros modelos o a análisis comparativos.
- Subtitulado y transcripción: combinado con un sistema ASR en inglés, puede producir subtítulos en francés para vídeos y reuniones.
- Traducción de contenido web: para blogs y sitios de comercio electrónico que necesiten versiones en francés de páginas en inglés, con despliegue en CPU o GPU de gama baja.
- Prototipado e investigación en traducción automática: sirve como baseline ajustado para experimentos académicos sobre el par en→fr.

## Benchmarks y rendimiento
La model card declara los siguientes resultados en el conjunto de evaluación:

| Metrica | Valor |
|---|---|
| BLEU | 52.9725 |
| Loss | 0.8554 |

El model-index no incluye resultados adicionales (lista `results` vacía). No se han publicado resultados de benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible, y estos no aplican a un modelo de traducción.

## Requisitos de hardware
- VRAM estimada para inferencia en fp32: aproximadamente 0,3 GB para los pesos (74,7 M de parámetros); en fp16, alrededor de 0,15 GB.
- Cabe holgadamente en cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) e incluso en CPU para cargas moderadas.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; para alto throughput, A100 o H100 permiten procesar lotes grandes.
- Opciones de despliegue: transformers (pipeline de translation), vLLM (soporte limitado para MarianMT), TGI, y exportación a ONNX. llama.cpp y Ollama no soportan MarianMT de forma nativa.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BLEU declarado | Licencia |
|---|---|---|---|---|
| christichun/marian-finetuned-kde4-en-to-fr | 74,7 M | no disponible | 52,97 | apache-2.0 |
| Helsinki-NLP/opus-mt-en-fr (base) | ~74 M | no disponible | no disponible | apache-2.0 |
| Helsinki-NLP/opus-mt-tc-big-en-fr | no disponible | no disponible | no disponible | apache-2.0 |

La comparación directa con el modelo base no es posible porque este último no declara BLEU en su model card. El ajuste fino reporta un BLEU de 52,97 sobre un conjunto de evaluación no especificado, por lo que la cifra no es directamente comparable con resultados de otros corpus.

## Limitaciones y advertencias
- El conjunto de datos de entrenamiento y evaluación no está documentado ("unknown dataset"), lo que impide verificar la representatividad del BLEU declarado.
- La model card está generada automáticamente y contiene secciones sin completar ("More information needed"), incluidas las de usos previstos y limitaciones.
- Riesgo de alucinación y de traducciones incorrectas en dominios especializados (legal, médico, técnico) no cubiertos por el corpus de ajuste.
- Solo traduce en→fr; no soporta la dirección inversa ni otros pares de idiomas.
- No se documentan sesgos conocidos, pero al derivar de OPUS-MT puede heredar los sesgos presentes en los corpus OPUS.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre la calidad del ajuste.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso en producción ni validación por la comunidad.
- El repositorio tiene 0,9 GB, un tamaño superior al esperado para 74,7 M de parámetros, probablemente por incluir múltiples checkpoints de entrenamiento.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/christichun/marian-finetuned-kde4-en-to-fr
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-en-fr
- Repositorio OPUS-MT (Helsinki-NLP): https://github.com/Helsinki-NLP/Opus-MT
- Corpus OPUS: https://opus.nlpl.eu/
