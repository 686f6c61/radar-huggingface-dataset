# dahyun-jeon/Qwen3.5-0.8B-LiteRT-fast

## Resumen

Qwen3.5-0.8B-LiteRT-fast es una reexportación del modelo Qwen/Qwen3.5-0.8B (solo el decodificador de texto) realizada por el usuario dahyun-jeon para el runtime LiteRT-LM de Google AI Edge, orientada a inferencia en dispositivos móviles. No se trata de un modelo nuevo ni de un ajuste fino: los pesos no han sido entrenados de nuevo, sino convertidos y cuantizados a partir del checkpoint original de Qwen, con licencia Apache-2.0. El objetivo declarado es reducir el coste de construcción del motor en teléfonos que recrean la instancia de inferencia con frecuencia, pasando de 28,3 s a 2,2 s en un Galaxy S24 Ultra.

El repositorio incluye dos artefactos: una build int8 para CPU de cualquier dispositivo (787,6 MB) con contexto KV de 2.048 tokens y una única firma de prefill de 32 tokens, y una build híbrida para el SoC Snapdragon 8 Gen 3 (SM8650) que compila el prefill en la NPU Hexagon v75 y deja el decode en CPU (1,29 GB, porque duplica los pesos). Esta segunda variante es la que aporta la mayor parte de la innovación técnica, con un parche numérico específico para la NPU.

El modelo base Qwen3.5-0.8B pertenece a la familia Qwen3.5 de Alibaba, con arquitectura híbrida que combina atención y capas GatedDeltaNet (atención lineal recurrente). La ficha se centra en la build LiteRT-LM, ya que es el objeto del repositorio; los datos del modelo base no incluidos en la model card se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con capas GatedDeltaNet (atención lineal con regla delta chunked) y atención; solo decodificador de texto |
| Parametros totales | 0,8B (heredados del modelo base Qwen3.5-0.8B) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 2.048 tokens de KV cache en esta build (la build de litert-community usa 4.096) |
| Tipos de cuantizacion | int8 dinámica en pesos principales; proyecciones de gate y convoluciones en fp32; export fp32 de referencia |
| Idiomas soportados | no disponible (la model card menciona pruebas en inglés y coreano) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); dos ficheros: `Qwen3.5-0.8B_int8_c2048_v2.litertlm` y `Qwen3.5-0.8B_hybrid_npu_p32.litertlm` |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-0.8B emplea una arquitectura híbrida en la que conviven capas de atención y capas GatedDeltaNet, un mecanismo de atención lineal con regla delta por chunks que reduce el coste computacional del contexto largo. Esta build no modifica los pesos: el autor realizó una conversión con litert-torch 0.9.4 mediante la función estándar `export_hf`, sustituyendo el conversor anterior y el kernel personalizado de rango ≤4 que usaba la build de litert-community. La consecuencia directa es que el grafo resultante solo funciona en CPU, porque el kernel de prefill emplea tensores de rango 5.

Los cambios respecto a la build comunitaria son fundamentalmente de empaquetado: una única firma `prefill_32` más `decode` (frente a once firmas de prefill de 1 a 1.024 tokens), KV cache reducida a 2.048, y la inclusión obligatoria de `pad_token` con id 248044, ya que el grafo enmascara las filas de padding por ese identificador. La reducción del número de firmas ataca el coste cuadrático en operaciones por firma de `IrAllocator::EmplaceBack` en LiteRT, que se pagaba once veces. No consta información sobre el dataset de entrenamiento, número de tokens, RLHF o DPO del modelo base en la información proporcionada.

La variante NPU híbrida compila `prefill_32` de forma ahead-of-time para el Hexagon v75 HTP con el plugin Qualcomm de LiteRT (QAIRT 2.50, pesos int8) y deja `decode` como grafo int8 de CPU. Incluye una corrección numérica relevante: la función `Exp` de HTP devuelve −131.008 en lugar de ~0 para entradas por debajo de −88, y la regla delta de GatedDeltaNet alcanza −115 dentro de un chunk, por lo que los exponentes de las puertas se recortan a −80 en tiempo de exportación.

