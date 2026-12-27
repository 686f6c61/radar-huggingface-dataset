# japan-opendata/ja-reading-tagger-v2

## Resumen

`ja-reading-tagger-v2` es un modelo de clasificacion de tokens en japones desarrollado por `japan-opendata` que resuelve el problema de la desambiguacion de lectura en homografos dependientes de contexto (同形异音语): palabras japonesas que se escriben igual pero se pronuncian de forma distinta segun el contexto. El modelo cubre un catalogo de 135 palabras y 298 clases, pensado para generar furigana, anotaciones de lectura (ruby) y alimentar sistemas de sintesis de voz (TTS).

Se construye sobre `sbintuitions/modernbert-ja-130m` (arquitectura ModernBERT en japones, licencia MIT) y se distribuye con licencia Apache-2.0. El modelo tiene 132.556.074 parametros, una longitud maxima de entrada de 256 tokens y segmentacion con SudachiPy (`sudachidict-core`, SplitMode.C). Incluye pesos en `safetensors` y dos variantes ONNX: una FP32 y otra con precision mixta selectiva que reduce el tamano del binario un 69,8% sin perdida de paridad.

La version v2.0 se presenta como candidata de release tras continuar el entrenamiento desde v1, aplicar una busqueda de Pareto sobre la tasa de retencion de datos de Aozora Bunko (0,60x a 1,00x), anadir 1.789 frases de contraste con lecturas modernas alternativas y aplicar temperature scaling (T = 2.942808). El resultado es una mejora notable de la calibracion (ECE de 15 bins de 0,1794 a 0,1149 en el conjunto homograph-eval) y de la precision en contextos OOD, con una ligera regresion en el conjunto general de dev_holdout.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), modelo base `sbintuitions/modernbert-ja-130m` |
| Parametros totales | 132.556.074 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (`max_length = 256`) |
| Tipos de cuantizacion | ONNX FP32 y ONNX Selective-MP (precision mixta selectiva: 10 de 78 capas MatMul retenidas en FP32); no se documentan cuantizaciones GGUF/INT4/INT8 |
| Idiomas soportados | japones (`ja`) |
| Licencia | Apache-2.0 (modelo derivado); modelo base MIT |
| Formato de pesos | `model.safetensors`, `onnx/model.onnx` (FP32) y `onnx/model_selective_mp.onnx` |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de tipo ModernBERT construido sobre el checkpoint japones `sbintuitions/modernbert-ja-130m`, al que se anade una cabeza de clasificacion de tokens para un espacio de 298 etiquetas distribuidas en 135 palabras (catalogo de 135 terminos y 298 clases). La tokenizacion combina el tokenizer de Hugging Face con segmentacion morfologica mediante `SudachiPy` (`sudachidict-core`, modo `SplitMode.C`), y a partir de los offsets se mapean los tokens a las candidatas de lectura almacenadas en `pron_map.json`. La entrada se trunca a 256 tokens.

El entrenamiento de v2.0 parte de la inicializacion de v1 y continua con una epoca (`lr = 1.5e-05`, `dropout = 0.1`, `seed = 42`, 1.199,11 segundos y un pico de 3.087,2 MiB de VRAM), con `focal_gamma = 1.0`, `logit_adj_tau = 0.3`, `upsample_minority = 2`, `upsample_aug = 3`, `weight_power = 0.3` y `max_weight = 4.5`. Se usaron 37.278 filas efectivas y se retuvo un 60% de las filas mayoritarias de Aozora Bunko (22.633 de 37.688), combinado con 1.789 frases de pares de contraste de lecturas modernas. La seleccion de hiperparametros se hizo exclusivamente sobre `dev_cal` (n = 2.000) maximizando `0.55*synth_acc + 0.45*real_acc - 0.25*span_ece` bajo la restriccion `dev_cal_real_acc >= v1_dev_cal_real_acc - 0.008`. No se documenta el uso de RLHF ni DPO; el ajuste posterior es una calibracion de temperatura (`temperature = 2.942808`, `prior_alpha = 0.0`, `override_tau = 0.0`) almacenada en `calibration_config.json`.

## Capacidades

