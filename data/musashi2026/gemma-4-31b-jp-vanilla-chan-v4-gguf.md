# musashi2026/Gemma-4-31B-JP-Vanilla-chan-v4-GGUF

## Resumen

Gemma-4-31B-JP-Vanilla-chan-v4-GGUF es una distribucion cuantizada en formato GGUF del modelo Gemma-4-31B-JP-Vanilla-chan-v4, un derivado de google/gemma-4-31B-it afinado y modificado por el usuario musashi2026 para conversacion y escritura creativa en japones. El modelo parte de los 30,47 mil millones de parametros del Gemma 4 de 31B y sustituye parte de la atencion por atencion lineal y compuertas de salida de bajo rango para mejorar el mantenimiento de contexto largo en roleplay y ficcion.

El repositorio ofrece tres niveles de cuantizacion pensados para GPUs de 24 GB, 16 GB y 12 GB, con un peso de 19,22 GiB, 11,83 GiB y 7,84 GiB respectivamente. La variante de 12 GB reduce el modelo a 24,52B parametros mediante poda no uniforme de FFN y destilacion desde el modelo padre. Se trata de un modelo solo de texto, con vocabulario recortado de 262.144 a 140.768 tokens y el codificador de imagenes eliminado.

Su relevancia practica reside en que permite ejecutar un modelo de 31B en GPUs de consumo con contexto de 16K, algo que el BF16 original (unos 60 GiB) no permite. Es importante destacar que los GGUF incluyen modificaciones estructurales en la atencion que requieren un llama.cpp parcheado, por lo que no cargan en builds estandar de llama.cpp, Ollama o LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de 60 capas con atencion hibrida (atencion lineal KDA en 6 capas, atencion con ventana deslizante de 1.024 tokens en 50 capas, atencion global en 10 capas) y compuertas de salida de bajo rango |
| Parametros totales | 30.467.975.868 en las versiones de 24 GB y 16 GB; 24,52B en la version Slim de 12 GB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No especificada de forma explicita; las pruebas de rendimiento se realizan con 16K tokens de contexto |
| Tipos de cuantizacion | Q5/Q6 mixto (5,42 BPW) para 24 GB; IQ4/IQ3 mixto (3,33 BPW) para 16 GB; IQ3/IQ2 mixto (2,74 BPW) para 12 GB; gates fijados a Q8_0 |
| Idiomas soportados | Japones (ja) e ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con parche requerido en llama.cpp); pesos padre en BF16 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Gemma 4 de google/gemma-4-31B-it, con 60 capas, y sobre ella aplica varias modificaciones. Se recorta el vocabulario a 140.768 tokens (japones, ingles y simbolos) y se elimina el codificador de imagenes, quedando un modelo solo de texto. Se sustituyen 6 de las 50 capas con ventana deslizante (L10, L12, L15, L20, L48 y L54) por atencion lineal KDA con 64 cabezas de dimension 128 y kernel de convolucion 4, con una memoria de estado fija de 25,7 MiB. Las 10 capas de atencion global pasan a separar K y V con un `v_proj` independiente, y en 9 de ellas (todas menos la capa L59) se anade una compuerta de salida de rango 128 tras la SDPA para reducir ruido de atencion en contextos largos.

El ajuste se orienta a conversacion en japones y escritura creativa: se ajusta localmente la direccion de rechazo en proyecciones de salida y capas FFN seleccionadas, reduciendo los rechazos en pruebas de comportamiento danino en japones del 97,1% al 1,0%, y se elimina la mezcla de registros no solicitados (del 14,6% al 0,0%). Tras las modificaciones se realiza una destilacion y realineado con las `o_proj` de las 10 capas globales congeladas. La version Slim de 12 GB aplica poda no uniforme de FFN (anchuras de hasta 21.248 en las capas 22 a 42 y en torno a 10.240 en el resto, media de 15.360), seguida de destilacion de distribucion de salida y destilacion on-policy, e incorpora una lente de correccion de salida de bajo rango (+10,9 MiB) ajustable con `LLAMA_OUTPUT_LENS_SCALE`.

## Capacidades

- Generacion de texto en japones e ingles, con enfasis en conversacion natural y escritura creativa en japones.
- Mantenimiento de contexto y de personajes en conversaciones largas de hasta 16K tokens (roleplay y ficcion).
- Inferencia del contenido entre lineas y coherencia de ambientacion en textos largos.
- Razonamiento basico y aplicacion de reglas nuevas, con y sin modo de razonamiento activado.
- Generacion de codigo y matematicas: no hay informacion especifica en la documentacion disponible.
- Soporte de tool calling y function calling: no documentado.
- Soporte de agentes y razonamiento multipaso: no documentado.
- Vision, audio u otras modalidades: no disponible (el codificador de imagenes fue eliminado).
- Modo de conversacion compatible con endpoints (`endpoints_compatible`), segun las etiquetas del repositorio.

## Casos de uso

- Roleplay y personajes interactivos de contexto largo: la atencion lineal y las compuertas de salida permiten sostener 16K tokens de historial manteniendo el registro del personaje, con tasas de generacion de 38 a 75 tok/s segun la variante.
- Escritura creativa y ficcion asistida: el modelo fue afinado para estilo japones natural y para evitar mezclar registros ajenos al solicitado, algo util en la generacion de novelas o dialogos.
- Asistente conversacional en japones en GPU de 16 GB: la variante IQ4 ocupa 14,19 GiB con 16K de contexto, encajando en tarjetas de 16 GB con margen para el sistema.
- Despliegue en GPU de 12 GB: la variant Slim carga en 10,20 GiB con 16K de contexto y genera a 74,8 tok/s en una RTX 4090, adecuada para entornos con VRAM limitada.
- Prototipado local sin cloud: el uso de llama.cpp parcheado permite ejecutar el modelo en una sola GPU de consumo sin servicios externos de inferencia.
- Integracion en entornos de produccion verificados: si bien no hay datos de tool calling, el etiquetado `endpoints_compatible` sugiere su uso detras de servidores compatibles con la API de endpoints.

