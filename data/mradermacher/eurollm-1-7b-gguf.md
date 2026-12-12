# mradermacher/EuroLLM-1.7B-GGUF

## Resumen

EuroLLM-1.7B-GGUF es la versión cuantizada en formato GGUF del modelo EuroLLM-1.7B, desarrollado originalmente por el consorcio utter-project (equipo del proyecto EuroLLM) y cuantizado por mradermacher. El modelo base es un transformer decoder-only de 1.656.850.432 parámetros (aproximadamente 1,7 mil millones), entrenado específicamente para cubrir las lenguas oficiales de la Unión Europea y un conjunto ampliado de idiomas adicionales. Esta versión GGUF permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles, sin necesidad de GPU de datacenter.

El modelo resuelve el problema de la escasez de modelos abiertos de tamaño pequeño con cobertura multilingüe real en lenguas europeas de menor资源, como el gaélico, el maltés, el esloveno o el estonio, que habitualmente quedan fuera de los grandes modelos generalistas. Al estar bajo licencia Apache 2.0, es apto para uso comercial y para integración en productos sin restricciones de atribución más allá de las habituales.

La relevancia actual radica en que combina tres factores poco frecuentes en un mismo artefacto: tamaño reducido (apto para CPU y GPUs de gama media), cobertura de 35 idiomas y licencia permisiva. La versión GGUF de mradermacher ofrece un abanico de cuantizaciones desde Q2_K (0,8 GB) hasta f16 (3,4 GB), lo que facilita el despliegue en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base EuroLLM-1.7B) |
| Parametros totales | 1.656.850.432 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q2_K, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | 35 idiomas: en, de, es, fr, it, pt, pl, nl, tr, sv, cs, el, hu, ro, fi, uk, sl, sk, da, lt, lv, et, bg, no, ca, hr, ga, mt, gl, zh, ru, ko, ja, ar, hi |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base EuroLLM-1.7B es un transformer decoder-only de aproximadamente 1,7 mil millones de parámetros. La información proporcionada no detalla la composición exacta del dataset de entrenamiento, el número de tokens utilizados ni si se aplicaron técnicas de RLHF o DPO. El proyecto EuroLLM tiene como objetivo explícito el desarrollo de modelos multilingües abiertos que cubran todas las lenguas oficiales de la UE, lo que implica un esfuerzo deliberado de recolección y filtrado de datos en idiomas de bajos recursos.

La versión aquí descrita es una cuantización estática realizada por mradermacher mediante el pipeline de conversión a GGUF. El autor indica que las cuantizaciones ponderadas o con imatrix no estaban disponibles en el momento de la publicación. No se especifican innovaciones técnicas adicionales como decodificación especulativa o atención lineal en la información disponible.

## Capacidades

- Generación de texto en 35 idiomas, con especial énfasis en las lenguas oficiales de la Unión Europea.
- Comprensión y generación multilingüe, incluyendo idiomas de bajos recursos como gaélico, maltés, esloveno, estonio, letón, lituano, croata y gallego.
- Capacidad de traducción entre pares de idiomas cubiertos.
- Generación de texto general (no se especifica entrenamiento específico en código o matemáticas en la información disponible).
- No se documenta soporte de tool calling ni function calling en la información proporcionada.
- No se documenta soporte de agentes ni razonamiento multi-paso en la información proporcionada.
- No se documenta modo thinking ni etiquetas think en la información proporcionada.
- No se documenta capacidad de visión ni audio.

## Casos de uso

