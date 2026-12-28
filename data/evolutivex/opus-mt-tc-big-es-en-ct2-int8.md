# EvolutiveX/opus-mt-tc-big-es-en-ct2-int8

## Resumen
`opus-mt-tc-big-es-en-ct2-int8` es una conversión a CTranslate2 con cuantización int8 del modelo OPUS-MT *tc-big* multilingüe `cat+oci+spa-eng` (checkpoint `opusTCv20210807+bt_transformer-big_2022-03-13`), desarrollado por Helsinki-NLP dentro del Tatoeba Translation Challenge. Lo publica el usuario EvolutiveX como obra derivada para su proyecto Voice-InterConnector, con el objetivo de disponer de un modelo ligero y desplegable de traducción de español, catalán y occitano a inglés, ya que OPUS-MT no ofrece un *tc-big* exclusivo de español a inglés.

El modelo traduce hacia un único idioma de destino (inglés) desde tres lenguas de origen (es, ca, oc), sin token de idioma en la entrada. Al ser una conversión sin reentrenamiento, hereda exactamente el comportamiento del checkpoint original publicada por Helsinki-NLP y no introduce mejoras de calidad; su aportación es el formato de pesos optimizado para inferencia en CPU y GPU con CTranslate2.

Es relevante porque reduce radicalmente los requisitos de memoria frente al checkpoint Marian original en float, permitiendo ejecutar traducción neuronal de calidad *tc-big* en entornos con recursos limitados, como aplicaciones de voz o pipelines de subtitulado. El repositorio ocupa aproximadamente 0,2 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian) |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | int8 |
| Idiomas soportados | es, ca, oc (origen) → en (destino) |
| Licencia | CC-BY 4.0 |
| Formato de pesos | CTranslate2 (model.bin), con tokenizadores SentencePiece source.spm y target.spm |

## Arquitectura y entrenamiento
El modelo subyacente es un Transformer encoder-decoder de tipo Marian, correspondiente al checkpoint `opusTCv20210807+bt_transformer-big_2022-03-13` del repositorio Tatoeba-MT (`cat+oci+spa-eng`). Se trata de la variante *big* de OPUS-MT, entrenada sobre datos del Tatoeba Translation Challenge, con vocabulario compartido SentencePiece de 32k tokens (`opusTCv20210807+bt.spm32k-spm32k`).

La conversión se ha realizado con CTranslate2 4.9.4 mediante `ct2-marian-converter`, aplicando cuantización int8 sobre los pesos. No hubo reentrenamiento ni ajuste fino: la conversión es reproducible y produce los mismos bytes con la misma versión de CTranslate2. Al tener un único idioma de destino, la entrada no requiere token de idioma. El autor advierte que si una versión futura de CTranslate2 cambia el formato, será necesario reconvertir el modelo original y publicar una nueva revisión.

## Capacidades
- Traducción neuronal de texto de español, catalán y occitano hacia inglés.
- Tokenización integrada mediante SentencePiece fuente y destino.
- Inferencia cuantizada en int8 optimizada para CTranslate2.
- Ejecución en CPU y GPU a través del runtime de CTranslate2.
- Diseñado para integrarse en el proyecto Voice-InterConnector como componente de traducción es→en.
- No dispone de generación de texto libre, razonamiento, código, tool calling, capacidades multimodales ni modo de razonamiento extendido, al ser un modelo específico de traducción.

