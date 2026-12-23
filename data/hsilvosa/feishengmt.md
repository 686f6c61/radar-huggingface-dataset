# hsilvosa/feishengmt

## Resumen

feishengmt v2.5 es un modelo de traduccion automatica especializado en ficcion china de los generos wuxia, xianxia y novelas web, desarrollado por el usuario hsilvosa como un ajuste fino (finetune) del modelo tencent/Hy-MT2-1.8B. Se trata de un transformer denso de 32 capas y 1.791 millones de parametros en precision bf16, disenado para traducir texto chino a 12 idiomas de destino, con el ingles como idioma principal y 11 idiomas secundarios completamente localizados mediante un glosario terminologico de 175 entradas por idioma.

El modelo resuelve un problema muy concreto: la traduccion de novelas web chinas, un dominio con terminologia recurrente (cultivacion, artes marciales, unidades de tiempo tradicionales como 时辰 o 一炷香) que los modelos genericos traducen de forma inconsistente. La version v2.5 amplia la cobertura a aleman, ruso, tailandes, arabe y vietnamita, incorpora destilacion multi-profesor con Index-Translate-9B y Gemma-3-27B, y se distribuye con un pipeline Python completo que gestiona ventanas de hasta 400 caracteres chinos, inyeccion de glosario y validacion de paridad de parrafos.

La relevancia actual radica en que ofrece una alternativa ligera (1.8B parametros, licencia Apache-2.0) para un caso de uso de alto volumen como es la traduccion de ficcion serializada, con variantes GGUF y ONNX para despliegue en escritorio y navegador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, 32 capas (hunyuan_v1_dense) |
| Parametros totales | 1.791.080.448 (1.79B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (la pipeline empaqueta ventanas de hasta 400 caracteres chinos; la variante ONNX menciona RoPE 8k) |
| Tipos de cuantizacion | bf16 (repo principal); GGUF IQ4_XS, Q4_K_S, Q4_K_M; ONNX q4f16 (WebGPU) |
| Idiomas soportados | 12 idiomas de destino: en, es, fr, pt, id, ja, ko, de, ru, th, ar, vi (origen: chino) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers), GGUF (llama.cpp), ONNX (transformers.js) |

## Arquitectura y entrenamiento

El modelo parte de tencent/Hy-MT2-1.8B, un transformer denso de 32 capas con pesos fusionados (merged weights), y se ajusta mediante DPO (Direct Preference Optimization) sobre datos de traduccion de ficcion china. La version v2.5 incorpora destilacion multi-profesor bilingue usando Index-Translate-9B y Gemma-3-27B, con ranking de calidad mediante google/metricx-24-hybrid-xl-v2p6. El entrenamiento cubre 12 idiomas de destino y un glosario terminologico v2 de 175 entradas localizadas en los 11 idiomas secundarios, incluyendo reglas para unidades de tiempo culturales chinas (时辰, 一炷香, 一盏茶, 一刻钟).

La innovacion tecnica principal no reside en la arquitectura sino en el ecosistema que la acompana: un pipeline Python incluido en el repositorio que empaqueta parrafos completos en ventanas de hasta 400 caracteres chinos, inyecta entradas de glosario con coincidencia de spans no solapados, aplica presets de convencion (core, ri, martial, pinyin) y valida la paridad de parrafos y comillas. Existe tambien un hermano podado de 1.2B (24 capas) con pruning balanceado en 12 idiomas y destilacion de logits de vocabulario completo desde el modelo de 1.8B.

## Capacidades

- Traduccion chino a 12 idiomas: ingles (principal), espanol, frances, portugues, indonesio, japones, coreano, aleman, ruso, tailandes, arabe y vietnamita.
- Traduccion de ficcion wuxia, xianxia y novelas web con terminologia especializada mediante glosario integrado.
- Gestion de glosario personalizable por novela mediante archivos JSON de overrides.
- Traduccion de texto clasico chino (chino tradicional OOD) con calidad medida en benchmarks.
- Procesamiento por ventanas de hasta 400 caracteres chinos con validacion de paridad de parrafos.
- Adherencia de idioma del 99,9% y cero caracteres CJK residuales en las ventanas evaluadas.
- No se menciona soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Traduccion de novelas web chinas a ingles: el modelo esta disenado especificamente para capitulos de novelas web, con un pipeline que empaqueta parrafos y aplica glosario para mantener consistencia terminologica entre capitulos.
- Localizacion a 11 idiomas secundarios: la cobertura de 12 idiomas con glosario localizado permite traducir la misma obra a espanol, frances, portugues, aleman, ruso, etc., manteniendo terminos culturales coherentes en cada idioma.
- Traduccion de ficcion wuxia y xianxia con terminologia especializada: el glosario v2 de 175 entradas y las reglas de unidades de tiempo chinas (时辰, 一炷香) resuelven la inconsistencia tipica de modelos genericos en este dominio.
- Despliegue en navegador: la variante ONNX q4f16 (932,8 MB) permite traduccion en el cliente via transformers.js y WebGPU, util para lectores que quieren traducir capitulos sin enviar texto a servidores externos.
- Traduccion en escritorio o CLI: las variantes GGUF (970 MB - 1,13 GB) permiten ejecutar el modelo con llama.cpp en equipos sin GPU dedicada, con cuantizacion imatrix de 12 idiomas.
- Procesamiento por lotes de bibliotecas de novelas: el pipeline CLI acepta archivos de capitulos y produce traducciones con validacion de paridad de parrafos, adecuado para editoriales o plataformas que traducen volumen alto.
- Traduccion de texto clasico chino: el modelo mantiene calidad en chino tradicional OOD (QE -32,55), util para textos historicos o literarios fuera del dominio de entrenamiento.

