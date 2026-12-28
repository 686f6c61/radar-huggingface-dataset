# Helsinki-NLP/opus-mt-tc-big-zle-itc

## Resumen

`opus-mt-tc-big-zle-itc` es un modelo de traducción automática neuronal desarrollado por el grupo de investigación de Lenguajes y Traducción de la Universidad de Helsinki (Helsinki-NLP), publicado en el marco del proyecto OPUS-TC. Pertenece a la familia de modelos Marian de traducción, en su variante "big" con aproximadamente 239 millones de parámetros, y está entrenado para traducir entre idiomas de la rama eslava oriental (bielorruso, ruso, ucraniano) y lenguas itálicas/románicas (catalán, español, francés, gallego, italiano, portugués, rumano y otras).

El modelo resuelve el problema de la traducción multilingüe "muchos-a-muchos" entre grupos lingüísticos concretos, empleando un único modelo de secuencia a secuencia con etiquetas de idioma. Su relevancia actual estriba en que ofrece cobertura de lenguas de bajos recursos (bielorruso, gallego, asturiano, occitano) junto a lenguas mayoritarias, con una licencia permisiva (Apache 2.0 / CC-BY 4.0) que facilita su integración en pipelines comerciales.

Con 239 millones de parámetros en formato safetensors y un repositorio de 2,5 GB, es un modelo de tamaño medio que puede ejecutarse en GPU de consumo y en CPU con cuantización, lo que lo hace práctico para traducción en producción sin infraestructura de gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian / OPUS-MT, variante "tc-big") |
| Parametros totales | 239.360.026 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en safetensors de precisión completa; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | be, ca, es, fr, gl, it, pt, ro, ru, uk (y variantes itálicas adicionales como ast, oci según los benchmarks) |
| Licencia | apache-2.0 (la model card enumera además cc-by-4.0) |
| Formato de pesos | safetensors (también compatible con PyTorch y TensorFlow según los tags) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Marian, un transformer encoder-decoder estándar diseñado específicamente para traducción automática. La variante "big" del proyecto OPUS-TC amplía la capacidad respecto a los modelos OPUS-MT clásicos, alcanzando los 239 millones de parámetros, lo que mejora la calidad en pares de idiomas con datos limitados.

Los modelos de la familia OPUS-TC se entrenan con datos de traducción paralela procedente del corpus OPUS, un agregado de recursos multilingües de múltiples dominios. El modelo utiliza etiquetas de idioma para indicar los idiomas de origen y destino, permitiendo la traducción many-to-many con un único conjunto de pesos. No se dispone en la información proporcionada de datos específicos sobre el número de tokens de entrenamiento, la composición detallada del dataset ni la aplicación de técnicas de RLHF o DPO, que son poco habituales en modelos de traducción de este tipo.

La innovación principal reside en su cobertura de lenguas de bajos recursos combinadas con lenguas románicas e itálicas en un mismo modelo, lo que permite traducciones cruzadas entre familias no directamente representadas en exceso en los corpus.

## Capacidades

- Traducción automática multilingüe entre lenguas eslavas orientales (bielorruso, ruso, ucraniano) y lenguas itálicas/románicas (catalán, español, francés, gallego, italiano, portugués, rumano, asturiano, occitano).
- Traducción many-to-many con etiquetas de idioma de origen y destino.
- Generación de texto condicionada a tarea de traducción (pipeline `translation`).
- Compatibilidad con entornos transformers, PyTorch y TensorFlow.
- No dispone de soporte de tool calling, function calling, agentes, razonamiento multi-paso, ni capacidades multimodales (visión o audio).
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Traducción de documentación técnica entre ruso y español para equipos de ingeniería: dado su rendimiento BLEU de 21,8 en rus-spa sobre FLORES-101, puede integrarse en pipelines de localización de manuales.
- Localización de contenido web para mercados de Europa del Este y Europa Occidental: el modelo cubre simultáneamente ucraniano, polaco, rumano y gallego, reduciendo el número de sistemas de traducción a mantener.
- Traducción de atención al cliente en tiempo real entre bielorruso y francés o portugués: con 239 millones de parámetros puede desplegarse en una única GPU, sirviendo peticiones de baja latencia en servicios conversacionales.
- Subtitulado y doblaje de contenido audiovisual: la combinación de lenguas románicas (español, italiano, portugués, francés) y eslavas orientales permite traducir guiones de documentales y series.
- Procesamiento de reseñas y opiniones multilingües para análisis de sentimiento: se usaría para normalizar a un idioma común textos en ruso, ucraniano y bielorruso antes de aplicar un clasificador.
- Traducción de documentación legal y administrativa entre rumano y catalán: el modelo está expuesto a dominios formales de OPUS y ofrece una licencia permisiva apta para uso comercial.
- Investigación en traducción de lenguas de bajos recursos: sirve como baseline para estudiar rendimiento en bielorruso, gallego, asturiano y occitano, donde el modelo presenta BLEU que va de 12,9 a 17,3.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto de test FLORES-101 devtest (métrica BLEU y chr-F):

