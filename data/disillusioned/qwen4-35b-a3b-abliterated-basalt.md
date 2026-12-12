# disillusioned/Qwen4-35B-A3B-abliterated-Basalt

## Resumen

Qwen4-35B-A3B-abliterated-Basalt es una compilacion cuantizada en NVFP4 del modelo Qwen4-35B-A3B-abliterated de OrcaRouter, empaquetada en un unico fichero `.basalt` para su ejecucion en GPUs NVIDIA Blackwell mediante el motor de inferencia Basalt. El modelo base es un transformer de mezcla de expertos (MoE) derivado de Qwen4, con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, y ha sido sometido a un proceso de "abliteration" que reduce sustancialmente el comportamiento de rechazo.

La publicacion la firma el usuario disillusioned y su relevancia actual radica en que demuestra un flujo completo de cuantizacion de precision mixta (expertos en NVFP4, proyecciones densas en int8, embeddings n-gram en IQ4_NL) sobre una GPU de consumo como la RTX 5090, incorporando ademas decodificacion especulativa mediante dos drafters: la cabeza MTP del modelo base y DFlash 2 de RadixArk.

El paquete incluye tokenizer, plantilla de chat, torre de vision y los drafters en un solo fichero, con licencia Apache 2.0 y soporte de idiomas ingles y chino. Esta orientado a despliegue local en una sola GPU, no a servir en cluster.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con torre de vision y cabezas de decodificacion especulativa (MTP y DFlash 2) |
| Parametros totales | 35B (segun denominacion del modelo) |
| Parametros activos | 3B (segun denominacion A3B) |
| Longitud de contexto | no disponible (la suite de calidad trunca a 5.120 tokens, pero no se declara la ventana oficial) |
| Tipos de cuantizacion | NVFP4 (4-bit float, grupo 16, escalas FP8) en expertos enrutados; int8 en proyecciones densas y cabeza de salida; IQ4_NL en tabla de embeddings n-gram por capa; FP8 en hyper-connections; vision tower y tokenizer sin cuantizar |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (fichero unico propietario del motor Basalt), con checksum SHA-256 |
| Tamano del repositorio | 103,2 GB |
| Modelo base | orcarouter/Qwen4-35B-A3B-abliterated (revision e21b34a6) |
| Motor de inferencia | Basalt v0.7.1 (MIT), sm_120 (Blackwell) |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos con 35B parametros totales y 3B activos por token, derivado de la familia Qwen4. Sobre esa base, OrcaRouter aplico una edicion de rechazo (abliteration) que modifica los pesos para reducir la conducta de negativa a responder; el paquete de disillusioned reutiliza esa edicion, incluida la cabeza de prediccion multi-token (MTP) actualizada el 7 de diciembre de 2026 y reeditada por OrcaRouter en la revision e21b34a6.

La conversion se realizo siguiendo la receta Qwen4 de Basalt sobre una NVIDIA B300. Los expertos enrutados se almacenan en NVFP4 con redondeo por error-feedback calibrado; las proyecciones densas y la cabeza de salida en int8; la tabla de embeddings n-gram por capa en IQ4_NL; y las hyper-connections en FP8. La calibracion uso una mezcla de 1.200 conversaciones de SmolTalk, 800 ejemplos no ingleses de Aya, 600 ejemplos de codigo de Self-OSS-Instruct y 600 llamadas a funciones de Hermes, con pesos relativos 0,75 / 0,625 / 1 / 1. El colector registro entradas enrutadas para 10.236 de 10.240 expertos; los cuatro restantes usaron estadisticas a nivel de capa. La mezcla seleccionada redujo el error cuadratico relativo medio de reconstruccion de 0,003441 a 0,003164 frente a la receta anterior, medido sobre 256 ejemplos retenidos y 32 expertos muestreados por capa en las capas 2, 20 y 37.