## Capacidades

- Generación de texto conversacional multi-turno, con plantilla ChatML simplificada y bloque think vacío en cada turno del asistente (modo pensamiento desactivado).
- Razonamiento y respuesta en inglés y coreano según las pruebas del autor; otros idiomas no documentados.
- Ejecución en CPU de cualquier dispositivo mediante el backend CPU de LiteRT-LM.
- Aceleración de prefill en NPU Hexagon v75 en Snapdragon 8 Gen 3, con decode en CPU.
- Gestión de padding mediante `pad_token` 248044 y tokens de parada 248044 y 248046.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni otras modalidades en la información disponible.

## Casos de uso

- Asistentes conversacionales en aplicaciones móviles: el modelo cabe en 787,6 MB y arranca en 2,2 s con caché de pesos caliente, lo que permite crear una instancia de motor por conversación sin penalizar la experiencia de usuario.
- Chat local sin conexión en Android: la build int8 para CPU funciona en cualquier dispositivo y evita enviar datos a servidores externos, adecuada para aplicaciones de privacidad estricta.
- Respuesta rápida en primer token en gama alta: con 0,55 s hasta el primer token en un Galaxy S24 Ultra para un prompt de 124 tokens, es viable en interfaces de chat que muestran respuesta en streaming.
- Procesamiento de prompts de hasta 1.024 tokens en NPU: la variante híbrida reduce el tiempo de primer token de 4,19 s a 2,53 s con prompts largos, útil para resúmenes o extracción de información sobre documentos cortos en el dispositivo.
- Traducción y asistencia bilingüe inglés-coreano: el autor valida recuperación en dos turnos (10 de 12) con prompts en ambos idiomas, lo que respalda aplicaciones de atención al usuario en esos mercados.
- Prototipado de pipelines LiteRT-LM: sirve como referencia para evaluar el coste de construcción de motor, la cuantización int8 y la integración de la NPU Qualcomm antes de escalar a modelos mayores de la familia Qwen3.5.
- Inferencia en entornos con CPU limitada: la firma única de prefill de 32 tokens reduce el coste de carga del grafo, adecuada para dispositivos que recrean el motor con frecuencia o para pruebas automatizadas en CI.

## Benchmarks y rendimiento

Mediciones del autor en Galaxy S24 Ultra (SM8650), LiteRT-LM 0.18.0, backend CPU, comparando con la build de litert-community:

| Metrica | litert-community | Esta build |
|---|---|---|
| Construccion de motor (cache de pesos caliente) | 28,3 s | 2,2 s |
| Conversacion nueva (build + prompt 124 tokens + respuesta) | 22,6–26,2 s | 2,1–2,3 s |
| Tiempo hasta primer token (124 tokens) | 0,90 s | 0,55 s |
| Prefill | 143 tok/s | 243 tok/s |
| Decode | 25,9 tok/s | 27,8 tok/s |

Variante NPU híbrida frente a la build CPU, mismo dispositivo, prompt de 1.024 tokens, caché de pesos caliente:

| Metrica | CPU | NPU hibrida |
|---|---|---|
| Primer token | 4,19 s | 2,53 s |
| Construccion de motor | 827 ms | 825 ms |
| Decode | 34,4 tok/s | 34,8 tok/s |

Corrección frente al checkpoint PyTorch: export fp32 con 152/152 top-1 y KL 0,0000 en modo teacher-forced; int8 sobre 980 posiciones (16 prompts, un tercio en coreano) con 895/980 top-1 (91,3 %) y KL medio 0,0235, idéntico a la build comunitaria. En el teléfono, conjunto de respuestas conocidas 5/7 y recuperación en dos turnos 10/12. La NPU mantiene ~86 ms por chunk de 32 tokens, mientras la CPU varía entre 83 y 147 ms según temperatura, de ahí que la ganancia vaya de pequeña en frío a ~40 % en caliente.

