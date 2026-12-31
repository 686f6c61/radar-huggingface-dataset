# Durfen/quijote-v6-eco

## Resumen

Quijote V6 Eco es un modelo de lenguaje causal entrenado desde cero por CarlosMartinD y publicado por Durfen para el benchmark Minigolfo (proyecto parametro-golfo). Es un transformer de 18 capas y 512 canales con mezcla de expertos (MoE), orientado a la modelizacion de texto en espanol, catalan, gallego y euskera. Su unico objetivo declarado es la investigacion en modelado de lenguaje: es un modelo base sin ajuste de instrucciones.

Tecnicamente destaca por combinar una arquitectura MoE de 541,5 millones de parametros totales (57,1 millones activos por token) con mecanismos de recuperacion en contexto: una rama inspirada en H-Net tras la capa 9, un residuo con compuerta ("Echo") que refuerza o penaliza la probabilidad de anclas vistas antes en el documento, y una mezcla de salida que combina predictor de vocabulario, puntero de copia y distribucion sobre continuaciones previas de sufijos coincidentes. Sobre el conjunto de evaluacion v1.2 de Minigolfo obtiene 0,971755 bits ponderados por byte (BPB), la metrica que define la propia competicion.

La relevancia actual es acotada pero concreta: es un punto de referencia reproducible (receta, manifiesto de ejecucion y codigo de inferencia publicados, con hashes SHA-256 por checkpoint) para estudiar si los mecanismos de copia y anclas lexicas mejoran la compresion de texto morfologicamente rica en lenguas ibericas, con un coste de entrenamiento estimado de 2,93e17 FLOPs en una sola H100 de 80 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal de 18 capas y 512 canales con MoE (2 de 32 expertos + 1 experto compartido por capa), atencion grouped-query (6 cabezas de consulta, 3 de clave/valor), rama H-Net tras la capa 9, residuo "Echo" con compuerta y mezcla de salida (vocabulario + puntero de copia + distribucion de continuaciones previas) |
| Parametros totales | 541.516.537 entrenables |
| Parametros activos | 57.097.273 por token |
| Longitud de contexto | 1.000 tokens (ventana de evaluacion oficial; el modelo recalcula el contexto en cada llamada y EOS reinicia el historial) |
| Tipos de cuantizacion | no disponible (los pesos publicados estan en FP32; no se documentan variantes GGUF, INT8 ni INT4) |
| Idiomas soportados | Espanol (es), catalan (ca), gallego (gl), euskera (eu) |
| Licencia | no disponible |
| Formato de pesos | safetensors (checkpoints `ck_010`, `ck_025`, `ck_050`, `ck_075`, `ck_100` en FP32), configuracion del modelo, tokenizer BPE ByteLevel de 16.384 tokens e implementacion PyTorch independiente |

Otros datos tecnicos: tokenizer BPE ByteLevel oficial de 16.384 tokens; `prefix_token_id=1` (EOS) como token inicial; tamano del repositorio 10,8 GB; libreria `transformers` con `custom_code` (requiere `trust_remote_code`).

## Arquitectura y entrenamiento

El nucleo es un transformer causal de 18 capas, ancho 512, con atencion grouped-query (6 cabezas de consulta y 3 de clave/valor). Cada capa enruta cada token a 2 de 32 expertos mas un experto compartido; cada experto tiene 512 canales ocultos y activacion ReLU al cuadrado. Ocho busquedas lexicas operan sobre los IDs originales del tokenizer, formas canonicas y rasgos de afijo, sin alterar los IDs de entrada y objetivo oficiales.

Sobre el transformer se anaden dos mecanismos orientados a la prediccion en contexto. Tras la capa 9, una rama inspirada en H-Net atiende a un subconjunto de estados contextuales. El mecanismo Echo eleva la probabilidad del ancla cuando el par BPE actual ya ha aparecido en el documento y la reduce cuando el predecesor solo tenia continuaciones distintas; cada token recibe la ancla mas reciente disponible mediante un residuo con compuerta, conservando ademas su ruta original. En la salida, una compuerta aprendida mezcla un predictor de vocabulario, un puntero de copia y una distribucion sobre continuaciones anteriores de sufijos coincidentes; esta ultima rama empareja hasta 16 tokens, con mayor peso para coincidencias mas largas y mas recientes. Ambas rutas de recuperacion usan unicamente el texto precedente del documento actual.

En entrenamiento se usaron las primeras 500.000 filas del conjunto fijo `rubenfb23/parametro-golfo-train` en orden, seguidas de 293.728 filas repetidas desde el principio: 6.201 actualizaciones de 128 filas, cada una con 1.000 objetivos, bajo autocast BF16 en una H100 de 80 GB. El coste estimado es de 292.885.205.228.744.427 FLOPs, incluyendo trabajo de optimizador y un margen separado para la mezcla de salida. Los checkpoints publicados son pesos EMA en FP32 de una unica ejecucion con semilla 101; el autor advierte que la ejecucion cambio varias partes de la linea base a la vez, por lo que las puntuaciones no aislan la contribucion del residuo Echo.

