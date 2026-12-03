# nanopidor/nodream-1-lite

## Resumen

nodream-1-lite es una modelo de lenguaje conversacional de tamano minusculo (9,3 millones de parametros) desarrollada por nanopidor y entrenada desde cero con arquitectura Llama. Esta disenada para mantener conversaciones basicas en ruso e ingles, y su proposito es mas experimental que productivo: el propio autor la presenta como un ejercicio de entrenamiento from-scratch con datos sinteticos, no como una herramienta fiable para tareas que requieran precision.

La relevancia de este modelo reside en su caracter didactico y en su huella minima: con 9,3 M de parametros y un repositorio de 0,1 GB, cabe en cualquier entorno, incluso en CPU, y sirve como referencia para quienes quieran entender el ciclo completo de entrenamiento de un modelo conversacional (tokenizador, formato de dialogo, calculo de loss solo en respuestas del asistente, exportacion a GGUF). No compite en capacidad con modelos de miles de millones de parametros.

Arquitectura transformer tipo Llama con 9 capas, anchura 256, 4 cabezas de atencion, MLP de 704 y vocabulario de 8192 tokens, con embeddings compartidos y contexto de 1024 tokens. Los pesos estan disponibles en safetensors y en dos cuantizaciones GGUF (f16 y q8_0) para llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (9 capas, anchura 256, 4 cabezas, MLP 704, embeddings compartidos) |
| Parametros totales | 9.327.360 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | f16 y q8_0 en GGUF; pesos originales en safetensors (precision no especificada) |
| Idiomas soportados | Ruso (ru) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

Es un transformer decoder-only con arquitectura Llama simplificada: 9 capas, dimension de modelo 256, 4 cabezas de atencion, capa MLP de 704 y embeddings compartidos entre entrada y salida. El tokenizador es byte-level BPE con un vocabulario de 8192 tokens, en el que los digitos se dividen en tokens individuales. El contexto maximo es de 1024 tokens y el formato de dialogo emplea los tokens especiales `<|user|>`, `<|assistant|>`, `<|system|>` y `<|eos|>`.

El entrenamiento se realizo desde cero sobre dialogos sinteticos en ruso e ingles, con aproximadamente 86 millones de tokens por epoca y secuencias de hasta 1024 tokens. El loss se calculo unicamente sobre los turnos del asistente. Se completaron 26,70 epocas (35.009 pasos) con un val loss final de 2,454, equivalente a una perplexity de 11,6. No se documenta uso de RLHF, DPO ni tecnicas de alineacion adicionales.

## Capacidades

- Generacion de texto conversacional multi-turno en ruso e ingles, con plantilla de chat integrada en el tokenizador (`apply_chat_template`).
- Respuestas a instrucciones simples y preguntas generales dentro de su ventana de 1024 tokens.
- Soporte de rol de sistema mediante el token `<|system|>`.
- Inferencia en CPU y en GPU de gama baja gracias a su tamano minimo.
- Exportacion a GGUF para su uso en llama.cpp y herramientas compatibles.
- No dispone de tool calling ni function calling.
- No soporta vision, audio ni otras modalidades.
- No incorpora modo de razonamiento extendido (thinking mode) ni capacidades de agente multi-paso.
- Capacidad aritmetica y de generacion de codigo muy limitada, segun advierte el propio autor.

## Casos de uso

- Docencia y aprendizaje: sirve como ejemplo completo y reproducible de un modelo conversacional entrenado desde cero, util para cursos sobre tokenizacion, formato de chat y calculo de loss enmascarado.
- Pruebas de infraestructura: al ocupar 0,1 GB, permite validar pipelines de despliegue (transformers, llama.cpp, TGI) sin consumir recursos de GPU.
- Prototipado de interfaces conversacionales: para maquetar una UI de chat con formato de roles y tokens especiales antes de integrar un modelo mayor.
- Experimentos de investigacion sobre modelos pequenos: linea base para estudiar el efecto del tamano, el vocabulario o el numero de epocas en la calidad de las respuestas.
- Generacion de texto de relleno o sintetico en entornos de test: para poblar bases de datos o pruebas automatizadas donde no se requiere exactitud factual.
- Despliegue en dispositivos embebidos o sin GPU: inferencia en CPU con llama.cpp usando el GGUF q8_0 para demostraciones offline de bajo coste.
- Comparativas de tokenizadores: su BPE con digitos separados permite analizar el impacto del diseno del vocabulario en tareas numericas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento reportado es el val loss final de 2,454 (perplexity 11,6) sobre el conjunto de validacion del propio corpus sintetico de entrenamiento.

## Requisitos de hardware

- VRAM estimada: inferior a 100 MB en f16 (9,3 M de parametros, aproximadamente 18,6 MB de pesos) y aun menor en q8_0; el repositorio completo ocupa 0,1 GB.
- GPU recomendadas: no requiere GPU; cualquier GPU con al menos 1 GB de memoria es suficiente. Funciona en CPU sin problema.
- Cabe en cualquier GPU de consumo, incluida una GTX 1050 o una iGPU moderna, y en Raspberry Pi para inferencia en CPU.
- Opciones de despliegue: transformers (AutoModelForCausalLM), llama.cpp y herramientas compatibles con GGUF (Ollama, entre otras), y text-generation-inference segun los tags del repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera una latencia muy baja en CPU, pero no hay cifras publicadas.
- Configuracion de generacion recomendada por el autor: temperature 0,7, top-k 40, top-p 0,9, repetition penalty 1,1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| nodream-1-lite | 9,3 M | 1024 | ru, en | Apache-2.0 | Entrenado desde cero con datos sinteticos; GGUF disponible |
| Modelos comparables de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de informacion sobre alternativas equivalentes en la documentacion proporcionada |

No se dispone de datos de benchmarks ni de modelos de referencia comparables en la informacion disponible para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Conocimiento factual muy limitado: el autor advierte explicitamente de errores en hechos, aritmetica y codigo.
- Riesgo alto de alucinacion y de invencion de datos.
- Posibles repeticiones y perdida de coherencia en respuestas largas.
- Ventana de contexto de solo 1024 tokens, insuficiente para documentos o conversaciones extensas.
- Solo ruso e ingles; no hay soporte documentado de castellano.
- No ha sido evaluada en seguridad ni alineacion; no se recomienda su uso en produccion orientada a usuarios.
- Entrenada con dialogos sinteticos, lo que puede introducir sesgos y artefactos propios del corpus generado.
- Licencia Apache-2.0: permite uso comercial, pero las limitaciones tecnicas desaconsejan cualquier aplicacion que requiera fiabilidad.

## Enlaces

- Hugging Face: https://huggingface.co/nanopidor/nodream-1-lite
- Repositorio GGUF: incluido en el mismo repositorio (`nodream-1-lite-f16.gguf`, `nodream-1-lite-q8_0.gguf`)
- Paper, blog o demo: no disponible en la informacion proporcionada
