# koldfrontier/tinfield-1-swift-ablit-q5km-gguf

## Resumen

Tinfield-1 Swift Abliterated Q5_K_M es una cuantización GGUF del modelo base badtheorylabs/Tinfield-1, un transformer denso de aproximadamente 177 mil millones de parámetros, a la que se le han aplicado dos LoRA publicadas (Swift-1.5 y Abliterated) antes de comprimir los pesos a formato Q5_K_M. El autor de la ficha, koldfrontier, distribuye el resultado como un único archivo GGUF de 118,2 GB pensado para runtimes compatibles con llama.cpp, LM Studio y Ollama, además de una variante en formato propietario `.basalt` para el motor Basalt/Lapilli.

El interés de esta publicación no reside en el modelo base, sino en la receta de cuantización: llama.cpp rechaza los K-quants cuando la anchura de fila no es múltiplo de 256, lo que afecta a las proyecciones down de los expertos y al embedding por capa. El autor fija explícitamente esos tensores a `q5_1` e `iq4_nl`, respectivamente, y publica el recetario completo junto a un informe de compilación. Según las mediciones declaradas con `basalt-bench --quality 16`, el pack obtiene una perplejidad de 2,1147 frente a 2,1877 del pack Qwen al que sustituye, con una divergencia KL un 15,3 % inferior.