## Benchmarks y rendimiento

Resultados de la version v2.5 en bf16, ejecucion greedy unica:

| Sistema | Parametros | Unseen (n=120) chrF / BLEU / COMET | External BWB (n=263) COMET | In-Domain (n=180) COMET | OOD Classical QE (n=22) | Runaway % (H/B/O) | CJK chars |
|---|---:|---|---:|---:|---:|---|---:|
| feishengmt v2.5 (1.8B) | 1.79B | 48,08 / 17,12 / 78,61 | 81,62 | 77,80 | -32,55 | 0,0 / 0,38 / 0,0 | 0 |
| feishengmt v2.5 (1.2B) | 1,18B | 47,88 / 16,42 / 77,97 | 81,09 | 77,39 | -37,62 | 0,0 / 0,76 / 0,56 | 0 |
| feishengmt v2.0 (1.8B) | 1.79B | 48,32 / 18,08 / 78,43 | 81,48 | 77,76 | -35,48 | 0,0 / 0,38 / 0,0 | 0 |

Resultados multilingues (Multilang Eval v2, 1.100 items no vistos, MetricX-24, menor es mejor):

| Metrica | v2.0 | v2.5 |
|---|---:|---:|
| Multilang Eval v2 MetricX-24 | 6,689 | 6,334 |
| Index-Translate-2B (idiomas secundarios originales) | 6,300 | 6,069 (6/6) |
| Aleman MetricX-24 | 4,34 (Index-Translate-2B) | 4,28 |
| COMET-QE20 global | -11,10 | -10,02 |
| Adherencia de idioma | 96,6% | 99,9% |
| Fugas CJK | 107 | 0 |

## Requisitos de hardware

- VRAM para inferencia en bf16: aproximadamente 3,6 GB de pesos mas overhead de activaciones; cabe en GPUs consumer de 8 GB o superiores.
- Variante GGUF Q4_K_M: 970 MB - 1,13 GB, ejecutable en CPU con llama.cpp y en GPUs consumer de 4 GB o superiores.
- Variante ONNX q4f16: 932,8 MB, disenada para WebGPU en navegador.
- Variante podada 1.2B: 2,36 GB en bf16; 643 - 765 MB en GGUF.
- GPUs recomendadas: cualquier GPU consumer moderna (RTX 3060 8 GB o superior) para bf16; A100/H100 no son necesarias dado el tamano del modelo.
- Opciones de despliegue: transformers (backend hf_backend incluido en el pipeline), llama.cpp (GGUF), transformers.js (ONNX/WebGPU), vLLM y TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| feishengmt v2.5 (1.8B) | 1.79B | No disponible (ventanas de 400 chars en pipeline) | COMET 78,61 unseen EN; MetricX-24 6,334 multilengua | Apache-2.0 | HF: bf16, GGUF, ONNX |
| feishengmt v2.5 (1.2B) | 1,18B | No disponible | COMET 77,97 unseen EN; MetricX-24 similar | Apache-2.0 | HF: bf16, GGUF, ONNX |
| tencent/Hy-MT2-1.8B (modelo base) | 1.79B | No disponible | No disponible en la informacion | Apache-2.0 | HF |
| Index-Translate-2B | No disponible | No disponible | MetricX-24 6,300 (secundarios originales); 4,34 aleman | No disponible | No disponible |

## Limitaciones y advertencias

- Modelo especializado en traduccion de ficcion china; su rendimiento fuera de ese dominio (texto tecnico, legal, conversacional) no esta evaluado.
- El modelo base es tencent/Hy-MT2-1.8B y esta version modificada no cuenta con el respaldo de Tencent, segun indica la propia model card.
- La longitud de contexto efectiva no esta documentada; la pipeline recomienda ventanas de hasta 400 caracteres chinos, lo que puede fragmentar traducciones de parrafos muy largos.
- La evaluacion se realizo con ejecucion greedy unica; no hay datos de robustez con sampling o temperaturas variables.
- Existe riesgo de alucinacion y de deriva terminologica fuera de las 175 entradas del glosario; se recomienda usar el pipeline con glosario y overrides por novela.
- La adherencia de idioma es del 99,9% en las ventanas evaluadas, pero no hay garantia en entradas atipicas o muy cortas.
- Aunque la licencia es Apache-2.0, el uso comercial debe verificar las obligaciones de atribucion y las condiciones del modelo base.
- Las variantes cuantizadas (GGUF, ONNX) pueden degradar la calidad respecto a bf16; no se publican metricas especificas por cuantizacion.

## Enlaces

- Hugging Face (repo principal): https://huggingface.co/hsilvosa/feishengmt
- Modelo base: https://huggingface.co/tencent/Hy-MT2-1.8B
- Variante GGUF: https://huggingface.co/hsilvosa/feishengmt-GGUF
- Variante ONNX: https://huggingface.co/hsilvosa/feishengmt-ONNX
- Hermano 1.2B: https://huggingface.co/hsilvosa/feishengmt-v2-1.2B
- Hermano 1.2B GGUF: https://huggingface.co/hsilvosa/feishengmt-v2-1.2B-GGUF
- Hermano 1.2B ONNX: https://huggingface.co/hsilvosa/feishengmt-v2-1.2B-ONNX
- Paper referenciado (arXiv): arxiv:2605.22064 (segun tags del Hub; no verificado)