## Benchmarks y rendimiento

Los datos publicados por el autor en la model card se miden contra el modelo base BF16 de 31B y el padre v4 en BF16, no frente a otros modelos de referencia como MMLU o HumanEval.

| Prueba | 31B BF16 original | v4 BF16 padre | 24 GB (Q5) | 16 GB (IQ4) | 12 GB (Slim, s=0,5) |
|---|---:|---:|---:|---:|---:|
| VRAM recomendada a 16K | ~60 GiB | ~60 GiB | 22,11 GiB | 14,19 GiB | 10,20 GiB |
| Velocidad (RTX 4090, 16K) | — | — | 38,6 tok/s | 55,7 tok/s | 74,8 tok/s |
| Perplejidad en chat (japones / ingles) | — | 2,901 / 4,272 | 2,909 / 4,327 | 3,068 / 4,720 | 3,457 / 6,608 |
| Conocimiento basico, media de 450 preguntas | 88,7% | 88,0% | 87,6% | 86,0% | 79,8% |
| Razonamiento con reglas nuevas (80 preguntas, sin pensar) | — | — | 70,0% | 60,0% | 48,8% |
| Juicio con reglas de tres valores (18 preguntas) | 14/18 | 14/18 | 15/18 | 15/18 | 14/18 |

## Requisitos de hardware

- VRAM a 16K de contexto: 22,11 GiB (24 GB, f16/f16) o 21,58 GiB (f16/q8_0); 14,19 GiB (16 GB, f16/q8_0) o 13,72 GiB (q8_0/q8_0); 10,20 GiB (12 GB Slim, f16/q8_0) o 9,73 GiB (q8_0/q8_0).
- GPU recomendadas: RTX 4090 de 24 GB para la variante Q5; tarjetas de 16 GB para la IQ4; tarjetas de 12 GB para la Slim.
- Cabe en GPU de consumo: si, la variante Slim esta disenada explicitamente para GPUs de 12 GB y la IQ4 para 16 GB.
- Opciones de despliegue: solo llama.cpp compilado con el parche incluido (`patches/llama_cpp_gemma4_v4/`); no es compatible con builds sin parchear de llama.cpp, Ollama ni LM Studio.
- Latencia y throughput: 38,6-38,9 tok/s en RTX 4090 a 16K con la Q5; 55,2-55,7 tok/s con IQ4; 73,1-74,8 tok/s con Slim.
- La lente de salida se controla con `LLAMA_OUTPUT_LENS_SCALE` (valor recomendado 0,5; 0,0 si se combina con un LoRA externo fuerte).

## Comparativa con modelos similares

No se dispone de datos comparativos frente a otros modelos de la misma categoria en la informacion proporcionada.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Gemma-4-31B-JP-Vanilla-chan-v4-GGUF | 30,47B (24,52B en Slim) | no especificada; probado a 16K | apache-2.0 | Hugging Face |
| google/gemma-4-31B-it | 31B | no disponible | apache-2.0 | Hugging Face |
| musashi2026/Gemma-4-31B-JP-Vanilla-chan-v4 | 30,47B | no disponible | apache-2.0 | Hugging Face |
| musashi2026/Gemma-4-31B-JP-Vanilla-chan-v4-Slim | 24,52B | no disponible | apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Requiere un llama.cpp parcheado: el propio autor indica que los builds oficiales de llama.cpp, Ollama y LM Studio no cargan estos GGUF.
- Sesgos: el modelo es un ajuste sobre Gemma 4 con direccion de rechazo atenuada ("abliterated"/"uncensored"); su comportamiento en temas sensibles difiere del original y sus sesgos no estan caracterizados en la documentacion disponible.
- Riesgo de alucinacion: el conocimiento basico cae al 79,8% en la variante Slim de 12 GB y la perplejidad en ingles sube a 6,608, lo que sugiere menor fidelidad en tareas de conocimiento.
- Limitaciones de idioma: solo japones e ingles; otros idiomas no estan validados.
- Licencia: el repositorio declara apache-2.0, pero el modelo base es google/gemma-4-31B-it, por lo que deben revisarse las condiciones de uso del modelo base en aplicaciones comerciales.
- Caveat de produccion: la atencion lineal y las compuertas de salida introducen cambios estructurales que afectan a la portabilidad; las versiones cuantizadas de baja precision pueden degradar el razonamiento y la coherencia a largo plazo.
- La lente de correccion de salida puede afectar al estilo si se combina con otros adaptadores, por lo que su valor debe ajustarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/musashi2026/Gemma-4-31B-JP-Vanilla-chan-v4-GGUF
- Modelo padre BF16 (30,47B): https://huggingface.co/musashi2026/Gemma-4-31B-JP-Vanilla-chan-v4
- Modelo padre Slim (24,52B): https://huggingface.co/musashi2026/Gemma-4-31B-JP-Vanilla-chan-v4-Slim
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Modelo v3: https://huggingface.co/musashi2026/Gemma-4-31B-JP-VanillaChan-v3
- Guia de beanste de agentes: https://huggingface.co/musashi2026/Gemma-4-31B-JP-Vanilla-chan-v4-GGUF/raw/main/AGENT_SETUP.md