## Capacidades

- Modelado de lenguaje y prediccion del siguiente token en espanol, catalan, gallego y euskera; devuelve log-probabilidades en `logits`.
- Puntuacion de perplejidad / bits por byte sobre documentos, disenado explicitamente para la evaluacion BPB de Minigolfo.
- Recuperacion en contexto: copia de tokens previos del documento, coincidencia de sufijos de hasta 16 tokens y refuerzo de anclas lexicas ya vistas.
- Representaciones lexicas derivadas de IDs originales, formas canonicas y rasgos de afijo, utiles para lenguas con morfologia rica.
- Capacidad multilingue limitada a las cuatro lenguas ibericas indicadas (es, ca, gl, eu).
- No dispone de ajuste de instrucciones: no hay chat, seguimiento de instrucciones, tool calling, function calling ni razonamiento de multiples pasos documentados.
- No se documentan capacidades de vision, audio, modo "thinking" ni etiquetas think.

## Casos de uso

- Investigacion en compresion y modelado de lenguaje: usar los BPB por idioma de los cinco checkpoints (`ck_010` a `ck_100`) para trazar curvas de aprendizaje por lengua y comparar contra otras ejecuciones del benchmark Minigolfo.
- Reproduccion de resultados: el manifiesto `run.json` con hashes SHA-256 de pesos y prefijos de entrada ordenados permite verificar ejecuciones y comparar cambios de receta con una linea base controlada.
- Evaluacion de mecanismos de copia en contexto: comparar el rendimiento del modelo activando y desactivando la ruta de coincidencia de sufijos y el ancla Echo en documentos con mucha repeticion (codigo, formularios, tablas) para medir su efecto real en BPB.
- Analisis linguistico de lenguas ibericas: las ocho busquedas lexicas sobre formas canonicas y afijos permiten inspeccionar como el modelo agrupa morfologia en espanol, catalan, gallego y euskera, por ejemplo en tareas de segmentacion o validacion de tokenizacion.
- Puntuacion de calidad de corpus: al devolver log-probabilidades, el modelo sirve para filtrar documentos de entrenamiento por perplejidad en las cuatro lenguas y detectar mezclas de idioma o texto corrupto.
- Linea base para preentrenamiento a escala pequena: con 57,1 millones de parametros activos y una sola H100, es una referencia util para calibrar recetas MoE propias antes de escalar a modelos mayores.
- Docencia y experimentacion sobre arquitecturas hibridas: el codigo de inferencia (`quijote6.py`) y la receta permiten estudiar en detalle atencion grouped-query, enrutado MoE con experto compartido y ramas de recuperacion integradas en un transformer.

## Benchmarks y rendimiento

Resultados sobre el conjunto de evaluacion v1.2 de Minigolfo (600 documentos, ventana de 1.000 tokens, `prefix_token_id=1`, `lm_eval==0.4.13`, batch size 4, FP32). Menos BPB es mejor. Puntuacion ponderada = 0,4 x ES + 0,2 x CA + 0,2 x GL + 0,2 x EU.

| Checkpoint | Paso | Objetivos | ES | CA | GL | EU | BPB ponderado |
|---|---:|---:|---:|---:|---:|---:|---:|
| `ck_010` | 621 | 79.488.000 | 1,192265 | 1,328914 | 1,386850 | 1,498128 | 1,319685 |
| `ck_025` | 1.551 | 198.528.000 | 0,997776 | 1,106528 | 1,162529 | 1,266167 | 1,106155 |
| `ck_050` | 3.101 | 396.928.000 | 0,925623 | 1,016784 | 1,073397 | 1,164791 | 1,021244 |
| `ck_075` | 4.651 | 595.328.000 | 0,897733 | 0,980805 | 1,037901 | 1,123162 | 0,987467 |
| `ck_100` | 6.201 | 793.728.000 | 0,884235 | 0,964191 | 1,022201 | 1,103916 | 0,971755 |

El euskera presenta sistematicamente el BPB mas alto de las cuatro lenguas en todos los checkpoints. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Pesos publicados en FP32: 541.516.537 parametros x 4 bytes = unos 2,2 GB por checkpoint, mas estados de activacion y cache de atencion para ventanas de hasta 1.000 tokens; con overhead de ejecucion se puede estimar un consumo de VRAM de un solo digito en GB (cifra no publicada por el autor).
- El repositorio completo ocupa 10,8 GB (cinco checkpoints FP32, configuracion, tokenizer e implementacion), pero en inferencia solo se descarga un subdirectorio (`ck_100/*`).
- Entrenamiento: una unica H100 de 80 GB con autocast BF16. El autor no documenta un requisito minimo de GPU para inferencia.
- No se documenta compatibilidad con GPU de consumo (RTX 4090, RTX 3090, etc.); al ser un transformer de 512 canales y 18 capas, el peso es pequeno, pero la implementacion usa `trust_remote_code` y operaciones PyTorch personalizadas, por lo que la viabilidad en consumer GPU no esta verificada oficialmente.
- Opciones de despliegue documentadas: unicamente PyTorch + `transformers` con `trust_remote_code=True` (entorno probado: Python 3.12, PyTorch 2.10.0, Transformers 4.57.6). No se publican recetas para vLLM, llama.cpp, Ollama ni TGI, y no hay pesos GGUF o cuantizados.
- Latencia y throughput: no disponible. El modelo recalcula el contexto completo en cada llamada, lo que penaliza la generacion autoregresiva frente a implementaciones con cache de KV persistente.

