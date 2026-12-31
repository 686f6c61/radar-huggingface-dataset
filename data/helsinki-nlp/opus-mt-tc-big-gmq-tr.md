# Helsinki-NLP/opus-mt-tc-big-gmq-tr

## Resumen

opus-mt-tc-big-gmq-tr es un modelo de traducción automática neuronal desarrollado por el Grupo de Investigación en Tecnología del Lenguaje de la Universidad de Helsinki dentro del proyecto OPUS-MT. Traduce desde lenguas germánicas septentrionales (danés, noruego —tanto bokmål como nynorsk— y sueco) hacia turco, en un único modelo multilingüe de origen.

El modelo emplea la arquitectura transformer-big de Marian NMT, con 234.963.801 parámetros en pesos completos y un tamaño de repositorio de 3,1 GB. La configuración multilingüe de origen permite cubrir tres pares de traducción (dan-tur, nob-tur y swe-tur) sin necesidad de desplegar un modelo distinto por idioma, lo que simplifica las infraestructuras de traducción con varios idiomas de partida.

Su relevancia práctica radica en que es un modelo maduro (publicado en 2022 y actualizado en 2026), con licencia permisiva (Apache 2.0 o CC-BY 4.0), pesos en safetensors y compatibilidad directa con la librería transformers, además de estar entrenado con datos de OPUS y evaluado en los conjuntos FLORES-101 y Tatoeba. Es una opción de bajo coste computacional para traducción de calidad en producción entre idiomas nórdicos y turco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer-big (Marian NMT, text2text-generation) |
| Parametros totales | 234.963.801 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | Origen: danés (da), noruego bokmål (nb/nob), noruego nynorsk (nno), noruego (nor), sueco (sv/swe). Destino: turco (tr) |
| Licencia | Apache 2.0 o CC-BY 4.0 |
| Formato de pesos | safetensors y PyTorch; el repositorio también declara compatibilidad con TensorFlow |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura transformer-big de Marian NMT, una implementación de traducción automática neuronal escrita en C++ puro y convertida posteriormente a PyTorch para su uso con transformers. La tokenización se realiza con SentencePiece con vocabularios de 32.000 unidades para origen y destino (spm32k, spm32k). El entrenamiento se llevó a cabo con los datos de opusTCv20210807, procedentes del corpus OPUS, siguiendo los procedimientos del repositorio OPUS-MT-train.

No se documenta en la información disponible el número exacto de tokens de entrenamiento, la composición detallada del dataset ni el uso de técnicas de optimización como RLHF o DPO; estos modelos de traducción de Marian se entrenan con objetivos supervisados de traducción automática. El modelo original de MarianNMT está disponible como archivo zip en el servidor de CSC (opusTCv20210807_transformer-big_2022-07-26.zip), y la versión convertida se distribuye a través de Hugging Face.

## Capacidades

- Traducción automática de texto entre danés, noruego (bokmål y nynorsk) y sueco hacia turco en un solo modelo multilingüe.
- Generación de texto a texto (text2text-generation) mediante la clase MarianMTModel.
- Traducción por lotes (batch) con relleno (*padding*) en una sola llamada a `generate()`.
- Uso mediante la API de transformers y carga directa de pesos safetensors.
- No dispone de tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento (etiquetas think); es un modelo de traducción puro.

## Casos de uso

- Traducción de documentación técnica multilingüe: el modelo puede traducir de forma consistente documentación escrita en danés, noruego o sueco al turco desde un único punto de despliegue, lo que reduce el número de modelos necesarios en la infraestructura.
- Localización de sitios web y aplicaciones: integración en un pipeline de localización que reciba contenido en cualquiera de los tres idiomas origen y genere la versión turca, manteniendo coherencia terminológica al procesar lotes de frases.
- Atención al cliente en turco: traducción de consultas y respuestas entre idiomas nórdicos y turco para centros de soporte que atienden usuarios procedentes de Dinamarca, Noruega y Suecia.
- Traducción de reseñas y contenido generado por usuarios: el modelo procesa lotes con `padding=True` y `generate()`, lo que lo hace adecuado para volúmenes medios de texto corto con latencia baja.
- Procesamiento de subtítulos y transcripciones: traducción de transcripciones o subtítulos de contenido audiovisual en lenguas nórdicas al turco, aprovechando la arquitectura Marian, optimizada para secuencias de longitud media.
- Localización de catálogos de producto y comercio electrónico: traducción de descripciones y fichas de producto de danés, noruego o sueco a turco en procesos periódicos por lotes.
- Investigación en traducción automática de bajos recursos: como modelo de referencia multilingüe en estudios sobre pares nórdicos-turco, con métricas publicadas en FLORES-101 y Tatoeba para comparación reproducible.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (model-index de la model card; no verificados):

