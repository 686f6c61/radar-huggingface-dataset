# jawdwdhwywyda/Muse-Glimmer-1.5-30B-NVFP4-assistant

## Resumen

Muse Glimmer 1.5 es un modelo de lenguaje causal denso de aproximadamente 29.600 millones de parametros desarrollado por Meta Superintelligence Labs y publicado en diciembre de 2026. Esta ficha corresponde concretamente a `Muse-Glimmer-1.5-30B-NVFP4-assistant`, un drafter DFlash-2 cuantizado en NVFP4 de aproximadamente 2.800 millones de parametros, cinco capas y entrenamiento QAT W4A16, disenado para decodificacion especulativa sobre el modelo principal `meta-models/Muse-Glimmer-1.5-30B-NVFP4`.

El drafter no sustituye al modelo principal: propone secuencias candidatas que el modelo objetivo verifica en paralelo, lo que acelera la inferencia autoregresiva sin modificar la distribucion final de salida. Es relevante ahora porque el modelo base, con 1M+ tokens de contexto, codificacion agentica y soporte multimodal de entrada, esta pensado para despliegue local en hardware de consumo, y la decodificacion especulativa es el mecanismo central para obtener latencias aceptables en esos entornos.

La familia Muse Glimmer 1.5 se distribuye bajo licencia Apache 2.0 con dos esquemas cuantizados QAD: NVFP4, para GPU NVIDIA Blackwell, e INT4, para hardware con operaciones INT8 nativas. Ambos se acompanan de drafter DFlash-2 y de un encoder perceptivo cuantizado en precision mixta. El repositorio ocupa 1,9 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter DFlash-2 (transformer causal, 5 capas) para decodificacion especulativa; el modelo objetivo es un transformer causal denso con encoder perceptivo ViT-G/14 |
| Parametros totales | No disponible para este drafter en la model card; el modelo base declara ~29,6B (incluido encoder de vision). El drafter se describe como de ~2,8B |
| Parametros activos | No aplica: arquitectura densa, no MoE |
| Longitud de contexto | No especificada para el drafter; el modelo base soporta 1M+ tokens |
| Tipos de cuantizacion | NVFP4 (W4A16 con bloques 1x16, escalas de bloque FP8 y escala de tensor FP32) en atencion, MLP y proyeccion de caracteristicas; sin cuantizacion de activaciones ni de KV cache en el drafter. La variante emparejada usa INT4 W4A16 con group size 256 |
| Idiomas soportados | No disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (tags del repositorio); 8-bit; modelopt |

## Arquitectura y entrenamiento

El drafter DFlash-2 es una red de cinco capas y aproximadamente 2.800 millones de parametros que se acopla al modelo objetivo para proponer tokens candidatos. Sus pesos se cuantizaron mediante entrenamiento consciente de cuantizacion (QAT) en regimen W4A16: pesos NVFP4 en atencion, MLP y proyeccion de caracteristicas, con activaciones y KV cache sin cuantizar. La cuantizacion NVFP4 emplea bloques de 1x16, escalas de bloque en FP8 y una escala de tensor en FP32.

El modelo base sobre el que opera es un transformer causal denso de 29,6B parametros con dimension oculta 6656, 52 capas, patron de atencion [Local, Local, Local, Global] repetido con ventana deslizante de 2048, atencion con compuerta, 32 cabezas Q y 2 KV (GQA 16:1), dimension de cabeza 128, FFN SwiGLU con dimension intermedia 19.968 y RoPE con theta 500.000 aplicado solo en capas locales. Incorpora un encoder perceptivo ViT-G/14 de ~1,8B parametros, 50 capas, anchura 1536 y parche de 14, con hasta 4096 tokens visuales por imagen, vocabulario de 202.048 entradas y corte de conocimiento el 28 de febrero de 2026. El entrenamiento emplea contenido multimodal de fuentes publicas, datos de terceros e informacion de productos y servicios de Meta, curado por redes de proveedores externos y personal de Meta; no se detalla el numero de tokens, la composicion exacta del dataset ni si hubo RLHF o DPO.