- Traducción automática europea: el modelo cubre las 24 lenguas oficiales de la UE más un conjunto ampliado, lo que permite construir pipelines de traducción entre pares como eslovaco-gallego o maltés-finés sin depender de un modelo multilingüe de gran tamaño. Su reducido tamaño facilita el despliegue en servidores modestos.
- Atención al cliente multilingüe en administraciones públicas: con 35 idiomas y licencia Apache 2.0, se puede integrar en sistemas de respuesta automática para ciudadanos que escriban en cualquiera de las lenguas cubiertas, incluyendo las de menor difusión.
- Generación de contenido localizado: redacción de textos comerciales, avisos o documentación en idiomas europeos minoritarios donde los modelos generalistas suelen producir respuestas de baja calidad o directamente en inglés.
- Procesamiento de documentos multilingües: resumen y extracción de información de corpus que mezclan varias lenguas europeas, aprovechando la cobertura amplia del modelo en un único artefacto de 1,7B parámetros.
- Despliegue en entornos con recursos limitados: la cuantización Q4_K_M (1,1 GB) permite ejecutar el modelo en CPU con llama.cpp o en GPUs de consumo con 4-6 GB de VRAM, habilitando aplicaciones de traducción y generación de texto en dispositivos locales sin conexión.
- Investigación en NLP de bajos recursos: el modelo sirve como línea base reproducible y de licencia permisiva para experimentos con lenguas europeas de bajos recursos, facilitando la comparación con modelos más grandes.
- Filtrado y clasificación de texto multilingüe: uso del modelo para tareas de moderación o clasificación en 35 idiomas en pipelines de bajo coste computacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: Q2_K ~0,8 GB, Q4_K_M ~1,1 GB, Q6_K ~1,5 GB, Q8_0 ~1,9 GB, f16 ~3,4 GB (tamaños de fichero; la VRAM necesaria es similar más el overhead de contexto).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para cuantizaciones bajas; RTX 3060, RTX 4060, RTX 4090 para cuantizaciones altas o f16. También funciona en CPU.
- Cabe en GPU de consumo: sí, en todas las cuantizaciones, incluidas GTX 1650, RTX 3050 y superiores.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF. El modelo base también es compatible con transformers y TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| EuroLLM-1.7B-GGUF (este) | 1,66B | No disponible | 35 | Apache 2.0 | GGUF |
| Qwen2.5-1.5B | 1,5B | 32K (tipico) | ~29 | Apache 2.0 | safetensors, GGUF |
| Llama-3.2-1B | 1,2B | 128K (tipico) | 8 oficiales | Llama 3.2 Community | safetensors, GGUF |
| Gemma-2-2B | 2,6B | 8K (tipico) | ~24 | Gemma Terms | safetensors, GGUF |

La comparativa se basa en características generales de modelos de tamaño similar; no se dispone de datos de rendimiento comparativo en la información proporcionada. EuroLLM-1.7B destaca por su cobertura explícita de lenguas europeas de bajos recursos y por la licencia Apache 2.0, mientras que Llama-3.2-1B y Gemma-2-2B tienen licencias con restricciones adicionales.

## Limitaciones y advertencias

- Riesgo de alucinación inherente a modelos de 1,7B parámetros; la precisión factual en tareas de conocimiento será inferior a la de modelos más grandes.
- La información proporcionada no detalla sesgos específicos del modelo base; se recomienda evaluar el comportamiento en dominios sensibles antes de producción.
- Cobertura desigual entre idiomas: aunque se listan 35 idiomas, el rendimiento en lenguas de muy bajos recursos (gaélico, maltés) probablemente sea inferior al de inglés, alemán, francés o español.
- No se documenta la longitud de contexto; conviene verificar en la model card del modelo base antes de usarlo con entradas largas.
- Las cuantizaciones de baja precisión (Q2_K, IQ3_XS) degradan la calidad; para producción se recomienda Q4_K_M o superior.
- El autor de la cuantización indica que no hay versiones ponderadas/imatrix disponibles, lo que puede afectar la calidad relativa de las cuantizaciones IQ frente a las estándar.
- La licencia Apache 2.0 del modelo base permite uso comercial, pero conviene revisar los términos del proyecto EuroLLM y del modelo base en utter-project/EuroLLM-1.7B.
- El modelo base incluye un formulario de acceso (gated) con campo opcional de contacto; la versión GGUF de mradermacher no requiere dicho formulario.

## Enlaces

- Repositorio Hugging Face de la cuantización: https://huggingface.co/mradermacher/EuroLLM-1.7B-GGUF
- Modelo base en Hugging Face: https://huggingface.co/utter-project/EuroLLM-1.7B
- Página de descargas del cuantizador: https://hf.tst.eu/model#EuroLLM-1.7B-GGUF
- Guía de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Peticiones de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
- Gráfico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- GitHub de mradermacher: https://github.com/mradermacher