## Comparativa con modelos similares

No se han publicado en la informacion disponible modelos comparables con metricas homologas de BPB en el conjunto v1.2 de Minigolfo. La tabla siguiente recoge las caracteristicas de Quijote V6 Eco que permitirian situarlo frente a alternativas de la misma categoria (modelos MoE pequenos preentrenados para lenguas ibericas), indicando los campos sin dato.

| Modelo | Parametros totales / activos | Contexto | Metrica publicada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Quijote V6 Eco (`ck_100`) | 541,5 M / 57,1 M | 1.000 tokens | 0,971755 BPB ponderado (Minigolfo v1.2) | no disponible | Hugging Face, pesos FP32, `custom_code` |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

Tampoco se dispone de comparaciones contra modelos densos de tamano equivalente ni contra modelos orientados a las mismas cuatro lenguas, ya que la informacion proporcionada solo incluye resultados del propio modelo.

## Limitaciones y advertencias

- Modelo base sin ajuste de instrucciones: no sigue ordenes, no mantiene formato de chat y no debe usarse directamente como asistente sin ajuste adicional.
- Contexto efectivo de 1.000 tokens (incluido el token EOS inicial), con recalculado completo del contexto en cada llamada; no es adecuado para documentos largos ni conversaciones extensas.
- Los mecanismos de recuperacion (copias, coincidencias de sufijos, anclas Echo) solo operan sobre el prefijo del documento actual y pueden reforzar repeticiones o errores ya presentes en el contexto.
- Al ser un modelo de lenguaje, puede alucinar; no hay datos publicados sobre tasas de alucinacion.
- Sesgos conocidos: no disponible. No se documentan evaluaciones de sesgo ni de seguridad.
- Cobertura linguistica restringida a es, ca, gl y eu; rendimiento en otras lenguas no evaluado. El euskera queda por detras de las otras tres en todos los checkpoints.
- Licencia no especificada en la informacion disponible: no se puede asumir uso comercial permitido; hay que consultar la model card y el repositorio antes de cualquier uso en produccion.
- Requiere `trust_remote_code=True`: el codigo custom del repositorio se ejecuta en tu entorno, por lo que se recomienda fijar una revision concreta y revisar `quijote5.py` y `quijote6.py` antes de habilitarlo, tal como indica el autor.
- Los resultados provienen de una unica ejecucion con semilla 101 en la que se cambiaron varios componentes de la linea base; las cifras no aislar el efecto del residuo Echo ni permiten atribuir la mejora a un unico cambio.
- El modelo puntua con muy pocas descargas y likes, y esta muy recien publicado (creado y actualizado el 31 de diciembre de 2026): el soporte de la comunidad y la validacion independiente son inexistentes por ahora.
- Rendimiento medido en FP32 con `lm_eval==0.4.13`; no hay datos de latencia, throughput ni de comportamiento bajo cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/Durfen/quijote-v6-eco
- Benchmark Minigolfo: https://github.com/cervanteslabs/parametro-golfo
- Evaluacion BPB v1.2: https://github.com/cervanteslabs/parametro-golfo/tree/04fe666a7e6da3d09d16ed24a5031b6695d56711/evals/bpb_heldout
- Codigo y receta de entrenamiento: https://github.com/CarlosMartinD/parametro-golfo/tree/ca5803e12d98f5a4d7612a618156b6948f5c8f7e/experimentos/quijote_v6
- Codigo de inferencia: https://github.com/CarlosMartinD/parametro-golfo/blob/ca5803e12d98f5a4d7612a618156b6948f5c8f7e/experimentos/quijote_v6/quijote6.py
- Conjunto de datos de entrenamiento: https://huggingface.co/datasets/rubenfb23/parametro-golfo-train/tree/afaac338583a34e7437504a26f2bfb12f7424285
- Implementacion Pícaro, base del codigo: https://github.com/ArthurOstapenko/parametro-golfo/tree/b42cb26496d2ceb914bff5284b5f1b9d731e8392/experimentos
- Articulo arXiv referenciado en las etiquetas del repositorio: arxiv:2507.07955
- Manifiesto de ejecucion (`run.json`) y fichero `SHA256SUMS`: incluidos en el propio repositorio de Hugging Face, en la raiz del modelo.
