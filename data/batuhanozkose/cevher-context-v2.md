# batuhanozkose/cevher-context-v2

## Resumen

Cevher Context v2 es un modelo de traduccion automatica ingles-turco (en→tr) basado en la arquitectura MarianMT (transformer encoder-decoder) con 236,9 millones de parametros, desarrollado por batuhanozkose. Se trata de un fine-tuning completo del modelo previo cevher-context (v1), entrenado especificamente para traduccion de corpus tecnicos y de preentrenamiento con preservacion de estructura y conciencia de contexto.

El modelo resuelve el problema de traducir documentos tecnicos multi-dominio manteniendo intacta la estructura del documento (tablas, listas, encabezados) y el contexto entre fragmentos. Incorpora 43 tokens especiales de contexto y centinelas para gestionar traduccion contextual, y se distribuye empaquetado con pesos PyTorch y un motor CTranslate2 INT8 de vocabulario separado que alcanza 41.274 tokens por segundo en GPU L40S.

Es relevante porque ofrece una alternativa ligera y de alta velocidad para pipelines de traduccion masiva de corpus, con licencia Apache 2.0 y un rendimiento declarado por el autor que mejora a su predecesor en todos los conjuntos de evaluacion retenidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MarianMT (transformer encoder-decoder) |
| Parametros totales | 236,9 millones (234.887.951 segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (CTranslate2); pesos PyTorch en safetensors |
| Idiomas soportados | ingles (en), turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch), CTranslate2 INT8 (directorio `ct2-int8/`) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer encoder-decoder de tipo MarianMT con 6 capas de encoder y 6 de decoder (`cevher-v2-6e6d`), seleccionada tras un bakeoff de tres profundidades de encoder bajo condiciones identicas. Se realizo un fine-tuning completo de los 236,9 millones de parametros durante 8.500 pasos sobre 1.835.201 ejemplos con 32.768 tokens por paso, con Stochastic Weight Averaging (SWA) sobre 5 checkpoints, regularizacion R-Drop con divergencia KL, una perdida anti-truncamiento en el token EOS y label smoothing de 0,10.

Los datos de entrenamiento se filtraron con Unbabel/wmt20-comet-qe-da: se puntuaron 1,2 millones de pares de WMT, MaCoCu y OPUS-100 y se descarto el 25% inferior (299.620 pares ruidosos, incluido el 44,2% de OPUS-100), quedando 900.380 pares humanos limpios. Ademas se anadieron 11.242 fragmentos contextuales multi-dominio de Nemotron (cc-hq, math-4plus, math-textbooks, wiki-rewrite, scientific-coding, rqa) y 3.000 frases destiladas de Qwen3-32B/14B-FP8. El modelo incorpora 43 tokens especiales de contexto y centinelas (etiquetas head, ctx, translate y M0..L7) y un vocabulario fuente bilingue que mantiene los subwords turcos en el encoder.

## Capacidades

- Traduccion automatica ingles-turco (en→tr) de alta velocidad.
- Traduccion con conciencia de contexto: gestion de fragmentos multi-dominio con tokens centinela para mantener coherencia entre segmentos.
- Preservacion de estructura documental: tablas, listas, encabezados y formato (estructura declarada del 99,79%-100% en los benchmarks).
- Traduccion de corpus tecnicos y de preentrenamiento (matematicas, codigo cientifico, textos wiki, preguntas-respuesta).
- Inferencia optimizada mediante CTranslate2 INT8 con vocabulario separado fuente/destino.
- Soporte de beam search (beam=2 en las evaluaciones declaradas).
- No dispone de tool calling, capacidades de agente, vision, audio ni modo de razonamiento.

## Casos de uso