## Requisitos de hardware

- VRAM/RAM: la build CPU ocupa 787,6 MB en disco; la híbrida NPU 1,29 GB porque mantiene los pesos dos veces (contexto HTP y CPU).
- GPU: no soportada en esta build; el kernel de prefill usa tensores de rango 5 y el autor indica explícitamente CPU only.
- NPU: exclusivamente Snapdragon 8 Gen 3 (SM8650) con Hexagon v75 para el fichero híbrido; requiere QAIRT 2.50, librerías QNN y `libLiteRtDispatch_Qualcomm.so` en el directorio de dispatch.
- Cabe en dispositivos móviles de gama alta y en cualquier CPU de escritorio o servidor para pruebas.
- Despliegue: LiteRT-LM (CLI `litert_lm_main` con `--backend=cpu` o `--backend=npu`); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos en Galaxy S24 Ultra según las tablas anteriores; en otros dispositivos no disponible.
- Advertencia de runtime: LiteRT-LM 0.18.0 requiere dos parches para la ruta NPU genérica (opciones Qualcomm en compilación y ejecución, y thread count más caché de pesos XNNPACK en la ruta NPU); con la versión de serie debe usarse el fichero CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-LiteRT-fast (esta build) | 0,8B | 2.048 | litertlm | Apache-2.0 | Prefill 32 único, CPU only, variante NPU SM8650 |
| litert-community/Qwen3.5-0.8B (`Qwen3.5-0.8B_int8.litertlm`) | 0,8B | 4.096 | litertlm | Apache-2.0 | Once firmas de prefill, soporte GPU, build de motor 28,3 s |
| Qwen/Qwen3.5-0.8B (original) | 0,8B | no disponible | safetensors | Apache-2.0 | Checkpoint PyTorch de referencia, sin conversión LiteRT |
| Otros modelos on-device de ~1B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- Contexto efectivo limitado a 2.048 tokens de KV cache, la mitad que la build comunitaria; prompts más largos requieren truncado o ventana deslizante.
- Sin soporte de GPU en esta build; el grafo de prefill de rango 5 impide su uso en backend GPU.
- La variante NPU solo funciona en Snapdragon 8 Gen 3; en cualquier otro SoC debe usarse el fichero CPU.
- El `pad_token` 248044 es obligatorio: eliminarlo degrada la corrección del padding (diferencia máxima 7,6e-6 con el token frente a 4,03 sin él).
- Una instancia de motor por conversación: LiteRT-LM #3165 arrastra estado recurrente entre conversaciones si se comparte el motor.
- Riesgo de alucinación inherente a un modelo de 0,8B; los resultados en el dispositivo (5/7 y 10/12) muestran fallos en preguntas de respuesta conocida y en recuperación multi-turno.
- Idiomas no declarados oficialmente; las pruebas se limitan a inglés y coreano, sin datos sobre castellano.
- Licencia Apache-2.0 permisiva para uso comercial, pero el autor no ofrece garantías sobre los pesos derivados ni sobre el comportamiento del runtime LiteRT-LM.
- La ruta NPU con LiteRT-LM 0.18.0 de serie falla con `Failed to find Qualcomm options in LiteRtOptions`; requiere parches no incluidos en el repositorio.
- No se documentan capacidades de tool calling, agentes, visión ni audio, por lo que no debe asumirse su disponibilidad en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dahyun-jeon/Qwen3.5-0.8B-LiteRT-fast
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- LiteRT-LM (Google AI Edge): https://github.com/google-ai-edge/LiteRT-LM
- Build comunitaria de referencia: `litert-community/Qwen3.5-0.8B` (fichero `Qwen3.5-0.8B_int8.litertlm`)
- Issue LiteRT-LM #3165 (estado recurrente compartido entre conversaciones): referencia citada en la model card, sin URL directa en la información disponible
- Paper, blog o demo adicionales: no disponibles en la información proporcionada
