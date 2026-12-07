# cheriftenga/nllb-200-distilled-600M-ewe-lora-v2

## Resumen

El modelo `cheriftenga/nllb-200-distilled-600M-ewe-lora-v2` es un adaptador LoRA para traducción automática bidireccional entre francés y éwé (ewe), una lengua gbe hablada en Togo y Ghana. Lo desarrolla Tenga Cherif Abdel Azize en el marco de un toolkit de NLP para lenguas de bajos recursos de Togo, y se construye mediante fine-tuning del modelo base `facebook/nllb-200-distilled-600M` de Meta AI sobre el corpus `cheriftenga/tg-nlp-toolkit-fr-ewe-v0.3`.

La versión v2 corrige la principal limitación de la v1, que era unidireccional (FR a EWE) y apenas mejoraba la comprensión en sentido inverso. Para ello duplica el corpus invirtiendo los pares de traducción, de modo que el adaptador aprende tanto a generar éwé como a interpretarlo. El resultado es un salto notable en EWE a FR, que pasa de 37,52 a 52,24 chrF++ respecto a la v1, mientras que FR a EWE se mantiene en torno a 47,95 chrF++.

El interés del modelo es doble: por un lado, aborda una lengua africana de bajos recursos con datos escasos y heterogéneos; por otro, demuestra que un adaptador LoRA de rango 16 sobre un modelo seq2seq de 600 millones de parámetros puede superar a Google Translate en ambas direcciones sobre un conjunto de referencia verificado de 241 pares. La licencia CC-BY-NC-SA-4.0, heredada del modelo base, limita su uso a fines no comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder seq2seq (NLLB-200 distilled) con adaptador LoRA |
| Parametros totales | 600 M en el modelo base; el adaptador LoRA se publica por separado (r=16, alpha=32) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explícita; el ejemplo de uso trunca a 128 tokens y genera hasta 128 tokens nuevos |
| Tipos de cuantizacion | no disponible (el repositorio contiene únicamente el adaptador PEFT en safetensors) |
| Idiomas soportados | francés (fra_Latn) y éwé (ewe_Latn) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA aplicado sobre `facebook/nllb-200-distilled-600M`, un transformer encoder-decoder de 600 millones de parámetros preentrenado por Meta AI para traducción multilingüe. El adaptador se inyecta únicamente en las proyecciones `q_proj` y `v_proj` de la atención, con rango r=16, alpha=32 y dropout de 0,05. El entrenamiento se realizó durante 3 épocas con una tasa de aprendizaje de 3e-4.

Los datos provienen del corpus `cheriftenga/tg-nlp-toolkit-fr-ewe-v0.3`, duplicado por inversión de pares para obtener comportamiento bidireccional: 105.024 ejemplos de entrenamiento (2 × 52.512) y 13.128 de desarrollo (2 × 6.564). Las fuentes son la Biblia éwé de 1913 alineada versículo a versículo con la Segond de 1910 (unas 16.000 parejas, dominio público) y el corpus OPUS NLLB ee-fr v1 filtrado por calidad (unas 49.600 parejas, licencia ODC-By). No se menciona en la información disponible el uso de RLHF ni DPO; el ajuste es supervisado sobre pares paralelos.

## Capacidades

- Traducción automática bidireccional francés a éwé y éwé a francés con un único adaptador.
- Generación de texto seq2seq mediante decodificación con beam search (el ejemplo de la model card usa `num_beams=4`).
- Manejo de los códigos de idioma NLLB (`fra_Latn`, `ewe_Latn`) para forzar el idioma de destino con `forced_bos_token_id`.
- Adaptación específica al éwé de la costa de Lomé (Togo), según declara el autor.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe limitada a los dos idiomas del fine-tuning; el modelo base soporta más lenguas, pero el adaptador no está entrenado para ellas.

## Casos de uso

- Traducción de documentación administrativa y sanitaria al éwé: el adaptador puede integrarse en un pipeline de traducción por lotes para materiales públicos dirigidos a hablantes de éwé, aunque el autor advierte que los dominios salud y administración aún están pendientes de cobertura específica.
- Localización de contenidos religiosos y comunitarios: dado que buena parte del corpus de entrenamiento es bíblico, el modelo rinde especialmente bien en registros religiosos y textos generalistas, lo que lo hace adecuado para organizaciones que traducen material eclesial o comunitario.
- Atención al ciudadano en Togo y Ghana: un chatbot o formulario puede traducir consultas en éwé a francés para que un operador las procese, y devolver la respuesta en éwé, aprovechando la mejora de la v2 en el sentido EWE a FR.
- Investigación en lingüística computacional de lenguas de bajos recursos: sirve como línea base reproducible y como ejemplo de fine-tuning LoRA bidireccional sobre NLLB, con métricas chrF++ y BLEU publicadas sobre un test verificado de 241 pares.
- Preservación y digitalización de textos en éwé: el modelo permite generar versiones en francés de documentos históricos o comunitarios para su catalogación, teniendo en cuenta la advertencia sobre ortografía antigua de la Biblia de 1913.
- Evaluación comparativa de traductores comerciales: el benchmark publicado frente a Google Translate (47,95 frente a 38,62 chrF++ en FR a EWE) permite usar el adaptador como referencia en estudios de calidad de traducción para lenguas africanas.
- Integración en aplicaciones móviles o de escritorio con recursos limitados: al ser un adaptador sobre un modelo de 600 M, puede desplegarse en entornos con GPU modesta o incluso CPU, siempre que se respete la licencia no comercial.

