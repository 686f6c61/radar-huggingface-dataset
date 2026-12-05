# makitty/quechua-chanka-mt-bpe

## Resumen

quechua-chanka-mt-bpe es un modelo de traducción automática neuronal español→quechua (variante chanka) entrenado desde cero por la autora makitty (Maria Contreras). Se trata de un transformer seq2seq de tipo Marian, con solo 15,58 millones de parámetros totales, diseñado específicamente como línea base en un experimento controlado sobre tokenización en lenguas aglutinantes de bajos recursos. El modelo emplea un tokenizador BPE estándar de 16k vocabulario en el lado quechua.

Su relevancia es fundamentalmente metodológica: sirve como referencia contra la que se compara quechua-chanka-mt-prpe, una variante con tokenizador guiado morfológicamente (PRPE). Los resultados publicados muestran que el tokenizador alternativo mejora un 68,7 % en BLEU y un 17,0 % en chrF, lo que evidencia el impacto del diseño del tokenizador en la traducción de lenguas aglutinantes. El trabajo forma parte de la evaluación extrínseca del artículo QuechuaTok (Contreras, 2026), que introduce la métrica Morphological Boundary Accuracy (MorphAcc).

El modelo se distribuye con licencia Apache 2.0, en formato safetensors, y está pensado para investigación y experimentación con traducción de bajos recursos, no como sistema de producción de alta calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer seq2seq tipo Marian (4 capas encoder, 4 capas decoder) |
| Parametros totales | 15.580.800 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | es (español), qu (quechua chanka) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

Nota: la model card indica aproximadamente 11,5 M de parámetros con d_model=256, mientras que el recuento real de safetensors es de 15.580.800; la discrepancia probablemente se debe a que la cifra de la model card excluye embeddings o componentes auxiliares.

## Arquitectura y entrenamiento

El modelo es un transformer encoder-decoder de tipo Marian, entrenado desde cero para la dirección español→quechua. La configuración descrita es compacta: d_model=256 y 4 capas en encoder y decoder. El tokenizador es un BPE estándar con vocabulario de 16k aplicado al lado quechua, sin ninguna guía morfológica. Se entrenó sobre el split `broad_train` del dataset makitty/quechua-chanka-unified-v2, compuesto por 91 000 pares de frases paralelas.

El entrenamiento se planteó como línea base de un ablación controlada frente a la variante PRPE, que incorpora un tokenizador guiado por fronteras morfológicas. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del corpus ni si se aplicaron técnicas de RLHF o DPO; dado el tamaño y el propósito del modelo, es razonable asumir un entrenamiento supervisado clásico, pero este extremo no está confirmado.

## Capacidades

- Traducción de texto español→quechua chanka.
- Generación de texto condicionada a la entrada (text2text-generation).
- Manejo de morfología aglutinante mediante segmentación BPE (sin guía morfológica explícita).
- Integración con la librería transformers y endpoints compatibles.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de capacidades de agente ni razonamiento multi-paso.
- Capacidades multilingües limitadas a los dos idiomas del par es-qu.
- No dispone de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigación en tokenización para lenguas de bajos recursos: el modelo sirve como referencia reproducible para medir el efecto de distintos tokenizadores sobre la calidad de traducción, comparándolo directamente con quechua-chanka-mt-prpe sobre el mismo corpus.
- Evaluación extrínseca de tokenizadores: al ser parte del experimento de QuechuaTok, permite calcular métricas como MorphAcc, BLEU y chrF y contrastar el impacto de la segmentación morfológica.
- Prototipado de herramientas de traducción para quechua: útil para experimentar con pipelines de traducción en entornos de investigación donde el tamaño reducido (0,1 GB) permite iterar rápido.
- Docencia y experimentación académica: su tamaño compacto y su licencia permisiva lo hacen adecuado para prácticas sobre NMT y arquitecturas Marian.
- Generación de corpus sintéticos de estudio: puede emplearse para producir traducciones de prueba y analizar errores morfológicos en quechuas.
- Integración en demostradores de bajo coste: al caber en CPU y GPUs modestas, permite desplegar demos de traducción es→qu en entornos con recursos limitados.

## Benchmarks y rendimiento

Resultados en el conjunto de test (n=12 206), según la model card:

| Tokenizador | MorphAcc % | BLEU | chrF |
|---|---|---|---|
| BPE (este modelo) | 6,67 | 4,18 | 35,13 |
| PRPE | 83,33 | 7,05 | 41,10 |

La variante PRPE supera a esta línea base en +68,7 % de BLEU y +17,0 % de chrF. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no son aplicables a un modelo de traducción de este tipo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 dado el tamaño del modelo (15,58 M de parámetros) y el repo de 0,1 GB.
- GPU recomendadas: cualquier GPU moderna es suficiente; no requiere A100 ni H100. Una RTX 4090 o incluso GPUs de gama baja lo ejecutan con holgura.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: transformers (librería nativa), endpoints compatibles; no se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño, se espera latencia muy baja en GPU y aceptable en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | BLEU (test) | chrF (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| quechua-chanka-mt-bpe (este) | 15,58 M | no disponible | 4,18 | 35,13 | apache-2.0 | Hugging Face |
| quechua-chanka-mt-prpe | no disponible | no disponible | 7,05 | 41,10 | no disponible | Hugging Face |
| Otros modelos es-qu | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación natural es con quechua-chanka-mt-prpe, del mismo autor y mismo corpus, que supera a este modelo en todas las métricas reportadas gracias a su tokenizador morfológico. No se dispone de información sobre otros modelos comparables de traducción español-quechua en la documentación proporcionada.

## Limitaciones y advertencias

- Calidad de traducción baja: BLEU de 4,18 y chrF de 35,13 indican un rendimiento limitado, insuficiente para uso en producción sin revisión humana.
- Tokenización inadecuada para morfología aglutinante: MorphAcc de solo 6,67 % refleja que el BPE estándar fragmenta mal las palabras quechuas.
- Riesgo de alucinación y errores gramaticales: al ser un modelo pequeño entrenado con 91k pares, es probable que genere formas verbales y sufijos incorrectos.
- Cobertura limitada: solo cubre español→quechua chanka; no se documenta la dirección inversa ni otras variantes del quechua.
- Corpus de entrenamiento reducido: 91 000 pares es un volumen bajo, lo que limita la generalización a dominios no vistos.
- Licencia Apache 2.0: permite uso comercial, pero la calidad del modelo hace desaconsejable su uso directo en producción.
- Sin datos de sesgos: no se documentan sesgos conocidos ni evaluaciones de robustez.
- Longitud de contexto no especificada: se desconoce el máximo de tokens de entrada/salida soportado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/makitty/quechua-chanka-mt-bpe
- Modelo comparativo PRPE: https://huggingface.co/makitty/quechua-chanka-mt-prpe
- Dataset de entrenamiento: https://huggingface.co/datasets/makitty/quechua-chanka-unified-v2
- Artículo QuechuaTok: https://arxiv.org/abs/2606.23943
