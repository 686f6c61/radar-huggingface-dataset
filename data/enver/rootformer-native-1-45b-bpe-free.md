# enver/rootformer-native-1.45b-bpe-free

## Resumen

Rootformer-Native-1.45B es un modelo de lenguaje para arabe clasico desarrollado por el usuario enver, publicado en Hugging Face con licencia Apache 2.0. Su rasgo diferencial es que elimina por completo la tokenizacion BPE y la sustituye por un flujo de eventos morfemicos sin perdida (Codec v2.2): radicales de raiz, patron morfologico (wazn), prefijos, sufijos y bytes de escape. El modelo se construye sobre un backbone de 28 capas de estilo Qwen3 con 1.45B parametros.

La release incluye dos checkpoints auditados: `v7b`, checkpoint principal por defecto (base BPE-free con pulido de QA y sharh), y `v8a`, checkpoint de investigacion que anade seis modulos de sarf/ialal de gramatica clasica (+123,230 parametros, +0.0085%) entrenados con warm-start de 3,500 pasos. Ademas se distribuye `ihalah_scholar/`, un verificador deterministico de citas del Coran (6,236 ayat) y de 70 obras del turath clasico (322,076 parrafos, 10,024 raices de diccionario).

Es relevante para investigadores interesados en tokenizacion morfologica sin BPE aplicada a arabe clasico, y para quienes necesitan grounding verificable en citas religiosas o clasicas. La model card documenta explicitamente sus limitaciones, incluida la incompatibilidad con vLLM y la tendencia a alucinar citas a escala de 1.45B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 28 capas estilo Qwen3 con flujo de eventos morfemicos (Codec v2.2), sin BPE |
| Parametros totales | 1.45B (v7b); v8a anade 123,230 parametros (+0.0085%) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (existen splits de evaluacion `test_long512`, que sugieren 512 eventos como referencia de evaluacion, no confirmado como contexto maximo) |
| Tipos de cuantizacion | no disponible (los pesos publicados estan en bf16) |
| Idiomas soportados | arabe (ar), con enfasis en arabe clasico |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16); libreria `custom` |

## Arquitectura y entrenamiento

El modelo reemplaza la tokenizacion subword por un flujo de eventos morfemicos sin perdida: cada unidad incluye radicales de la raiz (C1..Ck), patron morfologico (wazn), prefijo, sufijo y bytes de escape. El backbone es un transformer de 28 capas de estilo Qwen3 de 1.47B parametros aproximados. El checkpoint `v8a` incorpora seis modulos de sarf/ialal de gramatica clasica y una matriz `W_compat` (compat_scale 1.231, frob 1.104) que aprendio automaticamente combinaciones de raices debiles: pesos negativos para combinaciones prohibidas como `is_ajwaf_y × ya_before_L = -0.287` o `is_salim × weak_elision = -0.277`, y positivos para patrones clasicos como `is_salim × has_F = +0.275`.

Los datos de entrenamiento concretos (numero de tokens, composicion del dataset) no se detallan en la informacion proporcionada. Se menciona que el checkpoint `v7b` incluye pulido de QA y sharh, y que `v8a` se entreno con warm-start de 3,500 pasos. No se indica si hubo RLHF o DPO. La release se acompana de estudios de ablacion pre-registrados y resultados negativos publicados en el dataset `enver/rootformer-native-ablation-benchmarks`.

## Capacidades

- Generacion de texto en arabe clasico con representacion morfemica sin BPE.
- Razonamiento gramatical y morfologico: sarf (morfologia) e ialal (morfofonologia de raices debiles), evaluado en tareas de raices no vistas (B4b, B4a) y en tareas de nahw (nahw48: 40/48).
- Generacion de texto de estilo clasico y sharh (comentario de texto).
- Verificacion determinista de citas del Coran y del turath clasico mediante la herramienta `ihalah_scholar/` incluida en el repo.
- Capacidad de grounding de citas: deteccion automatica de versiculos fabricados.
- No se documenta soporte de tool calling, function calling, modo agente ni capacidades de vision o audio.

## Casos de uso

- Investigacion en tokenizacion morfologica: el modelo permite a研究者 comparar modelos BPE-free frente a modelos subword en arabe clasico usando los splits congelados (`val_mix`, `test_big`, `test_msa`, `test_long512`).
- Verificacion de citas religiosas: cualquier pipeline que genere texto del Coran puede pasar la salida por `ihalah_scholar/` para detectar versiculos alucinados antes de mostrarlos al usuario.
- Analisis morfologico y gramatical asistido: las sondas documentadas (nahw48, b4a_big, ptr) permiten usarlo como componente de analisis de raices y patrones sobre prosa clasica.
- Estudio de emergencia de leyes gramaticales: la matriz `W_compat` documentada publicamente sirve como objeto de estudio para mecánica interpretabilista en modelos pequenos.
- Generacion de comentarios clasicos (sharh) como herramienta de investigacion filologica, siempre con revision humana.
- Procesamiento de texto del turath clasico en pipelines de anotacion donde la fidelidad morfemica sin perdida es preferible a la tokenizacion subword.
- Linea base reproducible en estudios de alp acion: los splits congelados, el codigo de bootstrap apareado (B=4,000) y los SHA-256 publicados facilitan la replicacion.

## Benchmarks y rendimiento

La model card proporciona resultados de BPB en splits congelados, comparando `v7b` y `v8a` con bootstrap apareado (B=4,000). No se reportan benchmarks estandar tipo MMLU, HumanEval o GSM8K.

