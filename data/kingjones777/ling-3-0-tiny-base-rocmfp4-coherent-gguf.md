# kingjones777/Ling-3.0-tiny-base-ROCmFP4-COHERENT-GGUF

## Resumen

Ling-3.0-tiny-base-ROCmFP4-COHERENT-GGUF es una cuantización de 4 bits en formato GGUF del checkpoint base Ling-3.0-tiny-base, desarrollado originalmente por inclusionAI y cuantizado por el usuario kingjones777 para GPUs AMD con arquitectura gfx1151 (Strix Halo, Ryzen AI Max+ 395, Radeon 8060S). El archivo emplea el formato de tensor propietario ROCmFP4 (4,5 bits por peso en dos escalas por cada 32 pesos) junto con la etiqueta de cuantización COHERENT, y conserva el cabezal de predicción multi-token (MTP) para decodificación especulativa.

Con 8.210 millones de parámetros y una longitud de contexto de 262.144 tokens, el modelo se apoya en la arquitectura híbrida `bailing-hybrid`, que combina atención lineal KDA con atención latente multi-cabeza (MLA) y consultas comprimidas de rango bajo (`q_lora_rank` de 256). Es un checkpoint de base preentrenado, no ajustado a instrucciones: se distribuye para preentrenamiento continuo, adaptación al dominio y ajuste fino, no para uso conversacional directo.

