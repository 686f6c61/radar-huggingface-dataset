# brittnismith/politeness-twitter-xlm-roberta-base-sentiment-s2

## Resumen

`politeness-twitter-xlm-roberta-base-sentiment-s2` es un modelo de clasificación de texto derivado de `cardiffnlp/twitter-xlm-roberta-base-sentiment`, un encoder XLM-RoBERTa-base preentrenado sobre corpus de Twitter multilingüe y ajustado originalmente para análisis de sentimiento. El autor, `brittnismith`, lo ha reentrenado mediante `Trainer` de Hugging Face para una tarea aparentemente relacionada con cortesía en Twitter, aunque la model card no documenta explícitamente el dataset ni las etiquetas objetivo.

El modelo tiene 278.045.186 parámetros (coherente con XLM-RoBERTa-base más una cabeza de clasificación) y un tamaño de repositorio de 1,1 GB en formato safetensors. Se publica con 0 descargas y 0 likes, sin licencia declarada y sin idiomas especificados, lo que lo sitúa como un artefacto experimental de investigación más que como un modelo listo para producción.

Su relevancia es limitada pero concreta: sirve como ejemplo reproducible de fine-tuning ligero (3 épocas, batch 8, learning rate 2e-5) sobre un encoder multilingüe de Twitter, con una accuracy declarada de 0,9067 en el conjunto de evaluación. Es útil para quien necesite un clasificador de matices pragmáticos (cortesía) en redes sociales o como punto de partida para sus propios ajustes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa-base) con cabeza de clasificación de secuencias |
| Parametros totales | 278.045.186 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (XLM-RoBERTa-base soporta hasta 512 tokens) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizacion a int8/fp16 posible via herramientas externas) |
| Idiomas soportados | No disponibles declarados; el modelo base es multilingue (entrenado sobre Twitter en varios idiomas) |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Modelo base | cardiffnlp/twitter-xlm-roberta-base-sentiment |
| Tamano del repositorio | 1,1 GB |

## Arquitectura y entrenamiento

El modelo parte de `cardiffnlp/twitter-xlm-roberta-base-sentiment`, un XLM-RoBERTa-base (encoder de 12 capas, dimensión oculta 768, 12 cabezas de atención) preentrenado con masked language modeling sobre un corpus masivo de Twitter multilingüe y posteriormente ajustado para clasificación de sentimiento. Sobre esa base, `brittnismith` ha realizado un fine-tuning adicional con una cabeza de clasificación adaptada a la tarea de cortesía (el nombre del repositorio sugiere etiquetas de cortesía, pero la model card no las detalla).

El entrenamiento se ejecutó con `Trainer` de Transformers 5.24.1 sobre PyTorch 2.14.1+cu130, con los siguientes hiperparámetros: learning rate 2e-5, batch de entrenamiento y evaluación de 8, 3 épocas, optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-8, scheduler lineal y semilla 2. El conjunto de entrenamiento no está identificado ("on the None dataset"). La evolución por épocas muestra una accuracy de validación creciente: 0,8912 en la época 1 (paso 217), 0,9016 en la época 2 (paso 434) y 0,9067 en la época 3 (paso 651), con una pérdida de validación que sube de 0,3637 a 0,5106, lo que sugiere un ligero sobreajuste en la última época. No se documenta uso de RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades

- Clasificación de texto a nivel de secuencia (pipeline `text-classification`).
- Detección de matices pragmáticos en publicaciones de Twitter, presumiblemente cortesía frente a descortesía.
- Procesamiento multilingüe heredado del modelo base XLM-RoBERTa (entrenado sobre Twitter en varios idiomas), aunque el autor no declara la lista concreta.
- Manejo de texto informal, abreviaturas, emojis y ruido propio de redes sociales, gracias al preentrenamiento del backbone en Twitter.
- No soporta generación de texto, razonamiento multi-paso, tool calling, agentes, visión ni audio: es un encoder discriminativo, no un modelo generativo.
- No dispone de modo "thinking" ni etiquetas think.

## Casos de uso

- Moderación de comunidades en redes sociales: clasificar automáticamente respuestas y comentarios según su nivel de cortesía para priorizar revisiones humanas o aplicar avisos automáticos en foros y plataformas con alto volumen de interacción.
- Análisis de reputación de marca: procesar menciones en Twitter y medir la proporción de interacciones corteses frente a hostiles para informar informes de sentimiento social más matizados que el análisis de polaridad clásico.
- Investigación en lingüística computacional: estudiar patrones de cortesía por idioma, género o comunidad en corpus de Twitter, aprovechando el backbone multilingüe y la ligereza del modelo (278 M de parámetros).
- Detección temprana de toxicidad indirecta: complementar clasificadores de odio con una señal de cortesía/descortesía para reducir falsos positivos en sistemas de moderación que solo miran palabras clave.
- Enrutado de conversaciones en atención al cliente: clasificar mensajes entrantes de clientes en redes sociales y dirigir los tonos hostiles a agentes humanos senior y los corteses a respuestas automatizadas.
- Análisis de campañas de comunicación: evaluar el tono de las respuestas de una organización en Twitter y comparar la cortesía percibida antes y después de un cambio de política de comunicación.
- Filtrado de datasets para entrenamiento: usar el clasificador como etiquetador débil para seleccionar subconjuntos de tuits corteses o descorteses en la construcción de corpus para otros modelos.

