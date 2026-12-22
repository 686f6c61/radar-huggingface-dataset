# kingjones777/Tiel-Coder-35B-A3B-ROCmFP4-FAST-GGUF

## Resumen
Tiel-Coder-35B-A3B-ROCmFP4-FAST-GGUF es una requantización en formato ROCmFP4 del modelo Tiel-Coder-35B-A3B, un fine-tune orientado a programación agéntica construido sobre el modelo base ornith-ai/Ornith-1.5-35B-A3B. Lo publica el usuario kingjones777 y está pensado específicamente para ejecutarse en GPUs integradas AMD Ryzen AI Max+ 395 ("Strix Halo", gfx1151), que comparten memoria con la CPU a través del apertura GTT.

El modelo emplea una arquitectura MoE (mezcla de expertos) con 34.660.610.688 parámetros totales y aproximadamente 3B activos por token (según el sufijo A3B del nombre), lo que permite una ventana de contexto de 131.072 tokens con un peso en disco de 17,37 GiB. La cuantización ROCmFP4 usa 4,251 bits por peso en los expertos, la atención y los embeddings, mientras que la cabeza de salida (lm head) se conserva en Q6_K para reducir el error en el argmax.

Su relevancia radica en que permite ejecutar un modelo MoE de 35B en hardware de consumo con memoria unificada (Ryzen AI Max+ 395 con 128 GB), alcanzando velocidades de generación de 60-75 tok/s y procesamiento de prompt de 1.174-1.841 tok/s según el motor utilizado. Requiere un fork específico de llama.cpp (ROCmFPX) o el motor Super Roc, ya que el llama.cpp estándar no soporta los tipos de tensor ROCmFP4.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), tipo qwen35moe en llama.cpp |
| Parámetros totales | 34.660.610.688 |
| Parámetros activos | ~3B (según el sufijo A3B; no se detalla en la model card) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantización | ROCmFP4 (TYPE_101, 4,251 bpw) para expertos, atención y embeddings; Q6_K para la cabeza de salida; F32 para normas y sesgos |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (general.file_type = 103, Q4_0_ROCMFP4_FAST) |

## Arquitectura y entrenamiento
El modelo es un transformer MoE con 35B de parámetros totales y aproximadamente 3B activos, derivado de ornith-ai/Ornith-1.5-35B-A3B y fine-tuneado por peculiar-ragdoll como Tiel-Coder-35B-A3B, orientado a programación agéntica. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO.

La cuantización se realizó mediante una requantización en cascada: se partió del GGUF `UD-Q8_K_XL` (35,81 GiB) publicado por peculiar-ragdoll y se aplicó ROCmFP4 con `--allow-requantize`, lo que implica una pérdida adicional respecto a cuantizar desde pesos BF16/F32. El autor lo advierte explícitamente. Los pesos de los expertos MoE, la atención y `token_embd.weight` están en TYPE_101 (ROCmFP4), mientras que `output.weight` (lm head) se mantiene en Q6_K para evitar que el error de cuantización a 4 bits afecte directamente al argmax. El modelo soporta un modo de razonamiento (etiquetas think) activable por petición mediante `chat_template_kwargs.enable_thinking`.

## Capacidades
- Generación de texto conversacional y de código, con especialización en programación agéntica.
- Modo de razonamiento (etiquetas think) activable por petición, desactivado por defecto en la configuración recomendada.
- Soporte de tool calling / function calling: la model card reporta 7/8 en llamadas requeridas y 7/8 en automáticas.
- Contexto largo de 131.072 tokens, con caché de prompt (se reporta 6.962 de 6.986 tokens cacheados en el segundo turno).
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se mencionan capacidades de visión, audio ni otras modalidades.

## Casos de uso
- Programación agéntica local: el modelo está fine-tuneado para coding agéntico y soporta tool calling, por lo que puede integrarse en flujos de edición de código con herramientas externas ejecutándose íntegramente en un Ryzen AI Max+ 395 sin GPU discreta.
- Asistente de código en IDE con contexto largo: sus 131.072 tokens de ventana permiten cargar repositorios completos o múltiples archivos en un solo prompt, con procesamiento de prompt de 1.174-1.841 tok/s.
- Automatización de tareas de desarrollo en CI/CD: mediante tool calling puede invocar funciones para ejecutar tests, consultar documentación o aplicar parches, con latencia de generación de 60-75 tok/s.
- Chat multi-turno con caché de prompt: la caché de prompt verificada (6.962/6.986 tokens en el segundo turno) reduce el coste de conversaciones largas en escenarios de atención técnica o revisión de código iterativa.
- Despliegue en estaciones de trabajo con memoria unificada: al caber en 18,0 GiB de GTT residente, es adecuado para equipos con Ryzen AI Max+ 395 y 128 GB de RAM que no disponen de VRAM dedicada.
- Inferencia local con Super Roc o Lemonade: el modelo se distribuye con instrucciones para ambos motores, lo que facilita su uso en entornos de desarrollo local con API compatible con endpoints.
- Evaluación de cuantizaciones ROCmFP4: sirve como referencia para comparar el rendimiento de ROCmFP4 frente a Q8_K_XL en el mismo hardware (60,28 tok/s de generación frente a la versión Q8 de origen).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento son mediciones de velocidad de inferencia en Ryzen AI Max+ 395 (128 GB):