- Traduccion masiva de corpus para preentrenamiento: el modelo procesa decenas de miles de tokens por segundo en GPU (41.274 tok/s en WMT17 sobre L40S) y mantiene la estructura de documentos tecnicos, lo que lo hace adecuado para traducir datasets completos de ingles a turco antes de entrenar modelos mayores.
- Localizacion de documentacion tecnica: con preservacion estructural del 99,79%-100%, puede traducir manuales, guias y documentacion con tablas y listas sin romper el formato.
- Traduccion de contenido web y subtitulos: los resultados en OPUS-100 (chrF++ 46,73, COMET-22 0,8254) y el throughput de 40.808 tok/s lo hacen viable para procesar grandes volumenes de texto web y subtitulos.
- Pipeline de traduccion en produccion con CTranslate2: el motor INT8 de 266,8 MB sin dependencia de PyTorch permite desplegar el modelo en servidores con CPU (860 tok/s declarados) o GPU modestas, reduciendo costes de infraestructura.
- Traduccion de textos cientificos y matematicos: el entrenamiento incluye dominios math-4plus, math-textbooks y scientific-coding con un recall numerico declarado del 98,7% de media, adecuado para contenido tecnico con cifras y formulas.
- Generacion de datos sinteticos bilingues: puede usarse para crear pares paralelos en turco a partir de corpus en ingles, alimentando entrenamientos posteriores o evaluaciones multilingues.
- Traduccion contextual de documentos largos: los 43 tokens especiales de contexto permiten traducir fragmentos encadenados manteniendo coherencia terminologica entre secciones.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en la model card, evaluados con CT2 INT8, beam=2, en NVIDIA L40S:

| Benchmark | Origen / Split | n | v1 chrF++ | v2 chrF++ | Δ chrF++ | v1 COMET-22 | v2 COMET-22 | Δ COMET-22 | Estructura | Recall numerico | Velocidad L40S |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| WMT24++ | Humano (news/web/social) | 930 | 48,19 | 48,28 | +0,09 | 0,7867 | 0,7922 | +0,0055 | 100,0% | 97,9% | 16.637 tok/s |
| WMT17 | Humano (news test) | 2.998 | 52,64 | 53,48 | +0,84 | 0,8675 | 0,8768 | +0,0093 | 99,97% | 98,8% | 41.274 tok/s |
| OPUS-100 | Humano (web/subtitles) | 1.890 | 45,96 | 46,73 | +0,77 | 0,8180 | 0,8254 | +0,0074 | 99,79% | 99,7% | 40.808 tok/s |
| Nemotron 6-Dom Docs | Documentos 6 dominios disjuntos | 24 | 49,63 | 50,11 | +0,48 | 0,7902 | 0,7909 | +0,0007 | 100,0% | 98,4% | 9.174 tok/s |
| Media 4 conjuntos | Todos los conjuntos retenidos | 5.842 | 49,11 | 49,65 | +0,55 | 0,8156 | 0,8213 | +0,0057 | — | 98,7% | 860 tok/s (CPU) |

Bakeoff de arquitectura declarado por el autor (3.000 pasos, 595k ejemplos, n=500 por conjunto):