La innovacion destacable es la combinacion de destilacion consciente de cuantizacion (QAD) con decodificacion especulativa DFlash-2 y un encoder perceptivo en precision mixta, lo que permite servir el modelo en hardware local con perdida de precision acotada: segun la model card, NVFP4 presenta una perdida media de precision del 1,3 % frente al 2,0 % de INT4. Ademas se publica el motor *muse-inference*, basado en PyTorch, ExecuTorch y Helion, con fusion de kernels y servidor HTTP local.

## Capacidades

- Generacion de texto autoregresiva acelerada mediante decodificacion especulativa DFlash-2, con verificacion por parte del modelo objetivo NVFP4.
- Razonamiento y codigo en el modelo base, orientado a tareas agenticas de varios pasos con trazas de razonamiento mas concisas.
- Soporte de tool calling y function calling en el ecosistema *muse-inference*, segun la model card.
- Entrada multimodal de texto, imagen y video; salida exclusivamente de texto.
- Contexto extendido de 1M+ tokens en el modelo base, reforzado con entrenamiento en contexto largo.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de pensamiento o etiquetas think: no disponible en la informacion proporcionada.
- El drafter en si no es un modelo autonomo: solo aporta aceleracion de inferencia y no debe usarse como generador independiente.

## Casos de uso

- Servidor local de asistente de codigo: cargar `Muse-Glimmer-1.5-30B-NVFP4` junto con este drafter en *muse-inference* para reducir el coste por token en tareas de autocompletado y edicion de codigo, donde la propuesta especulativa acierta mas y amortiza la verificacion.
- Ejecucion de agentes de varios pasos en estaciones de trabajo con GPU Blackwell: el modelo base soporta tool calling y el drafter acelera las trazas largas de razonamiento que dominan este tipo de flujos.
- Analisis de repositorios extensos: con 1M+ tokens de contexto, el modelo base puede ingerir arboles de codigo completos y el drafter reduce la latencia de las respuestas generadas sobre ese contexto.
- Asistencia documental con imagenes y video: transcripciones, resumenes y preguntas sobre capturas o fotogramas, aprovechando las entradas multimodales del modelo base.
- Evaluacion comparativa de cuantizaciones en investigacion: servir el mismo modelo con NVFP4 y con INT4 y medir aceptacion del drafter y perdida de calidad, como referencia de despliegue en distintos chips.
- Despliegue aislado en hardware de consumo: un runtime sin aceleracion nativa NVFP4 puede servir el formato de pesos en W4A16 con activaciones BF16 o FP16, manteniendo memoria similar a la variante INT4.
- Pruebas de integracion en CI: levantar el servidor HTTP local de *muse-inference* para validar pipelines agenticos y de tool calling antes de pasar a produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta la perdida media de precision de las cuantizaciones frente al modelo BF16: 1,3 % para NVFP4 y 2,0 % para INT4, sin detallar las tareas evaluadas ni los modelos de comparacion.

## Requisitos de hardware