| Métrica | Super Roc 0.20.0 | ROCm 7.2.4 (llama.cpp ROCmFPX) |
|---|---|---|
| Procesamiento de prompt (p1k) | 1.740,2 tok/s | 1.174 tok/s (prompt de 4.000 tokens) |
| Procesamiento de prompt (p8k) | 1.841,5 tok/s | no disponible |
| Generación (p1k) | 74,82 tok/s | 60,28 tok/s |
| Generación (p8k) | 68,04 tok/s | no disponible |
| Generación de código | 74,9 tok/s | no disponible |
| Tool calls (requeridas / automáticas) | 7/8 / 7/8 | no disponible |
| Caché de prompt (turno 2) | 6.962 / 6.986 tokens | no disponible |
| Tiempo de carga | 20 s | no disponible |
| Memoria GTT residente | 18,0 GiB | 18,0 GiB |

Las mediciones de Super Roc se tomaron con una sola petición a la vez, sin drafter, el 23 de noviembre de 2026. Las de ROCmFPX usan un prompt fijo de 4.000 tokens con `cache_prompt: false` y mediana de 4 muestras tras descartar el warm-up.

## Requisitos de hardware
- VRAM/GTT estimada: 18,0 GiB residentes en GTT para el archivo FAST de 17,37 GiB.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), GPU integrada Radeon 8060S con memoria unificada y ancho de banda medido de ~215 GB/s.
- Otras GPU AMD en preview: RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201), sin velocidades publicadas.
- No cabe en GPU de consumo con VRAM dedicada de 16 GB o menos; requiere el entorno de memoria unificada de Strix Halo o GPUs con más memoria.
- Motores de despliegue: Super Roc (motor local específico para Strix Halo), Lemonade (con configuración de binario ROCm), o llama.cpp compilado desde el fork ROCmFPX (commit d3ca537) con `-DGGML_HIP=ON -DGPU_TARGETS=gfx1151`. El llama.cpp estándar no funciona porque no soporta los tipos de tensor ROCmFP4.
- Latencia y throughput: 74,82 tok/s de generación y 1.740,2 tok/s de prompt con Super Roc; 60,28 tok/s de generación y 1.174 tok/s de prompt con ROCmFPX.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tiel-Coder-35B-A3B-ROCmFP4-FAST | 34,66B totales (~3B activos) | 131.072 | ROCmFP4 + Q6_K (17,37 GiB) | Apache-2.0 | GGUF, requiere ROCmFPX/Super Roc |
| peculiar-ragdoll/Tiel-Coder-35B-A3B-GGUF | 34,66B totales (~3B activos) | no disponible | GGUF Q8_K_XL (35,81 GiB) | no disponible | GGUF, llama.cpp estándar |
| ornith-ai/Ornith-1.5-35B-A3B | 35B totales (~3B activos) | no disponible | no disponible | no disponible | modelo base |

El modelo comparado más directo es el Q8_K_XL del que deriva: ocupa el doble de espacio (35,81 GiB frente a 17,37 GiB) pero no sufre la pérdida de la requantización en cascada. Frente al modelo base Ornith-1.5-35B-A3B, Tiel-Coder añade el fine-tune para programación agéntica y la cuantización optimizada para Strix Halo.

## Limitaciones y advertencias
- Requantización en cascada: el modelo se construyó cuantizando desde un GGUF Q8_K_XL, no desde pesos BF16/F32, por lo que la pérdida de calidad es mayor que en una cuantización directa desde precisión completa. El autor lo advierte explícitamente.
- Compatibilidad restringida: no funciona con llama.cpp estándar; requiere el fork ROCmFPX (commit d3ca537) o el motor Super Roc.
- Rendimiento específico de hardware: las velocidades publicadas son exclusivas de Ryzen AI Max+ 395 (gfx1151); no hay datos para otras GPU AMD.
- Idiomas soportados: no disponibles en la información proporcionada.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no se han publicado evaluaciones de calidad que permitan cuantificarlo.
- Tool calling: la tasa reportada es de 7/8 en llamadas requeridas y automáticas, lo que implica una tasa de fallo del 12,5% en las pruebas realizadas.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Ornith-1.5-35B-A3B, cuya licencia no se detalla en la información disponible.
- El modo de razonamiento está desactivado por defecto en la configuración recomendada; debe activarse por petición.

## Enlaces
- Hugging Face: https://huggingface.co/kingjones777/Tiel-Coder-35B-A3B-ROCmFP4-FAST-GGUF
- Modelo base GGUF: https://huggingface.co/peculiar-ragdoll/Tiel-Coder-35B-A3B-GGUF
- Modelo base original: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Motor Super Roc: https://github.com/kingjones30/superroc
- Release AMD Preview 1: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de reportes en otras GPU AMD: https://github.com/kingjones30/superroc/issues/4
- Documentación de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- Fork ROCmFPX: https://github.com/charlie12345/ROCmFPX