- Clasificacion de tokens para desambiguacion de lectura en japones sobre un catalogo cerrado de 135 palabras y 298 clases (catalogo cerrado; nombres propios, numeros y caracteres alfabeticos quedan fuera del alcance).
- Generacion de lecturas para furigana y anotaciones ruby en textos japoneses.
- Alimentacion de pipelines de TTS con lecturas correctas dependientes de contexto.
- Desambiguacion de homografos (homograph disambiguation) mediante etiquetado por token con puntuaciones calibradas.
- Inferencia en CPU con ONNX Runtime, con variante de precision mixta selectiva para entornos sin GPU.
- Salida probabilistica calibrada (temperature scaling, ECE de 15 bins de 0,0054 en la evaluacion final de retencion).
- No se documentan capacidades de generacion de texto libre, razonamiento generico, tool calling, uso como agente, vision ni audio.

## Casos de uso

- Generacion de furigana en editorial: alimentar un pipeline que recibe texto japones, lo segmenta con SudachiPy en modo C y sustituye la anotacion de lectura mediante las etiquetas del modelo, con ECE calibrada baja para decidir donde conviene revisar manualmente.
- Sistemas TTS de consumo: insertar el modelo antes del motor de sintesis para fijar la pronunciacion de homografos como nombres propios de uso comun o compuestos, evitando errores audibles en la salida de voz.
- Correccion y control de calidad de textos: marcar области donde la confianza de la prediccion cae por debajo de un umbral usando `confidence-ECE` y la temperatura calibrada, y derivar esos tramos a revision humana.
- Despliegue en servidor sin GPU: usar `onnx/model_selective_mp.onnx` (152,96 MiB, p50 de 14,88 ms con 4 hilos de CPU, 1,42x mas rapido que FP32 ONNX y 2,07x con 1 hilo) para anotar texto a gran volumen con bajo coste de infraestructura.
- Accesibilidad y lectores de pantalla: dar soporte de lectura con furigana a aplicaciones que renderizan contenido japones en interfaces o documentos electronicos.
- Pipelines de catalogacion de contenido literario moderno: el modelo es especialmente adecuado para texto moderno, TTS, documentacion profesional y correccion, segun la guia del autor; para Aozora Bunko o literatura moderna clasica se recomienda combinarlo con `ja-reading-tagger-v1`.
- Evaluacion y benchmarking de tokenizacion japonesa: usar los conjuntos `dev_holdout` (n = 3.000), `homograph-eval` (n = 1.000) y `ood_n84` (n = 84, 93 palabras) como referencia reproducible con precisiones del 90,77%, 74,70% y 80,95% respectivamente.

## Benchmarks y rendimiento

Resultados de evaluacion del candidato seleccionado `v2_keep060_temp_cal` frente a la referencia v1 (`v1_public_raw`):

| Metrica | v1 | v2.0 | Variacion |
|---|---:|---:|---:|
| dev_holdout (n = 3.000), coincidencia de frase | 90,97% | 90,77% | -0,20 pt (McNemar p = 0,2101) |
| homograph-eval (n = 1.000), coincidencia de frase | 72,30% | 74,70% | +2,40 pt (p = 0,0079) |
| homograph-eval, coincidencia completa de objetivo | 77,00% | 79,70% | +2,70 pt (p = 0,0032) |
| homograph-eval, ECE (15 bins) | 0,1794 | 0,1149 | mejora |
| ood_n84 (n = 84), coincidencia de frase | 73,81% | 80,95% | +7,14 pt |
| ood_n84, objetivo en catalogo | 70,67% | 78,67% | +8,00 pt (p = 0,1094) |
| ood_n84, ECE (15 bins) | 0,2375 | 0,1503 | mejora |
| Evaluacion final de retencion (5.000 frases, 3.255 spans), ECE (15 bins) | 0,0211 | 0,0054 | -74,2% |
| Evaluacion final de retencion, precision de span | 97,82% | 97,33% | -0,49 pt (McNemar p = 0,0113) |

Rendimiento de las variantes ONNX (evaluacion en `dev.jsonl`, n = 200 / 100 spans, CPU):

| Variante | Tamano | CPU 4 hilos p50 | CPU 1 hilo p50 | Paridad de span con PyTorch | confidence-ECE (15 bins) |
|---|---:|---:|---:|---:|---:|
| FP32 ONNX | 506,12 MiB | 21,09 ms (1,00x) | 42,45 ms (1,00x) | 100,00% (100/100) | 0,0129 |
| Selective-MP ONNX | 152,96 MiB (-69,8%) | 14,88 ms (1,42x) | 20,54 ms (2,07x) | 100,00% (100/100) | 0,0132 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; las metricas anteriores son especificas del dominio de etiquetado de lecturas en japones.

