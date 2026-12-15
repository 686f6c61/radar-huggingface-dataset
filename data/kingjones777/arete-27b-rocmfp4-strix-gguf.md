# kingjones777/Arete-27B-ROCmFP4-STRIX-GGUF

## Resumen

Arete-27B-ROCmFP4-STRIX-GGUF es una cuantización GGUF en formato ROCmFP4 del modelo NousResearch/Arete-27B, publicada por el usuario kingjones777 y optimizada específicamente para el APU AMD Ryzen AI Max+ 395 (Radeon 8060S, arquitectura gfx1151, también conocida como Strix Halo). El modelo base es un fine-tune de Qwen3.8-27B con arquitectura híbrida densa de atención y SSM (familia `qwen35`), 64 capas, dimensión oculta 5120, FFN 17408, SSM interno 6144 y vocabulario de 248.320 tokens.

La relevancia de esta ficha radica en su enfoque muy específico: cuantizar un modelo de 26,9 mil millones de parámetros a 4,50 bits por peso (BPW) mediante importance matrix y rutas de prefill de 4 bits, de modo que quepa y funcione con velocidad razonable en hardware AMD con memoria unificada (128 GB). El autor reporta 457 tok/s de prompt processing y 35 tok/s de generación en un prompt de 1.566 tokens, además de 56,87 tok/s en generación de código.

