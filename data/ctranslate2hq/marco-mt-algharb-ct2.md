# CTranslate2HQ/Marco-MT-Algharb-ct2

## Resumen

Marco-MT-Algharb-ct2 es la conversion a CTranslate2 del modelo de traduccion automatica ATH-MaaS/Marco-MT-Algharb, un modelo especializado en traduccion multilingue construido sobre la arquitectura Qwen3. Lo desarrolla CTranslate2HQ, el espacio oficial del proyecto OpenNMT/CTranslate2 en Hugging Face, y su proposito es ofrecer una version optimizada para inferencia de alto rendimiento del modelo original sin alterar su precision: se mantiene en bfloat16, sin cuantizacion adicional.

El modelo resuelve el problema de desplegar traduccion neuronal de calidad en entornos de produccion donde la latencia y el uso de memoria son criticos. Al estar convertido a CTranslate2, puede ejecutarse con el runtime de CTranslate2, que implementa optimizaciones de inferencia (fusion de operaciones, gestion eficiente de cache KV y soporte de tipos de computo reducidos) orientadas a servidores de traduccion.

La relevancia actual radica en que cubre doce idiomas (ingles, chino, japones, coreano, arabe, estonio, serbio, ruso, ucraniano, checo, bhojpuri y aleman) bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales. El repositorio ocupa 29,5 GB, coherente con un modelo de gran tamano en bfloat16. No se dispone de informacion detallada sobre el numero de parametros ni la longitud de contexto en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en Qwen3 (familia indicada en los tags) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat16 (precision original); int8 e int8_float16 opcionales en tiempo de ejecucion |
| Idiomas soportados | en, zh, ja, ko, ar, et, sr, ru, uk, cs, bho, de |
| Licencia | Apache 2.0 |
| Formato de pesos | CTranslate2 (modelo convertido); requiere CTranslate2 >= 4.9.2 |

## Arquitectura y entrenamiento

El modelo base ATH-MaaS/Marco-MT-Algharb pertenece a la familia Qwen3, segun los tags del repositorio, y esta especializado en traduccion automatica mediante un formato de prompt conversacional (chat template) en el que se indica el idioma destino en lenguaje natural. La conversion a CTranslate2 preserva la precision bfloat16 del original, de modo que no hay perdida de calidad por cuantizacion en los pesos distribuidos.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas especificas del entrenamiento en la documentacion proporcionada. La conversion se realizo con `ct2-transformers-converter --model ATH-MaaS/Marco-MT-Algharb --quantization bfloat16`, usando CTranslate2 4.9.2 (commit 270f605) y transformers 5.25.1. El modelo original documenta las direcciones de traduccion soportadas y el formato de prompt en su propia model card.

## Capacidades

- Traduccion automatica multilingue entre doce idiomas: ingles, chino, japones, coreano, arabe, estonio, serbio, ruso, ucraniano, checo, bhojpuri y aleman.
- Traduccion dirigida por prompt: el idioma destino se especifica en el mensaje del usuario (por ejemplo, "Please translate the following text into Ukrainian").
- Generacion de texto autoregresiva mediante decodificacion greedy (`sampling_topk=1`) o muestreo configurable.
- Inferencia optimizada con el runtime CTranslate2, con soporte de ejecucion en CPU y GPU (`device="auto"`).
- Reduccion de memoria en tiempo de ejecucion mediante `compute_type="int8"` o `int8_float16` en GPU, a costa de cierta perdida de precision.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Traduccion de documentacion tecnica: el modelo puede traducir manuales y guias entre los doce idiomas soportados usando el chat template con el idioma destino indicado, integrandose en pipelines de localizacion automatizados.
- Atencion al cliente multilingue: permite traducir en tiempo real mensajes de soporte entre ingles, arabe, ruso, chino y otros idiomas cubiertos, con el runtime CTranslate2 ofreciendo baja latencia en servidores.
- Localizacion de productos de software: traduccion de cadenas de interfaz y textos de ayuda a los mercados cubiertos (por ejemplo, checo, estonio, serbio o bhojpuri), idiomas con menor cobertura en modelos genericos.
- Subtitulado y traduccion de contenido audiovisual: procesamiento por lotes de segmentos de texto con `generate_batch`, adecuado para flujos de postproduccion.
- Traduccion juridica o administrativa asistida: apoyo a traductores profesionales para pares como ingles-ucraniano o ingles-ruso, con revision humana posterior dado el riesgo de alucinacion.
- Despliegue en infraestructura con recursos limitados: el uso de `compute_type="int8"` en CPU permite servir traduccion en entornos sin GPU, util para organismos o proyectos con presupuesto reducido.
- Investigacion en traduccion automatica: modelo de referencia bajo Apache 2.0 para experimentos de evaluacion y comparacion de sistemas NMT.

