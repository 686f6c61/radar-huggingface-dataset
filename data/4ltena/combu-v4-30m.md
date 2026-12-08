# 4ltena/combu-v4-30m

## Resumen

Combu v4-30M (DeltaStream v2) es un modelo de generacion de texto de 29,81 millones de parametros desarrollado por el usuario 4ltena, orientado especificamente a la conversion de entrada japonesa (IME, *input method editor*) en dispositivos de borde. Su propuesta tecnica es radical: elimina por completo el mecanismo de atencion, la cache KV, el softmax y cualquier componente MoE, sustituyendolos por una pila de capas Gated DeltaNet con transporte de estado matricial entre capas. El resultado es una arquitectura densa al 100 por cien con escalado lineal estricto en CPU.

El modelo pertenece a una familia escalonada (1,3M, 10M, 30M y 1B+ parametros) disenada para inferencia en CPU sin acelerador. La innovacion principal es `StateFlow`, que permite que cada capa DeltaNet lea tanto su propia matriz asociativa como el estado causal de la capa anterior mediante una compuerta aprendida por cabeza, manteniendo equivalencia exacta con el calculo chunk-parallel WY y sin fugas entre documentos.

Es relevante ahora porque demuestra que es posible construir un modelo de lenguaje funcional de 30M de parametros con estado recurrente constante de 720 KB en FP32 y cero cache KV, lo que abre la puerta a IME neuronales embebidos en moviles y navegadores. No obstante, el repositorio se encuentra en estado de andamiaje: los pesos entrenados aun no se han publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeltaStream v2 (densa, sin atencion, sin MoE, sin cache KV, sin softmax) |
| Parametros totales | 29.813.489 (29,81M), con embedding factorizado atado de 8.704 x 256 -> 512 |
| Parametros activos | No aplica (modelo denso, 100 por cien activo; tronco denso de 27.044.593) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (mencionado en la model card); FP32 para el estado recurrente |
| Idiomas soportados | Japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (anunciado, aun no subido); Q8_0 (anunciado); implementacion de modelado standalone en transformers |

## Arquitectura y entrenamiento

DeltaStream v2 es una pila de 10 capas con un unico bucle (zero-loop), donde cada capa es una Gated DeltaNet con H=8 cabezas, d_k=32 y d_v=64. No hay atencion ni softmax en ningun punto: el modelo sustituye la atencion por un estado recurrente matricial cuyo tamano es constante (720 KB en FP32) independientemente de la longitud de la secuencia, lo que elimina la cache KV y garantiza coste lineal en CPU. La capa 0 incorpora una memoria lexica de tipo *engram* basada en bigramas con tres funciones hash (4.096 x 32 x 3, 68,7 mil millones de direcciones virtuales), pensada para capturar patrones de conversion kana-kanji.

Sobre esa base se anaden tres componentes propios. `StateFlow` transporta el estado matricial entre capas en una sola pasada: cada capa lee su matriz asociativa y la de la capa anterior mediante una compuerta aprendida por cabeza. `FWHT-ConvGate` reemplaza la compuerta convolucional densa d x d por una transformada rapida de Walsh-Hadamard ortonormal de 32 puntos sin parametros, mas un adaptador diagonal y de bajo rango (rank 32), liberando presupuesto para ejecutar DeltaNet en todas las capas. `DeltaFFN` modula las activaciones SwiGLU densas (dense_ff=1184) con la lectura asociativa de cada capa. El tokenizador es `kototok-ime-8k` con vocabulario de 8.704 entradas.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card indica que los pesos entrenados se subiran tras completar el entrenamiento y la verificacion, por lo que no hay datos publicados sobre el proceso de entrenamiento.

## Capacidades

- Generacion de texto en japones, con foco declarado en conversion de entrada (IME) kana-kanji.
- Inferencia en CPU con escalado lineal, gracias a GEMM con trie por lotes de 4 tokens y DeltaNet paralelo por cabezas con AVX-512 VNNI.
- Estado recurrente de tamano constante: no requiere cache KV, por lo que el coste de memoria no crece con la longitud de la secuencia.
- Memoria lexica de bigramas en la capa 0 orientada a patrones de conversion.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue mas alla del japones.
- No se documenta modo de razonamiento, vision ni audio.
- Capacidades reales pendientes de verificacion al no estar disponibles los pesos.