## Casos de uso
- Traducción de voz en tiempo real en Voice-InterConnector: el modelo es→en procesa transcripciones en español y devuelve inglés con latencia baja gracias a la cuantización int8 en CTranslate2.
- Subtitulado automático multilingüe de contenido en español, catalán y occitano a inglés: un único modelo cubre las tres lenguas de origen sin cambiar de checkpoint.
- Localización de documentación técnica: pipelines de pre-traducción que generan borradores en inglés para revisión humana posterior.
- Atención al cliente bilingüe: traducción de mensajes de usuarios en español o catalán a inglés en sistemas que apoyan a equipos de soporte anglófonos.
- Normalización de corpus académicos multilingües: conversión rápida de conjuntos en lenguas ibéricas a inglés para entrenamiento de otros modelos.
- Traducción en entornos con recursos restringidos (servidores CPU o GPUs de gama baja) donde un modelo Marian completo en float no cabría en memoria.
- Integración en aplicaciones de escritorio o móviles mediante CTranslate2, aprovechando el tamaño reducido del repositorio (0,2 GB).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- El repositorio pesa aproximadamente 0,2 GB, por lo que la inferencia en int8 cabe en cualquier GPU de consumo moderna (RTX 3060, RTX 4090, etc.) y también en CPU.
- Se puede ejecutar exclusivamente en CPU con CTranslate2, lo que lo hace viable en portátiles sin GPU.
- Para lotes grandes o alta concurrencia, se recomienda una GPU con al menos 4-6 GB de VRAM libre, aunque el dato exacto de VRAM máxima no está publicado.
- Opciones de despliegue: runtime de CTranslate2 (Python, C++), con integración en servidores propios; no se mencionan despliegues con vLLM, llama.cpp ni Ollama.
- Latencia y throughput no disponibles; al ser int8 y de tamaño reducido, se espera un throughput alto en CPU, aunque no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas origen→destino | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EvolutiveX/opus-mt-tc-big-es-en-ct2-int8 | Marian Transformer (tc-big) | es, ca, oc → en | int8 | CC-BY 4.0 | Hugging Face (CTranslate2) |
| Helsinki-NLP/opus-mt-tc-big-cat_oci_spa-en | Marian Transformer (tc-big) | es, ca, oc → en | float (sin cuantizar) | CC-BY 4.0 | Hugging Face (transformers) |
| Helsinki-NLP/opus-mt-es-en | Marian Transformer | es → en | float (sin cuantizar) | CC-BY 4.0 | Hugging Face (transformers) |

La ventaja principal del modelo de EvolutiveX frente al checkpoint original de Helsinki-NLP es el formato CTranslate2 int8, con menor huella de memoria y mayor velocidad de inferencia en CPU. Frente a `opus-mt-es-en`, cubre más lenguas de origen (ca, oc) y pertenece a la variante *big* del modelo, aunque no se dispone de benchmarks que permitan comparar la calidad de forma cuantitativa.

## Limitaciones y advertencias
- Es una mera conversión de formato: la calidad de traducción es la del checkpoint original de Helsinki-NLP, sin mejoras.
- Sesgos y errores del modelo original se heredan sin corrección; no se documentan sesgos específicos.
- Riesgo de alucinación o traducciones incorrectas en textos ambiguos, dominios muy especializados o longitudes superiores a las vistas en entrenamiento (contexto no disponible).
- Soporta solo tres lenguas de origen y un único destino (inglés); otras combinaciones no están cubiertas.
- Licencia CC-BY 4.0: requiere atribución al modelo original (Helsinki-NLP, OPUS-MT, Tatoeba Translation Challenge) para cualquier uso, incluido el comercial.
- Dependencia de la versión de CTranslate2 (conversión hecha con 4.9.4); una actualización incompatible del runtime obligaría a reconvertir el modelo.
- El autor recomienda reconvertir y publicar nueva revisión si cambia el formato del runtime.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/EvolutiveX/opus-mt-tc-big-es-en-ct2-int8
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-cat_oci_spa-en
- Repositorio OPUS-MT: https://github.com/Helsinki-NLP/Opus-MT
- Tatoeba Translation Challenge: https://github.com/Helsinki-NLP/Tatoeba-Challenge
- Repositorio Tatoeba-MT models: https://object.pouta.csc.fi/Tatoeba-MT-models/cat+oci+spa-eng/opusTCv20210807+bt_transformer-big_2022-03-13.zip
- CTranslate2: https://github.com/OpenNMT/CTranslate2
- Proyecto Voice-InterConnector: https://github.com/EvolutiveX/Voice-InterConnector
- Licencia CC-BY 4.0: https://creativecommons.org/licenses/by/4.0/
