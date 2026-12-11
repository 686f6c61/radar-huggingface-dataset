# Glimpse-Dictation/Glimpse-C1-2B

## Resumen

Glimpse C1 2B es un modelo de limpieza de dictado (dictation cleanup) desarrollado por Glimpse-Dictation. Su funcion es transformar transcripciones de voz en bruto en texto limpio y bien puntuado, ejecutandose integramente en el dispositivo del usuario. No es un modelo conversacional: esta especializado en eliminar muletillas, resolver autocorrecciones del hablante, aplicar puntuacion, interpretar comandos hablados y respetar reglas de estilo configurables.

Tecnicamente es un adaptador LoRA sobre Ternary Bonsai 2 2B de PrismML, un modelo ternario derivado de Qwen3.5 y cuantizado a 2 bits en formato MLX. El adaptador se distribuye junto con los pesos del modelo base (sin los tensores de vision) en un repositorio de 0,7 GB, con 1.882.232.640 parametros totales. La version actual del adaptador es C1.3.

Su relevancia radica en el despliegue local: corre en Mac (Metal) y Windows (Vulkan) a traves de la aplicacion Glimpse, con una latencia tipica de 0,27 s por limpieza en un Apple M2 Pro. La licencia del adaptador es restrictiva (glimpse-c1), mientras que los pesos del modelo base son Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5, base ternaria (Ternary Bonsai 2 2B) con adaptador LoRA |
| Parametros totales | 1.882.232.640 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2 bits (MLX 2-bit, pesos ternarios) |
| Idiomas soportados | no disponible oficialmente; evaluado en pruebas no inglesas (55 casos) y dictado en 24 idiomas en juicios ciegos |
| Licencia | glimpse-c1 (adaptador); Apache 2.0 (modelo base) |
| Formato de pesos | safetensors (`adapter.safetensors`, `model.safetensors`), config y tokenizer en JSON |

## Arquitectura y entrenamiento

El modelo base es Ternary Bonsai 2 2B de PrismML, un transformer derivado de Qwen3.5 con pesos ternarios cuantizados a 2 bits para ejecucion en MLX. Sobre el se aplica un adaptador LoRA entrenado por Glimpse; en el fichero `adapter.safetensors` los parametros alpha y r estan plegados en la matriz B. Los pesos distribuidos corresponden al modelo base MLX 2-bit con los tensores de vision eliminados.

El entrenamiento del adaptador se realizo sobre el prompt de limpieza propio de Glimpse, con la transcripcion del usuario encapsulada en etiquetas `<transcript>…</transcript>`. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La evaluacion se hizo sobre 535 dictados reales reservados y suites especificas: limpieza (171 casos), autocorrecciones (24), habla en bruto (52) y no ingles (55).

## Capacidades

- Limpieza de dictado: eliminacion de muletillas y arranques falsos, con una tasa de relleno eliminado del 81,7 % en C1.3.
- Resolucion de autocorrecciones del hablante (por ejemplo, "a las dos, no, a las tres" pasa a "a las tres").
- Puntuacion automatica de las frases generadas.
- Interpretacion de comandos hablados, como convertir el texto en una lista de puntos.
- Seguimiento de modos de escritura (correo formal, mensaje rapido) en 94 de 112 comprobaciones.
- Aplicacion de reglas de limpieza personalizadas: 104 de 130 casos en el runtime de Glimpse.
- Procesamiento multilingue parcial: 54 de 55 casos en la suite no inglesa.
- No soporta tool calling ni function calling segun la informacion disponible.
- No es un modelo de agentes ni de razonamiento multi-paso; esta afinado exclusivamente para limpieza.

## Casos de uso

- Dictado en escritorio: integrado en la aplicacion Glimpse para Mac y Windows, convierte la voz capturada en texto limpio sin salir del dispositivo, lo que evita enviar audio a servidores externos.
- Redaccion de correos por voz: el modo de escritura formal aplica el tono y la estructura adecuados, con una tasa de seguimiento de modos de aproximadamente el 80 % en casos reservados.
- Mensajeria rapida: el modo de chat genera mensajes breves e informales a partir de dictado en bruto, eliminando muletillas y aplicando puntuacion minima.
- Notas con listas: los comandos hablados permiten transformar una transcripcion en una lista de puntos sin edicion manual.
- Flujos con reglas de estilo corporativas: las reglas personalizadas (minusculas, puntos de lista, despedidas) se aplican de forma consistente, con 104 de 130 casos correctos en el runtime.
- Accesibilidad: usuarios con movilidad reducida pueden dictar y obtener texto publicable sin revision manual intensiva, gracias a la resolucion de autocorrecciones.
- Transcripcion de reuniones en local: la baja latencia (0,27 s por limpieza en M2 Pro) permite procesar segmentos de habla casi en tiempo real en equipos de consumo.

## Benchmarks y rendimiento

Resultados de la suite de limpieza de Glimpse, ejecutados en un M2 Pro con el prompt recomendado de cada modelo:

