# mradermacher/Qwen4-35B-A3B-Uncensored-v3_4-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-v3_4-GGUF es una coleccion de cuantizaciones estaticas en formato GGUF del modelo InterpreticAI/Qwen4-35B-A3B-Uncensored-v3_4, publicada por el usuario mradermacher. El modelo base se presenta como una variante "uncensored" (sin los filtros de rechazo habituales) de un supuesto Qwen4 con arquitectura de mezcla de expertos (MoE), con 35B de parametros nominales y 3B de parametros activos por token. El repositorio contiene unicamente los pesos cuantizados, no el modelo original.

La relevancia de esta ficha es limitada y conviene ser explicito: se trata de un artefacto de cuantizacion de terceros, sin model card tecnica propia, sin licencia declarada, sin idiomas declarados y sin resultados de benchmarks. El dato verificable mas solido es el recuento de parametros del safetensors asociado, 56.376.690.560 (unos 56,4B), que no coincide con el "35B" del nombre, algo habitual cuando el nombre comercial se refiere a parametros activos o a una convencion del autor y no al total real.

Por tanto, esta ficha debe leerse como una evaluacion del paquete GGUF disponible y no del modelo base, del que no se aporta informacion verificable en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), segun el nombre "A3B"; detalles no disponibles |
| Parametros totales | 56.376.690.560 (dato de safetensors); el nombre indica 35B |
| Parametros activos | 3B (segun el sufijo "A3B" del nombre); no confirmado |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (repo de 231,7 GB); origen convertido desde formato HF |
| Version de cuantizacion | quantize_version 2, output_tensor_quantised 1 |
| Repositorio | mradermacher/Qwen4-35B-A3B-Uncensored-v3_4-GGUF |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

La unica informacion arquitectonica disponible proviene del nombre del modelo: "35B-A3B" sugiere una arquitectura de mezcla de expertos con aproximadamente 35B de parametros y 3B activos por token, y "Uncensored-v3_4" indica una variante afinada para eliminar comportamientos de rechazo. No se dispone de datos sobre el numero de expertos, el mecanismo de enrutamiento, la longitud de contexto nativa ni la composicion del dataset de entrenamiento.

Tampoco hay informacion sobre el proceso de alineamiento (RLHF, DPO u otras tecnicas), sobre el volumen de tokens de entrenamiento ni sobre innovaciones tecnicas especificas. El repositorio es exclusivamente un conjunto de cuantizaciones estaticas generadas con una herramienta de conversion (convert_type: hf, quantize_version 2) a partir del modelo original de InterpreticAI; no incluye el proceso de entrenamiento ni pesos sin cuantizar.

## Capacidades

- Generacion de texto conversacional: la etiqueta "conversational" del repositorio y el pipeline asociado indican uso previsto para dialogo multi-turno.
- Ausencia de filtros de rechazo: la denominacion "Uncensored" implica que el modelo no aplica las negativas tipicas de los modelos alineados, lo que amplia el rango de respuestas pero incrementa el riesgo de contenido inapropiado.
- Compatibilidad con endpoints: la etiqueta "endpoints_compatible" sugiere que el GGUF puede servirse mediante infraestructura de inferencia compatible con la API de Hugging Face.
- Razonamiento, codigo, matematicas, vision, audio, tool calling y uso como agente: no disponible; no hay documentacion que confirme ninguna de estas capacidades.
- Capacidades multilingues: no disponible; no se declaran idiomas.

## Casos de uso