- El drafter DFlash-2 (~2,8B parametros) en NVFP4 W4A16 requiere del orden de 1,8-2 DB de memoria para sus pesos; el repositorio pesa 1,9 GB. No se puede inferir un requisito de VRAM unico, porque debe ejecutarse junto al modelo objetivo.
- El modelo objetivo de ~29,6B en NVFP4 necesita aproximadamente 16-18 GB solo para los pesos, mas KV cache y activaciones; la model card indica que NVFP4 e INT4 tienen consumos de memoria similares.
- Aceleracion nativa NVFP4: GPU NVIDIA Blackwell con Tensor Cores NVFP4. La variante INT4 (INT4w/INT8a) apunta a hardware con operaciones INT8 nativas, como Apple M5+ con Neural Accelerators, NVIDIA anteriores a Blackwell, GPU AMD o Intel y CPU.
- Runtimes sin aceleracion NVFP4 o INT8 nativa pueden servir ambos formatos en W4A16 con activaciones BF16 o FP16, con mayor memoria y menor rendimiento.
- Encoder perceptivo en PTQ de precision mixta: NVFP4 en la proyeccion ascendente del MLP y MXFP8 en atencion y proyeccion descendente del MLP; en la variante INT4/INT8 se corresponde con `Q4_1` y `Q8_0` en GGUF.
- Opciones de despliegue: *muse-inference* (PyTorch, ExecuTorch, Helion) con servidor HTTP local; la model card indica que el soporte nativo de Muse Glimmer 1.5 en motores upstream llegara mas adelante, y enlaza una guia de inicio temporal. La compatibilidad con vLLM, llama.cpp, Ollama o TGI no esta confirmada en la informacion disponible.
- Latencia y throughput: no disponibles; no se publican numeros de tokens por segundo ni factores de aceleracion del drafter.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Estado |
|---|---|---|---|---|---|
| `jawdwdhwywyda/Muse-Glimmer-1.5-30B-NVFP4-assistant` (este repo) | ~2,8B (drafter DFlash-2) | No especificado | NVFP4 W4A16 | Apache 2.0 | 0 descargas, 0 likes |
| `meta-models/Muse-Glimmer-1.5-30B-NVFP4` | ~29,6B (incluye encoder) | 1M+ | NVFP4, INT4 | Apache 2.0 | Modelo objetivo de este drafter |
| `meta-models/Muse-Glimmer-1.5-30B` | ~29,6B (incluye encoder) | 1M+ | BF16 (referencia) | Apache 2.0 | Variante de precision completa |

No se dispone en la informacion proporcionada de resultados de rendimiento para comparar frente a drafters de otros proveedores ni frente a alternativas de la misma categoria con datos verificables.

## Limitaciones y advertencias

- El repositorio parece un artefacto de publicacion de terceros: el autor es `jawdwdhwywyda`, con 0 descargas y 0 likes, y creado el 30 de diciembre de 2026, mientras que el modelo base pertenece a `meta-models`. Conviene verificar procedencia e integridad antes de usarlo en produccion.
- El drafter no es utilizable de forma autonoma: requiere el modelo objetivo NVFP4 y un runtime que implemente decodificacion especulativa DFlash-2.
- La model card no documenta numero de parametros exacto del drafter, idiomas soportados, benchmarks ni requisitos de hardware para el conjunto.
- La cuantizacion NVFP4 solo acelera en GPU NVIDIA Blackwell; en otros hardware se sirve en W4A16 con activaciones BF16 o FP16, con mayor consumo de memoria y menor rendimiento.
- El modelo base acepta hasta 4096 tokens visuales por imagen; el impacto en la latencia de inferencia no esta cuantificado en la informacion disponible.
- Riesgo de alucinacion en generacion de codigo y en tool calling: no hay datos publicados de evaluacion de fiabilidad, y las trazas de razonamiento mas cortas no garantizan verificacion correcta de las llamadas a herramientas.
- Sesgos conocidos: no disponibles; el entrenamiento incluye datos de productos y servicios de Meta y de redes de proveedores externos, pero no se publica una evaluacion de sesgos.
- La licencia Apache 2.0 permite uso comercial, pero deben cumplirse sus obligaciones de atribucion y inclusion de la licencia; no se documentan restricciones adicionales de uso aceptable en la informacion proporcionada.
- Existencia de un aviso en la model card sobre una guia de inicio temporal hasta que los motores upstream incorporen soporte nativo; las APIs y formato de pesos pueden cambiar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jawdwdhwywyda/Muse-Glimmer-1.5-30B-NVFP4-assistant
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Modelo completo: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Guia de inicio: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Coleccion Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Paper del encoder perceptivo: https://arxiv.org/abs/2504.13181
- Paper sobre escalas NVFP4 en KV cache: https://arxiv.org/abs/2609.19969
- Blog de DFlash-2: https://inco.ai/blog/dflash2/
- Articulo de NVIDIA sobre quantization-aware training: https://developer.nvidia.com/blog/how-quantization-aware-training-enables-low-precision-accuracy-recovery/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