## Benchmarks y rendimiento

La model card reporta un unico resultado de evaluacion, en la direccion ingles-ucraniano sobre FLORES-200 devtest (primeras 400 frases, decodificacion greedy):

| Benchmark | Direccion | Metrica | Resultado |
|---|---|---|---|
| FLORES-200 devtest (400 frases) | en → uk | BLEU | 29,86 |
| FLORES-200 devtest (400 frases) | en → uk | chrF | 58,89 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otras direcciones de traduccion) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 29,5 GB en bfloat16, por lo que la inferencia completa en esa precision requiere aproximadamente 30 GB o mas de memoria, dependiendo de la longitud de secuencia y del tamano de lote.
- Con `compute_type="int8"` o `int8_float16` el consumo de memoria se reduce sustancialmente, aunque no se especifica la cifra exacta en la documentacion.
- GPU recomendadas: A100 (40/80 GB) o H100 para inferencia en bfloat16 sin cuantizar; GPU con 24 GB (RTX 3090, RTX 4090) podrian ser viables solo con cuantizacion int8 y secuencias cortas, aunque no se confirma en la informacion disponible.
- Ejecucion en CPU posible mediante CTranslate2 con `device="cpu"` y `compute_type="int8"`, adecuada para traduccion por lotes sin requisitos de latencia estricta.
- Opciones de despliegue: runtime CTranslate2 (Python API `ctranslate2.Generator`) y servidor de traduccion de CTranslate2. No se documenta soporte nativo para vLLM, llama.cpp, Ollama o TGI en este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Marco-MT-Algharb-ct2 | no disponible | no disponible | 12 | Apache 2.0 | CTranslate2 |
| ATH-MaaS/Marco-MT-Algharb (original) | no disponible | no disponible | 12 | Apache 2.0 | safetensors (transformers) |
| NLLB-200 (Meta) | hasta 54B (variantes) | 512 tokens | 200 | CC-BY-NC 4.0 (no comercial) | safetensors, CTranslate2 |
| M2M-100 (Meta) | hasta 12B | 1024 tokens | 100 | MIT | safetensors |

La comparativa con NLLB-200 y M2M-100 se ofrece como referencia de categoria (traduccion multilingue), pero no se dispone de datos de rendimiento comparativo entre ellos y Marco-MT-Algharb en la informacion proporcionada. La ventaja principal de Marco-MT-Algharb-ct2 frente a NLLB-200 es la licencia Apache 2.0, que permite uso comercial sin las restricciones de CC-BY-NC.

## Limitaciones y advertencias

- Riesgo de alucinacion: como modelo generativo, puede producir traducciones plausibles pero incorrectas, especialmente en textos largos, ambiguos o con terminologia especializada; se recomienda revision humana en contextos criticos.
- Cobertura limitada a doce idiomas; no se garantiza calidad uniforme en todas las direcciones, y solo se ha publicado una evaluacion cuantitativa (en → uk).
- El benchmark publicado usa solo 400 frases de FLORES-200 devtest con decodificacion greedy, una muestra reducida que no refleja el rendimiento en dominios especializados.
- La cuantizacion a int8 o int8_float16 reduce la precision de las traducciones; la model card advierte de "cierto coste en precision" sin cuantificar.
- Requiere CTranslate2 >= 4.9.2; versiones anteriores no son compatibles con el formato del modelo.
- El formato CTranslate2 no es directamente compatible con ecosistemas como transformers, vLLM o llama.cpp; el tokenizador debe cargarse por separado con transformers.
- Licencia Apache 2.0: permite uso comercial, modificacion y redistribucion con atribucion; no se identifican restricciones adicionales, pero conviene revisar los terminos del modelo base ATH-MaaS/Marco-MT-Algharb.
- No se documentan sesgos especificos ni evaluaciones de seguridad en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/CTranslate2HQ/Marco-MT-Algharb-ct2
- Modelo base: https://huggingface.co/ATH-MaaS/Marco-MT-Algharb
- Repositorio CTranslate2: https://github.com/OpenNMT/CTranslate2
- Documentacion de CTranslate2: https://opennmt.net/CTranslate2/