- Despliegue local en estaciones de trabajo: al distribuirse en GGUF con cuantizaciones desde Q2_K hasta Q8_0, permite ejecutar el modelo en llama.cpp u Ollama en equipos con VRAM limitada eligiendo el nivel de cuantizacion adecuado.
- Experimentacion con modelos sin alineamiento: util para investigadores que estudian el efecto de eliminar los filtros de rechazo en el comportamiento conversacional, comparando respuestas frente a la version alineada.
- Prototipado de chatbots de dominio cerrado: la etiqueta "conversational" permite emplearlo como base para asistentes internos, siempre que se anada una capa propia de moderacion.
- Servicio de inferencia compatible con API: la etiqueta "endpoints_compatible" facilita montar un endpoint HTTP para pruebas de integracion con aplicaciones existentes.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece doce variantes (desde Q2_K hasta x-f16), lo que permite medir la degradacion de calidad segun el nivel de compresion en tareas concretas.
- Fine-tuning posterior sobre pesos cuantizados: aunque limitado, es posible partir de las variantes de mayor precision (Q8_0 o x-f16) para adaptaciones con QLoRA en entornos con recursos moderados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con 56,4B parametros totales, la variante x-f16 rondaria los 113 GB; Q8_0 unos 60 GB; Q6_K unos 46 GB; Q5_K_M unos 39 GB; Q4_K_M unos 34 GB; Q3_K_M unos 27 GB; Q2_K unos 19 GB. Son estimaciones por calculo, no datos publicados.
- GPU recomendadas: para las cuantizaciones altas (Q6_K a x-f16) se requiere una o varias A100 80 GB o H100; para Q4_K_M y Q5_K_M puede bastar una A100 40 GB o una RTX 6000 Ada 48 GB.
- GPU de consumo: las variantes Q2_K y Q3_K_M podrian caber en una RTX 4090 de 24 GB con offloading parcial a CPU; el resto requiere offloading significativo o multiples GPU.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; vLLM y TGI no son la via natural para este formato, aunque existen soportes parciales.
- Latencia y throughput: no disponible; al ser un MoE con 3B activos teoricos, la velocidad por token deberia ser superior a la de un denso de 56B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-v3_4 (este) | 56,4B totales / 3B activos (segun nombre) | no disponible | no disponible | GGUF | Sin benchmarks ni model card tecnica |
| Modelo base InterpreticAI/Qwen4-35B-A3B-Uncensored-v3_4 | no disponible | no disponible | no disponible | safetensors (HF) | Fuente de la cuantizacion; tampoco aporta datos tecnicos en la informacion disponible |
| Alternativas de la familia Qwen MoE (Qwen3-30B-A3B y similares) | ~30B totales / ~3B activos | 32K-128K segun version | Apache 2.0 en versiones abiertas | safetensors, GGUF | Referencia de categoria; datos no verificados en esta busqueda |

No se dispone de informacion suficiente para una comparativa rigurosa con alternativas concretas; los datos de la tercera fila son orientativos de la categoria y no proceden de la documentacion proporcionada.

## Limitaciones y advertencias

- Licencia no declarada: sin licencia explicita no hay autorizacion clara para uso comercial; conviene contactar con el autor antes de cualquier despliegue en produccion.
- Modelo "uncensored": la eliminacion de filtros de rechazo implica riesgo elevado de generar contenido ofensivo, ilegal o peligroso; requiere moderacion externa obligatoria.
- Sin model card tecnica: se desconocen contexto nativo, idiomas, datos de entrenamiento y proceso de alineamiento, lo que impide evaluar sesgos de forma fundamentada.
- Discrepancia de parametros: el nombre indica 35B pero el safetensors declara 56,4B; conviene verificar el modelo base antes de asumir requisitos de memoria.
- Riesgo de alucinacion: no cuantificado; al no haber benchmarks ni evaluaciones publicadas, no puede descartarse un comportamiento deficiente en tareas de razonamiento o factualidad.
- Cuantizaciones agresivas: Q2_K y Q3_K pueden degradar notablemente la coherencia; para uso serio se recomienda Q4_K_M o superior.
- Repositorio sin traccion: cero descargas y cero likes en el momento de la consulta, lo que reduce la probabilidad de que los fallos hayan sido detectados por la comunidad.
- Artefacto de terceros: el publicador no es el autor del modelo; la responsabilidad sobre el contenido original recae en InterpreticAI.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Uncensored-v3_4-GGUF
- Modelo base: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v3_4
