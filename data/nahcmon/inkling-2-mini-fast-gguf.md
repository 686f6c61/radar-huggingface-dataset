# nahcmon/Inkling-2-Mini-fast-GGUF

## Resumen

Inkling-2-Mini-fast-GGUF es una cuantización personalizada del modelo Inkling-2-Mini, un transformer de tipo mezcla de expertos (MoE) con capacidad de visión desarrollado originalmente por Thinking Machines. Esta versión, publicada por el usuario nahcmon, parte de un fine-tune sin censura de AtomicChat y aplica una cadena de optimizaciones de cuantización y un motor de inferencia modificado (inkling-fast-llama.cpp) para conseguir que el modelo completo, el proyector de visión y una caché KV de 128k tokens quepan en una única GPU de 12 GB.

El modelo tiene 26.976 millones de parámetros totales (26,97 mil millones) y se distribuye en un archivo GGUF de 9,24 GB más un proyector de visión de 0,35 GB. La propuesta central es la eficiencia en hardware de consumo: frente a los 12,2 tok/s del modelo original cuantizado en UD-Q4_K_M con llama.cpp estándar, esta versión alcanza 76,7 tok/s en decodificación con prompt corto y 56,0 tok/s tras un prompt de 48k tokens, según los datos del autor.

Es relevante ahora porque demuestra que es viable ejecutar un MoE de casi 27 mil millones de parámetros con visión y contexto de 128k en una RTX 3080 Ti, mediante repacking de pesos, compensación de error tipo GPTQ, escalas de bloque aprendidas y kernels fusionados. La contrapartida es que los pesos están "plegados" para el motor propietario y no cargan en llama.cpp estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con vision; pesos plegados para motor inkling-fast |
| Parametros totales | 26.976.357.376 (26,97 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 128k tokens (64k en la primera release) |
| Tipos de cuantizacion | IQ2_XXS..IQ2_S en gate/up de expertos, IQ2_XXS..IQ3_XXS en down de expertos, Q5_K en atención, KV cache q4_0; proyector de visión Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (9,24 GB el modelo; 0,35 GB el proyector de visión) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con capacidades de visión, derivado de thinkingmachines/Inkling-2-Mini. Sobre él, AtomicChat aplicó un fine-tune sin censura implementado como una LoRA de rango 1 sobre la salida de atención, las proyecciones down de los expertos y el embedding de tokens. Esta edición se fusionó en los pesos Q8 a precisión completa y solo esos tensores se recuantizaron con los mismos tipos, dejando intactos los gate/up de los expertos.

La cadena de optimización de esta cuantización incluye: cuantización con matrices de importancia para gate/up de expertos y tipos por grupo de capas para down; compensación de error estilo GPTQ por bloques de 256 columnas usando la covarianza de entrada de cada capa (KLD de 0,0491 a 0,0428 al mismo tamaño); escalas de bloque aprendidas por capa con códigos congelados sobre un conjunto de calibración de chat y documentos 3x mayor (KLD de 0,0428 a 0,0391); y plegado de pesos para agrupar proyecciones que comparten entrada en un solo tensor. El motor incorpora además kernels fusionados (activación SiTU, convolución corta con actualización de estado, convolución dinámica de K/V, clip L2 de filas, router MoE), atención flash con bandas que calcula el sesgo de posición relativa dentro del kernel, y una máscara de atención compartida por grafo. No se dispone de datos sobre el número de tokens de entrenamiento ni la composición del dataset original.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 128k tokens.
- Razonamiento y procesamiento de lenguaje natural.
- Capacidad de visión: entrada de imágenes mediante el proyector mmproj Q8_0 (fotos, capturas de pantalla y pegado directo).
- Modo de pensamiento (etiquetas think) heredado del modelo base.
- Modelo sin censura: responde a peticiones que el original rechaza (lenguaje soez, ficción oscura y otros), sin capa de seguridad adicional.
- Servicio concurrente: hasta 8 peticiones simultáneas con caché KV compartida.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local con contexto largo: el modelo mantiene conversaciones multi-turno de hasta 128k tokens en una sola GPU de 12 GB, adecuado para análisis de documentos extensos o historiales de chat prolongados.
- Análisis de imágenes y capturas de pantalla: gracias al proyector de visión, puede procesar fotos, screenshots y contenido pegado directamente, con velocidades de lectura de 855 a 1842 tok/s según el tipo de entrada.
- Generación de ficción sin restricciones: el fine-tune sin censura lo hace adecuado para escritura creativa de temática oscura o con lenguaje explícito donde el modelo original rechazaría la petición.
- Servicio multi-usuario en hardware de consumo: con 8 peticiones concurrentes y 196,5 tok/s agregados, puede desplegarse como backend de chat para un pequeño equipo en una única RTX 3080 Ti.
- Procesamiento por lotes de documentos largos: la velocidad de prefill de 1632 tok/s para un prompt de 48k tokens permite ingerir documentos extensos con latencia razonable.
- Prototipado de aplicaciones con requisitos de privacidad: al ejecutarse íntegramente en local sin dependencia de API externa, es apto para entornos donde los datos no pueden salir de la máquina.
- Investigación sobre cuantización extrema: sirve como referencia técnica para estudiar técnicas de GPTQ, escalas aprendidas y plegado de pesos en modelos MoE.

## Benchmarks y rendimiento

Datos de rendimiento del autor en RTX 3080 Ti 12 GB con Windows 11, contexto 128k, 8 slots, KV q4_0 y visión cargada:

| Metrica | Uncensored fast | Release anterior (fast-9.3-tuned) |
|---|---:|---:|
| Lectura foto (tok/s) | 855 | 843 |
| Lectura screenshot (tok/s) | 1001 | 973 |
| Lectura pegado (tok/s) | 1842 | 1805 |
| Decodificación primer turno (tok/s) | 82,5 | 82,1 |
| Decodificación seguimiento ~9k (tok/s) | 73,5 | 73,4 |

Calidad (KLD medio frente a logits de referencia Q8, 80 x 512 tokens, KV f16):

| Modelo | Tamano | Referencia | KLD medio | Top-1 |
|---|---:|---|---:|---:|
| Uncensored fast | 9,24 GB | uncensored Q8 | 0,0376 | 93,3% |
| Release anterior | 9,24 GB | uncensored Q8 | 0,0400 | 93,0% |
| Release anterior | 9,24 GB | original Q8 | 0,0391 | 93,1% |

Primera release (64k, un chat) frente a llama.cpp estándar:

| Metrica | Original (UD-Q4_K_M) | inkling-fast |
|---|---:|---:|
| Decodificación prompt corto | 12,2 tok/s (27,4 ajustado) | 76,7 tok/s |
| Decodificación tras prompt 48k | 12,5 tok/s | 56,0 tok/s |
| Prefill prompt 48k | 199 tok/s | 1632 tok/s |
| VRAM | 10,6 GB (resto en RAM) | 11,9 GB, todo en GPU |

Concurrencia: 8 peticiones simultáneas de 256 tokens, 26,7 tok/s cada una, 196,5 tok/s totales. TTFT de seguimiento: 131 ms (historial corto) a 219 ms (historial de 42k tokens).

## Requisitos de hardware

- VRAM: 11,9 GB para modelo, proyector de visión y caché KV de 128k con 8 slots; cabe en GPU de 12 GB.
- GPU recomendada: RTX 3080 Ti 12 GB (probada por el autor); cualquier GPU con 12 GB o más de VRAM.
- Cabe en GPU de consumo: sí, en modelos con 12 GB o superior (RTX 3080 Ti, 4070 Ti, 4080, 4090, etc.).
- Motor de despliegue: requiere obligatoriamente inkling-fast-llama.cpp (los pesos plegados no cargan en llama.cpp estándar).
- Alternativa de mayor calidad: nahcmon/Inkling-2-Mini-native-GGUF, con pesos de expertos sin recuantizar, 31-43 tok/s y 99% de acuerdo top-1 con matemática float.
- Throughput: 82,5 tok/s en decodificación de primer turno; 196,5 tok/s agregados con 8 peticiones concurrentes.
- Latencia: TTFT de 131 a 219 ms en seguimiento según longitud de historial.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Decodificacion | Licencia | Formato |
|---|---|---:|---:|---|---|
| Inkling-2-Mini-fast (esta ficha) | 26,97 mil M | 128k | 76,7-82,5 tok/s | Apache 2.0 | GGUF plegado |
| Inkling-2-Mini-native-GGUF | 26,97 mil M | 128k | 31-43 tok/s | Apache 2.0 | GGUF |
| Inkling-2-Mini UD-Q4_K_M (llama.cpp) | 26,97 mil M | 64k | 12,2-12,5 tok/s | Apache 2.0 | GGUF |

No se dispone de datos de benchmarks de terceros (MMLU, HumanEval, GSM8K) ni de comparativas con modelos de otros desarrolladores en la información proporcionada.

## Limitaciones y advertencias

- Los pesos están plegados para el motor inkling-fast-llama.cpp y no cargan en llama.cpp estándar, lo que limita la portabilidad.
- El modelo es un fine-tune sin censura sin capa de seguridad adicional; el usuario es responsable del uso y de las salidas generadas.
- Riesgo de alucinación inherente al modelo base; no se han publicado evaluaciones de fidelidad factual.
- Idiomas soportados no documentados; el rendimiento multilingüe no está verificado.
- La cuantización agresiva (IQ2/IQ3 en expertos) introduce degradación medible: KLD medio de 0,0376 y 93,3% de acuerdo top-1 frente a la referencia Q8.
- Los benchmarks de rendimiento proceden del autor y se limitan a una única configuración de hardware (RTX 3080 Ti, Windows 11); no hay validación independiente.
- El modelo base es de noviembre de 2026 según los metadatos del repositorio; verificar la vigencia y el soporte del motor antes de desplegar en producción.
- Licencia Apache 2.0 permite uso comercial, pero las condiciones del fine-tune sin censura y del motor modificado deben revisarse por separado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nahcmon/Inkling-2-Mini-fast-GGUF
- Modelo base sin censura: https://huggingface.co/AtomicChat/Inkling-2-Mini-Uncensored-GGUF
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- GGUF de Unsloth: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Variante de mayor calidad: https://huggingface.co/nahcmon/Inkling-2-Mini-native-GGUF
- Motor de inferencia: https://github.com/nahcmon/inkling-fast-llama.cpp
