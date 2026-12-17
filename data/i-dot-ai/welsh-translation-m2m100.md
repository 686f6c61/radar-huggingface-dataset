# i-dot-ai/welsh-translation-m2m100

## Resumen

`welsh-translation-m2m100` es un modelo de traduccion automatica neuronal bidirectional galés-inglés (cy↔en) desarrollado por i-dot-ai, especializado en texto legislativo. Se trata de un ajuste fino completo (full fine-tune) del modelo base `facebook/m2m100_418M`, con 483.905.536 parametros, entrenado sobre el corpus `i-dot-ai/legislation-welsh-translation` compuesto por 63.163 pares de legislacion extraidos de legislation.gov.uk. El modelo traduce en ambas direcciones con un unico conjunto de pesos.

Su relevancia radica en la especializacion de dominio: frente a modelos multilingues genericos, este ajuste se centra en el registro juridico-administrativo galés e inglés, un par de idiomas con recursos limitados y una terminologia legislativa muy especifica. La combinacion de un modelo seq2seq encoder-decoder de 418M de parametros con datos paralelos de dominio permite despliegues ligeros en entornos con recursos moderados.

El modelo se publica bajo licencia MIT, con pesos en formato safetensors compatibles con la libreria `transformers` y el pipeline de traduccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (M2M100) |
| Parametros totales | 483.905.536 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion via transformers/bitsandbytes) |
| Idiomas soportados | galés (cy), inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura M2M100, un transformer encoder-decoder seq2seq disenado originalmente para traduccion multilingue. El ajuste fino se realizo sobre `facebook/m2m100_418M`, manteniendo la estructura de 418M de parametros del modelo base y adaptando los pesos al dominio legislativo mediante full fine-tuning.

El entrenamiento utilizo el corpus `i-dot-ai/legislation-welsh-translation`, con 63.163 pares paralelos galés-inglés extraidos de legislation.gov.uk y publicados bajo Open Government Licence v3.0. Cada par se duplico en ejemplos cy→en y en→cy para que un unico modelo aprenda ambas direcciones. No se indica en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Traduccion de texto legislativo en ambas direcciones: galés a inglés (cy→en) e inglés a galés (en→cy).
- Generacion de texto de tipo seq2seq mediante `M2M100ForConditionalGeneration` y `M2M100Tokenizer`.
- Seleccion explicita del idioma destino mediante `forced_bos_token_id` y `src_lang`.
- Especializacion en registro juridico-administrativo (legislacion, normativa).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Traduccion de borradores legislativos: el modelo permite convertir textos normativos del inglés al galés para su publicacion oficial bilingue, aprovechando el entrenamiento sobre pares de legislation.gov.uk.
- Traduccion inversa de documentacion galo-english: util para investigadores y administraciones que necesitan consultar normativa galesa en inglés con terminologia juridica consistente.
- Localizacion de contenido administrativo: traduccion de avisos, formularios y comunicados oficiales entre ambos idiomas, con la ventaja de un modelo ligero desplegable en infraestructura modesta.
- Preprocesado de corpus paralelos: generacion de traducciones automaticas para ampliar datasets de investigacion en procesamiento del galés, un idioma de bajos recursos.
- Integracion en pipelines de publicacion bilingue: el modelo puede incorporarse en flujos de CI/CD documentales para pre-traducir contenido antes de revision humana.
- Sistemas de consulta multilingue en portales publicos: soporte de busqueda y presentacion de normativa en galés e inglés mediante traduccion automatica en tiempo de consulta.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre un conjunto de test de 1.000 pares en dominio, reservado del corpus de entrenamiento (diciembre de 2026):

| Direccion | chrF++ | Metrica neuronal |
|---|---|---|
| cy→en | 83.92 | 0.89 COMET-22 |
| en→cy | 81.77 | 0.91 LaBSE |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2 GB en precision fp32 para 418M de parametros; alrededor de 1 GB en fp16/bf16; menos de 1 GB con cuantizacion de 8 bits.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; tarjetas consumer como GTX 1060, RTX 2060, RTX 3060 o superiores son suficientes. A100/H100 no son necesarias salvo para procesamiento por lotes a gran escala.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 4 GB o mas de VRAM.
- Opciones de despliegue: `transformers` (referencia oficial), servidores de inferencia compatibles con modelos seq2seq; no se documentan conversiones a GGUF ni despliegues especificos en llama.cpp u Ollama.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Especializacion |
|---|---|---|---|---|---|
| `i-dot-ai/welsh-translation-m2m100` | 483,9M | no disponible | cy, en | MIT | Legislacion galés-inglés |
| `facebook/m2m100_418M` | 418M | no disponible | 100 idiomas | MIT | Traduccion multilingue generica |
| `Helsinki-NLP/opus-mt-cy-en` | no disponible | no disponible | cy, en | no disponible | Traduccion generica galés-inglés |

El modelo de i-dot-ai se diferencia del base `facebook/m2m100_418M` por su ajuste fino en dominio legislativo y por estar limitado a dos idiomas, lo que concentra su capacidad en el par cy-en. Frente a modelos como `opus-mt-cy-en`, ofrece cobertura bidirectional en un unico modelo y entrenamiento especifico sobre corpus normativo, aunque no se dispone de comparativas directas de rendimiento entre ambos en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio restringido: el ajuste se realizo sobre legislacion, por lo que el rendimiento fuera de ese registro puede degradarse respecto al modelo base.
- Cobertura limitada a dos idiomas: solo galés e inglés; no soporta otros idiomas del modelo M2M100 original.
- Riesgo de alucinacion y errores terminologicos: como todo modelo seq2seq, puede generar traducciones fluidas pero incorrectas en terminos juridicos; se recomienda revision humana en contextos oficiales.
- Sesgos: no se documentan analisis de sesgos en la informacion disponible.
- Longitud de contexto no especificada: se desconoce la ventana maxima efectiva; el ejemplo de uso limita a 256 tokens nuevos, lo que sugiere textos de longitud moderada.
- Restricciones de licencia: los pesos se publican bajo MIT, pero los datos de ajuste estan bajo Open Government Licence v3.0; conviene verificar las condiciones de atribucion si se redistribuyen derivados.
- Uso en produccion: requiere validacion en dominio antes de desplegar; el modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, lo que indica ausencia de validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/i-dot-ai/welsh-translation-m2m100
- Dataset de entrenamiento: https://huggingface.co/datasets/i-dot-ai/legislation-welsh-translation
- Modelo base: https://huggingface.co/facebook/m2m100_418M
- Fuente de los datos: https://www.legislation.gov.uk
- Licencia Open Government Licence v3.0: https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/