| Modelo | Limpieza (171) | Autocorrecciones (24) | Habla en bruto (52) | No ingles (55) |
|---|---|---|---|---|
| Glimpse C1 2B (C1 inicial) | 162 | 22 | 47 | 54 |
| Superwhisper S1-mini | 123 | 20 | 39 | 35 |
| SimpleWords v2 | 118 | 15 | 24 | 40 |
| Apple Intelligence | 114 | 15 | 27 | 36 |
| Bonsai 2B sin entrenar | 88 | 1 | 15 | 33 |

Evolucion de versiones del adaptador:

| Version | Limpieza (171) | Autocorrecciones (24) | Habla en bruto (52) | No ingles (55) | Relleno eliminado | Palabras reales cortadas |
|---|---|---|---|---|---|---|
| C1.3 (actual) | 161 | 22 | 47 | 54 | 81,7 % | 1,33 % |
| C1.2 | 159 | 21 | 46 | 54 | 74,6 % | 0,55 % |
| C1.1 | 160 | 22 | 44 | 54 | 71,0 % | 0,75 % |
| C1 | 162 | 22 | 47 | 54 | 53,5 % | 0,71 % |

En la evaluacion por frases sobre 535 dictados reservados, C1.3 acerto 462 limpiezas frente a 457 de C1.2, pero elimino o cambio algo relevante en 30 casos frente a 12. En juicios ciegos, C1.2 fue preferido a C1.1 por 84 a 73 (con 28 errores de significado frente a 48), y C1.1 fue preferido a C1 por 185 a 98.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio completo ocupa 0,7 GB, por lo que la huella en memoria es reducida gracias a la cuantizacion ternaria de 2 bits.
- GPU recomendadas: Apple Silicon con Metal (probado en M2 Pro) y GPUs compatibles con Vulkan en Windows.
- Cabe en GPU de consumo: si, dado el tamano del modelo (2B en 2 bits) y el formato MLX.
- Opciones de despliegue: aplicacion Glimpse (Mac y Windows); el formato MLX sugiere ejecucion mediante el stack MLX de Apple. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia: 0,27 s por limpieza tipica en un M2 Pro. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|
| Glimpse C1 2B | 1,88 mil millones (2 bits) | Limpieza de dictado local | glimpse-c1 (adaptador), Apache 2.0 (base) | Hugging Face y app Glimpse |
| Superwhisper S1-mini | no disponible | Limpieza de dictado | no disponible | Producto Superwhisper |
| SimpleWords v2 | no disponible | Limpieza de dictado | no disponible | no disponible |
| Apple Intelligence (limpieza) | no disponible | Limpieza integrada en el sistema | propietaria | macOS/iOS |

En la suite de limpieza de Glimpse, C1 supera a Superwhisper S1-mini (162 frente a 123), SimpleWords v2 (162 frente a 118) y Apple Intelligence (162 frente a 114). No se dispone de datos de contexto ni de arquitectura de los competidores.

## Limitaciones y advertencias

- Modelo de 2B: los dictados largos o muy enrevesados pueden devolver una correccion omitida o conservar una frase que deberia eliminarse.
- El seguimiento de modos de escritura se cumple en aproximadamente el 80 % de los casos reservados.
- C1.3 elimina mas relleno que C1.2, pero ocasionalmente corta palabras relevantes (1,33 % de palabras reales cortadas frente a 0,55 % en C1.2).
- Esta afinado exclusivamente para limpieza; no debe usarse como modelo conversacional.
- El rendimiento decae con prompts distintos al de limpieza de Glimpse.
- C1.2 puntua algo peor cuando la transcripcion llega sin puntuacion alguna.
- Licencia del adaptador restrictiva: uso gratuito a traves de la app Glimpse (incluido uso comercial) y uso personal en dispositivos propios; distribuirlo en otro producto, compartirlo, alojarlo, otros usos comerciales o entrenar con sus salidas requiere permiso escrito de Glimpse.
- No se documentan sesgos especificos ni tasas de alucinacion; al ser un modelo de limpieza, el riesgo principal es la alteracion de contenido relevante.
- Idiomas oficialmente soportados no disponibles; las pruebas no inglesas son limitadas (55 casos).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Glimpse-Dictation/Glimpse-C1-2B
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2-2B-mlx-2bit
- Anuncio del modelo C1: https://tryglimpse.cc/blog/c1-cleanup-model
- Aplicacion Glimpse: https://tryglimpse.cc
- Licencia del adaptador: https://huggingface.co/Glimpse-Dictation/Glimpse-C1-2B/blob/main/LICENSE-C1.md
- Version C1.3: https://huggingface.co/Glimpse-Dictation/Glimpse-C1-2B/tree/bb3f94ff422d6755c6ec30b20af16763a24956bf
- Version C1.2: https://huggingface.co/Glimpse-Dictation/Glimpse-C1-2B/tree/5d79ce62394e9ba1b2c0dbe77dd20bd3551daa7a
- Version C1.1: https://huggingface.co/Glimpse-Dictation/Glimpse-C1-2B/tree/5edd492637fe4098df74fec4959d82f72b56a932
- Version C1: https://huggingface.co/Glimpse-Dictation/Glimpse-C1-2B/tree/d424cc981fa7817f2d677533bd5fa01f625fa195
- Contacto de licencia: hello@tryglimpse.cc
