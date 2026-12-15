# ahrazzle/SiliGemma-4-E4B-E8Y-PCWSC-C2-4.5bpw

## Resumen

SiliGemma-4-E4B (SQ4_E8Y) es una cuantización de 4,5 bits por peso del modelo multimodal google/gemma-4-E4B-it, publicada por el usuario ahrazzle. El checkpoint empaqueta las 342 proyecciones lineales del modelo de lenguaje (3.945 millones de pesos) en el formato de retícula de Gosset E8 denominado SQ4_E8Y, con 144 bytes por cada 256 pesos, mientras que embeddings, normas, torres de visión y audio y cabezas no lineales permanecen en bfloat16. El resultado es un checkpoint de 10,76 GiB en disco frente a los 16,04 GiB del modelo base en BF16, una compresión de 1,49x sobre el total.

La relevancia de esta ficha es doble. Por un lado, demuestra que la cuantización Hessiana ingenua falla en Gemma-4-E4B-it: 114 de las 342 proyecciones tienen rango efectivo de la matriz de Gram de activaciones por debajo de 32 (mediana de 99,13), lo que provoca 18 fallos de factorización de Cholesky y una explosión de perplejidad fuera de dominio en C4. Por otro, propone una combinación de cuatro mecanismos (amortiguación Wishart, guarda de escala por canal realizada, guarda de rango bajo y empaquetado E8 directo en registros) que elimina esos fallos y mantiene la perplejidad por debajo de la referencia BF16 en la evaluación con BOS.

Se trata de un artefacto de investigación, con 34 descargas y 0 likes en el momento de la consulta, orientado a validar el formato SQ4_E8Y sobre un modelo multimodal de última generación, no a un despliegue de producción listo para usar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma4ForConditionalGeneration) con torres de visión y audio |
| Parametros totales | 6.887.229.258 (metadatos del Hub); 3.945.267.200 pesos cuantizados en las 342 proyecciones lineales del modelo de lenguaje |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | SQ4_E8Y (retícula Gosset E8, 4,5044 bits por peso, 144 bytes por superbloque de 256 pesos) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (3 shards, 11.555.568.004 bytes) |

## Arquitectura y entrenamiento

El modelo base es google/gemma-4-E4B-it, un modelo condicional de generación de imagen y texto con 42 capas de lenguaje y 342 proyecciones lineales cuantizables. La cuantización se aplica exclusivamente a esas proyecciones; el resto de tensores (embeddings, normas, torres de visión y audio, cabezas no lineales) se conserva en bfloat16 sin modificar.

El proceso de cuantización combina cuatro mecanismos en una única pasada. Primero, amortiguación Wishart: la covarianza por columna usa H_col + 0,015·h̄·I y el feedback de error usa H_a = H + 0,15·h̄·I en precisión FP64, lo que elimina las actualizaciones singulares del Hessiano. Segundo, guarda de escala por canal con error realizado en orden no conmutativo: la escala D_α se aplica estrictamente antes de la rotación Hadamard de bloque 8, seleccionando el α que minimiza el MSE de salida E8 real sobre α ∈ {0,0; 0,25; 0,375; 0,5} más un respaldo diádico de potencia de 2; 253 capas eligieron α=0,5, 85 eligieron α=0,375, 2 eligieron α=0,25 y 2 eligieron el respaldo diádico α=0,5. Tercero, guarda de respaldo estático de rango bajo: si el rango efectivo de la matriz de Gram de activaciones cae por debajo de 32, el feedback de error Cholesky por superbloque de 256 en orden de activación se sustituye automáticamente por proyección E8 estática precondicionada; el resultado son 228 capas GPTQ en orden de activación, 114 capas estáticas con guarda de rango bajo y 0 fallos de Cholesky. Cuarto, empaquetado E8 directo en registros: cada superbloque de 256 pesos ocupa 144 bytes (escala FP32 de superbloque, 8 subescalas uint8, máscara de coset de 32 bits y 128 bytes de nibbles de 4 bits de paridad par). La verificación offline sobre los 493.158.400 bloques E8 confirma 0 violaciones de paridad y una diferencia máxima de ida y vuelta de escala FP16 de 0,00390625.

No se ha publicado información sobre el número de tokens de entrenamiento del modelo base, la composición del dataset ni si se aplicó RLHF o DPO; esos datos corresponden a google/gemma-4-E4B-it y no aparecen en la información proporcionada.

## Capacidades

