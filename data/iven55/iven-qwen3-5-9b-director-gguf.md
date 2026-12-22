# Iven55/Iven-Qwen3.5-9B-Director-GGUF

## Resumen

Iven-Qwen3.5-9B-Director es un modelo derivado de Qwen3.5-9B, publicado por el usuario Iven55 en formato GGUF, especializado en la generacion de prompts de video cinematograficos en chino para modelos como Seedance 2.5, asi como en la descomposicion de guiones en clips y en flujos de trabajo de contexto largo con LM Studio Bionic. Parte del modelo base huihui-ai/Huihui-Qwen3.5-9B-abliterated, una variante "abliterated" (sin las capas de rechazo habituales) de Qwen3.5-9B, y ha sido ajustado mediante un proceso de dos etapas: SFT (supervised fine-tuning) seguido de DPO (direct preference optimization).

El modelo tiene 8.953.803.264 parametros (aproximadamente 9B) y una arquitectura hibrida que combina atencion completa con Gated DeltaNet, segun se describe en la model card. Su proposito es actuar como un "motor de direccion de storyboard cinematografico en chino", produciendo prompts listos para copiar y pegar en herramientas de generacion de video, con una salida limpia en bloques de texto plano y un modo de razonamiento ("think") que se limita a 120-260 caracteres de verificacion en chino.

Es relevante porque demuestra un caso de uso muy vertical: en lugar de un asistente generalista, el ajuste se centra en un formato de salida concreto, la fidelidad a guiones y dialogos, y la estabilidad en contextos largos (hasta 10K tokens con XML de "skill"), todo ejecutable en GPUs de consumo de 12 GB. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: Full-Attention + Gated DeltaNet (Qwen3_5ForConditionalGeneration, 32 capas) |
| Parametros totales | 8.953.803.264 (~9B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | Hasta 57.344 tokens segun metadatos del modelo base; recomendado 16.384 en 12 GB de VRAM |
| Tipos de cuantizacion | GGUF Q6_K (6.5655 BPW); el repositorio incluye tambien mmproj en BF16 |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Iven-Qwen3.5-9B-Director-Q6_K.gguf, 6.854 GiB) y mmproj-model-bf16.gguf (0.858 GiB) |

## Arquitectura y entrenamiento

El modelo se construye sobre huihui-ai/Huihui-Qwen3.5-9B-abliterated, una variante de Qwen3.5-9B con 32 capas que combina mecanismos de atencion completa con Gated DeltaNet (una arquitectura de atencion lineal/SSM hibrida). El ajuste se realizo con LoRA (r=64, alpha=128, lr=1.2e-4) sobre 248 proyecciones lineales del tronco linguistico (q/k/v/o_proj de atencion completa, in_proj_qkv/z/b/a y out_proj de Gated DeltaNet, y gate/up/down_proj del MLP), manteniendo congelados los modulos visual y merger para preservar la capacidad de vision del mmproj original. El entrenamiento se ejecuto en una RTX 5090 D de 32 GB con flash-linear-attention 0.6.2, Triton 3.9 y un MaskedLogitsTrainer que calcula la entropia cruzada solo sobre los tokens de respuesta.

El proceso tuvo dos etapas. La Stage 1 (SFT) uso 379 muestras de entrenamiento, incluyendo 112 con contexto largo real de Bionic 10K en XML de "skill", 220 con etiquetas think en chino y 159 sin etiquetas think, con max_seq_length=9216 sin truncado, 3 epocas y eval_loss de 1.698 en la epoca 2. La Stage 2 (DPO) uso 210 pares de preferencia (50 etiquetados manualmente y 160 con inyeccion de fallos, 105 con XML de Bionic 10K), con beta=0.1, lr=2e-5 y 1 epoca, alcanzando rewards/accuracies del 100% y rewards/margins de +14.153. El conjunto de datos de evaluacion consta de 276 escenarios independientes que cubren desde clips de 30 s hasta prompts con multiples imagenes de referencia.

## Capacidades

