# Horizon-Labs/multilingual-toxicity-base

## Resumen

Multilingual Toxicity (base) es un clasificador multi-etiqueta de comentarios tóxicos desarrollado por Horizon-Labs. Se construye sobre mmBERT-base de JHU CLSP (307,5 millones de parámetros) y reproduce el conjunto de etiquetas de Detoxify —toxicity, severe_toxicity, obscene, threat, insult, identity_attack y sexual_explicit—, lo que lo convierte en un sustituto directo de los modelos de moderación de Detoxify en 34 idiomas. Resuelve el problema de la moderación multilingüe: la mayoría de clasificadores de toxicidad disponibles solo funcionan en inglés.

El modelo se entrena sobre Civil Comments (CC0) y traducciones alojadas en Horizon-Labs/civil-comments-multilingual, con eliminación de textos de entrenamiento que aparecen en los conjuntos de evaluación. Emplea una cabeza de clasificación con activación sigmoide independiente por etiqueta, de modo que cada categoría recibe una probabilidad propia en lugar de una distribución softmax excluyente.

Su relevancia práctica es doble: por un lado, la licencia Apache-2.0 permite uso comercial sin restricciones; por otro, incluye pesos ONNX (incluida una variante int8 de 641 MB) y soporte para transformers.js, lo que habilita la inferencia en CPU y en el navegador. La integración verificada con LLM Guard permite sustituir el escáner de toxicidad por defecto en inglés por este modelo multilingüe.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (mmBERT-base), encoder transformer |
| Parámetros totales | 307.535.623 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (max_length usado en la integración con LLM Guard) |
| Tipos de cuantización | int8 (ONNX, `model_quantized.onnx`, 641 MB); fp32 en safetensors |
| Idiomas soportados | 34: en, de, fr, es, pt, it, nl, pl, ru, uk, cs, ro, sv, da, fi, hu, el, tr, ar, he, fa, hi, bn, ur, zh, ja, ko, vi, th, id, sw, am, tt |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (fp32 e int8) |

## Arquitectura y entrenamiento

El modelo parte de mmBERT-base, un encoder de la familia ModernBERT con atención de soporte multilingüe y 307,5 millones de parámetros. Sobre él se añade una cabeza de clasificación multi-etiqueta con siete salidas independientes activadas por sigmoide, siguiendo el esquema de Detoxify. La ventana de contexto operativa es de 512 tokens, suficiente para comentarios y mensajes cortos, que es el caso de uso objetivo.

El entrenamiento combina Civil Comments (dominio público, CC0) con traducciones multilingües del conjunto, generadas y publicadas como Horizon-Labs/civil-comments-multilingual. Los autores indican que los benchmarks se usaron solo para evaluación y que se eliminaron del entrenamiento los textos coincidentes con los conjuntos de test, lo que reduce el riesgo de contaminación. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de ajuste fino adicionales más allá del entrenamiento supervisado.

## Capacidades

- Clasificación multi-etiqueta de toxicidad con siete categorías independientes: toxicity, severe_toxicity, obscene, threat, insult, identity_attack y sexual_explicit.
- Detección de toxicidad en 34 idiomas, incluidos español, alemán, francés, ruso, árabe, hindi, chino, japonés, coreano, vietnamita, tailandés, indonesio, suajili, amárico y tártaro.
- Sustituto directo de Detoxify y de unitary/unbiased-toxic-roberta, con el mismo conjunto de etiquetas.
- Integración verificada con los escáneres de entrada y salida de LLM Guard (versión 0.3.16, rutas PyTorch y ONNX).
- Inferencia en CPU y en navegador mediante transformers.js con cuantización q8.
- No es un modelo generativo: no produce texto, no razona, no hace tool calling ni soporta agentes. Es exclusivamente un clasificador.

## Casos de uso

- Moderación de comentarios en plataformas multilingües: el modelo puntúa cada comentario con siete probabilidades independientes y permite aplicar umbrales por etiqueta; su cobertura de 34 idiomas evita mantener un clasificador distinto por mercado.
- Filtrado de prompts y respuestas en aplicaciones LLM: mediante el escáner Toxicity de LLM Guard se puede sustituir el modelo por defecto en inglés y detectar respuestas insultantes o amenazantes generadas por el propio modelo en varios idiomas.
- Moderación en el navegador sin backend: los pesos ONNX int8 (641 MB) y el soporte de transformers.js permiten clasificar texto en el cliente, útil para foros o chats donde no se quiere enviar contenido a un servidor.
- Prefiltrado en pipelines de anotación humana: el clasificador prioriza los comentarios con mayor probabilidad de toxicidad para revisión manual, reduciendo el volumen que llega a los moderadores.
- Análisis de reputación y monitorización de menciones: procesar reseñas, tuits o comentarios de producto en varios idiomas y agregar las puntuaciones por etiqueta para detectar picos de insultos o amenazas.
- Investigación en lingüística computacional: como línea base multilingüe con etiquetas comparables a Detoxify, facilita estudios cross-lingual sobre sesgos y prevalencia de toxicidad.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card:

