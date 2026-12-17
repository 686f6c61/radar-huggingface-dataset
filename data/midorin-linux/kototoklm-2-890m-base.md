# midorin-Linux/KototokLM-2-890M-Base

## Resumen

KototokLM-2-890M-Base es un modelo de lenguaje de tipo base (sin instrucciones) desarrollado por midorin-Linux, orientado principalmente al japones y compatible con la arquitectura de Qwen3 (`Qwen3ForCausalLM`). Se construye mediante Depth Up-Scaling (DUS): toma un checkpoint intermedio de KototokLM-2-580M-Base (24 capas) y duplica su pila de capas a 48, anadiendo despues 12.020 millones de tokens de preentrenamiento adicional en japones, ingles, chino, codigo y matematicas. El resultado es un modelo de 891 millones de parametros con una ventana de contexto de 2.048 tokens.

El modelo emplea un tokenizador propio, kototok (`kototok_global_264k`), con un vocabulario de 267.818 entradas, muy superior al de los tokenizadores convencionales, lo que reduce la longitud de las secuencias en japones. Su relevancia radica en que demuestra que la tecnica DUS permite escalar modelos pequenos de forma economica (94 horas de entrenamiento en una sola GPU) y mejora de forma medible la perdida de validacion (de 2,536 a 2,393) y el rendimiento en JCommonsenseQA respecto al modelo del que deriva.