- Generación de texto conversacional con plantilla de chat (chat_template.jinja incluido); el checkpoint es una variante -it y requiere aplicar la plantilla del tokenizador en lugar de prompts de texto plano.
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text), con torres de visión y audio preservadas en bfloat16.
- Razonamiento y derivaciones técnicas: la verificación con plantilla de chat produce derivaciones técnicas coherentes y aritmética exacta (17 x 23 = 391).
- Resolución de problemas matemáticos de varios pasos: 10/32 (31,25 %) en GSM8K con límite de 256 tokens nuevos y decodificación greedy.
- Recuperación de información en contexto largo: 100 % (9/9) en la prueba NIAH.
- Modo de pensamiento desactivable mediante el parámetro enable_thinking de la plantilla de chat.
- Capacidades multilingües: la model card declara únicamente inglés, por lo que no hay evidencia de soporte multilingüe.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Investigación en cuantización de modelos multimodales: el checkpoint sirve para reproducir y auditar el formato SQ4_E8Y sobre un modelo de 42 capas, con verificación offline de 493.158.400 bloques E8 y 0 violaciones de paridad; es el escenario principal para el que se publicó.
- Evaluación comparativa de métodos de cuantización: permite ejecutar ablaciones controladas de cinco brazos (BF16, RTN 4 bits, AWQ sin guarda, GPTQ sin amortiguación y SQ4_E8Y) bajo calibración idéntica de 49.152 tokens y splits de evaluación comunes, tal como documenta el autor.
- Despliegue con memoria reducida en GPUs de datacenter: al pasar de 16,04 GiB a 10,76 GiB en disco y reducir las proyecciones lineales de 7,35 GiB a 2,07 GiB, el modelo cabe con más margen en GPUs de 16-24 GB para tareas de imagen y texto.
- Análisis de sensibilidad de capas de rango bajo: las 114 capas con rango efectivo inferior a 32 identificadas en Gemma-4-E4B-it sirven como caso de estudio para diseñar guardas de cuantización en modelos con proyecciones estrechas (per_layer_input_gate, per_layer_projection).
- Pruebas de recuperación en contexto largo: el 100 % en NIAH permite usar el modelo en experimentos de question answering sobre documentos extensos, siempre que se respete la ventana de contexto del modelo base (no disponible en la información proporcionada).
- Generación de derivaciones técnicas y cálculo aritmético: adecuado para prototipos de asistencia técnica con plantilla de chat y enable_thinking=False, con la salvedad de que las respuestas verbosas en Markdown pueden truncarse si el límite de tokens nuevos es bajo.
- Validación de pipelines de carga de safetensors: la verificación de recarga con bos_token_id=2 y 32.736 tokens por split (0 claves ausentes, 0 claves inesperadas) sirve como test de integración para runtimes de cuantización.

## Benchmarks y rendimiento

Verificación de recarga con BOS (bos_token_id=2), 32.736 tokens por split:

| Brazo | WikiText-2 PPL (bos=2) | C4 OOD PPL (bos=2) |
|---|---:|---:|
| Referencia BF16 (google/gemma-4-E4B-it) | 68,8386 | 62,5761 |
| SQ4_E8Y convergido (esta release) | 66,9615 (-1,8771) | 59,8317 (-2,7444) |

Ablación controlada de cinco brazos (stream sin formato, 65.472 tokens por split, calibración de 49.152 tokens, NVIDIA H200 SXM):

| Brazo | WT2 PPL (raw) | C4 OOD PPL (raw) | MMLU (120 Q) | NIAH (9 Q) | Fallos de Cholesky |
|---|---:|---:|---:|---:|---:|
| Referencia BF16 | 115,6760 | 224,3532 | 35,83 % (43/120) | 100,0 % (9/9) | — |
| RTN 4 bits (g=32) | 175,5831 | 211,6955 | 24,17 % (29/120) | 100,0 % (9/9) | — |
| AWQ sin guarda (α=0,5) | 137,4431 | 223,4840 | 35,00 % (42/120) | — | — |
| GPTQ sin amortiguación (a=0) | 110,3888 | 253,7199 | 31,67 % (38/120) | — | 18 |
| SQ4_E8Y convergido (esta release) | 114,1834 | 220,5647 | 32,50 % (39/120) | 100,0 % (9/9) | 0 |

Evaluación con plantilla de chat oficial (enable_thinking=False, decodificación greedy): GSM8K 10/32 (31,25 %) con max_new_tokens=256; el autor atribuye los fallos restantes a explicaciones paso a paso en Markdown que se truncan antes de la línea de respuesta.