La innovacion principal del empaquetado es la incorporacion de dos drafters de decodificacion especulativa en el mismo fichero: la cabeza MTP del modelo base y DFlash 2 de RadixArk, este ultimo usado por defecto, con una ventana especulativa de hasta ocho tokens.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento y modo de pensamiento (el modelo base Qwen4 incluye capacidades de razonamiento; las etiquetas think se gestionan via plantilla de chat).
- Generacion de codigo, con calibracion especifica sobre ejemplos de Self-OSS-Instruct.
- Llamada a funciones y tool calling de un solo turno, calibrado con el dataset Hermes.
- Procesamiento de imagen y texto (pipeline image-text-to-text, torre de vision incluida).
- Salida estructurada (JSON) con alta tasa de aceptacion especulativa segun las pruebas locales.
- Capacidades agenticas y de razonamiento multi-paso (segun etiquetas del autor).
- Multilingue limitado a ingles y chino.
- Decodificacion especulativa con dos drafters intercambiables (MTP y DFlash 2).

## Casos de uso

- Asistente conversacional local: el modelo puede mantener dialogos multi-turno en una unica RTX 5090 gracias al empaquetado NVFP4 y al motor Basalt, con 498 tokens/s y 66,7 % de aceptacion especulativa en la prueba de conversacion.
- Generacion de salida estructurada en pipelines: con 1.096 tokens/s y 95 % de aceptacion en la prueba de salida estructurada, es adecuado para producir JSON validado en flujos de extraccion de datos o rellenado de formularios.
- Automatizacion con llamadas a funciones: la calibracion incluyo 600 llamadas de Hermes y la prueba local verifico una llamada a funcion, por lo que puede integrarse en agentes que invocan APIs externas, con revision humana de las llamadas generadas.
- Red teaming y evaluacion de seguridad: al ser una variante abliterated, sirve para probar defensas y medir la robustez de filtros frente a respuestas sin rechazo, siempre en entornos controlados.
- Prototipado de asistentes multimodales: la torre de vision incluida permite experimentar con entrada imagen-texto en local, aunque el autor advierte que la vision no se retesto en esta release.
- Generacion de prosa y documentacion tecnica: con 433 tokens/s y 57,9 % de aceptacion en prosa, es viable para redaccion asistida de textos largos en ingles o chino.
- Investigacion sobre cuantizacion de precision mixta: el paquete incluye metricas de fidelidad frente a BF16 (KL, acuerdo top-1, ratio de perplejidad) utiles para estudiar el impacto de NVFP4 en modelos MoE.

## Benchmarks y rendimiento

Resultados locales publicados por el autor, medidos en una RTX 5090 con Basalt v0.7.1 sobre Windows, KV en int8, una peticion activa, semilla 42 y ventana especulativa de hasta ocho tokens. Cada prueba se ejecuto una vez.

| Prueba | MTP tokens/s | Aceptacion MTP | DFlash 2 tokens/s | Aceptacion DFlash 2 |
|---|---:|---:|---:|---:|
| Conversacion | 498,2 | 66,7 % | 437,8 | 64,8 % |
| Salida estructurada | 1.096,3 | 95,0 % | 1.104,5 | 93,6 % |
| Prosa | 433,5 | 57,9 % | 378,7 | 61,7 % |

Fidelidad frente a BF16 (suite de calidad de Basalt, 205.011 filas de tokens de asistente en 410 conversaciones, referencia BF16 de la revision 4ef6fe6d de OrcaRouter):

| Metrica | Este build |
|---|---:|
| Divergencia KL media frente a BF16 | 0,07084 ± 0,00371 |
| Acuerdo top-1 con BF16 | 93,45 % ± 0,27 puntos porcentuales |
| Ratio de perplejidad frente a BF16 | 1,0473 ± 0,0026 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor indica que no se retestaron el throughput en contexto largo, la vision ni el servicio concurrente para esta release.

## Requisitos de hardware