| Modelo | Licencia | Civil Comments, AUC media (6 etiquetas) | Civil Comments, AUC toxicity | TextDetox (15 idiomas), AUC | TextDetox, F1 @ 0.5 | Etiquetas |
|---|---|---|---|---|---|---|
| Este modelo (308M) | Apache-2.0 | 0.988 | 0.971 | 0.854 | 0.433 | 7 Detoxify, multilingüe |
| multilingual-toxicity-small (141M) | Apache-2.0 | 0.988 | 0.972 | 0.835 | 0.547 | 7 Detoxify, multilingüe |
| unitary/unbiased-toxic-roberta (125M) | Apache-2.0 | 0.985 | 0.969 | 0.588 | 0.086 | 7 Detoxify + identity, inglés |
| unitary/toxic-bert (110M) | Apache-2.0 | 0.946 | 0.926 | 0.623 | 0.142 | 6 etiquetas, inglés |
| s-nlp/roberta_toxicity_classifier (125M) | OpenRAIL++ | 0.975 | 0.97 | no disponible | no disponible | no disponible |

El detalle de evaluación indica que Civil Comments se evalúa sobre 20.000 comentarios aleatorios y que la media de AUC se calcula sobre las seis etiquetas con al menos 20 positivos (severe_toxicity queda excluida por no alcanzar ese umbral). TextDetox usa 1.000 textos equilibrados por idioma en 15 lenguas. La cuantización int8 difiere del fp32 en 0,0008 de probabilidad media sobre 448 textos de prueba.

## Requisitos de hardware

- Inferencia en fp32: alrededor de 1,2 GB de VRAM o RAM (307,5 M de parámetros en fp32), más el overhead de activaciones para lotes pequeños.
- Inferencia con ONNX int8: aproximadamente 641 MB, apta para CPU y para el navegador.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobredimensionada para este modelo; también funciona en CPU sin GPU dedicada.
- Cabe en cualquier GPU consumer e incluso en dispositivos de gama baja con la variante int8.
- Despliegue: transformers (pipeline de text-classification), ONNX Runtime, transformers.js, LLM Guard y text-embeddings-inference.
- Latencia y throughput: no se han publicado cifras concretas en la información disponible; al tratarse de un encoder de 308M con contexto de 512 tokens, el coste por inferencia es bajo en CPU y muy bajo en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | TextDetox AUC | TextDetox F1 @ 0.5 |
|---|---|---|---|---|---|---|
| Horizon-Labs/multilingual-toxicity-base | 307,5M | 512 | 34 | Apache-2.0 | 0.854 | 0.433 |
| Horizon-Labs/multilingual-toxicity-small | 141M | no disponible | multilingüe | Apache-2.0 | 0.835 | 0.547 |
| unitary/unbiased-toxic-roberta | 125M | no disponible | inglés | Apache-2.0 | 0.588 | 0.086 |
| unitary/toxic-bert | 110M | no disponible | inglés | Apache-2.0 | 0.623 | 0.142 |

Frente a los modelos de Detoxify, la ventaja principal es la cobertura de 34 idiomas con etiquetas idénticas, a costa de un tamaño mayor (308M frente a 110-125M). La variante small de la propia familia obtiene un F1 superior en TextDetox a pesar de su menor tamaño, lo que sugiere que el modelo base prioriza la cobertura de etiquetas sobre la precisión binaria en ese benchmark.

## Limitaciones y advertencias

- Los autores advierten de que las puntuaciones en textos no ingleses tienden a ser más bajas que en inglés; el F1 @ 0.5 en TextDetox es de 0,433, por lo que puede ser necesario ajustar el umbral a la baja para contenido multilingüe.
- El umbral de 0,5 es solo una recomendación genérica; debe calibrarse sobre datos propios de cada plataforma.
- Riesgo de falsos positivos en lenguaje coloquial, ironía o reapropiación de términos por parte de comunidades concretas; el modelo no distingue contexto conversacional.
- No detecta solicitudes dañinas a un LLM (armas, autolesiones); para eso los autores remiten a content-safety-guard-small.
- No está especializado en discurso de odio con identificación del grupo objetivo; para eso existe multilingual-hate-speech-base.
- Ventana de 512 tokens: los documentos largos se truncan, lo que puede diluir la señal tóxica o perderla si aparece al final del texto.
- No se han publicado análisis de sesgos por idioma o demografía en la información disponible.
- La licencia Apache-2.0 permite uso comercial sin restricciones adicionales, pero la responsabilidad sobre las decisiones de moderación recae en el integrador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Horizon-Labs/multilingual-toxicity-base
- Modelo base mmBERT: https://huggingface.co/jhu-clsp/mmBERT-base
- Variante small: https://huggingface.co/Horizon-Labs/multilingual-toxicity-small
- Guard de seguridad de contenido: https://huggingface.co/Horizon-Labs/content-safety-guard-small
- Clasificador de discurso de odio: https://huggingface.co/Horizon-Labs/multilingual-hate-speech-base
- Dataset de entrenamiento: https://huggingface.co/datasets/Horizon-Labs/civil-comments-multilingual
- Dataset Civil Comments: https://huggingface.co/datasets/google/civil_comments
- Dataset TextDetox: https://huggingface.co/datasets/textdetox/multilingual_toxicity_dataset
- Detoxify (referencia de etiquetas): https://github.com/unitaryai/detoxify
- unitary/unbiased-toxic-roberta: https://huggingface.co/unitary/unbiased-toxic-roberta
- unitary/toxic-bert: https://huggingface.co/unitary/toxic-bert
- s-nlp/roberta_toxicity_classifier: https://huggingface.co/s-nlp/roberta_toxicity_classifier
- LLM Guard: https://github.com/protectai/llm-guard