| Par de idiomas | BLEU | chr-F |
|---|---|---|
| bel-cat | 16,8 | 0,48374 |
| bel-fra | 19,4 | 0,51278 |
| bel-glg | 15,3 | 0,45665 |
| bel-ita | 14,6 | 0,47204 |
| bel-por | 17,3 | 0,49561 |
| bel-ron | 14,9 | 0,46315 |
| bel-spa | 15,3 | 0,46011 |
| rus-ast | 13,6 | 0,45411 |
| rus-cat | 28,3 | 0,55262 |
| rus-fra | 32,9 | 0,59498 |
| rus-glg | 23,5 | 0,51668 |
| rus-ita | 22,7 | 0,52402 |
| rus-oci | 12,9 | 0,42301 |
| rus-por | 31,4 | 0,58045 |
| rus-ron | 24,7 | 0,52560 |
| rus-spa | 21,8 | 0,50622 |
| ukr-ast | 14,1 | 0,45629 |
| ukr-cat | 29,5 | 0,56383 |

No se han publicado en la información disponible resultados comparativos con otros modelos en MMLU, HumanEval o GSM8K, que no son tareas propias de este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 1,9-2,5 GB para los pesos, más overhead de activaciones y atención; unos 2,5-3,5 GB en total.
- VRAM estimada en fp16/bf16: aproximadamente 1-1,5 GB para los pesos más overhead.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM en fp32; en fp16 puede funcionar en GPUs de 2 GB.
- Cabe en GPUs de consumo: sí, en tarjetas como RTX 3060, RTX 3070, RTX 4060, RTX 4090 (sobrada), así como en GPUs integradas de gama media-alta con memoria compartida.
- Despliegue: compatible con transformers (pipeline `translation`), y exportable a formatos compatibles con CTranslate2 para mayor rendimiento. No se mencionan soporte oficial de llama.cpp, Ollama o TGI en la información proporcionada, aunque al ser un modelo Marian puede convertirse a CTranslate2.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (FLORES-101) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Helsinki-NLP/opus-mt-tc-big-zle-itc` | 239 M | no disponible | BLEU rango 12,9-32,9 según par | Apache 2.0 / CC-BY 4.0 | Hugging Face |
| `Helsinki-NLP/opus-mt-tc-big-en-itc` | no disponible | no disponible | no disponible | Apache 2.0 / CC-BY 4.0 | Hugging Face |
| `Helsinki-NLP/opus-mt-tc-big-zle-fra` | no disponible | no disponible | no disponible | Apache 2.0 / CC-BY 4.0 | Hugging Face |
| Modelos NLLB-200 (Meta) | 54 M - 54 B según variante | no disponible | no disponible | CC-BY-NC 4.0 (no comercial en algunas variantes) | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada; únicamente se puede señalar que la familia OPUS-TC comparte arquitectura y licencia permisiva con este modelo, y que NLLB-200, aunque más amplio, tiene restricciones licencia más severas.

## Limitaciones y advertencias

- Sesgos conocidos: proceden de los corpus OPUS subyacentes, con dominios mixture que puede sobrerrepresentar textos bíblicos, jurídicos y técnicos.
- Riesgo de alucinación: el modelo es un traductor secuencia a secuencia puro; no genera contenido libre, pero puede producir traducciones infieles o inventadas en frases largas o ambiguas.
- Limitaciones de contexto: la longitud máxima de entrada no está documentada en la información disponible; habitualmente estos modelos Marian tienen límites de 512 tokens.
- Limitaciones de idioma: aunque el repositorio lista 10 idiomas, los benchmarks cubren pares concretos (be, ru, uk hacia idiomas romances); no hay garantía de rendimiento equivalente en todos los pares posibles.
- Restricciones de licencia: la model card enumera apache-2.0 y cc-by-4.0, lo que requiere atribución en el caso de la CC-BY; el uso comercial está permitido en ambos casos.
- Caveat para producción: no es un modelo generativo generalista ni soporta tool calling o razonamiento; debe usarse exclusivamente como módulo de traducción. Conviene validar la calidad en el par específico y dominio que se vaya a emplear antes de desplegarlo.

## Enlaces

- Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-zle-itc
- Repositorio OPUS-MT (GitHub): https://github.com/Helsinki-NLP/OPUS-MT
- Proyecto OPUS: https://opus.nlpl.eu/
- Paper del proyecto OPUS-TC / Marian: no disponible en la información proporcionada.
