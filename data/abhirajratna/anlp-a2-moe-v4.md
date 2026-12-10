# abhirajratna/anlp-a2-moe-v4

## Resumen

anlp-a2-moe-v4 es un modelo de traduccion automatica decoder-only entrenado desde cero por el usuario abhirajratna como parte de un trabajo academico del curso ANLP (asignatura A2, parte 1, variante v4). Su proposito concreto es traducir vietnamita a ingles y japones a ingles, y forma parte de una familia de cinco modelos que solo se diferencian en la capa feed-forward, lo que lo convierte en un experimento controlado sobre arquitecturas MoE frente a alternativas densas.

El modelo tiene 33,5 millones de parametros totales, con 25,1 millones activos por token gracias a un esquema de mezcla de expertos con tres expertos enrutados (top-1) mas un experto compartido. La arquitectura es un transformer decoder-only de 8 capas con d_model 512 y 8 cabezas de atencion, con un vocabulario compartido de 16.384 tokens BPE byte-level para los tres idiomas.

Es relevante como referencia de modelos pequenos y eficientes para traduccion multilingue en entornos con recursos limitados: entrena con 114 millones de tokens en 3 epocas y alcanza BLEU de 43,78 en vi→en y 33,94 en ja→en sobre el split de test. Su licencia no esta declarada, lo que limita su uso comercial sin aclaracion previa del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con capa feed-forward MoE (3 expertos enrutados top-1 + 1 experto compartido, ancho oculto 512, router en float32) |
| Parametros totales | 33.575.424 |
| Parametros activos | 25.186.816 por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | vietnamita (vi), japones (ja), ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 0,1 GB, incluye codigo en `code/part1/` y `tokenizer.json`) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 8 capas, d_model 512 y 8 cabezas de atencion, con vocabulario byte-level BPE de 16.384 tokens compartido entre vietnamita, japones e ingles. La innovacion principal reside en la capa feed-forward: en lugar de una FFN densa, emplea una mezcla de expertos con tres expertos enrutados y seleccion top-1 mas un experto compartido siempre activo, con ancho oculto de 512 por experto y router calculado en float32 para estabilidad numerica. Esta configuracion reduce los parametros activos a 25,1 millones frente a los 33,6 millones totales.

El entrenamiento se realizo desde cero sobre el dataset belumind/en-vi-ja-curated-500k-triplets, con 114.291.660 tokens no-pad en 3 epocas y 9.933 pasos, con una tasa de aprendizaje maxima de 0,001. No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de alineacion adicionales; el objetivo es traduccion supervisada pura. El formato de entrada es `<|vi|> origen <|en|>` (o `<|ja|>`), y el modelo continua generando la traduccion al ingles hasta `<|eos|>`.

## Capacidades

- Traduccion vietnamita a ingles y japones a ingles, con formato de prompt explicito mediante tokens de idioma.
- Generacion autoregresiva decoder-only con decodificacion greedy evaluada en la model card.
- Manejo de tres idiomas con un unico vocabulario BPE byte-level compartido, lo que evita fragmentacion entre scripts latino y japones.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo thinking, vision ni audio.
- No se documenta traduccion inversa (en→vi, en→ja) ni otros pares de idiomas.

## Casos de uso

- Traduccion de documentacion tecnica de vietnamita a ingles: el modelo acepta el formato `<|vi|> ... <|en|>` y genera la traduccion completa, adecuado para pipelines por lotes donde el coste por token importa y el volumen de parametros activos (25 M) permite ejecucion en CPU.
- Localizacion de contenido japones a ingles en catalogos de producto: con BLEU de 33,94 en ja→en, es utilizable para borradores que despues revisa un humano, especialmente en dominios cercanos al dataset de entrenamiento.
- Prototipado academico de arquitecturas MoE: al ser una de cinco variantes que solo cambian la FFN, sirve como punto de partida reproducible para comparar MoE frente a denso en tareas de traduccion con presupuesto de computo fijo.
- Preprocesamiento de corpus multilingues: traduccion masiva de pares vi/en y ja/en para enriquecer datasets de entrenamiento de modelos mayores, con la ventaja de que el modelo completo ocupa 0,1 GB.
- Despliegue en dispositivos de borde: con 33,6 M de parametros totales, cabe en memoria de cualquier GPU consumer e incluso en CPU, adecuado para traduccion offline en aplicaciones moviles o embebidas.
- Investigacion sobre enrutamiento de expertos: el router en float32 y la seleccion top-1 con experto compartido permiten estudiar el balance de carga y el colapso de expertos en modelos pequenos.
- Generacion de subtitulos bilingues en tiempo casi real: la baja latencia esperada por el reducido numero de parametros activos facilita traduccion por segmentos en flujos de video.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el split de test (24.792 tripletas, 49.584 traducciones):

