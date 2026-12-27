# madmurdok/g-mesh-reranker-l6-qat

## Resumen

g-mesh-reranker-l6-qat es un cross-encoder de 6 capas derivado de `cross-encoder/ms-marco-MiniLM-L6-v2`, publicado por el autor madmurdok como un export ONNX cuantizado a uint8. Su funcion es reordenar los resultados de busqueda de codigo dentro de g-mesh, una herramienta de indexado de codigo: recibe una consulta y un fragmento de codigo (firma de funcion y lineas de contexto) y devuelve un unico logit de relevancia. El modelo se distribuye con el tokenizador incluido y se verifica por sha256.

La relevancia tecnica del artefacto esta en su metodo de obtencion: los pesos del modelo base se ajustaron mediante destilacion de puntuaciones desde un teacher mayor (`Alibaba-NLP/gte-reranker-modernbert-base`) sobre pares de busqueda de codigo, con entrenamiento consciente de cuantizacion (QAT), y despues se exportaron a ONNX y se cuantizaron a uint8. El resultado es un fichero de 23,17 MB con entradas `input_ids`, `attention_mask` y `token_type_ids` y salida `logits`.

Se trata de un modelo muy especializado, de uso principal en ingles y orientado exclusivamente al reordenamiento de candidatos de busqueda de codigo en cuatro lenguajes (Go, Python, Rust y TypeScript). No hay informacion de parametros totales explicitos, pero el modelo base MiniLM-L6 corresponde a la arquitectura BERT de 6 capas con dimension oculta 384.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT, cross-encoder de 6 capas (MiniLM-L6), dimension oculta 384 |
| Parametros totales | no disponible (el export uint8 ocupa 23.172.943 bytes) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible explicitamente; heredada del base MiniLM-L6 v2 (habitualmente 512 tokens) |
| Tipos de cuantizacion | uint8 (modelo QAT cuantizado, export ONNX) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (model_quint8.onnx), tokenizer.json y config.json |

## Arquitectura y entrenamiento

Arquitectura cross-encoder basada en MiniLM-L6, derivada de `microsoft/MiniLM-L12-H384-uncased` a traves de `cross-encoder/ms-marco-MiniLM-L6-v2`. Toma una pareja (consulta, fragmento de codigo) concatenada con los `token_type_ids` habituales y produce un logit unico. Las entradas de ONNX son `input_ids`, `attention_mask` y `token_type_ids`; la salida es `logits`. El tokenizador y el `config.json` se mantienen sin cambios respecto al modelo base.

El entrenamiento consistio en ajuste por destilacion de puntuaciones desde `Alibaba-NLP/gte-reranker-modernbert-base` (usado solo como teacher, sin incluir sus pesos) sobre pares de busqueda de codigo, seguido de entrenamiento consciente de cuantizacion (QAT) y export a ONNX cuantizado a uint8. Los datos de codigo provienen de ventanas de funciones con contexto de 23 repositorios open source bajo MIT, Apache-2.0 o BSD en Go, Python, Rust y TypeScript. Las consultas y etiquetas de relevancia son sinteticas, generadas por LLM en estilo lenguaje natural e identificador, con juicio de relevancia automatico. No se redistribuye ningun dato de entrenamiento.

## Capacidades

- Reordenamiento (reranking) de candidatos de busqueda de codigo mediante un logit de relevancia.
- Puntuacion conjunta de consulta y fragmento de codigo en arquitectura cross-encoder (no bi-encoder).
- Manejo de consultas en lenguaje natural e identificador (nombre de funcion, variable, etc.).
- Soporte de codigo en Go, Python, Rust y TypeScript en el dataset de entrenamiento.
- Export ONNX listo para inferencia con onnxruntime y compatibilidad con el formato `tokenizer.json`.
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- No es un modelo generativo: no produce texto, solo un score.

## Casos de uso

- Reordenamiento de resultados de busqueda dentro de g-mesh: dado un top de candidatos recuperados por un modelo de embeddings, el cross-encoder reordena y mejora recall@10 y MRR, tal como se refleja en su evaluacion (ver seccion de benchmarks).
- Busqueda semantica sobre indice de codigo propio: en pipelines donde primero se recupera un top-K por similitud coseno de embeddings y despues se refina con un reranker ligero, este modelo aporta una segunda fase de ordenacion con coste muy bajo (23 MB en uint8).
- Integracion en herramientas de IDE o editores para localizar funciones: los logits pueden combinarse con la similitud de embeddings (`logit + beta * cosine`) y exponerse como lista ordenada de coincidencias.
- Indexacion de documentacion tecnica en ingles: a pesar de no estar evaluado para ranking general de pasajes, su naturaleza cross-encoder en ingles permite probarlo en busquedas de documentacion en un contexto controlado, con las precauciones de la seccion de limitaciones.
- Clasificacion ligera de relevancia en pipelines de QA sobre codigo: usar el logit como umbral para filtrar candidatos irrelevantes antes de un paso mas costoso.
- Despliegue en entornos con computo limitado: al ser un modelo uint8 de 23 MB en ONNX, se puede ejecutar en CPU con onnxruntime dentro de servicios de busqueda o en un contenedor ligero.

