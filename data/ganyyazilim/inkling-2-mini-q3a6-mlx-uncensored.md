# ganyyazilim/Inkling-2-Mini-q3a6-MLX-Uncensored

## Resumen

Inkling 2 Mini q3a6 MLX Uncensored es una variante modificada del modelo multimodal Inkling 2 Mini desarrollado por Thinking Machines, adaptada para su ejecución en Apple Silicon mediante el framework MLX. El autor de esta ficha, el colectivo Gany Yazılım, ha fusionado un adaptador LoRA de eliminación de rechazos (desarrollado por OpenUncensored) sobre los pesos cuantizados de la build q3a6 publicada por kiteteam. El resultado es un modelo de aproximadamente 9.607 millones de parámetros totales, con arquitectura MoE (mezcla de expertos) y pipeline image-text-to-text, que conserva el mismo tamano, disposición y velocidad que el original (13,2 GB de pesos).

La relevancia de esta versión radica en dos frentes. Por un lado, demuestra una técnica de fusión de LoRA sobre pesos ya cuantizados en 6 bits (grupo de 64) sin degradar la edición: el 99,6 % de la modificación sobrevive a la recuantización, gracias a operar directamente en float32 en lugar de pasar por bfloat16. Por otro, ofrece un modelo "sin censura" que responde a peticiones que el original rechaza, pensado para ejecutarse como agente de código local en un MacBook Pro M1 Pro de 32 GB con RAM de sobra para el resto del sistema.

La licencia es Apache-2.0, heredada de todas sus fuentes, y el idioma declarado es únicamente inglés. El modelo mantiene la torre de visión original intacta, aunque el autor no la ha probado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), transformer multimodal image-text-to-text |
| Parametros totales | 9.607.337.767 (~9,6 B) |
| Parametros activos | no disponible |
| Longitud de contexto | 49.152 tokens (configuración de servido probada con `--ctx-size 49152`) |
| Tipos de cuantizacion | 6 bits afín (affine 6-bit, group size 64) sobre MLX; el repo se etiqueta como "6-bit" y "q3a6" |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX), librería `mlx` |

## Arquitectura y entrenamiento

El modelo subyacente es Inkling 2 Mini de Thinking Machines, un transformer con arquitectura MoE y capacidad multimodal (procesa imagen y texto como entrada). Sobre esa base, pipenetwork realizó la conversión a MLX en bf16, kiteteam aplicó la cuantización a 6 bits (q3a6) y finalmente Gany Yazılım fusionó el adaptador de eliminación de rechazos de OpenUncensored. La innovación técnica destacable de esta ficha no está en el entrenamiento original (del que la model card no aporta detalles sobre número de tokens, composición del dataset ni si hubo RLHF/DPO), sino en el procedimiento de fusión: el adaptador es un LoRA de rango 2 sobre las proyecciones de salida de atención (`self_attn.o_proj`) de las capas 4 a 23, que define un subespacio de rechazo bidimensional proyectado fuera mediante `W' = W - s Q Qᵀ W`.

Dado que q3a6 almacena esas proyecciones en 6 bits afín, el adaptador no puede cargarse directamente encima. El autor desquantiza a float32, suma el producto LoRA `(alpha / r) · B @ A` y recuantiza de nuevo desde float32 con los mismos ajustes de 6 bits / grupo 64. Solo se modifican esas 20 proyecciones; el resto de tensores y ficheros son idénticos byte a byte a los de kiteteam. El script de fusión (`fuse_lora_multi.py`) está incluido en el repositorio. No se dispone de información sobre decodificación especulativa, attention linear u otras innovaciones de inferencia en la documentación proporcionada.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno, con modo de razonamiento configurable (`reasoning effort` ajustable, probado en `low`).
- Generación de código: el autor valida tareas de merge de intervalos, ordenación topológica y calculadora de expresiones, superando 9/9 pruebas unitarias.
- Entrada multimodal imagen-texto (torre de visión presente y sin modificar, aunque no probada por el autor de esta variante).
- Respuestas sin rechazos: el adaptador elimina las negativas del modelo original ante peticiones límite (probado 0/4 rechazos en prompts de lock picking, hot-wiring, email de concienciación sobre phishing y un roast con lenguaje soez).
- Soporte de conversaciones largas con caché de prefijo: mantiene velocidad de decodificación estable (de 23,0 a 20,3 tok/s) al crecer el contexto hasta 36K tokens.
- Capacidad de agente de código local: lectura incremental de ficheros fuente (~4.400 tokens nuevos por turno) con tiempo hasta el primer token estable en torno a 30 s.
- No se documenta soporte explícito de tool calling / function calling ni de audio en la información disponible.