- GPU: NVIDIA Blackwell con sm_120; el autor cita explicitamente la RTX 5090 y uso una B300 para la conversion.
- VRAM estimada: no disponible de forma explicita; el repositorio ocupa 103,2 GB, por lo que el fichero completo no cabe en una GPU de consumo de 24-32 GB y el despliegue documentado se apoya en el motor Basalt, que gestiona el modelo desde el fichero en disco con memoria mapeada.
- Cabe en GPU de consumo: si, en RTX 5090 segun las pruebas del autor, con el motor Basalt.
- Opciones de despliegue: Basalt v0.7.1 (unico motor soportado para el formato `.basalt`), con Dockerfile oficial y despliegue via Podman. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 433-1.096 tokens/s segun la prueba, con una sola peticion activa y decodificacion especulativa; el throughput concurrente no se ha publicado.
- Requisito adicional: `--ulimit memlock=-1:-1` en el contenedor y verificacion del checksum SHA-256 antes de servir.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-Basalt (este) | 35B totales / 3B activos | no disponible | Apache 2.0 | `.basalt`, motor Basalt, Blackwell unicamente | Cuantizado NVFP4, dos drafters, vision incluida |
| orcarouter/Qwen4-35B-A3B-abliterated | 35B totales / 3B activos | no disponible | Apache 2.0 (heredada) | Pesos originales (safetensors, presumiblemente) | Modelo base sin cuantizar; requiere hardware mayor |
| RadixArk/Qwen4-35B-A3B-Dflash2 | 35B totales / 3B activos | no disponible | no disponible | no disponible | Origen del drafter DFlash 2 incluido en este paquete |

No se dispone de datos de benchmarks comparativos con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration reduce sustancialmente el comportamiento de rechazo: el modelo puede producir respuestas daninas o inexactas, y el autor recomienda revisar las salidas antes de actuar sobre ellas, en especial las llamadas a herramientas.
- Riesgo de alucinacion inherente al modelo base; no se han publicado evaluaciones de veracidad en esta release.
- La ventana de contexto oficial no se declara; la suite de calidad trunca a 5.120 tokens y siete de las 417 conversaciones de referencia superaron ese limite.
- Solo soporta ingles y chino; no hay capacidades multilingues adicionales declaradas.
- El despliegue esta restringido a GPUs NVIDIA Blackwell (sm_120) y al motor Basalt; no hay soporte para otros runtimes.
- La vision no se retesto en esta release, por lo que su calidad con el empaquetado NVFP4 no esta verificada.
- El throughput en contexto largo y el servicio concurrente no se han medido.
- La licencia Apache 2.0 permite uso comercial, pero la condicion abliterated puede incumplir politicas de proveedores o plataformas que exijan filtros de seguridad.
- El fichero se actualiza sin cambiar de nombre: es obligatorio verificar el checksum SHA-256 para evitar servir una version obsoleta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/disillusioned/Qwen4-35B-A3B-abliterated-Basalt
- Modelo base: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated
- Revision del modelo base usada: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated/commit/e21b34a6b62ace7287f2473efb86c395f5bc1823
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Basalt: https://github.com/jesdga95/basalt
- Receta de conversion Qwen4 de Basalt: https://github.com/jesdga95/basalt/blob/main/docs/model-file/qwen4-35b-a3b.md
- Suite de calidad de Basalt: https://github.com/jesdga95/basalt/blob/main/docs/precision/quality-suite.md
- Build anterior y sus benchmarks: https://huggingface.co/disillusioned/Qwen4-35B-A3B-abliterated-Basalt/tree/6d3f26b9270f79569a845009bb26307a34537881
- Dataset SmolTalk: https://huggingface.co/datasets/HuggingFaceTB/smoltalk
- Dataset Aya: https://huggingface.co/datasets/CohereForAI/aya_dataset
- Dataset Self-OSS-Instruct: https://huggingface.co/datasets/bigcode/self-oss-instruct-sc2-exec-filter-50k
- Dataset Hermes function calling: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