| Candidato | Parametros / tamano CT2 | WMT24++ chrF++ / COMET | WMT17 chrF++ / COMET | OPUS-100 chrF++ / COMET | Media chrF++ / COMET | Velocidad L40S / CPU | Decision |
|---|---:|---:|---:|---:|---:|---:|---|
| cevher-v2-6e6d | 237M / 266,8 MB | 48,64 / 0,8050 | 49,23 / 0,8518 | 46,35 / 0,8223 | 48,07 / 0,8264 | 26,0k / 860 tok/s | Seleccionado (full-FT a 8,5k pasos) |
| cevher-v2-6e3d | 174M / 181,1 MB | 40,20 / 0,7028 | 41,39 / 0,7530 | 43,06 / 0,7963 | 41,55 / 0,7507 | 46,4k / 930 tok/s | Eliminado (-6,52 chrF++) |
| cevher-v2-6e2d | 161M / 169,0 MB | 36,26 / 0,6332 | 37,24 / 0,6961 | 40,58 / 0,7601 | 38,03 / 0,6965 | 56,0k / 1.145 tok/s | Eliminado (-10,04 chrF++) |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 236,9 millones de parametros en FP32 los pesos ocupan aproximadamente 0,95 GB, y en INT8 (CTranslate2) el paquete completo pesa 266,8 MB.
- GPU recomendadas: NVIDIA L40S (velocidades declaradas de 41.274 tok/s en WMT17 y 16.637 tok/s en WMT24++ con CT2 INT8, beam=2). No se han publicado mediciones en A100, H100 ni RTX 4090.
- GPU de consumo: por tamano (266,8 MB en INT8), cabe en cualquier GPU de consumo moderna con al menos 1-2 GB de VRAM libres, aunque no hay datos de rendimiento publicados en esas tarjetas.
- CPU: 860 tok/s declarados en modo CPU con CT2 INT8, lo que permite despliegue sin GPU.
- Opciones de despliegue: CTranslate2 (motor INT8 incluido en `ct2-int8/`) y PyTorch/transformers con los pesos safetensors del directorio raiz. No se mencionan integraciones con vLLM, Ollama ni TGI.
- Throughput: 41.274 tok/s en WMT17 y 40.808 tok/s en OPUS-100 sobre L40S; 9.174 tok/s en documentos de 6 dominios; 860 tok/s en CPU.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparativas con otros modelos de traduccion en→tr (por ejemplo, modelos MarianMT de Helsinki-NLP, NLLB o M2M-100). Los unicos datos comparativos son frente a la version anterior del propio modelo (cevher-context v1), con mejoras de +0,55 chrF++ y +0,0057 COMET-22 de media en los cuatro conjuntos retenidos.

| Modelo | Parametros | Contexto | chrF++ medio (4 conjuntos) | COMET-22 medio | Licencia |
|---|---:|---|---:|---:|---|
| cevher-context-v2 | 236,9M | no disponible | 49,65 | 0,8213 | Apache 2.0 |
| cevher-context (v1) | no disponible | no disponible | 49,11 | 0,8156 | Apache 2.0 |
| MarianMT / NLLB / M2M-100 | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta la direccion ingles→turco; no se declara soporte para turco→ingles ni otros pares.
- Los resultados de benchmarks son declarados por el autor y estan marcados como no verificados (`verified: false`); no han sido reproducidos de forma independiente.
- El conjunto de evaluacion Nemotron 6-Dom Docs tiene solo 24 documentos, por lo que sus metricas tienen alta varianza.
- El modelo esta disenado para traduccion de corpus tecnicos y de preentrenamiento; su comportamiento en dominios conversacionales o literarios no esta documentado.
- No se dispone de informacion sobre sesgos, tasas de alucinacion ni comportamiento con entradas fuera de dominio.
- La longitud maxima de contexto no esta especificada en la informacion disponible, lo que limita la planificacion de documentos muy largos.
- El modelo requiere SentencePiece y los vocabularios separados (`source.spm`, `target.spm`, `source_vocabulary.json`, `target_vocabulary.json`) para el motor CTranslate2; un uso incorrecto de los vocabularios puede degradar la calidad.
- Aunque la licencia Apache 2.0 permite uso comercial, el modelo se basa en datos filtrados de WMT, MaCoCu, OPUS-100 y Nemotron, cuyas condiciones de uso deben revisarse antes de un despliegue comercial.
- El modelo tiene 0 descargas y 1 like en el Hub en el momento de la consulta, lo que indica una adopcion muy limitada y poca validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/batuhanozkose/cevher-context-v2
- Modelo base (v1): https://huggingface.co/batuhanozkose/cevher-context
- Modelo de evaluacion COMET-QE citado: Unbabel/wmt20-comet-qe-da (https://huggingface.co/Unbabel/wmt20-comet-qe-da)
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales del modelo.