## Benchmarks y rendimiento

Resultados sobre el test de referencia verificado al 100 % (241 pares, doble validación por dos hablantes nativos independientes, 97 % de concordancia):

| Dirección | Baseline zero-shot | v1 (unidireccional) | v2 (bidireccional) |
|---|---|---|---|
| FR a EWE chrF++ / BLEU | 37,22 / 11,17 | 47,39 / 22,20 | 47,95 / 22,42 |
| EWE a FR chrF++ / BLEU | 38,14 / 14,92 | 37,52 / 15,15 | 52,24 / 31,83 |

Comparación con Google Translate sobre los mismos 241 pares:

| Dirección | LoRA v2 chrF++ | Google Translate chrF++ | Diferencia |
|---|---|---|---|
| FR a EWE | 47,95 | 38,62 | +9,33 |
| EWE a FR | 52,24 | 49,86 | +2,38 |

Sobre el split test auto-alineado (6.564 pares) solo se publican los valores de baseline y v1 (FR a EWE: 34,96 y 41,83 chrF++; EWE a FR: 33,76 y 33,35 chrF++); para la v2 el autor remite a los resultados oficiales.

## Requisitos de hardware

- El adaptador LoRA es de tamaño reducido (el repositorio ocupa 0,0 GB según Hugging Face), pero requiere cargar el modelo base `facebook/nllb-200-distilled-600M` completo en memoria.
- VRAM estimada para inferencia en FP16: en torno a 1,2-1,5 GB para el modelo base de 600 M, más el overhead del adaptador y de las activaciones; no se dispone de cifras oficiales del autor.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente en la práctica; tarjetas como RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema, aunque para este tamaño las consumer son más que suficientes.
- Cabe en GPU de consumo y también puede ejecutarse en CPU, dado el reducido tamaño del modelo base.
- Opciones de despliegue: `transformers` con `peft` (método documentado en la model card); no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, y al ser un adaptador PEFT sobre un seq2seq, la ruta natural es Hugging Face Transformers con PEFT.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nllb-200-distilled-600M-ewe-lora-v2 | 600 M (base) + LoRA | no disponible | Fine-tuning LoRA bidireccional FR-EWE | CC-BY-NC-SA-4.0 | Hugging Face (adaptador) |
| facebook/nllb-200-distilled-600M | 600 M | 512 tokens (modelo NLLB estándar) | Traducción multilingüe zero-shot | CC-BY-NC-SA-4.0 | Hugging Face |
| Google Translate (EWE) | propietario | no disponible | Servicio comercial | propietario | API de Google |

Frente al modelo base, el adaptador mejora entre 10,73 y 14,10 puntos de chrF++ en el test verificado. Frente a Google Translate, lo supera en ambas direcciones según el benchmark del autor, aunque con un margen menor en EWE a FR (+2,38 chrF++). No se han localizado en la información disponible otras alternativas open source específicas para FR-EWE con las que comparar directamente.

## Limitaciones y advertencias

- Mezcla de éwé antiguo y moderno: parte del corpus proviene de la Biblia de 1913 con ortografía antigua, por lo que el modelo hereda esa variación; el objetivo declarado es el éwé hablado actual de Lomé, que aún no está plenamente cubierto.
- Defectos conocidos según el autor: redundancias ocasionales y artefactos de tokenización en la salida.
- Dominio sesgado hacia lo religioso y generalista: los ámbitos de salud y administración aún no están cubiertos de forma específica y se encuentran en proceso de traducción manual de glosarios temáticos.
- Riesgo de alucinación y de traducciones plausibles pero incorrectas, especialmente fuera del dominio de entrenamiento o con textos largos o muy técnicos.
- Limitación de longitud: el ejemplo de uso trunca la entrada a 128 tokens y genera hasta 128 tokens nuevos; no se documenta el comportamiento con secuencias más largas.
- Restricción de licencia: CC-BY-NC-SA-4.0 impide el uso comercial sin acuerdo separado con el titular; además obliga a compartir bajo la misma licencia las obras derivadas.
- Atribución requerida: los datos de OPUS/NLLB están bajo ODC-By y exigen atribución a https://opus.nlpl.eu/.
- El adaptador debe cargarse junto con el modelo base; no es un modelo autónomo y no puede desplegarse sin `facebook/nllb-200-distilled-600M`.
- Evaluación limitada a 241 pares de referencia; los resultados deben interpretarse con cautela y no extrapolarse a otros registros o variantes dialectales del éwé.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cheriftenga/nllb-200-distilled-600M-ewe-lora-v2
- Modelo base: https://huggingface.co/facebook/nllb-200-distilled-600M
- Dataset de entrenamiento: https://huggingface.co/datasets/cheriftenga/tg-nlp-toolkit-fr-ewe-v0.3
- Repositorio del toolkit: https://github.com/cherif-tg/tg_nlp_toolkit
- Benchmark frente a Google Translate: https://github.com/cherif-tg/tg_nlp_toolkit/blob/main/docs/13-benchmark-google-translate.md
- OPUS, corpus paralelos: https://opus.nlpl.eu/