La relevancia actual es doble: por un lado, demuestra una técnica reproducible para cuantizar arquitecturas con anchuras de fila irregulares sin degradar la calidad; por otro, la componente "abliterated" elimina la dirección de rechazo del modelo, lo que lo hace atractivo para investigación sobre alineamiento y para entornos donde se requiere baja tasa de negativas, aunque el propio autor reconoce que ese efecto no está respaldado por baterías de evaluación formales. La licencia es la Qwen Community 1.0, que permite redistribuir derivados con atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Tinfield-1); sin confirmar detalles de atención en la informacion disponible |
| Parametros totales | 176.943.899.520 (~177 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q5_K_M con overrides: `ffn_down_exps` y `ffn_down_shexp` en q5_1, `per_layer_token_embd` en iq4_nl |
| Idiomas soportados | No disponible |
| Licencia | Qwen Community 1.0 (license_name: qwen-community-1.0) |
| Formato de pesos | GGUF (archivo unico de 118.202.877.376 bytes, SHA256 `689117960c3f7acb1d2e6a759f73170e5e6a53c39e067cbc1ac15cf05272ee43`) |

## Arquitectura y entrenamiento

El modelo base Tinfield-1 es un transformer denso de unos 177 mil millones de parámetros. La model card no detalla la composición del dataset de entrenamiento, el número de tokens, ni si hubo fases de RLHF o DPO; tampoco especifica innovaciones de atención o decodificación. Lo que sí documenta es el proceso de fusión: sobre Tinfield-1 se aplicaron dos LoRA publicadas, `nchapman/Qwen3.8-Flash-Next-Swift-1.5-LoRA` y `nazeshinjite/Qwen3.8-Flash-Next-Abliterated-LoRA`, y el resultado se cuantizó una sola vez a Q5_K_M.

La innovación técnica destacable está en la receta de cuantización. Los K-quants de llama.cpp exigen anchuras de fila múltiplo de 256; las proyecciones down de los expertos (640 columnas) y `per_layer_token_embd` (160 columnas) no cumplen esa condición, por lo que el build las fija a `q5_1` e `iq4_nl` respectivamente. El recetario se publica como `tensortypes-q51.txt` en el repositorio hermano en formato `.basalt`, junto a un informe de compilación completo. El autor advierte que ambas LoRA se derivaron sobre el modelo base, no sobre Tinfield, de modo que el resultado es "Tinfield + esos dos deltas", no una ablación calculada desde las activaciones propias de Tinfield.

## Capacidades

- Generación de texto conversacional en formato multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y respuesta directa: las tres pruebas puntuales realizadas respondieron sin rechazo, según el autor.
- Reducción de negativas por abliteración: se aplicó una dirección de rechazo sobre el modelo fusionado.
- Compatibilidad con tooling de inferencia local: llama.cpp, LM Studio y Ollama.
- Compatibilidad con endpoints: el tag `endpoints_compatible` sugiere integración con infraestructura de serving estándar.
- Capacidades multilingües: no disponible.
- Tool calling, function calling, agentes, visión, audio o modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre alineamiento y abliteración: el modelo permite estudiar cómo se comporta un transformer de 177 B tras eliminar la dirección de rechazo, comparando respuestas con el base sin ablacionar en experimentos controlados.
- Despliegue local en estaciones de trabajo con llama.cpp: el GGUF único se carga directamente en llama.cpp o LM Studio, lo que facilita probar un modelo de gran tamaño sin infraestructura de serving dedicada.
- Evaluación de recetas de cuantización: el recetario `tensortypes-q51.txt` y las métricas de perplejidad y KL sirven como referencia reproducible para quien cuantice arquitecturas con anchuras de fila irregulares.
- Generación de texto conversacional en entornos con requisitos de baja tasa de negativas: útil en escenarios de escritura creativa o generación de contenido donde los rechazos sistemáticos resultan disruptivos, siempre con revisión humana.
- Benchmarking comparativo de packs GGUF: las cifras de PPL, KL y top-1 agreement permiten contrastar este pack con otras cuantizaciones del mismo modelo base en pipelines de evaluación propios.
- Sustitución de un pack Qwen en un pipeline existente: el autor lo presenta explícitamente como reemplazo del pack Qwen que reemplaza, con métricas medidas contra ese mismo pack, lo que simplifica la migración en despliegues que ya usan esa familia.

## Benchmarks y rendimiento

Mediciones declaradas por el autor con `basalt-bench --quality 16`, corpus de 16 chunks y 4.080 filas puntuadas, contra una base de divergencia KL construida con los pesos F16 del propio modelo.

| Metrica | Este modelo | Pack Qwen sustituido | Delta |
|---|---:|---:|---:|
| Perplejidad | 2,1147 | 2,1877 | 3,3 % inferior |
| Divergencia KL | 0,09644 | 0,11384 | 15,3 % inferior |
| Top-1 agreement | 91,96 % | 91,52 % | +0,44 puntos |

El F16 fusionado puntúa 2,0507 de perplejidad, por lo que la cuantización cuesta 0,064 puntos (3,1 %); el resto de la brecha corresponde al modelo, no a la compresión. El autor advierte que ambos packs se evaluaron contra sus propias bases F16, de modo que la perplejidad es comparable directamente pero la KL y el top-1 comparan referencias distintas y son solo indicativos. La decodificación en 2x V100-SXM2 con el motor Basalt midió 61,6 tokens/s; el rendimiento en llama.cpp diferirá. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF pesa 118,2 GB, por lo que se necesita al menos esa cantidad de memoria, ya sea en VRAM o repartida entre VRAM y RAM del sistema.
- GPU recomendadas: para carga completa en VRAM, configuraciones multi-GPU con 2x A100 80 GB, 2x H100 80 GB o 2x V100 32 GB (el autor midió decodificación en 2x V100-SXM2). Una RTX 4090 de 24 GB no puede alojar el modelo completo.
- ¿Cabe en GPU de consumo? No en una sola unidad. Es viable en configuraciones multi-GPU de gama alta o mediante offloading parcial a RAM del sistema con llama.cpp.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama y el motor Basalt/Lapilli (este último con el archivo `.basalt` del repositorio hermano).
- Latencia y throughput: 61,6 tokens/s en 2x V100-SXM2 con el motor Basalt; el rendimiento en llama.cpp no está medido en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---:|---|---|---|---|
| Tinfield-1 Swift Ablit Q5_K_M (este) | ~177 B | No disponible | GGUF Q5_K_M | Qwen Community 1.0 | Abliterado, dos LoRA fusionadas, PPL 2,1147 |
| Pack Qwen sustituido (referencia del autor) | No disponible | No disponible | No disponible | No disponible | PPL 2,1877, KL 0,11384, top-1 91,52 % |
| Tinfield-1 F16 fusionado | ~177 B | No disponible | F16 (no publicado) | Qwen Community 1.0 | PPL 2,0507, fuente de la cuantización |
| Tinfield-1 base (badtheorylabs) | ~177 B | No disponible | No disponible | Qwen Community 1.0 | Sin LoRA Swift ni abliteración |

No se dispone de datos de benchmarks estándar ni de especificaciones de contexto para establecer comparaciones con modelos de otras familias de tamaño similar.

## Limitaciones y advertencias

- La abliteración no está respaldada por evaluaciones formales: no hay batería HarmBench ni XSTest, solo tres pruebas puntuales que respondieron sin rechazo.
- Ambas LoRA se derivaron sobre el modelo base, no sobre Tinfield, por lo que la ablación no refleja las activaciones propias del modelo final.
- Riesgo de alucinación: no evaluado en la información disponible; un modelo de 177 B sin benchmarks publicados requiere validación propia antes de producción.
- El F16 de origen no está publicado (354 GB); habría que reconstruirlo desde los shards upstream, lo que complica la reproducibilidad exacta.
- Idiomas soportados y longitud de contexto no documentados: no se puede garantizar comportamiento multilingüe ni conversaciones de contexto largo.
- Licencia Qwen Community 1.0: permite redistribuir derivados con atribución, pero conviene revisar sus cláusulas de uso comercial y las licencias propias de cada LoRA antes de desplegar.
- Este repositorio distribuye pesos cuantizados, es decir, una copia modificada, no el checkpoint original.
- El rendimiento medido (61,6 tokens/s) corresponde al motor Basalt sobre 2x V100; en llama.cpp será distinto y no está cuantificado.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, sin validación independiente por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/koldfrontier/tinfield-1-swift-ablit-q5km-gguf
- Variante en formato Basalt: https://huggingface.co/koldfrontier/tinfield-1-swift-ablit-q5km-basalt
- Recetario de cuantización: https://huggingface.co/koldfrontier/tinfield-1-swift-ablit-q5km-basalt/blob/main/tensortypes-q51.txt
- Modelo base: https://huggingface.co/badtheorylabs/Tinfield-1
- LoRA Swift-1.5: https://huggingface.co/nchapman/Qwen3.8-Flash-Next-Swift-1.5-LoRA
- LoRA Abliterated: https://huggingface.co/nazeshinjite/Qwen3.8-Flash-Next-Abliterated-LoRA
- Licencia Qwen Community 1.0: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE
