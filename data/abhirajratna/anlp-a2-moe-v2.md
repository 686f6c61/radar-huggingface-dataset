# abhirajratna/anlp-a2-moe-v2

## Resumen

anlp-a2-moe-v2 es un modelo de traduccion automatica decoder-only entrenado desde cero por el usuario abhirajratna (autor individual, sin organizacion detras) como parte de una asignacion academica de la asignatura ANLP. Resuelve un problema acotado: la traduccion de vietnamita a ingles y de japones a ingles, con un vocabulario BPE compartido entre los tres idiomas. Es relevante no por su rendimiento absoluto, sino como ejemplo didactico de comparacion de capas feed-forward en un transformer pequeno: es una de cinco variantes que solo difieren en dicha capa.

La arquitectura es un transformer decoder-only de 8 capas, d_model 512 y 8 cabezas de atencion, con una capa feed-forward de tipo mixture-of-experts de 4 expertos enrutados (top-1) y anchura oculta de 512 por experto. Tiene 33,6 millones de parametros totales y 21,0 millones activos por token. El contexto maximo no esta documentado en la informacion disponible.

El modelo se entreno con 114,3 millones de tokens (sin contar padding) durante 3 epocas y 9.933 pasos, sobre el dataset belumind/en-vi-ja-curated-500k-triplets. En el split de test alcanza BLEU de 42,82 en vi→en y 33,19 en ja→en. Es un artefacto de investigacion con 12 descargas, sin licencia declarada, y no esta pensado para uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con FFN de tipo mixture-of-experts (4 expertos enrutados, top-1) |
| Parametros totales | 33.579.520 |
| Parametros activos | 20.996.608 por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | vietnamita (vi), japones (ja), ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 0,1 GB, incluye codigo en `code/part1/` y `tokenizer.json`) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 8 capas con d_model 512 y 8 cabezas de atencion. La innovacion respecto a un transformer estandar esta en la capa feed-forward: en lugar de una FFN densa, usa un mixture-of-experts con 4 expertos enrutados, seleccion top-1 y anchura oculta de 512 por experto. El router se mantiene en float32, un detalle habitual para estabilizar el enrutamiento en modelos MoE pequenos. El vocabulario es de 16.384 tokens con BPE a nivel de byte, compartido entre los tres idiomas.

El entrenamiento cubre 114.291.660 tokens no-pad en 3 epocas (9.933 pasos) con un learning rate maximo de 0,001. El dataset es belumind/en-vi-ja-curated-500k-triplets, con 24.792 tripletas (49.584 traducciones) reservadas para test. No se documenta en la informacion disponible si hubo RLHF, DPO ni ninguna fase de alineacion posterior; por el caracter academico del proyecto, es probable que el entrenamiento sea puramente de modelado de lenguaje sobre pares de traduccion, pero esto no se confirma. El formato de entrada es `<|vi|> origen <|en|>` (o `<|ja|> ...`), y el modelo continua generando la traduccion al ingles hasta `<|eos|>`.

## Capacidades

- Traduccion vietnamita → ingles y japones → ingles en un unico modelo con vocabulario compartido.
- Generacion autoregresiva de texto condicionada por tokens de idioma especiales (`<|vi|>`, `<|ja|>`, `<|en|>`).
- Manejo de texto en tres idiomas a nivel de tokenizacion (BPE de byte), incluido japones sin segmentacion previa.
- Capacidad de comparacion arquitectonica: al ser una de cinco variantes que solo cambian la FFN, permite aislar el efecto del MoE frente a alternativas densas.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- Capacidades multilingues limitadas estrictamente a vi, ja y en; no hay evidencia de generalizacion a otros idiomas.

## Casos de uso

- Evaluacion academica de arquitecturas MoE: el modelo sirve para comparar, con el mismo presupuesto de entrenamiento y datos, el rendimiento de una FFN MoE top-1 frente a las otras cuatro variantes del proyecto, midiendo BLEU y perplejidad por direccion de traduccion.
- Prototipado de pipelines de traduccion vi→en en entornos con recursos muy limitados: con 21 millones de parametros activos y un repo de 0,1 GB, cabe en cualquier GPU consumer e incluso en CPU para lotes pequenos.
- Generacion de subtitulos o documentacion tecnica de vietnamita a ingles en proyectos internos sin requisitos de calidad de produccion, como paso previo a una revision humana.
- Traduccion de contenido japones a ingles en volumen bajo dentro de un flujo de investigacion, usando el formato de prompt con tokens de idioma para forzar la direccion.
- Baseline para experimentos de destilacion o poda: su tamano reducido y su naturaleza MoE lo hacen util como punto de partida para estudiar el enrutamiento de expertos en modelos pequenos.
- Docencia y reproducibilidad: el codigo de carga se distribuye en el propio repo (`code/part1/`), lo que facilita replicar la inferencia y auditar el formato de entrada en un curso o taller.

