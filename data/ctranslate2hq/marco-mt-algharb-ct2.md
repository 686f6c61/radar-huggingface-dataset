# CTranslate2HQ/Marco-MT-Algharb-ct2

## Resumen

Marco-MT-Algharb-ct2 es la conversion a CTranslate2 del modelo de traduccion automatica Marco-MT-Algharb, desarrollado por ATH-MaaS y convertido por CTranslate2HQ. El modelo original esta basado en la arquitectura Qwen3 y esta especializado en traduccion multilingue, cubriendo 12 idiomas: ingles, chino, japones, coreano, arabe, estonio, serbio, ruso, ucraniano, checo, bhojpuri y aleman.

La version ct2 aplica cuantizacion bfloat16 y empaqueta los pesos en el formato optimizado de CTranslate2, lo que permite inferencia eficiente en CPU y GPU sin necesidad de cargar el modelo completo en formato transformers. El repositorio ocupa 29,5 GB, coherente con un modelo de gran tamano almacenado en bfloat16.

Su relevancia radica en que ofrece una alternativa de traduccion multilingue con licencia Apache 2.0, desplegable mediante la libreria CTranslate2 (usada por OpenNMT y compatible con servidores de traduccion de alto rendimiento), con soporte para idiomas poco habituales en modelos comerciales como el bhojpuri.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en Qwen3 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat16 |
| Idiomas soportados | en, zh, ja, ko, ar, et, sr, ru, uk, cs, bho, de |
| Licencia | Apache 2.0 |
| Formato de pesos | CTranslate2 (ct2), bfloat16 |
| Tamano del repositorio | 29,5 GB |
| Libreria | ctranslate2 |
| Pipeline | translation |
| Modelo base | ATH-MaaS/Marco-MT-Algharb |

## Arquitectura y entrenamiento

El modelo base Marco-MT-Algharb emplea la arquitectura Qwen3, una familia de transformers densos con atencion estandar y mecanismos de normalizacion tipo RMSNorm. La model card de la conversion no detalla el numero de parametros, la composicion del dataset de entrenamiento ni si se aplicaron tecnicas de alineacion como RLHF o DPO; esa informacion corresponde al modelo original y no esta incluida en la informacion disponible.

La conversion a CTranslate2 se realizo con `ct2-transformers-converter` version 4.9.4 y transformers 5.27.1, aplicando cuantizacion bfloat16 y copiando los ficheros de tokenizacion (added_tokens.json, merges.txt, tokenizer.json, vocab.json, entre otros). CTranslate2 aplica optimizaciones de inferencia como fusion de operadores y gestion eficiente de memoria, orientadas a despliegue en produccion de traduccion automatica.

## Capacidades

- Traduccion automatica multilingue entre 12 idiomas: ingles, chino, japones, coreano, arabe, estonio, serbio, ruso, ucraniano, checo, bhojpuri y aleman.
- Traduccion hacia y desde el ingles como idioma pivote habitual, segun el formato de prompt de la model card ("Please translate the following text into Ukrainian").
- Formato conversacional mediante plantilla de chat (apply_chat_template) con mensajes de rol user.
- Decodificacion greedy configurable (sampling_topk=1) y control de longitud maxima de generacion.
- Inferencia acelerada en CPU y GPU mediante CTranslate2, con seleccion automatica de dispositivo y tipo de computo.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento en la informacion disponible.

## Casos de uso