## Benchmarks y rendimiento

Los resultados declarados en la model card (generados automáticamente por `Trainer`) son los siguientes:

| Metrica | Valor |
|---|---|
| Accuracy (evaluacion final, epoca 3) | 0,9067 |
| Loss de evaluacion (epoca 3) | 0,5106 |
| Accuracy (epoca 1, paso 217) | 0,8912 |
| Accuracy (epoca 2, paso 434) | 0,9016 |
| Loss de evaluacion (epoca 1) | 0,3637 |
| Loss de evaluacion (epoca 2) | 0,4406 |

El campo `model-index` del autor está vacío (`results: []`), por lo que no hay comparación oficial con otros modelos. No se han publicado resultados de benchmarks adicionales (MMLU, GLUE, F1 por clase, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,1 GB de pesos más overhead de activaciones; en fp16/bf16 baja a unos 560 MB.
- VRAM estimada en int8: alrededor de 280-350 MB, adecuada para GPUs de gama baja.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para fp16; RTX 3060, RTX 4060, T4, L4 o superiores son suficientes. No requiere A100 ni H100.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1650 en adelante) e incluso en CPU con latencias aceptables para clasificación por lotes.
- Opciones de despliegue: `transformers` (pipeline `text-classification`), `optimum` para exportación a ONNX, `text-embeddings-inference` no aplica (no es un modelo de embeddings), `vLLM` no es adecuado para encoders de clasificación, `llama.cpp` no soporta XLM-RoBERTa. Se recomienda `transformers` con `torch.no_grad()` o `onnxruntime` para producción.
- Latencia y throughput estimados: no disponibles en la información proporcionada; para un encoder de 278 M parámetros en GPU moderna se esperan decenas de milisegundos por secuencia y miles de secuencias por segundo en batch, pero son estimaciones no verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `brittnismith/politeness-twitter-xlm-roberta-base-sentiment-s2` | 278 M | No disponible (base: 512) | Clasificacion de cortesia en Twitter | No disponible | Hugging Face, 0 descargas |
| `cardiffnlp/twitter-xlm-roberta-base-sentiment` | ~278 M | 512 | Sentimiento multilingue en Twitter | No disponible en la informacion | Hugging Face, ampliamente usado |
| `cardiffnlp/twitter-roberta-base-sentiment-latest` | ~125 M | 512 | Sentimiento en Twitter (ingles) | No disponible en la informacion | Hugging Face, muy popular |
| `finiteautomata/bertweet-base-sentiment-analysis` | ~135 M | 128 | Sentimiento en Twitter (ingles) | No disponible en la informacion | Hugging Face |

La comparativa se basa en el modelo base y en alternativas conocidas de la misma familia (clasificadores de sentimiento sobre Twitter). No se dispone de datos de rendimiento comparativo del modelo evaluado frente a estas alternativas más allá de la accuracy declarada de 0,9067 sobre un conjunto no identificado.

## Limitaciones y advertencias

- La model card está generada automáticamente y contiene múltiples secciones "More information needed": no se documenta el dataset de entrenamiento, las etiquetas, la composición demográfica ni el idioma.
- La licencia no está declarada, lo que impide determinar si el uso comercial está permitido; hay que contactar con el autor o asumir riesgo legal antes de desplegarlo en producción.
- El modelo base `cardiffnlp/twitter-xlm-roberta-base-sentiment` tiene su propia licencia y condiciones que se heredan en el fine-tuning; conviene revisarlas.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas en contextos distintos al de Twitter (texto formal, dominios técnicos, idiomas no representados en el corpus de entrenamiento).
- El aumento de la pérdida de validación en la época 3 (0,5106 frente a 0,3637 en la época 1) sugiere sobreajuste; la accuracy final puede no generalizar bien fuera del conjunto de evaluación.
- La longitud máxima de contexto no está declarada en la model card; se hereda del backbone (512 tokens en XLM-RoBERTa-base), por lo que textos más largos se truncarán.
- Sesgos conocidos del backbone: XLM-RoBERTa entrenado en Twitter hereda sesgos de género, origen y idioma del corpus; los clasificadores de cortesía pueden amplificar estereotipos sobre cómo "debería" hablarse en distintas comunidades.
- Con 0 descargas y 0 likes, no hay evidencia comunitaria de uso ni validación independiente del rendimiento.
- No apto para decisiones de moderación totalmente automatizadas sin supervisión humana, dado el riesgo de falsos positivos y la falta de documentación sobre el conjunto de evaluación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/brittnismith/politeness-twitter-xlm-roberta-base-sentiment-s2
- Modelo base: https://huggingface.co/cardiffnlp/twitter-xlm-roberta-base-sentiment
- Documentación de XLM-RoBERTa: https://huggingface.co/docs/transformers/model_doc/xlm-roberta
- Documentación del pipeline de clasificación de texto: https://huggingface.co/docs/transformers/tasks/sequence_classification