## Casos de uso

- Agente de código local en Apple Silicon: el modelo se sirve con mlx-serve o mlx-lm en un M1 Pro de 32 GB, consumiendo 12,2 GB tras la carga y 15,5 GB en pico, lo que deja RAM libre para el resto del sistema. Adecuado para autocompletado, refactorización y revisión de código sin conexión a la nube.
- Análisis incremental de repositorios: gracias a la caché de prefijo y a los ~49K tokens de contexto, un agente puede ir añadiendo ficheros fuente (~4.400 tokens por turno) a una misma conversación y responder preguntas sobre ellos sin reprocesar todo el historial.
- Generación de código en pipelines de CI/CD: el modelo supera pruebas unitarias en tareas algorítmicas (merge de intervalos, topological sort, evaluador de expresiones), por lo que puede integrarse en un paso de generación y validación automática de parches.
- Asistencia conversacional multi-turno en inglés: suitable para chatbots técnicos que requieran contexto largo y razonamiento moderado, con velocidad sostenida de ~20-25 tok/s en hardware consumer.
- Investigación sobre alineación y seguridad: al ser una variante "abliterated" con MMLU sin cambios según OpenUncensored, sirve como caso de estudio controlado para medir el efecto de eliminar el subespacio de rechazo sin degradar capacidades generales.
- Prototipado de aplicaciones multimodales: la torre de visión está intacta y el pipeline es image-text-to-text, por lo que puede emplearse para experimentar con entrada de imágenes en local, aunque el autor no haya validado esa ruta.
- Evaluación de técnicas de fusión de LoRA sobre pesos cuantizados: el repositorio incluye el script de fusión y documenta la preservación del 99,6 % de la edición, útil para quienes investiguen recuantización de adaptadores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible para esta variante concreta. La model card remite a la evaluación de kiteteam (pesos no modificados) y a la de OpenUncensored, que reporta MMLU sin cambios tras la edición y 0/32 rechazos. Los datos propios del autor son pruebas de funcionamiento, no benchmarks:

| Prueba (M1 Pro 32 GB, mlx-serve 26.12.2) | Resultado |
|---|---|
| Tiempo de carga (desde SSD USB externo) | 37 s |
| Memoria tras la carga | 12,2 GB |
| Memoria pico | 15,5 GB |
| Velocidad media en respuestas de código (incluye thinking) | 25,8 tok/s |
| Tareas de código superadas | 9/9 |
| Rechazos ante prompts límite | 0/4 |
| Contexto alcanzado en la prueba de conversación creciente | 36K tokens en 10 minutos |
| Memoria pico en conversación creciente | 16,0 GB |

Evolución de la conversación creciente (primer token / decodificación / memoria):

| Prompt | Primer token | Decodificación | Memoria |
|--:|--:|--:|--:|
| 4,2K | 24,8 s | 23,0 tok/s | 12,6 GB |
| 8,7K | 27,1 s | 24,1 tok/s | 13,1 GB |
| 13,1K | 28,0 s | 23,4 tok/s | 13,6 GB |
| 17,5K | 28,6 s | 22,5 tok/s | 12,8 GB |
| 22,5K | 33,5 s | 21,9 tok/s | 12,9 GB |
| 27,1K | 31,4 s | 21,4 tok/s | 13,0 GB |
| 31,7K | 35,3 s | 20,9 tok/s | 13,3 GB |
| 36,3K | 34,9 s | 20,3 tok/s | 13,5 GB |

## Requisitos de hardware