| Metrica | vi→en | ja→en | Global |
|---|---|---|---|
| Perplejidad (tokens objetivo) | 3,375 | 4,358 | 3,835 |
| BLEU (greedy) | 43,78 | 33,94 | 38,9 |
| chrF (greedy) | 63,61 | 57,93 | 60,77 |

Firma sacreBLEU: `nrefs:1|case:mixed|eff:no|tok:13a|smooth:exp|version:2.6.0`.

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (33,6 M de parametros, aproximadamente 134 MB de pesos mas activaciones y cache KV); en fp16 o bf16 baja a unos 67 MB de pesos.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; funciona en RTX 3060, RTX 4090, A100 o H100 sin aprovechar su capacidad, por lo que el cuello de botella sera el preprocesado y la tokenizacion.
- Cabe en GPU consumer y en CPU: si, en practicamente cualquier GPU consumer y en CPU moderna.
- Opciones de despliegue: al incluir codigo propio en `code/part1/` con `load_pretrained`, el despliegue requiere el repositorio completo; no hay integracion documentada con vLLM, llama.cpp, Ollama ni TGI, y al no existir pesos GGUF no es directamente compatible con llama.cpp.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por tamano, se espera latencia de milisegundos por secuencia corta en GPU y de decenas a cientos de milisegundos en CPU.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. A modo de referencia estructural, se compara con alternativas genericas de traduccion de la misma escala:

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| anlp-a2-moe-v4 | 33,6 M totales / 25,2 M activos | no disponible | vi, ja, en | no disponible | Hugging Face, 12 descargas |
| Helsinki-NLP opus-mt-* | ~70-300 M por par | 512 tokens tipico | multiples pares | CC-BY 4.0 (segun variante) | Hugging Face, ampliamente usado |
| NLLB-200-distilled-600M | 600 M | 512 tokens | 200 idiomas | CC-BY-NC 4.0 | Hugging Face |
| M2M-100-418M | 418 M | 1024 tokens | 100 idiomas | MIT | Hugging Face |

La comparacion de rendimiento cuantitativo con estos modelos no esta disponible en la informacion proporcionada; los BLEU del modelo solo son validos frente a su propio split de test.

## Limitaciones y advertencias

- Licencia no declarada: no hay autorizacion explicita para uso comercial; debe contactarse con el autor antes de cualquier despliegue en produccion.
- Modelo academico con 12 descargas y 0 likes: no ha pasado por validacion independiente ni por pruebas de robustez fuera del split de test.
- Solo traduce hacia ingles (vi→en y ja→en); no se documenta traduccion inversa ni otros pares.
- El BLEU en ja→en (33,94) es notablemente inferior al de vi→en (43,78), lo que sugiere mayor dificultad con el japones y riesgo de salidas menos fieles en ese par.
- Entrenado con solo 114 millones de tokens y 3 epocas: cobertura limitada de dominios, registros y terminologia especializada; probable degradacion en textos tecnicos, legales o coloquiales alejados del corpus.
- Riesgo de alucinacion y de omitir o repetir segmentos en entradas largas, comun en modelos pequenos entrenados desde cero.
- Longitud de contexto no documentada: no debe asumirse capacidad para documentos largos sin pruebas previas.
- El formato de entrada es rigido (`<|vi|> ... <|en|>`); un prompt mal formado puede producir salidas degeneradas.
- No hay pesos cuantizados publicados ni soporte en runtimes estandar, lo que complica el despliegue en herramientas habituales.
- Sesgos linguisticos y culturales no evaluados: el corpus de entrenamiento no esta descrito en detalle mas alla de su nombre.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abhirajratna/anlp-a2-moe-v4
- Dataset de entrenamiento: https://huggingface.co/datasets/belumind/en-vi-ja-curated-500k-triplets
- Codigo de carga incluido en el repositorio: `code/part1/model.py` (funcion `load_pretrained`)
- Tokenizador incluido en el repositorio: `tokenizer.json`
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