## Benchmarks y rendimiento

Resultados publicados por el autor en el split de test (24.792 tripletas, 49.584 traducciones), decodificacion greedy:

| Metrica | vi→en | ja→en | Global |
|---|---|---|---|
| Perplejidad (tokens objetivo) | 3,494 | 4,580 | 4,000 |
| BLEU (greedy) | 42,82 | 33,19 | 38,05 |
| chrF (greedy) | 62,95 | 57,07 | 60,01 |

Firma sacreBLEU: `nrefs:1|case:mixed|eff:no|tok:13a|smooth:exp|version:2.6.0`. No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (33,6 millones de parametros, unos 134 MB de pesos) y alrededor de 70 MB en fp16; el repo completo ocupa 0,1 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, GTX 1650) es mas que suficiente; tambien funciona en CPU para inferencia interactiva.
- Cabe holgadamente en GPU consumer y en hardware integrado; no requiere A100 ni H100.
- Opciones de despliegue: al incluir codigo propio de carga (`load_pretrained` desde `code/part1/`) y tokenizer de Hugging Face, la via natural es PyTorch nativo. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y la ausencia de pesos GGUF hace improbable un despliegue directo en estas herramientas sin conversion manual.
- Latencia y throughput: no disponibles en la informacion proporcionada; por tamano, se espera inferencia en milisegundos por frase en GPU y decenas de milisegundos en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. A modo de referencia estructural, se compara con alternativas genericas de la misma categoria (traduccion multilingue de codigo abierto), sin cifras de rendimiento verificadas para este modelo frente a ellas:

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| anlp-a2-moe-v2 | 33,6 M totales / 21,0 M activos | no disponible | vi, ja, en | no disponible | Hugging Face (12 descargas) |
| Helsinki-NLP opus-mt (variantes vi-en, ja-en) | ~70-80 M por par | 512 tokens aprox. | pares especificos | CC-BY 4.0 (segun variante) | Hugging Face, ampliamente usado |
| NLLB-200 distilled 600M | 600 M | 512 tokens | 200 idiomas | CC-BY-NC 4.0 | Hugging Face |
| M2M-100 418M | 418 M | 1024 tokens | 100 idiomas | MIT | Hugging Face |

La comparacion de rendimiento real entre estos modelos y anlp-a2-moe-v2 no esta disponible; las cifras de parametros y contexto de las alternativas son orientativas y deben verificarse en sus respectivas model cards.

## Limitaciones y advertencias

- Licencia no declarada: sin licencia explicita no hay permiso claro para uso comercial; debe asumirse uso restringido a investigacion hasta que el autor la defina.
- Proyecto academico: es una entrega de asignatura, sin garantias de mantenimiento, soporte ni correccion de errores.
- Riesgo de alucinacion y de traduccion infiel, especialmente en japones → ingles, donde el BLEU cae a 33,19 frente a 42,82 en vietnamita → ingles.
- Solo traduce hacia ingles; no se documenta calidad en las direcciones inversas ni entre vi y ja.
- Longitud de contexto no documentada: no se puede garantizar el comportamiento con documentos largos, y el entrenamiento con 114 millones de tokens sugiere una cobertura limitada de dominio y registro.
- Sesgos desconocidos: no se documenta analisis de sesgos, y el dataset de entrenamiento (500k tripletas curadas) puede arrastrar sesgos de dominio o de estilo.
- No apto para produccion: con 12 descargas, cero likes y un entrenamiento de 3 epocas, no hay evidencia de robustez fuera del split de test.
- El formato de entrada depende de tokens especiales exactos (`<|vi|>`, `<|ja|>`, `<|en|>`, `<|eos|>`); un prompt mal formado degrada la salida sin aviso.
- No se documentan cuantizaciones ni pesos GGUF, lo que limita el despliegue en herramientas de inferencia ligera sin trabajo adicional de conversion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abhirajratna/anlp-a2-moe-v2
- Dataset de entrenamiento: https://huggingface.co/datasets/belumind/en-vi-ja-curated-500k-triplets
- Repositorio de sacreBLEU (firma de evaluacion): https://github.com/mjpost/sacrebleu
- No se han encontrado en la busqueda web papers, blogs, repositorios adicionales ni demos asociados a este modelo.
