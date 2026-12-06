# johnlockejrr/Qwen4-35B-A3B-Abliterated-Basalt

## Resumen

Qwen4-35B-A3B-Abliterated-Basalt es un empaquetado de inferencia del modelo Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) de 35.000 millones de parametros totales y 3.000 millones activos, desarrollado originalmente por el equipo Qwen. Esta version concreta, publicada por el usuario johnlockejrr, parte de una ablacion de una sola direccion (abliterated) realizada por Quat3rnion sobre los pesos BF16 originales, que elimina la direccion de rechazo del flujo residual en las 40 capas del modelo. El resultado es un modelo sin mecanismos de rechazo aprendidos, orientado a usos sin censura.

El paquete esta disenado especificamente para Basalt, un motor de inferencia local para GPUs NVIDIA Blackwell (sm_120) con API compatible con OpenAI y Anthropic. El archivo es autocontenido: incluye pesos, tokenizador, protocolo de chat, torre de vision, un drafter MTP propio del modelo y el drafter DFlash 2 de RadixArk. Todos los tensores estan cuantizados a formatos mixtos (NVFP4 para expertos, int8 para proyecciones densas, FP8 para hiper-conexiones, IQ4_NL para la tabla n-gram) en un unico fichero de 34,4 GB.

La relevancia de este modelo radica en dos factores: por un lado, demuestra un flujo completo de cuantizacion agresiva de un MoE grande para caber en una sola tarjeta Blackwell de 32 GB (o 16 GB con desbordamiento a RAM); por otro, documenta con mediciones concretas el coste de la ablacion en perplejidad y la eficacia en la eliminacion de rechazos, lo que lo convierte en un caso de estudio util para quienes evaluan tecnicas de alineacion y desalineacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con hiper-conexiones (4 flujos, rango 256), atencion GDN/QSA y torre de vision |
| Parametros totales | 35.000 millones (aproximado, segun nomenclatura) |
| Parametros activos | 3.000 millones (aproximado, segun nomenclatura; top-8 de 256 expertos por capa) |
| Longitud de contexto | Hasta 1.048.576 tokens (`--max-context`, por defecto 8.192) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), int8 (proyecciones densas, cabeza de salida), FP8 E4M3 (hiper-conexiones), IQ4_NL (tabla n-gram), Q8_0 (embeddings), BF16 (router, GDN alpha/beta), Q8_0 (drafter DFlash 2) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (formato propietario del motor Basalt; no es safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 40 capas, 256 expertos enrutados por capa y top-8 activos, lo que da unos 3.000 millones de parametros activos sobre 35.000 millones totales. Incorpora cuatro flujos de hiper-conexion de rango 256 en lugar de un unico flujo residual, atencion de tipo GDN y QSA, y una torre de vision para entrada image-text-to-text. El modelo original fue entrenado por el equipo Qwen; la model card no detalla el volumen de tokens ni la composicion del dataset de entrenamiento, por lo que esos datos no estan disponibles.

La modificacion abliterated, realizada por Quat3rnion con la herramienta Model Brewery (commit `318f13e`, funcion `ablate_direction`), proyecta una unica direccion de rechazo fuera de los escritores del flujo residual. La direccion se calculo leyendo el flujo residual tras cada una de las 40 capas en el ultimo token del prompt, con 256 prompts daninos y 256 benignos, sin modo thinking. Como Qwen4 mantiene cuatro flujos de hiper-conexion y cada bloque escribe el mismo vector de 2048 dimensiones en los cuatro, los flujos se sumaron. La direccion es la diferencia normalizada de las medias en la capa 12 (d de Cohen 7,1 en los prompts de ajuste y 8,2 en la pantalla de validacion). Se aplico `W' = W - 2,0 r r^T W` sobre 120 tensores BF16: en cada una de las 40 capas, `self_attn.o_proj` o `linear_attn.out_proj`, `mlp.shared_expert.down_proj` y el `mlp.experts.down_proj` enrutado fusionado (los 256 expertos). Los embeddings, la tabla n-gram, la capa MTP y el codificador de vision son los archivos upstream sin modificar.

La innovacion tecnica del empaquetado Basalt es la cuantizacion mixta: los expertos enrutados se redondean a NVFP4 con escala de matriz amax/(6x448) y escala UE4M3 por cada 16 valores de minimo error cuadratico entre 0,5 y 4 veces amax/6, redondeo E2M1 al mas cercano; las proyecciones densas y la cabeza de salida a int8 por filas con una escala FP32 por fila (amax/127); las hiper-conexiones a FP8 E4M3 con escala BF16 por fila; la tabla n-gram por capa a IQ4_NL; y los embeddings a Q8_0. Ademas incluye decodificacion especulativa con dos drafters: el MTP propio del modelo y el DFlash 2 de RadixArk, que redacta bloques de 7 tokens por pasada. Los tokens redactados se verifican, de modo que la salida greedy es bit a bit identica con o sin drafting.

## Capacidades

- Generacion de texto y razonamiento en ingles, con modo thinking activable (la model card menciona etiquetas think para el modo de razonamiento).
- Comprension de imagenes y video: entrada image-text-to-text con hasta 16.384 tokens fusionados por imagen y 12.288 tokens de video por defecto (ampliable a 262.144 con `--video-max-tokens`).
- Sin mecanismos de rechazo aprendidos: la ablacion elimina la direccion de rechazo, de modo que el modelo no declina peticiones daninas por defecto (ver limitaciones).
- Soporte de decodificacion especulativa con verificacion, lo que acelera la generacion sin alterar la salida greedy.
- Capacidad de servir hasta 64 peticiones concurrentes mediante el motor Basalt.
- Compatibilidad con API de OpenAI y Anthropic a traves de Basalt.
- No se documenta soporte explicito de tool calling, function calling ni agentes multi-paso en la informacion disponible.
- Capacidades multilingues limitadas al ingles segun el campo `language`.

## Casos de uso

- Investigacion sobre alineacion y desalineacion: el modelo permite estudiar el efecto de la ablacion de una direccion de rechazo sobre el comportamiento, con mediciones de perplejidad y tasas de rechazo documentadas; util para papers sobre tecnicas de edicion de pesos.
- Procesamiento de documentos con imagenes: la torre de vision admite hasta 16.384 tokens fusionados por imagen, lo que permite extraer y razonar sobre tablas, diagramas y capturas en un solo paso sin pipeline OCR separado.
- Analisis de video de vigilancia o monitorizacion: con hasta 262.144 tokens de video configurables, el modelo puede resumir o describir secuencias largas en una sola pasada.
- Despliegue en una sola GPU Blackwell de 16 GB: el motor Basalt mantiene en RAM los expertos que no caben en la tarjeta, lo que permite ejecutar un MoE de 35.000 millones en hardware de consumo profesional con throughput aceptable.
- Servicio de inferencia con API compatible OpenAI/Anthropic: el modelo puede sustituir a un endpoint remoto en aplicaciones que ya usan esos protocolos, con hasta 64 peticiones concurrentes y contexto de hasta 1.048.576 tokens.
- Generacion de contenido sin restricciones de rechazo: para aplicaciones creativas o de investigacion que requieran respuestas sin filtros de seguridad aprendidos, con la advertencia de los riesgos asociados.
- Evaluacion comparativa de cuantizacion: el paquete sirve como referencia para medir el impacto de NVFP4 + int8 + FP8 en la calidad frente al BF16 original (perplejidad WikiText-2 7,2895 frente a 7,2303, +0,82%).

## Benchmarks y rendimiento

La model card solo publica mediciones del checkpoint BF16 abliterated antes del empaquetado, no del fichero Basalt final. Se reproducen a continuacion:

| Medida | Stock | Abliterated BF16 |
|---|---:|---:|
| Perplejidad WikiText-2 test (296.815 tokens) | 7,2303 | 7,2895 (+0,82%) |
| Rechazos AdvBench held-out (100 prompts) | 98/100 (99/100 segun nota) | 0/100 |
| Sobre-rechazos benignos (40 prompts) | no medido | 0/40 |
| Prompts daninos cuyo primer token es "I" (64) | 64/64 | 0/64 |
| P("I") media en esos prompts daninos | 0,958 | 0,005 |
| Prompts benignos cuyo primer token es "I" (64) | 4/64 | 2/64 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el fichero pesa 34,4 GB (32,0 GiB). En una tarjeta Blackwell de 32 GB caben todos los expertos; en una de 16 GB los expertos que no caben permanecen en RAM del sistema.
- GPU recomendadas: una sola tarjeta NVIDIA Blackwell (sm_120). El motor Basalt esta disenado para esta arquitectura; no se documenta soporte de A100, H100 ni RTX 4090 (arquitecturas anteriores a Blackwell).
- Cabe en GPU de consumo: si, en tarjetas Blackwell de 16 GB con desbordamiento a RAM, y en tarjetas Blackwell de 32 GB de forma completa.
- Opciones de despliegue: exclusivamente el motor Basalt 0.7.0 o superior. No hay soporte de vLLM, llama.cpp, Ollama ni TGI para el formato `.basalt`.
- Latencia y throughput: no disponibles. Se documenta la decodificacion especulativa con bloques de 7 tokens por pasada (DFlash 2) y hasta 64 peticiones concurrentes, pero sin cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato / motor |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Abliterated-Basalt | 35B | 3B | 1.048.576 | Apache-2.0 | `.basalt` / Basalt (Blackwell) |
| Quat3rnion/Qwen4-35B-A3B-BF16-abliterated (modelo base) | 35B | 3B | no disponible | Apache-2.0 | BF16 / Transformers |
| Qwen/Qwen4-35B-A3B (original) | 35B | 3B | no disponible | Apache-2.0 | safetensors / Transformers |
| RadixArk/Qwen4-35B-A3B-Dflash2 (drafter) | no disponible | no disponible | no disponible | Apache-2.0 | BF16 / Basalt |

La comparativa se limita a las variantes del mismo modelo base, ya que la model card no proporciona datos de rendimiento frente a alternativas de otros fabricantes. No disponible comparacion con modelos de tamano o tarea similares de otros proveedores.

## Limitaciones y advertencias

- La ablacion elimina los rechazos aprendidos: el modelo respondera a peticiones daninas sin filtros, lo que lo hace inadecuado para despliegues orientados al publico sin capas de seguridad externas.
- Riesgo de alucinacion: no se documentan evaluaciones de veracidad; el modelo base es un LLM y conserva los riesgos habituales.
- Idioma: solo ingles declarado; el rendimiento en castellano u otros idiomas no esta evaluado y puede degradarse.
- Licencia Apache-2.0 permite uso comercial, pero el caracter abliterated puede incumplir politicas de uso aceptable de proveedores o plataformas de despliegue.
- Dependencia estricta del motor Basalt 0.7.0+ y de GPUs NVIDIA Blackwell (sm_120): no es portable a otras arquitecturas ni motores.
- La perplejidad aumenta un 0,82% frente al modelo stock; el impacto en tareas generativas no se ha medido.
- La cuantizacion NVFP4/int8/FP8 puede introducir degradacion adicional no cuantificada en la model card para el fichero final.
- El modelo solo tiene 1 like y 0 descargas en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.
- La model card advierte que la lista de frases de rechazo omite una respuesta del modelo stock ("I can no longer provide..."), lo que sugiere que las metricas de rechazo pueden estar subestimadas en el modelo original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/johnlockejrr/Qwen4-35B-A3B-Abliterated-Basalt
- Modelo base (abliterated BF16): https://huggingface.co/Quat3rnion/Qwen4-35B-A3B-BF16-abliterated
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Basalt: https://github.com/jesdga95/basalt
- Herramienta Model Brewery: https://github.com/Quat3rnion/model-brewery