## Requisitos de hardware

- VRAM estimada para inferencia: no se publica estimacion oficial. Un encoder de 132,5 millones de parametros en FP32 requiere del orden de 0,5 GB de pesos; el pico de entrenamiento documentado (1 epoca, batch reducido) fue de 3.087,2 MiB de VRAM.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente para los pesos FP32; el modelo no requiere A100 ni H100 y esta disenado para ejecucion en CPU.
- GPU de consumo: cabe holgadamente en RTX 4090, RTX 3090, RTX 3060 y gamas inferiores; incluso una iGPU con 1-2 GB compartidos es suficiente.
- Opciones de despliegue: ONNX Runtime (`onnx/model.onnx` o `onnx/model_selective_mp.onnx`) con `CPUExecutionProvider` es la ruta documentada; tambien es compatible con la libreria `transformers` (`AutoTokenizer`, `safetensors`) y la etiqueta `endpoints_compatible` del Hub sugiere despliegue en Inference Endpoints.
- Latencia y throughput: con la variante Selective-MP, p50 de 14,88 ms por fragmento de 256 tokens con 4 hilos de CPU y 20,54 ms con 1 hilo; la variante FP32 tarda 21,09 ms y 42,45 ms respectivamente. El throughput depende del tamano medio de los fragmentos y de la longitud acotada a 256 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ja-reading-tagger-v2 | 132,6 M | 256 tokens | Clasificacion de tokens (lecturas de 135 palabras, 298 clases) | Apache-2.0 | Hugging Face |
| ja-reading-tagger-v1 (v1.5 Selective-MP) | no disponible | no disponible | Misma tarea; 97,82% de precision de span en Aozora, 90,97% en dev_holdout | no disponible | misma cuenta del autor segun la model card |
| sbintuitions/modernbert-ja-130m | ~130 M | no disponible | Encoder base en japones (no etiqueta lecturas) | MIT | Hugging Face |
| Herramientas de furigana basadas en diccionario (p. ej. SudachiPy + `pron_map.json` sin modelo) | N/A | N/A | Lectura por regla, sin contexto | variable | no disponible |

No se dispone de comparativas con otros modelos publicados del mismo dominio en la informacion proporcionada.

## Limitaciones y advertencias

- El catalogo esta cerrado a 135 palabras y 298 clases; no cubre nombres propios, numeros, caracteres alfabeticos ni terminos fuera de catalogo.
- El autor marca el estado como CONDITIONAL GO: en la evaluacion final de retencion la precision de span bajo de 97,82% a 97,33% (-0,49 pt, McNemar p = 0,0113), una regresion estadisticamente significativa.
- Para Aozora Bunko, literatura moderna clasica o texto con vocabulario arcaico se recomienda usar `ja-reading-tagger-v1` en paralelo; el propio autor advierte de que v2.0 esta orientado a texto moderno, TTS, documentacion profesional y correccion.
- La calibracion depende de la temperatura fijada (`T = 2.942808`) y de un esquema ECE de 15 bins de igual anchura; otros esquemas de calibracion pueden ofrecer metricas distintas.
- Longitud maxima de 256 tokens: fragmentos mas largos deben trocearse, con el riesgo de perder contexto para desambiguar homografos en fronteras de fragmento.
- Solo japones; no hay soporte multilingue ni deteccion de idioma.
- No se documentan sesgos especificos, pero al estar entrenado con Aozora Bunko y texto moderno puede reflejar la distribucion y las convenciones de lectura de esas fuentes.
- No hay datos publicados de alucinacion fuera del ambito de etiquetado; al ser un clasificador de etiquetas, los errores son lecturas incorrectas o fuera de catalogo.
- La licencia Apache-2.0 permite uso comercial sin restricciones adicionales conocidas; el modelo base `sbintuitions/modernbert-ja-130m` es MIT, lo que no introduce obligaciones de atribucion adicionales mas alla de las de Apache-2.0.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/japan-opendata/ja-reading-tagger-v2
- Modelo base: https://huggingface.co/sbintuitions/modernbert-ja-130m
- Repositorio del autor (no verificado en la informacion disponible): no disponible
- Paper o blog tecnico: no disponible
- Demo: no disponible