- Generacion de prompts de video cinematograficos en chino para Seedance 2.5, con salida en bloque de texto plano listo para copiar.
- Descomposicion de guiones completos en clips, con respeto a ejes de 180 grados, lineas de tiempo en segundos enteros y dialogos originales entre comillas.
- Modo de razonamiento ("think") con etiquetas think, limitado a 120-260 caracteres de verificacion en chino (comprobacion de ejes, lineas de tiempo, dialogos y palabras prohibidas).
- Capacidad de vision: soporta entrada de imagen y texto (pipeline image-text-to-text) mediante el mmproj BF16, incluyendo prompts con referencias @图1/@图2/@图3.
- Generacion de codigo Python basica (con resultados limitados segun los benchmarks del autor).
- Generacion de archivos SKILL.md en chino para flujos de trabajo de agentes.
- Soporte de contexto largo (hasta 10K+ tokens con XML de "skill") con estabilidad de formato.
- Capacidades multilingues limitadas a chino e ingles; el ajuste prioriza el chino.
- No se menciona soporte explicito de tool calling o function calling en la informacion disponible.

## Casos de uso

- Generacion de prompts de video para Seedance 2.5: el modelo produce bloques de texto plano directamente copiables en la herramienta de generacion de video, con lineas de tiempo en segundos enteros y descripciones de camara, iluminacion y sonido, lo que elimina la necesidad de reformatear la salida.
- Descomposicion de guiones en clips: a partir de un guion completo, el modelo divide la narrativa en clips de 30 s o 2x15 s con continuidad de eje y de raccord, util para equipos de produccion que preparan storyboards.
- Flujos de trabajo con LM Studio Bionic y contexto largo: el modelo se entrena especificamente con XML de "skill" de 10K tokens, por lo que mantiene el formato de salida incluso con system prompts extensos, adecuado para pipelines de agentes que inyectan instrucciones largas.
- Generacion de prompts con imagenes de referencia: usando el mmproj BF16, el modelo puede recibir imagenes de referencia (@图1, @图2, @图3) y generar prompts que las integran, util para produccion de video con consistencia de personajes o escenarios.
- Creacion de archivos SKILL.md en chino: el modelo genera documentacion de habilidades para agentes en chino, con formato Markdown completo, util para equipos que documentan flujos de trabajo de IA.
- Reparacion de prompts defectuosos: el modelo puede recibir un prompt mal formado y corregirlo (eliminando palabras en ingles filtradas, falsos informes de autoverificacion o reglas filtradas), util como paso de control de calidad en pipelines de generacion de video.
- Generacion de codigo Python de apoyo: aunque con resultados limitados, el modelo puede generar scripts de verificacion sin dependencias para validar prompts, util como complemento en pipelines de QA.

## Benchmarks y rendimiento

Los datos disponibles provienen de la model card del autor y se basan en una evaluacion propia con el verificador `yd_verifier v2`, no en benchmarks estandar como MMLU o HumanEval.

| Prueba | Gemma-4-12B (Think ON) | Iven-Qwen3.5-9B-Director (Think ON) | Iven-Qwen3.5-9B-Director (Think OFF) |
|---|---|---|---|
| t1_clip_split (division de guion en clips) | 0.75 FAIL | 1.00 PASS (25.0 s) | 1.00 PASS (37.6 s) |
| t2_sd25_live_action (accion realista) | 0.30 FAIL | 1.00 PASS (20.6 s) | 1.00 PASS (17.8 s) |
| t3_sd25_anime_sakuga (anime) | 0.00 FAIL | 1.00 PASS (24.1 s) | 1.00 PASS (17.6 s) |
| t4_sd25_with_refs (tres imagenes de referencia) | 0.00 FAIL | 0.83 (738 caracteres, ligeramente por debajo de 850) | 1.00 PASS (17.9 s) |
| t5_python_code (pruebas unitarias en Python) | 0.00 FAIL | 0.25 (sintaxis completa, aserciones con defectos) | 0.10 (comillas sin cerrar al final) |
| t6_skill_markdown (SKILL.md en chino) | 0.40 FAIL | 1.00 PASS (48.8 s) | 1.00 PASS (37.9 s) |
| Media | 0/6 (0.2417) | 4/6 (0.8467, 40.9 tok/s) | 5/6 (0.8500, 40.9 tok/s) |