| Tarea | Dataset | BLEU | chr-F |
|---|---|---|---|
| Translation dan-tur | flores101-devtest | 23,4 | 0,56363 |
| Translation nob-tur | flores101-devtest | 19,0 | 0,52696 |
| Translation swe-tur | flores101-devtest | 22,2 | 0,54996 |
| Translation dan-tur | tatoeba-test-v2021-08-07 | 43,0 | 0,67830 |
| Translation swe-tur | tatoeba-test-v2021-08-07 | 34,2 | 0,63653 |

No se han publicado resultados adicionales ni comparativas con modelos similares en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 234.963.801 parámetros y pesos en precisión completa (FP32, repo de 3,1 GB), la inferencia pura requiere aproximadamente 4–5 GB de VRAM (pesos más activaciones y caché de atención). En FP16/BF16, alrededor de 2–3 GB.
- GPU recomendadas: modelos de gama media (RTX 3060 12 GB, RTX 4070, RTX 4090) para servicio de alta concurrencia; A100 o H100 si se despliega junto con otros modelos o con lotes grandes.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 6 GB de VRAM en FP16 y 8 GB en FP32; también en CPU con llama.cpp o PyTorch para cargas moderadas.
- Opciones de despliegue: transformers (`MarianMTModel` + `MarianTokenizer`), el pipeline `translation` (eliminado en transformers 5, disponible con `transformers<5`), scripts de MarianNMT originales con el archivo zip de CSC, y servidores compatibles con la API de Hugging Face (endpoints_compatible).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto | Licencia | Rendimiento publicado |
|---|---|---|---|---|---|
| opus-mt-tc-big-gmq-tr | 234.963.801 | da/nb/sv → tr | no disponible | Apache 2.0 o CC-BY 4.0 | BLEU 19–43 según par y dataset |
| opus-mt-tc-big-gmq-en (mismo proyecto, par gmq-en) | no disponible | da/nb/sv → en | no disponible | Apache 2.0 o CC-BY 4.0 | no disponible en esta ficha |
| Modelos OPUS-MT individuales por par (p. ej. opus-mt-dan-tur) | no disponible | 1 par | no disponible | Apache 2.0 o CC-BY 4.0 | no disponible en esta ficha |

La información disponible no incluye comparativas con modelos de traducción de terceros (por ejemplo, modelos NLLB o M2M-100) para estos pares, por lo que no se dispone de datos de comparación con alternativas externas.

## Limitaciones y advertencias

- Sesgos y contenido: el modelo se entrenó sobre conjuntos públicos de OPUS que pueden contener contenido perturbador, ofensivo o que propague estereotipos históricos y actuales, tal como advierte la propia model card.
- Riesgo de alucinación: en modelos de traducción neuronal el riesgo se manifiesta como omisiones, repeticiones o traducciones inventadas, especialmente en frases largas o poco habituales; no se han documentado estudios propios del autor sobre este comportamiento.
- Cobertura lingüística: solo traduce de danés, noruego y sueco hacia turco; no ofrece traducción inversa (turco → nórdico) ni de otros idiomas. La cobertura de nynorsk (nno) está citada como idioma origen, aunque los benchmarks publicados solo cubren pares con bokmål y sueco.
- Restricciones de licencia: licencia dual Apache 2.0 o CC-BY 4.0; con CC-BY 4.0 se exige atribución. Revisar la atribución requerida en uso comercial.
- Compatibilidad: en transformers 5 se ha eliminado el pipeline `translation` recomendado en versiones anteriores de la model card; es necesario usar `MarianMTModel.generate()` directamente o instalar `transformers<5`.
- Modelo de traducción puro: no soporta tool calling, agentes, visión ni razonamiento, por lo que no debe emplearse fuera de tareas de traducción o generación texto a texto.
- Despliegue en producción: verificar el comportamiento en dominios especializados (jurídico, técnico, sanitario) con una evaluación propia antes de sustituir a un proveedor comercial.

## Enlaces

- Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-gmq-tr
- Modelo original MarianNMT: https://object.pouta.csc.fi/Tatoeba-MT-models/gmq-tur/opusTCv20210807_transformer-big_2022-07-26.zip
- Documentación de Marian en transformers: https://huggingface.co/docs/transformers/model_doc/marian
- Repositorio OPUS-MT: https://github.com/Helsinki-NLP/Opus-MT
- Repositorio de entrenamiento OPUS-MT-train: https://github.com/Helsinki-NLP/OPUS-MT-train
- README de modelos gmq-tur (Tatoeba Challenge): https://github.com/Helsinki-NLP/Tatoeba-Challenge/tree/master/models/gmq-tur/README.md
- Tatoeba Translation Challenge: https://github.com/Helsinki-NLP/Tatoeba-Challenge/
- Corpus OPUS: https://opus.nlpl.eu/
- Marian NMT: https://marian-nmt.github.io/
- Referencia sobre sesgos (Sheng et al., 2021): https://aclanthology.org/2021.acl-long.330.pdf
- Referencia sobre sesgos (Bender et al., 2021): https://dl.acm.org/doi/pdf/10.1145/3442188.3445922
