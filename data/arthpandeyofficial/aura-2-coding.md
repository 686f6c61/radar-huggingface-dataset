# arthpandeyofficial/Aura-2-Coding

## Resumen

Aura-2-Coding es un ajuste fino (finetune) del modelo Qwen2.5-14B-Instruct publicado por el usuario arthpandeyofficial en Hugging Face. Se presenta como un modelo "GDT standalone", es decir, un checkpoint autónomo que ya incorpora en sus pesos la actualización de la "Semana 0", de modo que puede ejecutarse directamente con Transformers sin necesidad de cargar adaptadores PEFT por separado ni descargar de nuevo el modelo base.

La relevancia técnica del proyecto reside en su método de entrenamiento, denominado GDT, que mantiene el backbone congelado mientras un adaptador LoRA de rango 8 aprende actualizaciones revisadas, combinando ejemplos nuevos con ejemplos de replay y comparando el candidato con el checkpoint anterior antes de promoverlo. El modelo se distribuye con licencia Apache 2.0, está orientado a generación de texto conversacional en inglés y ocupa 12,2 GB en el repositorio.

Conviene señalar que el autor no documenta resultados de benchmarks de código: las únicas evaluaciones publicadas son 12/12 en preguntas de fundamentos y 10/12 en preguntas sobre GDT, medidas sobre el adaptador antes de fusionarlo. El nombre "Coding" no está respaldado por métricas de generación de código en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2), ajuste fino de Qwen/Qwen2.5-14B-Instruct |
| Parametros totales | No disponible de forma verificada (el repo ocupa 12,2 GB; el recuento de parametros de la ficha de HF no esta verificado) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Pesos en 4 bits (bitsandbytes FP4 con doble cuantizacion); proyecciones query y value de las 48 capas en FP16; embeddings y cabeza de salida en FP16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-14B-Instruct, revisión `cf98f3b3bbb457ad9e2bb7baf9a0125b6b88caa8`, y aplica un ajuste supervisado mediante el método GDT del autor. En este esquema el backbone permanece congelado y un adaptador LoRA de rango 8, con 6.291.456 parámetros entrenables, aprende actualizaciones sobre ejemplos filtrados. El pipeline filtra registros en staging, mezcla ejemplos nuevos con replay y compara el candidato con el checkpoint previo antes de promoverlo.

La pasada final de entrenamiento utilizó 48 prompts GDT repetidos cinco veces más 80 ejemplos de replay, ejecutada en dos GPUs Tesla T4. Las actualizaciones del adaptador se sumaron a las proyecciones query y value desquantizadas de las 48 capas, que se almacenan en FP16 para preservar los cambios de pequeña magnitud. El resto de proyecciones lineales del transformer usan bitsandbytes FP4 con doble cuantización, mientras que los embeddings y la cabeza de salida se mantienen en FP16. No se documenta el volumen total de tokens de entrenamiento ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles, con plantilla de chat compatible con `apply_chat_template`.
- Escritura de codigo basica, segun el ejemplo de la model card (funciones Python sencillas); no hay evaluacion publicada que lo cuantifique.
- Ajuste fino orientado a actualizaciones incrementales verificadas (rondas GDT con replay y criterio de promocion).
- Capacidad multilingue limitada al ingles segun la etiqueta de idioma declarada.
- No se documenta soporte de tool calling, function calling, modo thinking, vision, audio ni razonamiento multi-paso con agentes.
- Etiquetas think: no mencionadas en la model card.
- Compatibilidad declarada con endpoints (`endpoints_compatible`).

## Casos de uso

