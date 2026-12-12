# Animateus/gemma-4-E2B-ru-en-GGUF

## Resumen

Animateus/gemma-4-E2B-ru-en-GGUF es una cuantizacion GGUF del checkpoint base google/gemma-4-E2B de Google, publicada por el usuario Animateus y pensada para su uso en llama.cpp. Su particularidad no es la cuantizacion en si, sino que el vocabulario original de 262.144 tokens se ha recortado a 88.101 entradas conservando unicamente los tokens relevantes para ruso e ingles estadounidense. El resultado es un fichero Q6_K de 2,34 GB frente a los 3,85 GB de la version sin recortar del mismo autor.

El modelo conserva 2.820.694.819 parametros (el dato de safetensors del modelo base), con licencia Apache 2.0 y las restricciones adicionales de uso de la familia Gemma que Google mantiene. No incluye los codificadores de audio ni de vision del modelo original. Esta pensado para sugerencias de texto en dispositivo dentro de la aplicacion TypeSeer, no para uso conversacional general.

Es relevante porque demuestra una tecnica poco habitual: la poda del vocabulario y de las tablas de embeddings asociadas (token_embd y per_layer_token_embd) como via para reducir el peso de modelos con vocabularios enormes, manteniendo casi intacta la calidad en los idiomas para los que se recorta. Es un checkpoint base, no ajustado por instrucciones, por lo que debe usarse con texto crudo para continuacion, no con formato de chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4 E2B), con tablas de embeddings por token |
| Parametros totales | 2.820.694.819 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K con importance matrix (unico fichero publicado) |
| Idiomas soportados | Ruso e ingles estadounidense (vocabulario recortado); otros idiomas funcionan peor |
| Licencia | Apache 2.0, con Terminos de Uso, Politica de Uso Prohibido y Declaracion de Uso Previsto de Gemma |
| Formato de pesos | GGUF para llama.cpp |
| Vocabulario | 88.101 tokens (recortado desde 262.144) |
| Tamano del fichero | 2,34 GB |
| Codificadores multimodales | No incluidos (sin audio ni vision) |

## Arquitectura y entrenamiento

El modelo base es google/gemma-4-E2B, un transformer de la familia Gemma 4 con 2.820.694.819 parametros. Segun la model card, aproximadamente la mitad de esos parametros corresponden a tablas con una fila por token (embeddings de token y embeddings por capa), lo que explica el enorme vocabulario de 262.144 entradas. El checkpoint distribuido aqui no ha sido reentrenado: se convirtio a bf16 con convert_hf_to_gguf.py de llama.cpp (build b11115), se recorto el vocabulario y se cuantizo a Q6_K usando la misma importance matrix que Animateus/gemma-4-E2B-GGUF.

La innovacion tecnica es la poda del vocabulario. Se conservaron todos los tokens que aparecen al menos 3 veces en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), todos los tokens necesarios para las fusiones del tokenizador que construyen esos tokens, y todos los tokens de control, de byte y ASCII imprimibles. Se eliminaron el resto de filas de token_embd y per_layer_token_embd, junto con las entradas y fusiones correspondientes del tokenizador, renumerando los ids de token y remapeando los ids de tokens especiales. No se indica en la informacion disponible si el modelo base uso RLHF, DPO ni el numero de tokens de entrenamiento.

## Capacidades

- Generacion de texto por continuacion (modelo base, sin ajuste por instrucciones): completa texto crudo, no sigue instrucciones en formato de chat.
- Prediccion de texto en ruso e ingles estadounidense con calidad practicamente identica a la version sin recortar (100,0% y 97,6% de lineas con los mismos tokens, respectivamente).
- Sugerencias de texto en dispositivo: el caso de uso declarado es TypeSeer.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas; otros idiomas se escriben con tokens mas cortos o bytes y se predicen notablemente peor (en polaco, 0,0% de tokens identicos y 11,6% de sugerencias identicas).
- Capacidades especiales: sin vision ni audio (codificadores no incluidos); sin modo thinking documentado.

## Casos de uso