Telemetría: el autor marca los datos de consumo como UNCONTROLLED_DATACENTER_PROVISIONAL_TELEMETRY, medidos en NVIDIA H200 SXM con sondeo NVML a ~99 Hz durante una decodificación idéntica de 386 tokens.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 10,76 GiB en disco (3 shards safetensors); en carga en memoria hay que sumar los tensores BF16 no cuantizados (8,69 GiB) y las activaciones y caché KV, por lo que el pico supera con holgura los 12-14 GB.
- GPU recomendadas: el autor midió en NVIDIA H200 SXM; por tamaño, una GPU de 24 GB (RTX 4090, A10G, L4 de 24 GB) es el mínimo razonable para cargar el modelo completo en bfloat16 sin offload.
- GPU de consumo: cabe en RTX 4090 (24 GB) y en GPUs de 16 GB solo con offload parcial a CPU o con cuantización adicional de los tensores BF16 restantes; no cabe en GPUs de 8-12 GB sin técnicas de descarga.
- Opciones de despliegue: la librería declarada es transformers; el autor proporciona siliquant_e8y_runtime.py para la recarga de los shards SQ4_E8Y. No hay evidencia de soporte en vLLM, llama.cpp, Ollama ni TGI, dado que el formato E8 es propietario de esta release.
- Latencia y throughput: no disponible; la telemetría NVML del autor es provisional y no publica cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato y cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SiliGemma-4-E4B (SQ4_E8Y) | 6.887.229.258 | no disponible | safetensors, SQ4_E8Y 4,5044 bpw | apache-2.0 | Hugging Face, 34 descargas |
| google/gemma-4-E4B-it (BF16) | no disponible | no disponible | safetensors, bfloat16 | no disponible en la información | Hugging Face (modelo base) |
| RTN 4 bits (g=32) sobre el mismo base | 6.887.229.258 | no disponible | cuantización round-to-nearest 4 bits | apache-2.0 | brazo de ablación, no publicado como checkpoint |
| GPTQ sin amortiguación (a=0) sobre el mismo base | 6.887.229.258 | no disponible | GPTQ 4 bits | apache-2.0 | brazo de ablación, no publicado como checkpoint |

La comparativa relevante es interna: frente a RTN 4 bits, SQ4_E8Y mejora WikiText-2 de 175,58 a 114,18 y MMLU de 24,17 % a 32,50 %; frente a GPTQ sin amortiguación, evita 18 fallos de Cholesky y reduce C4 OOD de 253,72 a 220,56. Frente a la referencia BF16, pierde 3,33 puntos de MMLU (39/120 frente a 43/120) pero mantiene NIAH al 100 % y mejora ligeramente la perplejidad en la evaluación con BOS.

## Limitaciones y advertencias

- Artefacto de investigación: 0 likes y 34 descargas; no hay evidencia de validación externa ni de uso en producción.
- Idioma: la model card declara solo inglés; no hay datos de rendimiento en castellano ni en otros idiomas.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad; la caída de MMLU de 35,83 % a 32,50 % respecto a BF16 indica degradación medible en conocimiento.
- Truncamiento en generación: con max_new_tokens=256, las respuestas verbosas en Markdown se cortan antes de la línea de respuesta, lo que explica parte del 31,25 % en GSM8K; hay que ampliar el límite o forzar formatos concisos.
- Restricciones de licencia: la release declara apache-2.0, pero el modelo base google/gemma-4-E4B-it tiene su propia licencia que no aparece en la información proporcionada; conviene verificar la compatibilidad antes de uso comercial.
- Formato propietario: SQ4_E8Y no es compatible con runtimes estándar; requiere siliquant_e8y_runtime.py y no hay soporte conocido en vLLM, llama.cpp, Ollama ni TGI.
- Dependencia de la plantilla de chat: el checkpoint es -it y requiere aplicar chat_template.jinja; los prompts de texto plano degradan la calidad.
- Longitud de contexto no documentada: no se puede planificar el uso en tareas de contexto largo más allá de lo que permita el modelo base.
- Telemetría provisional: las mediciones de consumo energético están marcadas como no controladas y provisionales.
- Sesgos: no se ha publicado información sobre sesgos del modelo base ni de la cuantización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahrazzle/SiliGemma-4-E4B-E8Y-PCWSC-C2-4.5bpw
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Licencia del checkpoint: LICENSE (referenciado en la model card, sin URL directa en la información proporcionada)
- Artefactos citados en la model card sin URL pública: siliquant_e8y_runtime.py, bos2_grounded_eval.json, BENCHMARK_RECEIPT.json, chat_eval_verification.json, chat_template.jinja