| Split congelado | v7b BPB | v8a BPB | Delta (v8a - v7b) | p-valor apareado (B=4000) |
|---|---:|---:|---:|---:|
| val_mix | 0.8911 | 0.8888 | -0.00231 | 0.00025 |
| test_big | 0.9879 | 0.9852 | -0.00252 | 0.00025 |
| test_p0 | 0.9896 | 0.9897 | +0.00010 | 0.814 (nulo) |
| test_w4 | 1.0190 | 1.0168 | -0.00202 | 0.00025 |
| test_msa | 0.8415 | 0.8404 | -0.00150 | 0.00025 |
| test_long512 | 0.9115 | 0.9087 | -0.00287 | 0.00025 |

Otras metricas reportadas por la model card:

- Morfologia de raices no vistas (B4b, 120 raices en cuarentena, wad3_zero_leak = 0.0): `B4b orig` CE baja de 5.8375 a 5.8147; `B4b exp` CE baja de 5.8774 a 5.8328.
- Sondas diagnosticas: `b4a_big` sube de 48.24% a 49.90%; `b4a_exp (n=220)` baja de 40.00% a 37.27% (pero CE mejora de 1.0019 a 0.9886); `ptr_big` de 0.5142 a 0.5201; `ptr_l512` de 0.4283 a 0.4334; `nahw48` 40/48; `sk05` 17/18.
- Desglose por componente: `morph_frame` mejora en 6/6 splits, `radicals` en 5/6 splits, `mode` empeora ligeramente en 4/6.

## Requisitos de hardware

- VRAM estimada en bf16: ~2.9 GB de pesos (1.45B × 2 bytes) mas overhead de activaciones; la model card no detalla la VRAM total observada.
- Velocidad observada por el autor: 225.7-258.2 B/s (26.7-31.6 eventos morfemicos/s) en RTX A5000 con decodificacion PyTorch eager.
- GPUs recomendadas: no se especifican; RTX A5000 es la referencia medida. Por tamano, cabria en GPUs consumer con al menos 4-6 GB de VRAM, pero no hay datos publicados de pruebas en consumer.
- Opciones de despliegue: PyTorch (libreria `custom`); no es compatible out-of-the-box con vLLM por usar eventos morfemicos estructurados en lugar de IDs BPE. No se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: 26.7-31.6 eventos morfemicos por segundo en RTX A5000 (decodificacion eager).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tokenizacion | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Rootformer-Native-1.45B | 1.45B | no disponible | Morfemica, sin BPE | Apache 2.0 | Hugging Face (enver) |
| enver/rootformer-v17.12-muhaqqiq-musaddiq | 27B (segun nombre) | no disponible | Morfemica Rootformer | no disponible | Hugging Face (enver) |
| enver/rootformer-omni-v25-arabic-code-27b | 27B (segun nombre) | no disponible | Morfemica Rootformer | no disponible | Hugging Face (enver) |

No se han identificado en la informacion disponibles otros modelos comparables de arabe clasico con tokenizacion morfemica sin BPE que permitan una comparacion cuantitativa directa. Los dos modelos 27B del mismo autor son la referencia natural en la misma familia, pero se ofrecen como companion y superan ampliamente el tamano del 1.45B.

## Limitaciones y advertencias

- Alucinacion de hechos y de citas del Coran a escala 1.45B: el autor documenta explicitamente casos donde `v8a` fabrico citas de [Al-Baqara: 286]; nunca usarlo sin `ihalah_scholar/` para citas religiosas o factuales.
- Incompatibilidad con vLLM: la representacion por eventos morfemicos no encaja en el pipeline estandar de vLLM, lo que limita el despliegue en produccion a servidores propios adaptados.
- `v7b` es el checkpoint por defecto: `v8a` no llego a los umbrales agresivos de promocion (B4b <= -0.20) y no tuvo control sin v8 en el mismo pod; el autor recomienda conservar ambos.
- `mode` regresa ligeramente en 4/6 splits; no todas las cabezas del diseno mejoran.
- La columna 6 de `W_compat` (`is_quad`) duplica `has_L2` en v8.0, bug documentado pendiente de limpieza en v8.0b.
- Idioma: solo arabe, con enfasis en arabe clasico; no hay datos de capacidades multilingues.
- Capacidad de razonamiento ver: las metricas reportadas son de BPB y sondas especificas de morfologia/gramatica, no de benchmarks generales.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar el texto de licencia completo publicado en el repo.
- Escala 1.47B: las capacidades generales de razonamiento y mundo son las propias de un modelo de ese tamano, con los riesgos tipicos de alucinacion y cobertura limitada de dominio.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/enver/rootformer-native-1.45b-bpe-free
- Dataset de ablaciones y benchmarks: https://huggingface.co/datasets/enver/rootformer-native-ablation-benchmarks
- Checkpoint companion 27B muhaqqiq-musaddiq: https://huggingface.co/enver/rootformer-v17.12-muhaqqiq-musaddiq
- Checkpoint companion 27B omni arabic-code: https://huggingface.co/enver/rootformer-omni-v25-arabic-code-27b
- Resultados de busqueda web: no se han encontrado enlaces relevantes sobre el modelo; los resultados devueltos (Wikipedia de Enver Pasha, Enver Hoxha, enver.com, parents.fr) no guardan relacion con el modelo.
