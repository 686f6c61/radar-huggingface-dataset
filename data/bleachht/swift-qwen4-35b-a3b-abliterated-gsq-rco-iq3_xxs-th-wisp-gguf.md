# bleachht/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-IQ3_XXS-TH-Wisp-GGUF

## Resumen

Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-IQ3_XXS-TH-Wisp-GGUF es una cuantizacion GGUF de un fine-tune del modelo Qwen4-35B-A3B de Alibaba, orientada a inferencia eficiente en memoria y a la generacion de respuestas en tailandes. El autor, bleachht, parte del fine-tune Swift de UkisAI (que reduce a la mitad los tokens de razonamiento), aplica la ablacion de huihui-ai (que elimina la direccion de rechazo de los pesos) y anade un parche de cabeza de salida Wisp v3.5 para corregir la deriva de script en tailandes.

Se trata de un modelo de arquitectura MoE (mezcla de expertos) con 35.000 millones de parametros totales y 3.000 millones activos por token, lo que permite servir el modelo con un coste computacional por token relativamente bajo. La cuantizacion IQ3_XXS reduce el peso a unos 15,7 GB, lo que hace viable su ejecucion en una GPU de consumo de 12 GB combinada con RAM del sistema.

La relevancia de esta ficha radica en que combina cuatro transformaciones sobre el modelo base (fine-tune, ablacion, parche de idioma y cuantizacion agresiva) y en que el autor documenta con detalle el proceso y las mediciones de rendimiento sobre un motor especifico (Basalt-RTX40). Es un caso representativo de la cadena de derivaciones que caracteriza al ecosistema open source actual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), derivada de Qwen4-35B-A3B |
| Parametros totales | 35.000 millones (aproximado, segun nombre del modelo) |
| Parametros activos | 3.000 millones (aproximado, segun nombre del modelo) |
| Longitud de contexto | 233.000 tokens probados por el autor; el ejemplo de llama.cpp usa 32.768 |
| Tipos de cuantizacion | IQ3_XXS (shard 1); cabeza de salida en Q8_0; n-gram table en BF16 o Q8_0; proyector visual en BF16 |
| Idiomas soportados | Tailandes (th), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (multi-shard, 2 ficheros) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos con 35.000 millones de parametros totales y 3.000 millones activos por token, lo que reduce el coste de inferencia respecto a un modelo denso del mismo tamano. Sobre esa base, UkisAI aplico un fine-tune denominado Swift, disenado para reducir aproximadamente a la mitad los tokens de razonamiento empleados en la generacion. Posteriormente, huihui-ai aplico una ablacion que proyecta fuera de los pesos la direccion de rechazo, de modo que el modelo responde a solicitudes que el original rechazaria.

La contribucion especifica de esta ficha es el parche Wisp v3.5 sobre la cabeza de salida. El autor parte del GGUF abliterado de huihui-ai, toma el `lm_head.weight` en BF16 del Qwen4-35B-A3B original y ejecuta Wisp con un detector Ridge de rango 3 y una mascara de 248.320 tokens, con un cambio relativo de 0,272 en la cabeza. El resultado se escribe en Q8_0 y los otros 910 tensores se copian byte a byte. El objetivo del parche es suprimir la aparicion de caracteres chinos u otros scripts extranos, la union indebida de subpalabras en ingles y las fugas posteriores a las etiquetas think en respuestas en tailandes. No se dispone de informacion sobre el volumen de tokens de entrenamiento ni sobre la composicion del dataset.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento reducido (fine-tune Swift), lo que disminuye el numero de tokens de razonamiento por respuesta.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con proyector visual separado en BF16.
- Generacion de codigo y matematicas, heredada de las capacidades del modelo base Qwen4.
- Soporte de conversaciones multi-turno con contexto largo, con hasta 233.000 tokens probados.
- Generacion en tailandes con correccion de deriva de script mediante el parche Wisp v3.5.
- Generacion en ingles como segundo idioma declarado.
- Capacidad de respuesta sin rechazo en solicitudes que el modelo original denegaria, por efecto de la ablacion.
- Soporte de decodificacion especulativa mediante MTP y DFlash 2 en el motor Basalt.

## Casos de uso

