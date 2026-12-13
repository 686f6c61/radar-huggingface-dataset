# Abhiram393/English-French-T5-Translation

## Resumen

English-French-T5-Translation es un ajuste fino del modelo google-t5/t5-small desarrollado por Abhiram Kasani en el marco de un proyecto academico de la Saginaw Valley State University. El modelo resuelve una tarea concreta: traduccion directa de ingles a frances mediante una formulacion text-to-text, en la que la entrada se prefija con la instruccion "translate English to French:". Se trata, por tanto, de un modelo encoder-decoder transformer de 60,5 millones de parametros, no de un modelo de proposito general.

La relevancia de esta ficha es limitada y conviene ser explicito: el ajuste se realizo sobre solo 500 pares de frases de entrenamiento y 100 de evaluacion extraidos de OPUS Books, con 3 epocas y 189 pasos de entrenamiento en una unica NVIDIA Tesla T4 en Google Colab. No es un modelo de produccion, sino una demostracion academica del flujo completo de ajuste fino, evaluacion y publicacion en Hugging Face.

El modelo tiene 0 descargas y 0 likes en el momento de redactar esta ficha, y el autor no publica resultados numericos finales de BLEU ni chrF, indicando que no se reportan hasta su verificacion independiente. Cualquier uso real deberia considerar alternativas consolidadas como Helsinki-NLP/opus-mt-en-fr o NLLB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (T5) |
| Parametros totales | 60.506.624 (60,5 M) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 128 tokens (longitud maxima de secuencia usada en entrenamiento; limite arquitectonico de T5-small: 512 tokens) |
| Tipos de cuantizacion | no disponible (el autor no publica variantes cuantizadas; al ser un modelo de 60,5 M es viable convertirlo a GGUF, ONNX o int8 con herramientas estandar) |
| Idiomas soportados | ingles (entrada) y frances (salida) |
| Licencia | no disponible (el autor indica "Not specified") |
| Formato de pesos | safetensors (repo de 0,2 GB), compatible con PyTorch/Transformers |

## Arquitectura y entrenamiento

El modelo parte de google-t5/t5-small, un transformer encoder-decoder denso que unifica todas las tareas de NLP como generacion text-to-text. El ajuste fino mantiene la arquitectura intacta y solo actualiza los pesos mediante entrenamiento supervisado sobre pares de frases ingles-frances. El preprocesado anade el prefijo de tarea de T5 ("translate English to French:"), tokeniza con el tokenizer de T5 con SentencePiece, trunca a 128 tokens y aplica padding dinamico.

Los hiperparametros son los tipicos de un ejercicio docente: 3 epocas, batch size de 8, learning rate 5e-5, weight decay 0,01, optimizador AdamW, precision FP32, evaluacion por epoca y 189 pasos totales. El conjunto de datos es el subconjunto ingles-frances de Helsinki-NLP/opus_books, con 500 muestras de entrenamiento y 100 de evaluacion (semilla 42). No se menciona RLHF, DPO ni ninguna innovacion tecnica adicional; el seguimiento de experimentos se realizo con Weights & Biases. La perdida de entrenamiento inicial registrada fue de aproximadamente 2,3835, sin que se publiquen valores finales de validacion.

## Capacidades

- Traduccion directa de ingles a frances en modalidad texto a texto, con frases de entrada razonablemente cortas (hasta 128 tokens).
- Generacion condicionada mediante el prefijo de tarea de T5, lo que permite reutilizar el mismo checkpoint para otras tareas text-to-text si se reajusta.
- Capacidad de ajuste fino posterior (downstream) para dominios especializados, segun indica el propio autor.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- No dispone de modo de pensamiento ni etiquetas think.
- No tiene capacidades de vision, audio ni multimodalidad.
- Multilingue limitado estrictamente al par ingles-frances; no cubre otras lenguas.

## Casos de uso

