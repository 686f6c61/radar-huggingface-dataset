# japan-opendata/ja-sentiment-v2

## Resumen

`ja-sentiment-v2` es un clasificador de sentimiento en japones de tres clases construido sobre el encoder `sbintuitions/modernbert-ja-130m` (132.404.739 parametros) y publicado por Japan Open Data Lab bajo licencia Apache-2.0. El modelo realiza analisis de sentimiento a nivel de documento o frase, con etiquetas de polaridad positiva, negativa y neutra (los nombres exactos de etiqueta se cargan desde `inference_config.json`), y su pipeline en el Hub es `text-classification` con el unico idioma declarado: japones.

La version v2 introduce dos cambios respecto a la version anterior (v1.5): un ajuste fino con WiSE-FT (`alpha = 0.85`, candidato `S1_ce_a85`) y un escalado de temperatura calibrado sobre `dev_cal` (`T = 2.317856`), orientados a mejorar la calibracion en casos de sarcasmo y sentimiento condicional. Ademas, distribuye tres artefactos ONNX sin dependencia de PyTorch: una referencia FP32 de 505,61 MiB, una variante de precision mixta selectiva INT8/FP32 de 168,94 MiB y un modelo SmoothQuant INT8 de capa completa de 127,75 MiB, que es el artefacto recomendado por defecto para CPU.