En una prueba adicional con contexto Bionic 10K (escenario "lavanderia, juego de discos", no incluido en entrenamiento): con el modo think activado se obtuvieron 42.2 s (31.0 tok/s), cadena de pensamiento de 171 caracteres en chino y 1.526 caracteres de texto plano con 12/12 puntos clave y 0 palabras en ingles filtradas; con el modo think desactivado, 24.1 s (40.1 tok/s) y 1.199 caracteres.

## Requisitos de hardware

- VRAM estimada: aproximadamente 8,3 GiB con contexto de 16K y Q6_K, segun la model card; el archivo GGUF pesa 6,854 GiB y el mmproj 0,858 GiB.
- GPU recomendadas: Intel Arc B580 de 12 GB (medida de referencia del autor), RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB; para mayor velocidad, RTX 4090, A100 o H100.
- Cabe en GPU de consumo: si, en GPUs de 12 GB o mas con contexto de 16K; el autor advierte de no subir a 57.344 tokens en 12 GB.
- Opciones de despliegue: LM Studio (con Bionic), llama.cpp (formato compatible con llama.cpp@2.89.0), llama-server; no se menciona soporte de vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: aproximadamente 40,9 tok/s en Intel Arc B580 con Vulkan y contexto de 16K; 31,0 tok/s con modo think activado y 40,1 tok/s con modo think desactivado en el escenario de prueba.
- Parametros de muestreo recomendados: temperature=0.5-0.6, top_p=0.9; GPU Offload completo (-ngl 99).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (media evaluacion del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Iven-Qwen3.5-9B-Director (Q6_K) | ~9B | Hasta 57.344 (recomendado 16.384) | 4/6 con think ON, 5/6 con think OFF | Apache 2.0 | GGUF en Hugging Face |
| Huihui-Qwen3.5-9B-abliterated (base) | ~9B | Hasta 57.344 | No disponible | Apache 2.0 | Hugging Face |
| Huihui-Gemma4-12B-YD-Director (Q4_K) | ~12B | No disponible | 0/6 con think ON (0.2417) | No disponible | GGUF (mencionado en la model card) |
| Huihui-Qwythos-9B | ~9B | No disponible | No disponible | No disponible | Mencionado en la model card |

## Limitaciones y advertencias

- El modelo base es una variante "abliterated", lo que implica que se han reducido o eliminado las capas de rechazo del modelo original; esto puede aumentar el riesgo de generar contenido inapropiado o no seguro en contextos generalistas.
- El ajuste esta muy especializado en generacion de prompts de video en chino; su rendimiento en tareas generales de conversacion, razonamiento o codigo es limitado (0,25 y 0,10 en la prueba de Python).
- El rendimiento en generacion de codigo es bajo segun los benchmarks del autor; no es adecuado para tareas de programacion en produccion.
- Los benchmarks presentados son propios del autor con un verificador personalizado (`yd_verifier v2`), no estandarizados; no hay resultados en MMLU, HumanEval, GSM8K u otros benchmarks publicos.
- El soporte multilingue se limita a chino e ingles; el ajuste prioriza el chino, por lo que el rendimiento en otros idiomas no esta documentado.
- Riesgo de alucinacion: como modelo de 9B ajustado, puede generar detalles inventados en prompts o guiones; no se han publicado evaluaciones de fidelidad factual fuera del dominio de storyboard.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base "abliterated" puede tener implicaciones eticas y de seguridad que deben evaluarse antes de un despliegue en produccion.
- El repositorio tiene 0 descargas y 0 "likes" en el momento de la consulta; no hay validacion independiente de la comunidad.
- El autor advierte de no configurar el contexto a 57.344 tokens en GPUs de 12 GB; hacerlo puede provocar degradacion del rendimiento o errores de memoria.
- La fecha de creacion del repositorio (2026-12-22) es posterior a la fecha actual; los datos deben tratarse con cautela.

## Enlaces

- Hugging Face: https://huggingface.co/Iven55/Iven-Qwen3.5-9B-Director-GGUF
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen3.5-9B-abliterated
- Modelo comparado mencionado: Huihui-Gemma4-12B-YD-Director (sin enlace disponible en la informacion proporcionada)
- Modelo comparado mencionado: Huihui-Qwythos-9B (sin enlace disponible en la informacion proporcionada)
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