## Benchmarks y rendimiento

Evaluacion publicada en la model card sobre el split held-out de g-mesh eval v2, con consultas en lenguaje natural (NL) e identificador (name) sobre los cuatro lenguajes. El logit del reranker se combina con el coseno de embedding como `logit + beta * cosine`, con beta ajustado en un split separado.

| Reranker | NL recall@10 | NL MRR | name recall@10 | name MRR |
|---|---|---|---|---|
| ms-marco-MiniLM-L6-v2 (beta 40) | 67.50 | 46.33 | 96.47 | 87.55 |
| **este modelo** (beta 5) | **71.99** | **52.79** | 95.67 | **89.94** |

## Requisitos de hardware

- Tamaño del artefacto: 23,17 MB (uint8 ONNX), lo que permite ejecucion en CPU sin GPU dedicada.
- VRAM estimada para inferencia en GPU: no disponible, pero por el tamaño del modelo es previsiblemente inferior a 1 GB; el modelo cabe con holgura en cualquier GPU consumer (RTX 3050, RTX 4060, RTX 4090, etc.).
- GPU recomendadas: no especificadas; al ser un modelo pequeno, cualquier GPU con soporte ONNX Runtime (o incluso CPU) es suficiente.
- Opciones de despliegue: onnxruntime (verificado por el autor con el ejemplo en Python de la model card), integracion en Python con `tokenizers` + `onnxruntime`. No hay datos sobre vLLM, llama.cpp, Ollama o TGI para este export ONNX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros / tamaño | Contexto | Evaluacion en codigo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| g-mesh-reranker-l6-qat | L6 MiniLM, 23,17 MB en uint8 | no disponible | NL recall@10 71.99; name MRR 89.94 (eval v2 g-mesh) | Apache-2.0 (con herencia de MS MARCO no comercial) | ONNX en HF |
| cross-encoder/ms-marco-MiniLM-L6-v2 | L6 MiniLM (base) | no disponible | NL recall@10 67.50; name recall@10 96.47 (mismo eval) | Apache-2.0 | HF |
| Alibaba-NLP/gte-reranker-modernbert-base | no disponible | no disponible | teacher, no evaluado en el split de g-mesh | Apache-2.0 | HF |

## Limitaciones y advertencias

- El propio autor indica que el modelo es un cross-encoder pequeno en ingles y no esta evaluado para ranking general de pasajes ni para idiomas distintos del ingles.
- Su uso previsto es exclusivamente el reordenamiento de candidatos en g-mesh; extrapolarlo a otras tareas de ranking conlleva riesgo.
- La evaluacion se realizo en un split propio (g-mesh eval v2) con consultas y etiquetas sinteticas generadas por LLM, no en benchmarks estandar publicos.
- Herencia de MS MARCO: el modelo base se entreno con MS MARCO, cuyos datasets se publican "for non-commercial research purposes only"; esa procedencia se hereda en todos los fine-tunes, incluido este, aunque la licencia declarada del repositorio sea Apache-2.0. Es un punto importante para uso comercial en produccion.
- Riesgo de alucinacion minimo en sentido clasico (no es generativo), pero si puede asignar puntuaciones altas a fragmentos irrelevantes fuera del dominio de codigo entrenado.
- El codigo de entrenamiento cubre solo Go, Python, Rust y TypeScript; la calidad en otros lenguajes no esta garantizada.
- La salida es un logit que requiere calibracion/blending con la similitud de embeddings (beta = 5 en el caso evaluado) para obtener un ranking efectivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/madmurdok/g-mesh-reranker-l6-qat
- Repositorio g-mesh: https://github.com/madmurdok/g-mesh
- Modelo base: https://huggingface.co/cross-encoder/ms-marco-MiniLM-L6-v2
- Teacher usado para destilacion: https://huggingface.co/Alibaba-NLP/gte-reranker-modernbert-base