- Evaluacion experimental de aprendizaje continuo: el modelo sirve como sujeto de pruebas para pipelines GDT que comparan checkpoints tras cada ronda de actualizacion, dado que la card describe el metodo de promocion con replay.
- Prototipado de asistentes conversacionales en ingles: puede integrarse con Transformers mediante plantilla de chat para experimentos internos de generacion de respuestas, siempre validando la salida.
- Generacion de funciones Python sencillas como borrador: el ejemplo de la model card (media acumulada) muestra el tipo de tarea esperada, adecuada para pruebas de tuberias de asistencia a la programacion antes de revision humana.
- Pruebas de cuantizacion 4 bits en infraestructura modesta: al distribuirse con pesos bitsandbytes FP4 y proyecciones FP16, permite experimentar con despliegue de bajo bit-width en GPUs de gama media.
- Investigacion sobre sesgos de replay frente a datos nuevos: la card reconoce que el adaptador confundio la proporcion de datos nuevos con la de replay, lo que convierte al modelo en caso de estudio sobre mezcla de datos en ajustes incrementales.
- Banco de pruebas de regresion tras fusionar adaptadores: util para verificar que la fusion de un LoRA rango 8 en query y value no rompe la generacion de texto.

## Benchmarks y rendimiento

| Evaluacion | Resultado | Modelo evaluado | Notas |
|---|---|---|---|
| Fundamentos (12 preguntas) | 12/12 | Adaptador GDT antes de la fusion | Evaluacion propia del autor; no es un benchmark publico |
| Preguntas GDT (12 preguntas) | 10/12 | Adaptador GDT antes de la fusion | 24 prompts cortos de desarrollo guiaron el entrenamiento |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K ni similares) en la informacion disponible. El propio autor advierte que estas comprobaciones no establecen rendimiento general de programacion.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada; el repo ocupa 12,2 GB y los pesos se almacenan en 4 bits con proyecciones query y value en FP16, lo que reduce el requisito respecto a un checkpoint FP16 completo, pero no se publica una cifra de memoria.
- GPU recomendadas: el entrenamiento se ejecuto en dos Tesla T4; no se documentan GPU recomendadas para inferencia.
- La card prescribe PyTorch con CUDA, Transformers 4.52.4, Accelerate 1.7.0 y bitsandbytes 0.48.2.
- Opciones de despliegue: `AutoModelForCausalLM` con `device_map="auto"` y `torch_dtype="auto"`; no se documentan soporte de vLLM, llama.cpp, Ollama ni TGI, ni existe build GGUF publicado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Aura-2-Coding | No verificado (base de 14B segun el nombre del modelo base) | No disponible | Solo 12/12 y 10/12 en pruebas internas | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen2.5-14B-Instruct | 14B (por denominacion del checkpoint base) | No disponible en la informacion proporcionada | Benchmarks publicados por Qwen, no incluidos aqui | Apache 2.0 | Hugging Face oficial |
| Otras alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparacion defendible con los datos disponibles es frente a su modelo base Qwen2.5-14B-Instruct: Aura-2-Coding lo amplia con un ajuste GDT de rango 8 fusionado y cuantizacion 4 bits, sin evidencia publicada de mejora en tareas de codigo.

## Limitaciones y advertencias

- El autor reconoce que el adaptador confundio la proporcion de datos nuevos con la proporcion de replay, lo que indica un entrenamiento sensible a la mezcla de datos.
- Las unicas evaluaciones son pruebas internas de 12 preguntas; no acreditan rendimiento general ni de programacion.
- Riesgo de alucinacion y de codigo incorrecto: la card recomienda revisar y probar el codigo generado antes de usarlo.
- Entrenamiento con solo 48 prompts GDT repetidos cinco veces mas 80 ejemplos de replay: volumen muy reducido, con riesgo de sobreajuste y de olvido catastrófico.
- Idiomas: solo ingles declarado.
- Aunque la licencia es Apache 2.0, el borrado de un registro del indice GDT no garantiza su eliminacion de los pesos, segun el propio autor; relevante para requisitos de privacidad.
- Repositorio sin traccion (0 descargas, 0 likes) y creado el mismo dia de la consulta, por lo que no hay evidencia externa de uso en produccion.
- No hay pesos GGUF ni soporte documentado de motores de inferencia de alto rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arthpandeyofficial/Aura-2-Coding
- Modelo base Qwen2.5-14B-Instruct: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales del autor o del metodo GDT.
