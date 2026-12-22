# mradermacher/EuroLLM1.5-9B-Base-GGUF

## Resumen

EuroLLM1.5-9B-Base es un modelo de lenguaje de 9.152.319.488 parámetros desarrollado por el consorcio EuroLLM (utter-project), orientado a cubrir las lenguas oficiales y regionales de la Unión Europea junto con un conjunto amplio de idiomas adicionales. Esta ficha corresponde a la cuantización GGUF publicada por mradermacher, que convierte el modelo base en formatos ejecutables con llama.cpp, Ollama y otros motores compatibles con GGUF.

El modelo emplea una arquitectura transformer decoder-only de 9B parámetros con licencia Apache 2.0, lo que permite uso comercial sin restricciones. Su principal valor diferencial es la cobertura lingüística: 35 idiomas declarados, incluyendo todas las lenguas de la UE (incluidas maltés, irlandés, gaélico, estonio, letón, lituano, esloveno, eslovaco, croata, búlgaro, griego, húngaro, rumano, finlandés, checo, danés, sueco, neerlandés, polaco, portugués, italiano, francés, alemán, español, catalán, gallego y ucraniano) más chino, ruso, coreano, japonés, árabe e hindi.

La relevancia de esta ficha reside en que ofrece el modelo en cuantizaciones GGUF desde Q2_K (3,7 GB) hasta f16 (18,4 GB), lo que permite desplegarlo en hardware de consumo y en entornos sin GPU dedicada, manteniendo la cobertura multilingüe europea. El repositorio ocupa 81,6 GB en total y acumula 3.248 descargas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (no disponible el detalle interno) |
| Parámetros totales | 9.152.319.488 (9,15B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | 35: en, de, es, fr, it, pt, pl, nl, tr, sv, cs, el, hu, ro, fi, uk, sl, sk, da, lt, lv, et, bg, no, ca, hr, ga, mt, gl, zh, ru, ko, ja, ar, hi |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas); el modelo base original en safetensors |
| Modelo base | utter-project/EuroLLM1.5-9B-Base |
| Tamaño del repositorio | 81,6 GB |
| Librería | transformers (metadatos); GGUF para inferencia con llama.cpp |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de tratarse de un transformer decoder-only de 9B parámetros. La model card de la cuantización GGUF no incluye datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El modelo se distribuye como modelo base (sin ajuste por instrucciones), lo que implica que está pensado para fine-tuning posterior o para tareas de continuación de texto, no para uso conversacional directo sin adaptación.

La innovación destacable de esta publicación concreta es la propia cuantización: mradermacher genera cuantizaciones estáticas con el formato GGUF de llama.cpp, e indica que las cuantizaciones ponderadas/imatrix están disponibles en un repositorio separado (EuroLLM1.5-9B-Base-i1-GGUF). El proceso de cuantización convierte los pesos originales en formatos de 2 a 16 bits por peso, con tamaños desde 3,7 GB (Q2_K) hasta 18,4 GB (f16). La model card advierte que las cuantizaciones IQ suelen ser preferibles a las no-IQ de tamaño similar.

## Capacidades

- Generación de texto en 35 idiomas, con especial cobertura de las lenguas oficiales y regionales de la UE.
- Modelo base: no incluye ajuste por instrucciones, por lo que no está optimizado para seguir instrucciones conversacionales sin fine-tuning.
- Capacidad de continuación de texto y modelado de lenguaje general.
- Multilingüismo amplio: incluye idiomas de bajos recursos como maltés, irlandés, gaélico, estonio, letón, lituano y esloveno.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento en la información disponible.
- No se documenta soporte de decodificación especulativa ni attention lineal.

## Casos de uso