La cuantización no es un GGUF estándar: requiere un runtime capaz de cargar los tipos ggml 100-106 (ROCmFP4), ya que llama.cpp de serie rechaza estos tipos de tensor. El repositorio ocupa 26,6 GB e incluye, además del GGUF principal, dos ficheros de ruta de prefill que deben usarse exclusivamente con este archivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido denso de atención + SSM, familia `qwen35` (64 capas, hidden 5120, FFN 17408, SSM inner 6144) |
| Parametros totales | 26.895.998.464 (26,9 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens nativos en el GGUF; el comando de ejemplo usa 131.072 |
| Tipos de cuantizacion | Q4_0_ROCMFP4_STRIX (tipo ggml 105), 4,50 BPW; `output.weight` y `token_embd.weight` en Q6_K; rutas de prefill int4 (`.a4w` y `.a4r`) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (más ficheros auxiliares `.a4w` y `.a4r` de ruta de prefill) |

## Arquitectura y entrenamiento

El modelo base, NousResearch/Arete-27B, es un fine-tune de Qwen3.8-27B con arquitectura híbrida `qwen35`: combina capas de atención con capas de máquina de estados (SSM), lo que reduce el coste de memoria y cómputo en contextos largos frente a un transformer puramente atencional. El GGUF tiene 851 tensores, 64 bloques y un vocabulario de 248.320 tokens. No incluye tensores `nextn` ni MTP en el archivo, por lo que la decodificación especulativa debe servirse con un drafter externo (DFlash2 de la familia Qwen3.8-27B).

La cuantización se construyó a partir de los safetensors BF16 del modelo base, convertidos primero a un GGUF BF16 único (51.305,09 MiB a 16,00 BPW) y luego cuantizados con `llama-quantize --imatrix` usando una importance matrix de 531 fragmentos × 512 tokens de texto agéntico de calibración (497 entradas de imatrix), con `output.weight` y `token_embd.weight` en Q6_K. El resultado pasa a 14.416,30 MiB (4,50 BPW), con un tiempo de pared de 191,9 s. Adicionalmente se generaron dos ficheros de ruta de prefill de 4 bits (`int4_weights` de Super ROC): una ruta de cinco tensores (`ffn_gate, ffn_up, attn_gate, attn_q, attn_qkv`) con clip 3 y fine 64, y una ruta rotada de `ffn_down` con bloque 256. Estas rutas están acopladas a este GGUF concreto: el motor comprueba número de capas y anchura, pero si se usan con otro archivo de 27B el modelo carga y da respuestas incorrectas.

## Capacidades

- Generación de texto conversacional en inglés (y presumiblemente multilingüe, aunque los idiomas soportados no están documentados).
- Razonamiento y generación de código: el autor reporta 56,87 tok/s en generación de código con 6 prompts, con 2.386/3.646 borradores aceptados.
- Tool calling / function calling: validado con 8/8 llamadas válidas con `tool_choice` requerido y 7/8 en modo `auto`; el ejemplo de humo devuelve `get_weather({"city":"Paris"})` con `finish_reason=tool_calls`.
- Reutilización de caché de prefijo: el segundo turno de un prefijo de 1.513 tokens reutilizó 1.513/1.513 tokens en caché; el turno siguiente reutilizó 1.572/1.592.
- Decodificación especulativa mediante drafter externo DFlash2 (Qwen3.8-27B-DFlash2-Q4_K_M.gguf), con tasas de aceptación medidas de 286/646, 230/638 y 220/676 borradores según longitud de prompt.
- Modo de pensamiento desactivable: el comando de ejemplo usa `--think off`, lo que indica que el modelo base soporta un modo de razonamiento (etiquetas think) que aquí se recomienda desactivar.
- Contexto largo nativo de 262.144 tokens, con rendimiento estable medido hasta 26.821 tokens de prompt.
- Prompt lookup activable (`--prompt-lookup`) para acelerar la generación cuando el prompt comparte contenido con la salida.

## Casos de uso

- Asistente de código en local sobre hardware AMD: con 56,87 tok/s de generación de código y soporte de tool calling, el modelo puede integrarse en un IDE o CLI de programación que ejecute en un Ryzen AI Max+ 395 sin GPU discreta, manteniendo los datos en el equipo.
- Agentes con uso de herramientas en estación de trabajo: la validación de 8/8 tool calls con `tool_choice` requerido permite construir agentes que encadenen llamadas a APIs (clima, búsqueda, ejecución de comandos) con un contexto de 131.072 tokens para mantener el historial completo de la sesión.
- Procesamiento de documentos largos: el contexto nativo de 262.144 tokens y el prompt processing de 840 tok/s a 13.384 tokens permiten analizar contratos, informes o bases de código extensas en una sola pasada sin trocear.
- Chat multi-turno con caché de prefijo: la reutilización casi total de la caché (1.513/1.513 y 1.572/1.592 tokens) hace viable un asistente conversacional con system prompt e historial largos donde solo se procesa el turno nuevo.
- Evaluación de cuantizaciones y reproducibilidad: el autor publica hashes sha256, corpus de perplejidad y curvas PPL frente a Q8_0 (4,87744 / 4,88189 / 4,90393 frente a 4,79726), lo que sirve como referencia para quien quiera comparar recetas de cuantización en gfx1151.
- Despliegue de inferencia privada en un único nodo: al caber en 128 GB de memoria unificada con 4,50 BPW, el modelo se puede servir con `superroc serve llm` como endpoint compatible con OpenAI (`endpoints_compatible` en los tags) para uso interno sin depender de la nube.
- Generación especulativa con drafter: la combinación con DFlash2 permite acelerar la decodificación en tareas de código y texto estructurado, con tasas de aceptación superiores al 60 % en los prompts de código medidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica métricas de perplejidad y velocidad:

| Metrica | Resultado |
|---|---|
| Perplejidad Q8_0 de referencia (no distribuido) | 4,79726 (1,000×) |
| Perplejidad STRIX, ruta desactivada | 4,87744 (1,0167×) |
| Perplejidad STRIX, ruta de cinco tensores activada | 4,88189 (1,0176×) |
| Perplejidad STRIX, ruta completa (cinco tensores + down rotada + atención plegada) | 4,90393 (1,0222×) |
| Umbral de calidad declarado (1,02× Q8_0) | 4,89321 |
| Prompt processing, prompt de 1.566 tokens | 457,0 tok/s |
| Generación tras ese prompt (hasta 256 tokens) | 35,0 tok/s |
| Prompt processing, prompt de 13.384 tokens | 840,05 tok/s |
| Generación tras ese prompt | 26,1 tok/s |
| Prompt processing, prompt de 26.821 tokens | 775,8 tok/s |
| Generación tras ese prompt | 21,4 tok/s |
| Generación de código (6 prompts, hasta 256 tokens) | 56,87 tok/s (rango 38,9–64,9) |
| Tool calls válidas, `tool_choice` required / auto | 8/8 / 7/8 |

Las mediciones se hicieron en un AMD Ryzen AI Max+ 395 (Radeon 8060S, gfx1151), 128 GB de memoria unificada, ROCm 7.2.4, con caché de prompt fría (`cached_tokens=0` en cada petición cronometrada), temperatura 0 y media de dos ejecuciones.

## Requisitos de hardware

- VRAM / memoria: el GGUF principal ocupa 15.127.583.872 bytes (unos 14,1 GiB) a 4,50 BPW; con las dos rutas de prefill (8.638.237.208 y 2.878.866.208 bytes) el total ronda los 24,7 GiB. El repositorio completo ocupa 26,6 GB.
- Hardware de referencia: AMD Ryzen AI Max+ 395 (Radeon 8060S, gfx1151) con 128 GB de memoria unificada, ROCm 7.2.4. Es el único hardware con cifras medidas publicadas.
- GPU recomendadas: no hay datos para GPUs discretas NVIDIA o AMD; el modelo está empaquetado para gfx1151 y tipos ggml ROCmFP4, por lo que no es portable a CUDA sin reconversión.
- Cabe en GPU de consumo: sí, en el sentido de que el APU Strix Halo es hardware de consumo de gama alta; no hay datos de que quepa en una RTX 4090 (24 GB) porque el formato no es compatible con CUDA.
- Opciones de despliegue: `superroc serve llm` (runtime Super ROC con soporte de los tipos ggml 100-106). llama.cpp estándar rechaza estos tipos de tensor. No hay soporte documentado para vLLM, Ollama ni TGI.
- Latencia y throughput: prompt processing de 457 a 840 tok/s según longitud; generación de 21,4 a 35,0 tok/s en texto general y 56,87 tok/s en código con drafter DFlash2 activo.
- Requisitos de entorno: ROCm 7.2.4 con `LD_LIBRARY_PATH` apuntando a su `lib`, `--think off`, `--presence-penalty 0`, `-t 0`, contexto 131.072, drafter Qwen3.8-27B-DFlash2-Q4_K_M.gguf y `--prompt-lookup`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| Arete-27B-ROCmFP4-STRIX-GGUF (este) | 26,9 B | 262.144 | GGUF ROCmFP4 4,50 BPW + rutas int4 | Apache-2.0 | Hugging Face, 315 descargas | Solo runtime Super ROC; optimizado para gfx1151 |
| NousResearch/Arete-27B (base) | 26,9 B | No disponible | Safetensors BF16 | Apache-2.0 | Hugging Face | Modelo de referencia sin cuantizar; 51.305 MiB en BF16 |
| Qwen3.8-27B (familia base) | 27 B | No disponible | Múltiples | No disponible | Hugging Face | Arquitectura `qwen35`; su drafter DFlash2 es compatible con este GGUF |
| Qwen3.8-27B-DFlash2-Q4_K_M.gguf (drafter) | No disponible | No disponible | GGUF Q4_K_M | No disponible | z-lab/Qwen3.8-27B-DFlash2-GGUF | No es un modelo de chat, es el drafter para decodificación especulativa |

## Limitaciones y advertencias

- Compatibilidad de runtime: requiere un runtime que cargue ROCmFP4 (tipos ggml 100-106); llama.cpp de serie rechaza estos tensores. Esto limita el despliegue a Super ROC y a ROCm 7.2.4.
- Acoplamiento de las rutas de prefill: los ficheros `.a4w` y `.a4r` solo son válidos con este GGUF. El motor verifica número de capas y anchura, pero con otro archivo de 27B carga y produce respuestas incorrectas sin avisar.
- Degradación de calidad: la ruta completa se sitúa en 1,0222× la perplejidad de Q8_0, ligeramente por encima del umbral de 1,02× declarado por el autor (4,89321). La ruta desactivada o la de cinco tensores sí quedan por debajo.
- Aceptación del drafter: el drafter es el de la familia Qwen3.8-27B base, no del fine-tune; el autor advierte de que un fine-tune puede aceptar menos borradores que el modelo base.
- Idiomas: no hay lista de idiomas soportados publicada, aunque el modelo base es de la familia Qwen, que suele ser multilingüe. No se debe asumir cobertura de castellano sin evaluarla.
- Riesgo de alucinación: no hay benchmarks de razonamiento o fidelidad publicados; las únicas pruebas de humo son la capital de Australia y una llamada a herramienta.
- Licencia: Apache-2.0 en el modelo base y en esta cuantización, lo que permite uso comercial, pero conviene revisar las condiciones del runtime Super ROC y del drafter DFlash2, cuyas licencias no están documentadas en la información disponible.
- Sesgos: no hay información sobre sesgos del modelo base ni de la cuantización.
- Uso en producción: la cuantización está pensada para un hardware concreto y un runtime concreto; no hay evidencia de estabilidad fuera de ese entorno ni de soporte de servidores de inferencia estándar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Arete-27B-ROCmFP4-STRIX-GGUF
- Modelo base: https://huggingface.co/NousResearch/Arete-27B
- Drafter DFlash2: https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2-GGUF