- Atencion al cliente en tailandes: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a su ventana de hasta 233.000 tokens y al parche Wisp, que evita la mezcla de scripts en las respuestas.
- Procesamiento de documentos escaneados con OCR y comprension visual: la torre de vision en BF16 permite extraer y resumir informacion de imagenes dentro de un pipeline de digitalizacion.
- Generacion de codigo en produccion: las capacidades heredadas de Qwen4 permiten autocompletar y revisar codigo, con la ventaja de un coste por token reducido al activar solo 3.000 millones de parametros.
- Asistente local en una estacion de trabajo: con 12 GB de VRAM y unos 30 GB de RAM del sistema, el modelo se puede servir en una RTX 4070 Ti para tareas de asistencia sin conexion.
- Investigacion sobre alineacion y seguridad: al estar abliterado, sirve para estudiar el comportamiento de modelos sin la direccion de rechazo y para evaluar mecanismos de salvaguarda externos.
- Traduccion y localizacion th-en: el parche de cabeza de salida reduce las fugas de caracteres extranjeros, lo que mejora la calidad de las traducciones al tailandes.
- Despliegue en entornos con recursos limitados: la cuantizacion IQ3_XXS y el reparto de expertos entre VRAM y CPU permiten ejecutar un MoE de 35.000 millones en hardware de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor si documenta mediciones de velocidad en un RTX 4070 Ti de 12 GB con el motor Basalt-RTX40:

| Metrica | Valor medido |
|---|---|
| Decodificacion en respuestas cortas | 170-180 tok/s |
| Prefill a 233K tokens de contexto | ~38 s |
| Decodificacion a 233K tokens de contexto | 140-150 tok/s |
| Prueba de aguja (needle test) a 233K | 12/12 |
| Comparativa Basalt vs Strata (SC117) | 131 vs 123 tok/s (version temprana); 170 vs 123 tok/s (version actual) |
| Tareas de vision (Basalt vs Strata) | 89 s vs 167 s |

El autor indica que no ha comparado el rendimiento con llama.cpp.

## Requisitos de hardware

- VRAM estimada: 12 GB para el shard 1 en IQ3_XXS con reparto de expertos entre GPU y CPU; el pack Basalt completo ocupa unos 29 GB de disco.
- GPU recomendadas: NVIDIA RTX 40 (Ada, sm_89) con 12 GB o mas para el motor Basalt-RTX40; para RTX 50 (Blackwell) se indica el Basalt upstream; otras GPU deben usar el GGUF con llama.cpp o LM Studio.
- RAM del sistema: unos 30 GB libres junto a la GPU de 12 GB.
- Software: CUDA Toolkit 13 y Python 3.12 o superior para Basalt; llama.cpp con soporte de Qwen4 para el GGUF.
- Opciones de despliegue: llama.cpp (con `--ple` para la n-gram table y `--mmproj` para vision), LM Studio, Basalt-RTX40.
- Latencia y throughput: 170-180 tok/s en decodificacion corta y 140-150 tok/s a contexto largo en el hardware medido; no hay datos de latencia en otras configuraciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este modelo (Swift-Qwen4-35B-A3B abliterated Wisp) | 35B totales / 3B activos | 233K probados | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | Apache 2.0 | Pesos originales en Hugging Face |
| ukisai/Swift-Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | Apache 2.0 | Fine-tune en Hugging Face |
| huihui-ai/Huihui-Qwen4-35B-A3B-abliterated | 35B totales / 3B activos | no disponible | Apache 2.0 | GGUF abliterado en Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta abliterado: responde a solicitudes que el original rechazaria, por lo que requiere salvaguardas externas antes de exponerlo a terceros.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no cuantificado en la informacion disponible.
- El parche Wisp v3.5 esta disenado para tailandes; su efecto sobre otros idiomas no esta documentado.
- La cuantizacion IQ3_XXS introduce perdida de precision respecto a los pesos originales en BF16.
- El autor no ha probado este GGUF concreto en llama.cpp ni en LM Studio; solo lo ha validado en Basalt-RTX40 tras conversion a `.basalt`.
- El shard 2 (n-gram table) y el proyector visual no se incluyen en este repositorio y deben obtenerse del repositorio de UkisAI.
- El rendimiento medido corresponde a una unica configuracion de hardware (RTX 4070 Ti de 12 GB) y no es extrapolable a otras GPU.
- La licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado recae en el usuario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bleachht/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-IQ3_XXS-TH-Wisp-GGUF
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Fine-tune Swift de UkisAI: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- GGUF de UkisAI: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF
- Abliteracion de huihui-ai: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated-GGUF
- Pack Basalt de estos pesos: https://huggingface.co/bleachht/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-IQ3_XXS-TH-Wisp-Basalt
- Motor Basalt-RTX40: https://github.com/FahadAlAlawi/basalt-RTX40
- Motor Basalt upstream: https://github.com/jesdga95/basalt