- Fine-tuning para atención al cliente en lenguas europeas de bajos recursos: al ser un modelo base con cobertura de 35 idiomas, se puede adaptar con datos propios para sectores como administración pública o banca en maltés, irlandés o estonio, donde pocos modelos abiertos ofrecen cobertura.
- Traducción automática entre lenguas de la UE: el modelo puede servir como base para fine-tuning en pares de idiomas poco representados (por ejemplo, esloveno-croata o letón-lituano) aprovechando su entrenamiento multilingüe.
- Generación de texto en sistemas embebidos o sin GPU: las cuantizaciones Q4_K_S (5,4 GB) y Q4_K_M (5,7 GB) permiten ejecutar el modelo en CPU con llama.cpp u Ollama, adecuado para despliegues en servidores sin acelerador.
- Prototipado de aplicaciones multilingües en local: con la cuantización Q8_0 (9,8 GB) se obtiene calidad cercana al modelo original en una GPU de consumo de 12-16 GB, útil para experimentación sin depender de APIs externas.
- Investigación en lingüística computacional: el modelo base permite estudiar representaciones multilingües y sesgos en 35 idiomas, con licencia Apache 2.0 que facilita la publicación de resultados.
- Generación de contenido en idiomas regionales europeos: catalán, gallego, gaélico o maltés, donde los modelos comerciales suelen tener menor calidad; el modelo puede usarse como base para fine-tuning en tareas de redacción o resumen.
- Sistemas de autocompletado o continuación de texto en aplicaciones de escritorio: la cuantización Q2_K (3,7 GB) cabe en equipos con 8 GB de RAM y permite inferencia en CPU, aunque con pérdida de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización): Q2_K ~3,7 GB; Q3_K_S ~4,2 GB; Q3_K_M ~4,7 GB; Q3_K_L ~5,0 GB; IQ4_XS ~5,2 GB; Q4_K_S ~5,4 GB; Q4_K_M ~5,7 GB; Q5_K_S ~6,5 GB; Q5_K_M ~6,6 GB; Q6_K ~7,6 GB; Q8_0 ~9,8 GB; f16 ~18,4 GB. Añadir margen para el contexto KV cache.
- GPU recomendadas: para f16, una GPU de 24 GB (RTX 3090/4090, A10, L4); para Q8_0, una GPU de 12-16 GB (RTX 4070 Ti, RTX 4080); para Q4_K_M, una GPU de 8 GB (RTX 3060 Ti, RTX 4060) o incluso CPU.
- Cabe en GPU de consumo: sí, desde Q4_K_M en adelante en GPUs de 8 GB; las cuantizaciones Q2_K a Q3_K_L pueden ejecutarse en CPU con 8 GB de RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, koboldcpp, y cualquier motor compatible con GGUF. El modelo base original (safetensors) puede ejecutarse con transformers, vLLM o TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato GGUF |
|---|---|---|---|---|---|
| EuroLLM1.5-9B-Base (esta ficha) | 9,15B | No disponible | 35 | Apache 2.0 | Sí (Q2_K a f16) |
| Llama 3.1 8B | 8B | 128K | ~8 principales | Llama 3.1 Community | Sí |
| Mistral 7B v0.3 | 7,3B | 32K | ~5 principales | Apache 2.0 | Sí |
| Gemma 2 9B | 9,2B | 8K | ~20 | Gemma Terms | Sí |

La ventaja diferencial de EuroLLM1.5-9B-Base frente a Llama 3.1 8B, Mistral 7B y Gemma 2 9B es la cobertura de 35 idiomas, incluyendo lenguas europeas de bajos recursos que los modelos comparables no soportan o soportan con calidad limitada. En contrapartida, es un modelo base sin ajuste por instrucciones, mientras que los comparables suelen distribuirse también en variantes instruct. Los datos de contexto de EuroLLM no están disponibles, por lo que no se puede comparar en ese eje.

## Limitaciones y advertencias

- Modelo base: no está ajustado por instrucciones, por lo que su uso directo en chat o seguimiento de instrucciones producirá resultados pobres; requiere fine-tuning o uso como modelo de continuación.
- Sesgos conocidos: no documentados en la información disponible, pero al entrenarse con datos web multilingües es probable que herede sesgos de género, culturales y geográficos; se recomienda evaluación específica antes de uso en producción.
- Riesgo de alucinación: no cuantificado en la información disponible; como todo modelo de lenguaje, puede generar contenido plausible pero incorrecto.
- Limitaciones de contexto: la longitud de contexto no está documentada, lo que impide planificar aplicaciones que requieran ventanas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no hay restricciones conocidas para producción.
- Caveat importante: las cuantizaciones de baja precisión (Q2_K, Q3_K) degradan notablemente la calidad; la model card recomienda Q4_K_S o Q4_K_M como equilibrio calidad/velocidad, y Q8_0 o f16 para máxima calidad.
- La model card del modelo base incluye un formulario de contacto opcional (extra_gated_fields) para que el equipo EuroLLM solicite feedback; no afecta al acceso al modelo.
- El repositorio ocupa 81,6 GB, por lo que descargar todas las cuantizaciones requiere espacio considerable; se recomienda descargar solo la cuantización necesaria.

## Enlaces

- Repositorio Hugging Face de la cuantización: https://huggingface.co/mradermacher/EuroLLM1.5-9B-Base-GGUF
- Modelo base original: https://huggingface.co/utter-project/EuroLLM1.5-9B-Base
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/EuroLLM1.5-9B-Base-i1-GGUF
- Página de resumen del modelo: https://hf.tst.eu/model#EuroLLM1.5-9B-Base-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y peticiones de cuantización: https://huggingface.co/mradermacher/model_requests
- Gráfica de perplejidad por tipo de cuantización: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
