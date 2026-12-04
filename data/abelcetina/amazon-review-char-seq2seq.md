# abelcetina/amazon-review-char-seq2seq

## Resumen

`abelcetina/amazon-review-char-seq2seq` es un modelo seq2seq a nivel de carácter desarrollado por el usuario abelcetina, publicado en Hugging Face bajo licencia Apache 2.0. Su propósito es la inversión de polaridad de reseñas: recibe una reseña de Amazon y genera una versión con el sentimiento opuesto (de positiva a negativa o viceversa), usando un símbolo inicial de control para seleccionar la dirección de la transformación. Se trata de un modelo pequeño y experimental, no de un LLM generativo de propósito general.

La arquitectura es un encoder-decoder LSTM sobre caracteres codificados en one-hot, con dimensión latente de 512 y longitud máxima de 300 caracteres. Se entrenó con teacher forcing sobre pares sintéticos de reseñas de Amazon en ambas direcciones y emplea decodificación greedy por argmax. El repositorio ocupa 0.0 GB, lo que confirma que es un modelo de escala muy reducida.

Su relevancia es limitada y acotada a experimentación: sirve como referencia didáctica de transferencia de sentimiento a nivel de carácter y como componente de demostración en pipelines de aumento de datos o análisis de robustez de clasificadores de sentimiento. No está pensado para generación de texto abierta ni para uso en producción a gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder LSTM (seq2seq) a nivel de carácter, entrada one-hot |
| Parametros totales | no disponible (dimension latente 512; recuento exacto no publicado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 300 caracteres (longitud máxima de entrada y salida) |
| Tipos de cuantizacion | no disponible (pesos Keras H5 y NumPy NPZ, sin variantes cuantizadas publicadas) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Keras (`model.weights.h5`), NumPy (`weights.npz`), más `vocab.json` y `config.json` |

## Arquitectura y entrenamiento

El modelo es un seq2seq clásico con encoder y decoder LSTM, operando sobre caracteres codificados en one-hot. La dimensión latente es de 512 y la secuencia se trunca a un máximo de 300 caracteres. El primer símbolo de la entrada actúa como token de control que indica la dirección de la transformación (hacia negativo o hacia positivo). La decodificación es greedy por argmax, sin búsqueda por haz ni muestreo.

El entrenamiento se realizó con teacher forcing sobre pares sintéticos de reseñas de Amazon, en ambas direcciones de polaridad. La model card no detalla el número de tokens, el tamaño del dataset ni si se aplicaron técnicas de regularización o ajuste fino adicional. Los artefactos publicados incluyen métricas en `char_seq2seq.json` y generaciones de prueba en `generations_test.jsonl`, aunque sus valores no se recogen en la información disponible.

## Capacidades

- Inversión de polaridad de reseñas en inglés: transforma una reseña positiva en negativa o viceversa, seleccionando la dirección mediante el primer símbolo de entrada.
- Generación de texto a nivel de carácter, limitada a secuencias de hasta 300 caracteres.
- Funcionamiento en modo inferencia con NumPy puro (`weights.npz`), sin necesidad de framework de deep learning en tiempo de ejecución.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de capacidades multimodales (visión, audio) ni de modo de razonamiento explícito.
- Capacidad multilingüe nula más allá del inglés.

## Casos de uso

- Aumento de datos para clasificadores de sentimiento: generar reseñas con polaridad invertida permite ampliar y equilibrar datasets de entrenamiento de clasificadores binarios en inglés.
- Pruebas de robustez de modelos de análisis de sentimiento: alimentar clasificadores con reseñas invertidas sintéticamente para medir su sensibilidad a la paráfrasis y a la polaridad.
- Demostración didáctica de seq2seq a nivel de carácter: útil en materiales docentes sobre encoder-decoder, teacher forcing y decodificación greedy.
- Prototipado rápido en entornos sin GPU: al poder ejecutarse con NumPy sobre `weights.npz`, se integra en scripts ligeros de preprocesamiento.
- Investigación sobre transferencia de estilo controlada: estudiar cómo un token de control inicial condiciona la generación en modelos pequeños.
- Generación de contraejemplos en auditorías de moderación de reseñas: producir variantes de polaridad opuesta para evaluar sistemas de detección de contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card referencia métricas en `char_seq2seq.json` y generaciones en `generations_test.jsonl`, pero sus valores no se incluyen en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el modelo cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no requiere GPU dedicada; cualquier GPU consumer (por ejemplo, GTX 1660, RTX 3060) es más que suficiente.
- Cabe en GPU consumer: sí, en todas las gamas actuales.
- Opciones de despliegue: inferencia directa con Keras/TensorFlow usando `model.weights.h5`, o con NumPy usando `weights.npz`; no hay soporte nativo en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma publicada; por el tamaño del modelo y la longitud máxima de 300 caracteres, se espera latencia de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| abelcetina/amazon-review-char-seq2seq | LSTM seq2seq a nivel de carácter | 300 caracteres | en | Apache 2.0 | Hugging Face (32 descargas) |
| Modelos de transferencia de estilo basados en transformers (por ejemplo, variantes de T5 pequeños ajustados) | Transformer encoder-decoder | Cientos de tokens | Multilingüe según checkpoint | Variable | Hugging Face |
| Clasificadores de sentimiento (por ejemplo, DistilBERT SST-2) | Transformer encoder | 512 tokens | en | Apache 2.0 | Hugging Face |

La comparación directa es limitada: no se dispone de benchmarks publicados para este modelo ni de alternativas exactamente equivalentes de inversión de polaridad a nivel de carácter con las que contrastarlo. Los modelos citados cubren tareas relacionadas (clasificación de sentimiento o transferencia de estilo) pero no son equivalentes funcionales.

## Limitaciones y advertencias

- Modelo de escala muy reducida y ámbito estrecho: no es un LLM de propósito general.
- Entrenado exclusivamente sobre pares sintéticos, lo que puede producir generaciones poco naturales o repetitivas.
- Longitud máxima de 300 caracteres: las reseñas más largas se truncan y pierden información.
- Solo inglés; no hay soporte para otros idiomas.
- Decodificación greedy sin búsqueda por haz: menor calidad y diversidad que estrategias más elaboradas.
- Riesgo de alucinación y de artefactos a nivel de carácter, especialmente en palabras poco frecuentes.
- Sin datos publicados sobre sesgos; al derivarse de reseñas de Amazon, puede heredar sesgos de dominio y de estilo de esos textos.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de benchmarks y de validación externa desaconseja su uso en producción sin evaluación previa.
- No dispone de soporte en los principales servidores de inferencia (vLLM, TGI, llama.cpp), lo que limita su integración en infraestructuras estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abelcetina/amazon-review-char-seq2seq