- Traduccion de documentacion tecnica: el modelo puede traducir manuales y guias del ingles a ucraniano, ruso, checo o aleman usando el prompt de traduccion documentado, con BLEU 30,44 en en-uk sobre FLORES-200.
- Localizacion de productos para mercados de Europa del Este y Asia: cubre simultaneamente ruso, ucraniano, checo, serbio, chino, japones y coreano, lo que permite un unico modelo para multiples mercados.
- Traduccion de contenido para comunidades de idiomas de bajos recursos: el soporte de bhojpuri (bho) es poco comun en modelos comerciales y resulta util para preservacion linguistica y acceso a contenido.
- Servicio de traduccion de alto rendimiento en CPU: al estar en formato CTranslate2, puede desplegarse en servidores sin GPU usando el backend optimizado de OpenNMT, reduciendo costes de infraestructura.
- Traduccion de soporte al cliente multilingue: integrado en un pipeline de atencion al cliente, traduce tickets y conversaciones entre ingles y los 11 idiomas restantes con decodificacion greedy determinista.
- Traduccion de articulos periodisticos y contenido web: el modelo acepta texto libre en el prompt y devuelve la traduccion, adecuado para procesamiento por lotes de parrafos cortos (max_length=256 en el ejemplo).
- Investigacion en traduccion automatica: al ser Apache 2.0 y estar disponible en formato ct2, sirve como baseline reproducible para experimentos de MT multilingue.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor |
|---|---|---|
| FLORES-200 devtest, en-uk, primeras 400 frases, greedy | BLEU | 30,44 |
| FLORES-200 devtest, en-uk, primeras 400 frases, greedy | chrF | 59,09 |

No se han publicado resultados de benchmarks adicionales (otros pares de idiomas, MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 29,5 GB en bfloat16; la inferencia completa requiere aproximadamente 30 GB de VRAM o RAM si se carga el modelo entero. No se dispone de datos de cuantizacion a int8 o int4 para esta conversion.
- GPU recomendadas: A100 40GB/80GB, H100, o GPUs con al menos 32 GB de VRAM para cargar el modelo en bfloat16. En GPUs consumer de 24 GB (RTX 4090) no cabe el modelo completo en bfloat16.
- CPU: CTranslate2 permite inferencia en CPU con cuantizacion adicional (int8) generada por el usuario, aunque no se documenta en la model card; el rendimiento en CPU no esta medido en la informacion disponible.
- Opciones de despliegue: CTranslate2 (libreria nativa), servidor de traduccion de OpenNMT, y potencialmente integracion con transformers para el tokenizador. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Marco-MT-Algharb-ct2 | no disponible | no disponible | 12 | Apache 2.0 | CTranslate2 (bfloat16) |
| NLLB-200 (Meta) | 600M a 54B | 512 tokens | 200 | CC-BY-NC 4.0 | transformers, ct2 |
| M2M-100 (Meta) | 418M a 10B | 1024 tokens | 100 | MIT | transformers |
| Qwen3 base | variable | variable | multilingue | Apache 2.0 | safetensors |

Marco-MT-Algharb-ct2 se distingue por su licencia Apache 2.0 (frente a la restriccion no comercial de NLLB-200) y por incluir bhojpuri, idioma ausente en la mayoria de modelos de traduccion. La comparativa de rendimiento con NLLB o M2M-100 no esta disponible porque solo se publica BLEU/chrF en en-uk.

## Limitaciones y advertencias

- No se documentan sesgos conocidos ni evaluaciones de sesgo en la informacion disponible.
- Riesgo de alucinacion en traduccion: como todo modelo generativo, puede producir traducciones fluidas pero infieles, especialmente en pares de idiomas poco representados como bhojpuri.
- Cobertura limitada a 12 idiomas; no es un modelo multilingue universal como NLLB-200.
- La longitud de contexto no esta documentada, lo que dificulta planificar la traduccion de documentos largos sin fragmentacion.
- La cuantizacion bfloat16 del repositorio (29,5 GB) impide su despliegue en GPUs consumer de 24 GB sin cuantizacion adicional.
- La model card de la conversion remite a la del modelo original para terminos de uso y licencia; la licencia Apache 2.0 permite uso comercial, pero conviene verificar la model card de ATH-MaaS/Marco-MT-Algharb.
- Solo se evalua en un par de idiomas (en-uk) con 400 frases; el rendimiento en el resto de pares es desconocido.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/CTranslate2HQ/Marco-MT-Algharb-ct2
- Modelo base: https://huggingface.co/ATH-MaaS/Marco-MT-Algharb
- CTranslate2 (GitHub): https://github.com/OpenNMT/CTranslate2
- OpenNMT: https://opennmt.net