Se distribuye bajo licencia MIT, en formato safetensors y BF16, con pesos convertidos a la convencion de nombres de Qwen3. No ha recibido ajuste por instrucciones, por lo que debe utilizarse como base para fine-tuning o como modelo de continuacion de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only compatible con Qwen3 (`Qwen3ForCausalLM`), 48 capas, 16 cabezas, head_dim 64, sin GQA, dimension 1024 |
| Parametros totales | 891,0 M (617 M sin contar embeddings) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | japones (ja), ingles (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (BF16) |

Otros datos tecnicos: vocabulario de 267.818 entradas (matriz redondeada a 267.904), embeddings compartidos con la capa de salida (274,3 M de parametros), RoPE con theta 10.000, RMSNorm pre-norm, QK-Norm, SwiGLU con dimension intermedia 2.816 y sin sesgos. Tamano del repositorio: 1,8 GB.

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only denso con 48 capas, 16 cabezas de atencion de dimension 64 (sin GQA), dimension oculta 1024 y bloque SwiGLU de dimension intermedia 2.816. Incluye RoPE con theta 10.000, RMSNorm en configuracion Pre-Norm, QK-Norm y ausencia total de sesgos. La implementacion original se basa en karpathy/build-nanogpt y los pesos se renombraron a la convencion de Qwen3, verificando que los logits en FP32 coinciden antes y despues de la conversion.

El entrenamiento parte del checkpoint step 17.750 de KototokLM-2-580M-Base (9,31 B tokens, antes del decaimiento de la tasa de aprendizaje). Se aplica Depth Up-Scaling duplicando las 24 capas en el orden `[0..23, 0..23]` sin escalado de pesos ni eliminacion de capas; los embeddings y la RMSNorm final se heredan y no se conserva el estado del optimizador. Tras el DUS la perdida de validacion sube a 3,320 y vuelve a 2,730 en los primeros 500 pasos.

El preentrenamiento adicional usa 12,02 B tokens del dataset `midorin-Linux/kototoklm-cpt-12B` (24 configuraciones, 1 epoca, sin solapamiento con los datos de 580M), repartidos en tres fases: Stage 1 de 2,0 B tokens para reparar las junturas entre capas, Stage 2 de 8,0 B con mayor proporcion de japones y Stage 3 de 2,0 B de datos de alta calidad para el decaimiento. Se optimiza con AdamW (beta1 0,9, beta2 0,95, weight decay 0,1), tasa maxima 5e-4 con esquema WSD (warmup de 1.000 pasos, fase constante y decaimiento lineal en los ultimos 3.818 pasos), z-loss de 1e-4, clipping de gradiente 1,0 y precision mixta BF16 con pesos, gradientes y estado del optimizador en FP32. El lote es de 524.288 tokens por paso (2.048 x 256 secuencias) durante 22.917 pasos, con un coste total de unas 94 horas en una RTX PRO 6000 Blackwell de 96 GB (pasos 0 a 19.000) y una A100 de 40 GB (pasos 19.000 a 22.917).

## Capacidades

- Generacion de texto autoregresiva en japones, ingles y chino, con especial atencion al japones.
- Modelo base sin ajuste por instrucciones: no sigue instrucciones de forma fiable ni mantiene formatos de chat estructurados.
- Razonamiento y conocimiento de sentido comun en japones, medido en JCommonsenseQA.
- Generacion de codigo y resolucion de problemas matematicos basicos, gracias a la inclusion de datos de codigo y matematicas en las tres fases de entrenamiento.
- No dispone de tool calling ni function calling nativo.
- No dispone de modo de razonamiento explicito ni etiquetas think.
- No tiene capacidades de vision, audio ni multimodalidad.
- Capacidad multilingue limitada a los tres idiomas entrenados; el chino tiene una presencia marginal (0,07 B tokens en Stage 1 y practicamente nula en las fases posteriores).
- Tokenizador kototok con vocabulario de 267.818 entradas, optimizado para japones, que reduce el numero de tokens por caracter respecto a tokenizadores BPE convencionales.
- Etiqueta `<|endoftext|>` (ID 267817) usada como separador de documento y como EOS; el tokenizador la anade automaticamente al inicio salvo que se indique `add_special_tokens=False`.

## Casos de uso

- Fine-tuning para tareas japonesas especificas: al ser un modelo base de 891 M con licencia MIT, sirve como punto de partida para ajuste supervisado en clasificacion de texto, resumen o generacion de respuestas en japones, con coste de computo reducido (cabe en una GPU de consumo).
- Continuacion de texto y generacion libre en japones: el modelo produce texto coherente en japones con contexto de 2.048 tokens, adecuado para prototipos de generacion de articulos, descripciones o textos sinteticos.
- Investigacion sobre Depth Up-Scaling: su card documenta de forma detallada el proceso de duplicacion de capas, la recuperacion de la perdida y las curvas por paso, lo que lo convierte en una referencia reproducible para experimentos de escalado de arquitecturas pequenas.
- Evaluacion comparativa de modelos japoneses pequenos: el modelo publica resultados en JCommonsenseQA con una metodologia de evaluacion en estilo de complementacion (0-shot) que puede replicarse para comparar otros modelos de menos de 1.000 M de parametros.
- Generacion de codigo asistida en entornos con recursos muy limitados: con 891 M de parametros y cuantizacion a 8 o 4 bits, puede ejecutarse en CPU o en GPU de gama baja para autocompletado o generacion de fragmentos cortos, aunque sin garantias de calidad comparable a modelos mayores.
- Educacion e investigacion en PLN japones: util como modelo didactico para estudiar tokenizacion con vocabulario grande (267.818 entradas), efectos de DUS y estrategias de decaimiento de la tasa de aprendizaje (WSD).
- Base para destilacion: por su tamano reducido y su licencia permisiva, puede emplearse como alumno o como profesor auxiliar en pipelines de destilacion hacia modelos aun mas pequenos.

## Benchmarks y rendimiento

Los unicos resultados publicados son la perdida de validacion y JCommonsenseQA (validacion, 1.119 preguntas) evaluado en estilo de complementacion 0-shot. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estandar en la informacion disponible.

| Metrica | KototokLM-2-890M-Base | KototokLM-2-580M-Base | Notas |
|---|---|---|---|
| Perdida de validacion (nats/token) | 2,393 | 2,536 | Mismo conjunto de evaluacion (163.840 tokens, mezcla de japones, ingles, codigo y matematicas) |
| JCommonsenseQA `acc_norm` | 0,668 (0,665 con pesos BF16 publicados) | 0,591 | Evaluacion 0-shot por complementacion |
| JCommonsenseQA `acc_sum` | 0,699 (0,697 con pesos BF16 publicados) | 0,626 | Evaluacion 0-shot por complementacion |

Comparativa de JCommonsenseQA con otros modelos, medida con la misma metodologia (0-shot por complementacion):

| Modelo | Parametros | `acc_norm` | `acc_sum` |
|---|---|---|---|
| sbintuitions/sarashina2.2-0.5b | 793 M | 0,735 | 0,721 |
| KototokLM-2-890M-Base | 891 M | 0,668 | 0,699 |
| rinna/japanese-gpt2-medium | 336 M | 0,594 | 0,610 |
| KototokLM-2-580M-Base | 583 M | 0,591 | 0,626 |
| rinna/japanese-gpt2-small | 110 M | 0,535 | 0,561 |
| llm-jp/llm-jp-3-980m | 990 M | 0,515 | 0,677 |
| KototokLM-300M-Base | 292 M | 0,464 | 0,506 |
| llm-jp/llm-jp-3-440m | 447 M | 0,446 | 0,614 |
| rinna/japanese-gpt2-xsmall | 37 M | 0,437 | 0,453 |
| Qwen/Qwen2.5-0.5B | 494 M | 0,430 | 0,469 |

Evolucion durante el entrenamiento (seleccion de pasos):

| Paso | Tokens vistos | Perdida de validacion | `acc_norm` | `acc_sum` |
|---|---|---|---|---|
| 0 (tras DUS) | 0 | 3,320 | 0,599 | 0,553 |
| 2.500 | 1,31 B | 2,677 | 0,593 | 0,624 |
| 5.000 | 2,62 B | 2,621 | 0,616 | 0,641 |
| 10.000 | 5,24 B | 2,596 | 0,630 | 0,659 |
| 15.000 | 7,86 B | 2,591 | 0,632 | 0,673 |
| 19.000 | 9,96 B | 2,594 | 0,647 | 0,681 |
| 21.000 | 11,01 B | 2,453 | 0,674 | 0,690 |
| 22.916 | 12,01 B | 2,393 | 0,668 | 0,699 |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 1,8 GB solo para pesos, mas el coste de la cache KV. Con 2.048 tokens de contexto y 48 capas de 16 cabezas de dimension 64, la cache KV ocupa del orden de decenas de MB, por lo que el total se mantiene por debajo de 3 GB.
- En cuantizacion de 8 bits: alrededor de 1 GB de pesos; en 4 bits: alrededor de 0,6 GB. No se han publicado checkpoints cuantizados oficiales.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente en BF16 (por ejemplo, RTX 3050, RTX 4060, RTX 4090). En entornos de servidor, A100, H100 o RTX PRO 6000 son sobredimensionadas para inferencia, pero utiles para fine-tuning.
- Cabe holgadamente en GPU de consumo, incluidas GPUs integradas con 8 GB o en CPU con llama.cpp si se convierte a GGUF.
- Opciones de despliegue: `transformers` (verificado en versiones 4.57 y 5.27), text-generation-inference y endpoints compatibles segun las etiquetas del Hub. No se ha publicado soporte verificado de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible; la compatibilidad con Qwen3 sugiere que vLLM podria funcionar, pero no esta confirmado.
- Latencia y throughput: no disponibles. El modelo no publica mediciones de latencia ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento JCommonsenseQA (`acc_norm` / `acc_sum`) | Disponibilidad |
|---|---|---|---|---|
| KototokLM-2-890M-Base | 891 M | 2.048 | MIT | 0,668 / 0,699 | Hugging Face, safetensors BF16 |
| sbintuitions/sarashina2.2-0.5b | 793 M | no disponible | no disponible | 0,735 / 0,721 | Hugging Face |
| llm-jp/llm-jp-3-980m | 990 M | no disponible | no disponible | 0,515 / 0,677 | Hugging Face |
| KototokLM-2-580M-Base | 583 M | no disponible | MIT | 0,591 / 0,626 | Hugging Face |
| Qwen/Qwen2.5-0.5B | 494 M | no disponible | no disponible | 0,430 / 0,469 | Hugging Face |

KototokLM-2-890M-Base se situa por detras de sarashina2.2-0.5b en JCommonsenseQA pese a tener mas parametros, pero supera claramente a llm-jp-3-980m en `acc_norm` y a Qwen2.5-0.5B en ambas metricas. Su principal ventaja frente a los demas es la licencia MIT y la documentacion exhaustiva del proceso de entrenamiento.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no responde a comandos ni mantiene conversaciones multi-turno; su uso en produccion requiere fine-tuning previo.
- Ventana de contexto corta (2.048 tokens), insuficiente para tareas que requieran documentos largos o razonamiento extendido.
- Sesgos conocidos: no se han documentado sesgos especificos, pero al entrenarse con datos web en japones, ingles y chino es probable que herede sesgos de esas fuentes. No se ha realizado ninguna evaluacion de sesgo ni de toxicidad.
- Riesgo de alucinacion: elevado, como en cualquier modelo base de este tamano; no dispone de mecanismos de verificacion ni de calibracion de la incertidumbre.
- Limitaciones de idioma: el chino esta practicamente ausente en las fases 2 y 3 del entrenamiento, por lo que su rendimiento en chino sera muy inferior al de japones e ingles. El espanol no esta soportado.
- Restricciones de licencia: MIT permite uso comercial sin restricciones, pero el usuario debe verificar las licencias de los datasets de entrenamiento (fineweb-2-edu-japanese, FineWeb2-HQ, fineweb-edu, DCLM, finepdfs-edu, Wikipedia), que pueden imponer condiciones adicionales sobre los datos derivados.
- Caveat de evaluacion: los resultados de JCommonsenseQA se obtuvieron con un metodo de complementacion 0-shot distinto al de `llm-jp-eval`, por lo que no son directamente comparables con las cifras publicadas por otros modelos en esa suite.
- El modelo no ha sido probado en produccion ni tiene descargas ni likes en el Hub en el momento de la consulta; su madurez y soporte comunitario son minimos.
- La cache KV y el rendimiento en contextos largos no se han medido; el limite de 2.048 tokens esta fijado en la configuracion y no se ha explorado extension mediante RoPE scaling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/midorin-Linux/KototokLM-2-890M-Base
- Modelo base: https://huggingface.co/midorin-Linux/KototokLM-2-580M-Base
- Dataset de preentrenamiento continuado: https://huggingface.co/datasets/midorin-Linux/kototoklm-cpt-12B
- Codigo de entrenamiento: https://github.com/midorin-Linux/KototokLM-2-890M
- Tokenizador kototok: https://github.com/sahenjp/kototok
- Repositorio base de entrenamiento: https://github.com/karpathy/build-nanogpt