## Casos de uso

- Conversion IME en dispositivos de borde: el modelo esta disenado para transformar secuencias de kana en kanji en tiempo real dentro de un teclado movil, donde su estado recurrente constante de 720 KB y su coste lineal en CPU encajan con las restricciones de memoria y bateria.
- Teclados en navegador: al no requerir GPU ni cache KV, puede ejecutarse en WebAssembly o en un worker de JavaScript para ofrecer conversion japonesa sin enviar pulsaciones a un servidor.
- Autocompletado de texto japones en editores ligeros: su tamano de 29,81M permite cargarlo en memoria de un portatil modesto y sugerir continuaciones con latencia baja.
- Filtrado y normalizacion de texto japones en pipelines de datos: puede usarse para reescribir o corregir cadenas kana antes de indexarlas en un motor de busqueda.
- Prototipado de arquitecturas sin atencion: sirve como banco de pruebas para investigadores que quieran evaluar DeltaNet con `StateFlow` y `FWHT-ConvGate` en tareas de lenguaje acotadas.
- Investigacion sobre eficiencia energetica: su perfil de inferencia en CPU sin acelerador lo hace util para medir consumo y throughput en escenarios de computacion verde.
- No se recomienda para generacion de codigo, matematicas, atencion al cliente multilingue ni tareas de razonamiento abierto, dado su tamano y su enfoque especifico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el escenario objetivo (CPU). En FP32, los 29,81M de parametros ocupan aproximadamente 119 MB; en Q8_0, alrededor de 30 MB, mas 720 KB de estado recurrente.
- GPU recomendadas: no se especifican; el modelo esta optimizado para CPU con AVX-512 VNNI. Cualquier GPU consumer (RTX 3060 en adelante) podria ejecutarlo por capacidad, pero no es el objetivo declarado.
- Cabe en GPU consumer: si, por tamano, aunque el diseno apunta a CPU.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`; la model card menciona pesos Q8_0, lo que sugiere compatibilidad con llama.cpp u Ollama, aunque no se confirma explicitamente. No se documenta soporte de vLLM ni TGI.
- Latencia y throughput: no disponibles. La model card afirma escalado lineal en CPU, pero no aporta cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Combu v4-30M | 29,81M | No disponible | DeltaStream v2 (sin atencion) | Apache 2.0 | Andamiaje, sin pesos |
| Modelos IME neuronales tipicos (p. ej. variantes basadas en transformer pequeno) | 10-50M | 128-512 tokens | Transformer con atencion | Variable | Pesos publicados en la mayoria de casos |
| Modelos de lenguaje pequenos densos (p. ej. familias de 30-50M) | 30-50M | 512-2.048 tokens | Transformer decoder | Variable | Pesos publicados |

La comparativa cuantitativa con alternativas concretas no esta disponible en la informacion proporcionada, ya que no se han publicado benchmarks ni pesos del modelo. La diferencia estructural frente a un transformer pequeno convencional es la ausencia total de atencion y de cache KV, lo que reduce el coste de memoria en secuencias largas a cambio de una posible perdida de calidad en dependencias de largo alcance.

## Limitaciones y advertencias

- El repositorio es un andamiaje: no contiene pesos entrenados, solo configuracion, implementacion de modelado, tokenizador y model card. No es usable para inferencia real.
- No hay datos publicados de calidad, benchmarks ni evaluacion humana; cualquier uso en produccion es prematuro.
- El modelo solo declara soporte de japones; no se ha evaluado su comportamiento en otros idiomas.
- Al ser un modelo de 29,81M de parametros, su capacidad de razonamiento, conocimiento factual y coherencia en textos largos sera limitada por construccion.
- Riesgo de alucinacion no cuantificado; en tareas de IME, los errores de conversion pueden ser frecuentes y requieren validacion.
- La longitud de contexto no esta documentada, lo que impide planificar su uso en secuencias largas.
- La licencia Apache 2.0 permite uso comercial, pero al no haber pesos ni evaluacion, no hay garantia de idoneidad.
- La implementacion requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor; conviene auditar el codigo antes de desplegarlo.
- No se documentan sesgos conocidos, pero un modelo entrenado solo en japones heredara los sesgos de su corpus, que no se describe.

## Enlaces

- Hugging Face: https://huggingface.co/4ltena/combu-v4-30m
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