- Sugerencias de texto en teclados moviles: el modelo esta disenado para continuar texto en ruso e ingles con baja latencia (1,9 s para 120 pulsaciones, 0,5 s de CPU, 254 MB de pico de memoria en la medicion del autor), lo que encaja en un teclado que predice la siguiente palabra.
- Autocompletado en editores de texto en dispositivo: al ser un fichero de 2,34 GB y funcionar con llama.cpp, puede ejecutarse localmente sin conexion, util para aplicaciones de escritura que priorizan privacidad.
- Procesamiento de texto en ruso en entornos con recursos limitados: mantiene el 97,6% de sugerencias identicas a la version completa, por lo que sirve para tareas de continuacion y generacion asistida en ruso con un coste de almacenamiento un 39% menor.
- Prototipado de aplicaciones de escritura bilingue ruso-ingles: permite experimentar con generacion de texto en ambos idiomas en un portatil o equipo de gama media sin GPU dedicada.
- Filtrado y completado de texto en pipelines de datos: puede usarse para generar continuaciones de lineas de texto en corpus ruso-ingleses, aunque al ser un modelo base requiere prompts de texto crudo.
- Evaluacion de tecnicas de poda de vocabulario: sirve como referencia para comparar el impacto del recorte en distintos idiomas (el autor publica metricas para ruso, ingles y polaco), util en investigacion sobre compresion de modelos.
- Generacion de texto de bajo coste en produccion con llama.cpp: integrable en servicios que ya usan llama.cpp y necesitan un modelo pequeno y rapido para tareas de continuacion simple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica mediciones propias de su test de continuacion de texto (longitud media, temperatura 0), comparando la version completa con la recortada:

| Idioma | Recortado para el | Mismos tokens | Misma sugerencia | Caracteres ahorrados (completo → recortado) | Primera palabra correcta (completo → recortado) |
|---|---|---|---|---|---|
| Ruso | Si | 100,0% | 97,6% | 1,31 → 1,29 | 36,6% → 36,6% |
| Ingles | Si | 97,6% | 71,8% | 2,36 → 2,38 | 56,0% → 55,8% |
| Polaco | No | 0,0% | 11,6% | 1,75 → 0,36 | 40,4% → 13,3% |

Mediciones de rendimiento del autor con 120 pulsaciones: version completa 2,3 s, 0,9 s de CPU y 372 MB de pico; version recortada 1,9 s, 0,5 s de CPU y 254 MB de pico.

## Requisitos de hardware

- VRAM estimada para inferencia: al ser un fichero Q6_K de 2,34 GB, cabe en GPUs con 3-4 GB de VRAM libres; en CPU funciona con unos 254 MB de pico segun la medicion del autor.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM (por ejemplo, RTX 3050, RTX 4060) es suficiente; tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), y cualquier frontend compatible con GGUF; el autor documenta brew install llama.cpp y llama-cli -hf Animateus/gemma-4-E2B-ru-en-GGUF:Q6_K.
- Latencia y throughput estimados: 1,9 s y 0,5 s de CPU para 120 pulsaciones en el test del autor; no se publican tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vocabulario | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Animateus/gemma-4-E2B-ru-en-GGUF | 2.820.694.819 | no disponible | 88.101 (recortado) | Apache 2.0 + restricciones Gemma | GGUF Q6_K, 2,34 GB |
| Animateus/gemma-4-E2B-GGUF | 2.820.694.819 | no disponible | 262.144 (completo) | Apache 2.0 + restricciones Gemma | GGUF, 3,85 GB |
| google/gemma-4-E2B | 2.820.694.819 | no disponible | 262.144 | Apache 2.0 + restricciones Gemma | safetensors (modelo base) |

No se dispone de datos de rendimiento comparativo con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo base, no ajustado por instrucciones: no debe usarse con formato de chat ni esperar que siga instrucciones.
- El recorte de vocabulario degrada notablemente el rendimiento en idiomas distintos del ruso y el ingles; en polaco el modelo apenas acierta (11,6% de sugerencias identicas).
- No incluye los codificadores de vision ni de audio del modelo original, por lo que no puede procesar imagenes ni audio.
- Riesgo de alucinacion inherente a un modelo de lenguaje base; no se documentan mitigaciones.
- Sesgos conocidos: no documentados en la informacion disponible, aunque el modelo base se entreno con datos web (FineWeb y FineWeb-2) que pueden introducir sesgos.
- Restricciones de licencia: aunque el tag es Apache 2.0, Google aplica los Terminos de Uso, la Politica de Uso Prohibido y la Declaracion de Uso Previsto de Gemma, que siguen aplicando a estos pesos independientemente de quien los redistribuya.
- No es una publicacion oficial de Google; "Gemma" es una marca de Google LLC y el repositorio no esta afiliado ni patrocinado por Google.
- La longitud de contexto no esta documentada en la informacion disponible.
- El vocabulario recortado implica que palabras fuera de el se representan con tokens mas cortos o bytes, lo que puede afectar a la coherencia en textos con terminologia tecnica o nombres propios.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Animateus/gemma-4-E2B-ru-en-GGUF
- Version sin recortar del mismo autor: https://huggingface.co/Animateus/gemma-4-E2B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Terminos de Uso de Gemma: https://ai.google.dev/gemma/terms
- Politica de Uso Prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
- Declaracion de Uso Previsto de Gemma: https://ai.google.dev/gemma/intended_use_statement