Su relevancia radica en que requiere obligatoriamente un fork específico de llama.cpp que incorpore tanto la arquitectura `bailing-hybrid` como los tipos ROCmFP4; el llama.cpp oficial no puede cargar el archivo. En hardware objetivo (Ryzen AI Max+ 395 con ROCm 7.2.4) alcanza 107,2 t/s sin borrador y 115,2 t/s con MTP activado (`n-max 3`), lo que lo convierte en una opción de inferencia local de bajo consumo de memoria (4,8 GB de repositorio) para estaciones AMD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `bailing-hybrid` (atención lineal KDA + MLA con consultas comprimidas de rango bajo) |
| Parametros totales | 8.209.997.600 (8,21 mil millones) |
| Parametros activos | no disponible (no se especifica si es MoE; la model card menciona expertos y routers) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | ROCmFP4 (4,5 bits/peso), Q6_K (6,56 bits/peso), Q8_0 (8,5 bits/peso), FP32 (32 bits/peso); ftype `102` (`Q4_0_ROCMFP4_COHERENT`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (4.769.679.040 bytes; 549 tensores; `block_count` 25: 24 capas + 1 capa MTP) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura denominada `bailing-hybrid`, una combinación híbrida de atención lineal KDA y atención latente multi-cabeza (MLA). A diferencia de Ling-3.0-flash, que fija `q_lora_rank` en `null` y utiliza una única proyección ancha `q_proj`, Ling-3.0-tiny configura `q_lora_rank` en 256, de modo que sus capas MLA ejecutan una ruta de consulta comprimida en dos etapas (`q_a_proj` → norma RMS → `q_b_proj`). Esta peculiaridad obliga a que cualquier implementación de `bailing-hybrid` adaptada a flash no pueda cargar tiny sin parcheo. La model card indica además la presencia de expertos y routers en la distribución de tensores, si bien no detalla configuración de mezcla de expertos.

El archivo GGUF incluye 549 tensores repartidos en 25 bloques (24 capas más una capa MTP adicional). Los metadatos de cabecera revelan un reparto de precisión asimétrico: expertos, cabezal de borrador integrado, atención y capas recurrentes en ROCmFP4 (4,5 bits/peso, 4,34 GB); cabeza de salida y embedding de entrada en Q6_K (6,56 bits/peso, 0,40 GB); routers, capas recurrentes y cabezal de borrador en FP32 (32 bits/peso, 21 MB); y cabezal de borrador en Q8_0 (8,5 bits/peso, 5 MB). Con `tie_word_embeddings` en `false`, ambas cabezas (`output.weight` y `token_embd.weight`, 1536 × 157184) se forzaron a Q6_K y se auditaron por nombre exacto de tensor. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO para este checkpoint base.

## Capacidades

- Generación de texto como modelo de continuación: no está ajustado a instrucciones, por lo que debe usarse con prompts de continuación de texto, no con formatos de chat.
- Razonamiento y matemáticas: no se documentan benchmarks que permitan cuantificarlas; el modelo hereda las capacidades del checkpoint base `inclusionAI/Ling-3.0-tiny-base`.
- Decodificación especulativa con cabezal MTP integrado: soporta `--spec-type draft-mtp` con hasta 3 tokens de borrador, con ganancia medible de +7,5 % en throughput en este checkpoint.
- Contexto largo de 262.144 tokens, adecuado para tareas de continuación, resumen de documentos extensos y preentrenamiento continuo sobre corpus grandes.
- Preentrenamiento continuo y ajuste fino: es su propósito declarado, con cabezas de embedding y salida protegidas en Q6_K para minimizar la degradación por cuantización.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible (no se menciona en la model card; al ser un modelo base, el comportamiento conversacional no está garantizado).
- Capacidades multilingües: no disponible.
- Soporte de servidor mediante `llama-server` tras compilar el fork `kingjones30/ROCmFPX` con `GGML_HIP=ON`, `GPU_TARGETS=gfx1151` y `GGML_NATIVE=ON`.

## Casos de uso

- Preentrenamiento continuo en dominio especializado: el modelo actúa como punto de partida para continuar el preentrenamiento sobre corpus médicos, jurídicos o técnicos, aprovechando su contexto de 262.144 tokens y su licencia MIT, que permite redistribución y uso comercial sin restricciones.
- Ajuste fino supervisado para generar modelos instruct: las cabezas de embedding y salida en Q6_K réducen la pérdida de precisión durante el ajuste, y la relación de cuantización de 4,64 bits/peso permite entrenar en un solo dispositivo AMD con 128 GB de memoria unificada.
- Inferencia local en estaciones de trabajo AMD: con 4,77 GB de archivo y ~107 t/s en un Ryzen AI Max+ 395 con Radeon 8060S, el modelo cabe íntegramente en memoria unificada y alimenta aplicaciones de generación de texto y prototipado de pipelines.
- Evaluación de técnicas de decodificación especulativa: el cabezal MTP permite medir el impacto real del borrador integrado con `--spec-type draft-mtp --spec-draft-n-max 3`, una tarea de investigación reproducible dado que la model card documenta los comandos y semillas exactos.
- Pruebas de portabilidad del stack llama.cpp en ROCm: exige un build parcheado (`strings libllama.so | grep bailing-hybrid` como verificación) y sirve como caso de prueba de la integración de los tipos ROCmFP4 con arquitecturas híbridas KDA/MLA en gfx1151.
- Generación de continuaciones de documentos técnicos o literarios sin asistente: apto para autocompletado de texto largo, con prompts que inviten a continuación en lugar de instrucciones, dado que no existe ajuste instruct.
- Servidor de texto interno con `llama-server`: exposición de un endpoint local compatible con clientes de texto para procesos batch (análisis de documentos, generación de resúmenes de continuaciones) sin necesidad de GPU de centro de datos.

## Benchmarks y rendimiento

El único rendimiento cuantificado en la información disponible es el throughput de generación, medido en AMD Ryzen AI Max+ 395 (Radeon 8060S, gfx1151), ROCm 7.2.4, 128 GB de memoria unificada, con `llama-cli -dio -ngl 999 -st -c 2048 -n 512 --temp 0 --seed 1234` y tres repeticiones:

| Configuracion | Flags | Generacion (mediana) | Ejecuciones (t/s) |
|---|---|---:|---|
| Sin borrador | `--spec-type none` | 107,2 t/s | 106,8 / 107,6 / 107,2 |
| MTP n-max 3 | `--spec-type draft-mtp --spec-draft-ngl 999 --spec-draft-n-max 3` | 115,2 t/s | 114,7 / 115,3 / 115,2 |

La ganancia de MTP n-max 3 es de +7,5 %. La model card advierte de que, en hardware y flags idénticos, los otros checkpoints base de la familia miden de forma distinta: `tiny-base-midtrain` +5,1 % y `tiny-base-30T` −4,4 %, todas comparaciones con rangos disjuntos frente a una dispersión base de 0,2–0,7 %. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM o memoria unificada: el archivo GGUF ocupa 4.769.679.040 bytes (~4,8 GB); el repositorio completo suma 4,8 GB.
- GPU objetivo documentada: AMD Radeon 8060S (gfx1151) en Ryzen AI Max+ 395 con 128 GB de memoria unificada, con ROCm 7.2.4.
- Cabe en GPU de consumo con memoria unificada o dedicada de 8 GB o superior; no se documentan pruebas en GPUs NVIDIA ni en gfx distintos de gfx1151.
- Opciones de despliegue: exclusivamente `llama.cpp` mediante el fork `kingjones30/ROCmFPX` (rama `main`), con compilación `cmake -B build -DGGML_HIP=ON -DGPU_TARGETS=gfx1151 -DGGML_NATIVE=ON -DCMAKE_BUILD_TYPE=Release` y objetivo `llama-server`. El `llama.cpp` oficial no carga el archivo porque le faltan la arquitectura `bailing-hybrid` y los tipos ROCmFP4; vLLM, TGI y Ollama no están soportados según la información disponible.
- Throughput y latencia: 107,2 t/s sin borrador y 115,2 t/s con MTP n-max 3 en el hardware descrito, con contexto de 2048 y 512 tokens generados; no se publican latencias de primer token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.0-tiny-base-ROCmFP4-COHERENT-GGUF (este) | 8,21 mil millones | 262.144 | ROCmFP4 + Q6_K + Q8_0 + FP32, 4,64 bits/peso | MIT | Hugging Face; requere fork ROCmFPX de llama.cpp |
| inclusionAI/Ling-3.0-tiny-base (cuantizacion upstream) | 8,21 mil millones | 262.144 | no disponible | MIT | Hugging Face |
| inclusionAI/Ling-3.0-tiny (instruct) | no disponible | 262.144 | no disponible | MIT | Hugging Face |
| inclusionAI/Ling-3.0-flash (`q_lora_rank: null`) | no disponible | no disponible | no disponible | MIT | Hugging Face |

No se dispone de datos comparativos de rendimiento entre estas variantes en la información proporcionada. La diferencia documentada entre tiny y flash es la ruta de consulta: tiny usa `q_lora_rank` 256 con dos proyecciones MLM comprimidas, mientras que flash usa una única `q_proj` ancha. Los tres checkpoints base de la familia (`tiny-base`, `tiny-base-midtrain`, `tiny-base-30T`) difieren en la eficacia de su cabezal MTP (+7,5 %, +5,1 % y −4,4 % respectivamente).

## Limitaciones y advertencias

- No es un modelo instruct: es un checkpoint de base preentrenado; usar prompts de continuación y no de chat. La model card aclara que el `chat_template.jinja` incluido es un activo del tokenizador y no hace conversacionales los pesos.
- No carga en llama.cpp oficial: se requiere compilar el fork `kingjones30/ROCmFPX` con la arquitectura `bailing-hybrid` y los tipos ROCmFP4; el proyecto upstream `charlie12345/ROCmFPX` no incluye `bailing-hybrid` y la implementación basada en flash no soporta la consulta de rango bajo de tiny.
- Cuantización de 4 bits: el archivoprompone 4,64 bits/peso en total; aunque las cabezas y los routers se mantienen en mayor precisión, no hay evaluaciones publicadas de degradación de calidad tras la cuantización.
- Sesgos: no disponible; no se documentan análisis de sesgo del checkpoint base ni de la cuantización.
- Alucinación: no disponible; no hay pruebas de fiabilidad factual en la información proporcionada.
- Idiomas: no disponibles; la model card no declara cobertura lingüística.
- Restricción de hardware: el rendimiento solo está verificado en gfx1151 con ROCm; el uso en otras GPUs AMD o NVIDIA no está acreditado y puede requerir adaptaciones del fork.
- Riesgo de implementación del MTP: la model card demuestra que el beneficio de la decodificación especulativa depende del checkpoint y puede ser negativo (`tiny-base-30T` rinde −4,4 %); conviene medirlo antes de habilitarlo en producción.
- Tipos de tensor ROCmFP4 no reconocidos por Hugging Face: la etiqueta de tamaño y precisión que muestra la plataforma puede no coincidir con el contenido real del archivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kingjones777/Ling-3.0-tiny-base-ROCmFP4-COHERENT-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny-base
- Fork de llama.cpp con soporte de `bailing-hybrid` y ROCmFP4: https://github.com/kingjones30/ROCmFPX
- Proyecto upstream ROCmFPX: https://github.com/charlie12345/ROCmFPX