Su relevancia practica es de tipo operativo: el repositorio ocupa 1,4 GB e incluye configuracion de calibracion congelada, configuracion de inferencia y tokenizador independiente, de modo que se puede ejecutar clasificacion binaria/multiclase en produccion con solo `onnxruntime`, `tokenizers` y `numpy`, sin entorno de PyTorch. Para un modelo de 132 millones de parametros, la ficha reporta una exactitud sellada del 99,30% sobre 5.000 ejemplos con ECE15 de 0,0031 en la variante INT8 recomendada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 132.404.739 (132,4 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 512 tokens (truncado en el ejemplo de referencia con `enable_truncation(max_length=512)`); longitud maxima nativa no disponible |
| Tipos de cuantizacion | FP32, precision mixta selectiva INT8/FP32, SmoothQuant INT8 de capa completa |
| Idiomas soportados | Japones (`ja`) |
| Licencia | Apache-2.0 (modelo derivado y scripts); modelo base `sbintuitions/modernbert-ja-130m` con licencia MIT |
| Formato de pesos | ONNX (`model.onnx`, `model_selective_mp.onnx`, `model_sq_int8.onnx`), safetensors, `tokenizer.json`, `calibration_config.json`, `inference_config.json` |

Artefactos ONNX incluidos:

| Fichero | Tamano (MiB) | SHA-256 (prefijo 16) | Notas |
|---|---:|---|---|
| `onnx/model.onnx` | 505,61 | `1e10e8783461c56f...` | Referencia FP32, sin ficheros `.data` externos |
| `onnx/model_selective_mp.onnx` | 168,94 | `9a3fae8fb0fd1d87...` | Precision mixta selectiva INT8/FP32, sin `.data` externos |
| `onnx/model_sq_int8.onnx` | 127,75 | `e4e094461534756e...` | Recomendado por defecto en CPU: SmoothQuant INT8 de capa completa, sin `.data` externos |

Parametros de calibracion congelados (`calibration_config.json`):

| Parametro | Valor |
|---|---|
| `winner_candidate` | `S1_ce_a85` |
| `wise_ft_alpha` | 0,85 |
| `temperature` | 2,317856 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `sbintuitions/modernbert-ja-130m`, un encoder de la familia ModernBERT con 132.404.739 parametros y tokenizador japones. La innovacion tecnica concreta de esta version no reside en la arquitectura base, sino en el procedimiento de ajuste y calibracion: se aplica WiSE-FT (interpolacion de pesos entre el modelo base y el modelo ajustado) con `alpha = 0,85`, estrategia orientada a conservar la cobertura del modelo preentrenado mientras se adapta a la tarea de clasificacion de sentimiento, y a continuacion un escalado de temperatura ajustado sobre el conjunto de desarrollo `dev_cal` con `T = 2,317856`, que reduce la sobreconfianza de la salida softmax.

La cuantizacion es otro elemento tecnico central: se distribuye una variante SmoothQuant INT8 de capa completa, con un overhead nulo en las operaciones GeGLU (delta de operadores `Mul` igual a 0) y un pico de RSS de 247,1 MB en inferencia. El objetivo declarado es obtener paridad numerica con FP32 (99,94% de acuerdo, KL = 0,00012) manteniendo el artefacto en 127,75 MiB. No se proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO en el ajuste supervisado de la tarea.

## Capacidades

- Clasificacion de texto en japones en tres clases de sentimiento con salida de probabilidades calibradas (logits divididos por la temperatura congelada antes del softmax).
- Manejo explicitado de sarcasmo, ironia y sentimiento condicional: es el eje declarado del ajuste v2 respecto a v1.5.
- Salida probabilistica calibrada, con ECE15 de 0,0031 en la variante INT8 recomendada, apta para umbrales y decisiones automatizadas.
- Ejecucion en CPU sin PyTorch mediante `onnxruntime`, `tokenizers` y `numpy`.
- Tres variantes de precision intercambiables (FP32, precision mixta selectiva, INT8) con paridad numerica documentada frente a la referencia.
- Soporte de longitudes largas en un encoder (truncado configurable; el ejemplo de la model card aplica 512 tokens).
- No se declara soporte de tool calling, function calling, capacidades de agente, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Analisis de resenas de productos en comercio electronico: clasificar resenas japonesas en positiva, negativa y neutra; la calibracion de temperatura permite fijar umbrales estables para enrutar quejas a soporte, como ilustra el propio ejemplo de la model card con una resena sobre el embalaje danado.
- Monitorizacion de reputacion de marca en redes sociales: procesar volcados de menciones en japones en lotes en CPU, con el modelo INT8 de 127,75 MiB y 247,1 MB de RSS pico, sin GPU y con coste marginal bajo.
- Encuestas de satisfaccion post-servicio: clasificar respuestas abiertas japonesas y construir metricas agregadas de polaridad; la salida de probabilidades permite ponderar por confianza en lugar de usar una etiqueta dura.
- Triaje de tickets de atencion al cliente: separar quejas negativas de consultas neutras antes de la asignacion a agentes humanos, usando la clase negativa como senal de prioridad.
- Analisis de sentimiento de opinion politica o de administraciones publicas sobre textos en japones, con la advertencia de que el modelo es un artefacto independiente no afiliado a ninguna agencia gubernamental.
- Deteccion de sarcasmo e ironia como caso diferencial: es la debilidad residual principal, por lo que se emplearia para generar una bandera de revision humana en lugar de una decision automatica, con el 77,3% de exactitud reportado en el subconjunto especifico de sarcasmo.
- Despliegue de inferencia en entornos sin PyTorch (contenedores minimos, dispositivos edge o entornos auditados), aprovechando el conjunto de artefactos ONNX autocontenidos sin ficheros `.data` externos.

## Benchmarks y rendimiento

Evaluacion sellada de un solo uso (`n = 5.000`) y estres fuera de dominio (`n = 84`), segun la model card:

| Variante | Tamano (MiB) | Exactitud 3 clases (`n = 5.000`) | Flips pos-neg | ECE15 | Paridad vs FP32 (`n = 5.000`) |
|---|---:|---:|---:|---:|---|
| `v1.5 SMP` (linea base Wave 1) | 152,36 | 0,9942 | 2 | 0,0053 | Linea base |
| `v2_fp32_onnx` | 505,61 | 0,9932 | 1 | 0,0026 | Referencia |
| `v2_selective_mp` | 168,94 | 0,9928 | 1 | 0,0029 | 99,96% de acuerdo (`KL = 0,00013`) |
| `v2_sq_int8` (recomendado) | 127,75 | 0,9930 | 1 | 0,0031 | 99,94% de acuerdo (`KL = 0,00012`, `p = 0,1796` vs v1.5) |

Estres fuera de dominio (`n = 84`, sarcasmo/ironia y condicional):

| Metrica | v1.5 | v2 |
|---|---:|---:|
| Exactitud OOD | 88,10% | 91,67% (+3,57 pt, `p = 0,4531`) |
| ECE de 10 bins | 0,1082 | 0,0624 |
| Exactitud en subconjunto de sarcasmo (`n = 22`) | No disponible | 77,3% |
| Tasa de flip pos-neg en sarcasmo (`n = 22`) | No disponible | 22,7% |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar de NLP en la informacion disponible: al ser un modelo puramente clasificador, la evaluacion se limita a la tarea de sentimiento.

## Requisitos de hardware

- Inferencia en CPU viable: la variante SmoothQuant INT8 ocupa 127,75 MiB en disco y reporta un pico de RSS de 247,1 MB, medido con `CPUExecutionProvider` y `intra_op_num_threads = 4`.
- Variante FP32: 505,61 MiB de artefacto; requiere mas memoria y es significativamente mas lenta en CPU, pero sirve como referencia numerica.
- Variante de precision mixta selectiva: 168,94 MiB, compromiso intermedio entre FP32 e INT8 con 99,96% de acuerdo con FP32.
- No se documenta nada sobre uso de GPU: no hay requisitos de VRAM ni GPU recomendadas (A100, H100, RTX 4090 u otras) en la informacion proporcionada. El despliegue documentado es unicamente ONNX Runtime sobre CPUExecutionProvider.
- Opciones de despliegue conocidas: ONNX Runtime (unica documentada, con `onnxruntime`, `tokenizers` y `numpy`), y compatibilidad nominal con cargas de safetensors del modelo base, aunque no se documentan procedimientos para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. No se publican mediciones de tokens por segundo ni de latencia por peticion; solo el pico de memoria ya citado y el numero de hilos de ejecucion del ejemplo.
- Para despliegue en lote de alto volumen se recomendaria dimensionar a partir de 247 MB de RSS por proceso y paralelizar por instancias, dado que no hay datos de throughput.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `japan-opendata/ja-sentiment-v2` | Clasificador de sentimiento japones (3 clases), 3 variantes ONNX | 132,4 M | Truncado a 512 en el ejemplo | 99,30% de exactitud sellada (`n = 5.000`), ECE15 0,0031, 91,67% OOD (`n = 84`) | Apache-2.0 (derivado), MIT (base) | Hugging Face, 0 descargas y 0 likes en el momento de la ficha |
| `sbintuitions/modernbert-ja-130m` | Encoder base japones (ModernBERT) | 132,4 M | No disponible | No aplica como clasificador sin ajuste | MIT | Hugging Face |
| `japan-opendata` v1.5 SMP (linea base Wave 1) | Version previa del clasificador | No disponible en detalle | No disponible | 99,42% sellada, ECE15 0,0053, 88,10% OOD | Apache-2.0 segun la licencia del proyecto derivado | Artefacto interno del proyecto |
| Otros clasificadores de sentimiento japones (p. ej. derivados de BERT/MobileBERT) | Clasificadores BERT en japones | No disponible | No disponible | No disponible | No disponible | No disponible en la informacion proporcionada |

La comparativa principal es entre variantes del propio modelo y, como alternativa estructural, el encoder base `sbintuitions/modernbert-ja-130m`, que no es un clasificador de sentimiento como tal y requeriria ajuste. No se dispone de datos verificables de otros clasificadores japoneses para una comparacion numerica honesta.

## Limitaciones y advertencias

- Sarcasmo e ironia sutiles siguen siendo el punto debil: 77,3% de exactitud y 22,7% de tasa de flip pos-neg en un subconjunto especifico de `n = 22` casos de sarcasmo fuera de dominio. Es una muestra muy pequena y de alta incertidumbre.
- La mejora OOD de +3,57 puntos es direccional pero no estadisticamente significativa a `n = 84` (`p = 0,4531`), segun reconoce la propia model card.
- Sobre el split oficial de `n = 5.000`, v2 es estadisticamente indistinguible de v1.5 en exactitud (0,9930 frente a 0,9942, `p = 0,1796`): la mejora real se mide en calibracion (ECE15 de 0,0053 a 0,0031) y en reduccion de flips extremos (de 2 a 1, sobre 5.000 ejemplos).
- Unicidad de idioma: el modelo declara solo japones; el uso sobre texto en castellano u otros idiomas no esta soportado ni evaluado.
- Truncado a 512 tokens en el ejemplo de referencia: textos japoneses largos pueden perder contexto relevante. La longitud maxima nativa no se documenta.
- Riesgo de alucinacion de etiqueta nulo (es un clasificador), pero riesgo real de sobreconfianza si no se aplica la division por temperatura (`T = 2,317856`); usar los logits en crudo invalida la calibracion reportada.
- La calibracion esta congelada para el dominio de evaluacion descrito; recalibrar es necesario si el dominio destino cambia sustancialmente (resenas de producto frente a redes sociales, por ejemplo).
- Licencia derivada Apache-2.0 pero modelo base MIT: para redistribucion conviene conservar ambas atribuciones.
- El modelo es un artefacto independiente de Japan Open Data Lab y no esta respaldado, patrocinado ni afiliado a los autores del modelo base ni a ninguna agencia gubernamental; no debe presentarse como oficial de datos publicos japoneses.
- Clandestinidad de uso: 0 descargas y 0 likes en el Hub y creado el 2026-12-28, por lo que no existe comunidad, issues ni validacion externa de los resultados.
- No hay soporte de tool calling, agentes, vision ni entrada multimodal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/japan-opendata/ja-sentiment-v2
- Modelo base: https://huggingface.co/sbintuitions/modernbert-ja-130m
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- ONNX Runtime: https://onnxruntime.ai/
- Paper de ModernBERT (no enlazado en la informacion proporcionada, referencia general de la familia arquitectonica): no disponible
- Blog, demo, repositorio de scripts o paper propios del modelo: no disponibles en la informacion proporcionada