- Demostracion academica de un pipeline completo de ajuste fino: sirve para ilustrar en clase o en un tutorial como se pasa de un modelo preentrenado a un checkpoint especializado, incluyendo tokenizacion, entrenamiento con Seq2SeqTrainer y publicacion en el Hub.
- Prototipado rapido de traduccion EN-FR en entornos con recursos minimos: al ocupar 0,2 GB y 60,5 M de parametros, se puede cargar en CPU o en cualquier GPU consumer para pruebas de concepto.
- Generacion de datos sinteticos de traduccion para aumentar un corpus pequeno en frances, siempre con revision humana posterior.
- Experimentos de comparacion de tecnicas de ajuste (learning rate, epocas, tamano de dataset) usando este checkpoint como linea base reproducible.
- Traduccion de descripciones cortas en aplicaciones de aprendizaje de idiomas, donde el usuario puede validar la salida y el coste de error es bajo.
- Fine-tuning sobre un corpus de dominio (por ejemplo, textos tecnicos o literatura) partiendo de este modelo para adaptarlo a un vocabulario especifico.
- Evaluacion de metricas de traduccion (BLEU, chrF, SacreBLEU) en un entorno controlado con 100 pares de referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor menciona que se calcularon BLEU, chrF, perdida de entrenamiento y validacion, pero indica explicitamente que los valores numericos finales no se reportan hasta su verificacion independiente. El unico dato numerico publicado es la perdida de entrenamiento inicial (aproximadamente 2,3835).

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: en torno a 250-300 MB (60,5 M de parametros mas overhead de activaciones y tokenizer).
- VRAM estimada en FP16: aproximadamente 130-150 MB; en int8, alrededor de 70-80 MB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el autor entreno en una NVIDIA Tesla T4, y el modelo cabe sobradamente en RTX 3060, RTX 4060, RTX 4090, A100 o H100.
- Cabe en cualquier GPU consumer e incluso en CPU para inferencia interactiva con latencias de decenas de milisegundos por frase corta.
- Opciones de despliegue: transformers (AutoModelForSeq2SeqLM), Text Generation Inference (el repo esta marcado como endpoints_compatible), ONNX Runtime, y conversion a GGUF para llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles de forma oficial; por el tamano del modelo, se espera un throughput alto (cientos de frases por segundo en GPU moderna) y latencia inferior a 100 ms por frase de 128 tokens en GPU, aunque son estimaciones, no mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Abhiram393/English-French-T5-Translation | 60,5 M | 128 tokens (entrenamiento) | en-fr | no disponible | Hugging Face, 0 descargas |
| Helsinki-NLP/opus-mt-en-fr | ~77 M | ~512 tokens | en-fr | CC-BY-4.0 | Hugging Face, ampliamente usado |
| google-t5/t5-small (base) | 60,5 M | 512 tokens | multilingue (entrenado en C4) | Apache 2.0 | Hugging Face, muy usado |
| facebook/nllb-200-distilled-600M | 600 M | 1024 tokens | 200 idiomas | CC-BY-NC-4.0 | Hugging Face, ampliamente usado |

No se dispone de datos de rendimiento comparativo (BLEU/chrF) para el modelo de Abhiram393, por lo que la comparacion se limita a parametros, contexto, licencia y disponibilidad. En la practica, opus-mt-en-fr y NLLB distilled son alternativas mas maduras y con licencia clara para traduccion EN-FR.

## Limitaciones y advertencias

- Entrenado con solo 500 pares de frases: la cobertura lexica y de estructuras sintacticas es muy reducida y la calidad decayera fuera del dominio de OPUS Books.
- El autor advierte de que la terminologia tecnica puede no traducirse correctamente y de que la calidad varia segun la complejidad de la frase.
- Riesgo alto de alucinacion y de traducciones incompletas o incorrectas, especialmente en frases largas o con vocabulario especializado.
- El dataset de OPUS Books puede contener sesgos linguisticos y culturales; no se documenta ninguna mitigacion.
- Longitud de contexto efectiva de 128 tokens en entrenamiento, muy inferior al limite arquitectonico de 512 de T5-small; frases mas largas quedaran truncadas.
- Licencia no especificada: no se puede garantizar el uso comercial. Antes de cualquier despliegue en produccion es necesario contactar con el autor o asumir el riesgo legal.
- No apto para traducciones medicas, legales o financieras sin verificacion humana, tal como indica el propio autor.
- Sin resultados de BLEU/chrF publicados ni verificados de forma independiente.
- Sin mantenimiento aparente: 0 descargas, 0 likes y un unico autor academico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Abhiram393/English-French-T5-Translation
- Modelo base: https://huggingface.co/google-t5/t5-small
- Dataset OPUS Books: https://huggingface.co/datasets/Helsinki-NLP/opus_books
- Paper T5: https://arxiv.org/abs/1910.10683
- Documentacion de Transformers: https://huggingface.co/docs/transformers/
- Weights & Biases: https://wandb.ai/