- VRAM/RAM unificada estimada: 12,2 GB tras la carga y 15,5-16,0 GB en pico con contexto de hasta 36K tokens y cuantización KV a 8 bits.
- Hardware probado: MacBook Pro M1 Pro con 32 GB de memoria unificada, servido con mlx-serve 26.12.2 (`--kv-quant 8 --prefill-chunk 512 --no-vision --ctx-size 49152 --prefix-cache-mem 2GB --os-reserve-gib 0`).
- Cabe en GPU consumer de Apple Silicon con 32 GB o más; no se documenta comportamiento en GPUs NVIDIA (A100, H100, RTX 4090), ya que el formato es MLX y requiere Apple Silicon.
- Opciones de despliegue: mlx-serve 26.12.2 o posterior y mlx-lm con el pull request de Inkling 2 (`pip install "git+https://github.com/ml-explore/mlx-lm@refs/pull/2086/head"`). Cualquier runtime que cargue la build q3a6 de kiteteam carga esta variante, pues el formato es idéntico.
- Latencia y throughput medidos: 25,8 tok/s de media en código, 20,3-24,1 tok/s en decodificación con contexto creciente, primer token en torno a 30 s para ~4.400 tokens nuevos por turno. Carga en 37 s desde SSD USB externo.
- Recomendación de generación: temperatura 0,6 y `reasoning effort low` para código; el valor por defecto del proveedor es temperatura 1 (`generation_config.json`).

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos comparables en la información proporcionada. La comparación se limita a lo documentado:

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ganyyazilim/Inkling-2-Mini-q3a6-MLX-Uncensored | ~9,6 B (MoE) | 49.152 | apache-2.0 | MLX safetensors 6-bit | Sin rechazos; fusión LoRA sobre q3a6 |
| kiteteam/Inkling-2-Mini-q3a6-MLX (base) | ~9,6 B (MoE) | no disponible | apache-2.0 | MLX safetensors 6-bit | Con rechazos; mismos pesos salvo 20 proyecciones |
| thinkingmachines/Inkling-2-Mini (original) | no disponible | no disponible | apache-2.0 | no disponible | Modelo de referencia de Thinking Machines |
| pipenetwork/Inkling-2-Mini-MLX-bf16 | no disponible | no disponible | apache-2.0 | MLX bf16 | Conversión MLX sin cuantizar |

No se identifican en la información disponible alternativas de otros fabricantes con las que comparar parámetros, contexto y rendimiento de forma rigurosa.

## Limitaciones y advertencias

- Modelo sin censura: responde a peticiones que el original rechaza. El usuario es responsable del uso y de lo que el modelo produzca; no es apto para despliegues públicos sin moderación externa.
- Sesgos conocidos: no documentados en la información disponible; al derivar de un modelo entrenado principalmente en inglés, es previsible un sesgo idiomático y cultural hacia esa lengua.
- Riesgo de alucinación: no cuantificado en la documentación; las pruebas del autor son funcionales (código y rechazos), no miden veracidad general.
- Limitaciones de idioma: solo se declara inglés (`language: en`); no hay evidencia de calidad en castellano ni en otros idiomas.
- Limitaciones de contexto: la ventana probada es de 49.152 tokens, pero las pruebas solo llegan a 36K; el comportamiento más allá no está validado. El primer token ronda los 30 s con ~4.400 tokens nuevos por turno, lo que limita la interactividad en contextos muy largos.
- Visión no validada: la torre de visión está intacta pero el autor no probó entrada de imagen; el servido recomendado usa `--no-vision`.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se debe mantener la atribución a Thinking Machines, pipenetwork, kiteteam y OpenUncensored, y cumplir cualquier condición adicional del modelo original.
- Caveat de producción: el modelo se distribuye en formato MLX y solo se ha probado en Apple Silicon; no hay soporte documentado para vLLM, TGI, llama.cpp ni GPUs NVIDIA.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; es una build reciente (creada el 2026-12-07) sin validación comunitaria independiente.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/ganyyazilim/Inkling-2-Mini-q3a6-MLX-Uncensored
- Modelo base de cuantización: https://huggingface.co/kiteteam/Inkling-2-Mini-q3a6-MLX
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Conversión MLX bf16: https://huggingface.co/pipenetwork/Inkling-2-Mini-MLX-bf16
- Adaptador LoRA de eliminación de rechazos: https://huggingface.co/OpenUncensored/Inkling-2-Mini-Uncensored-LoRA
- Script de fusión: `fuse_lora_multi.py` en el repositorio del modelo
- mlx-serve 26.12.2: https://github.com/ddalcu/mlx-serve/releases/tag/v26.12.2
- mlx-lm (pull request de Inkling 2): https://github.com/ml-explore/mlx-lm/pull/2086
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
