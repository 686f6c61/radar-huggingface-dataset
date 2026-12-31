# benthecarman/gemma-4-12B-it-uncensored-NVFP4

## Resumen

`gemma-4-12B-it-uncensored-NVFP4` es una cuantización en formato NVFP4 (punto flotante de 4 bits nativo de NVIDIA Blackwell) de `spellbreak/gemma-4-12B-it-uncensored`, un ajuste fino "uncensored" del modelo multimodal `google/gemma-4-12B-it`. Lo publica el usuario `benthecarman` en Hugging Face y está pensado específicamente para servirse con motores de inferencia que aprovechan las instrucciones FP4 de las GPU Blackwell: vLLM, SGLang y TensorRT-LLM.

El problema que resuelve es doble. Por un lado, reduce el coste de memoria de un modelo de 12B parámetros multimodal (imagen, texto y audio) mediante cuantización selectiva: solo se cuantizan las 144 proyecciones MLP y se mantienen en BF16 las 184 proyecciones de atención editadas junto con embeddings, `lm_head`, normas y todos los módulos multimodales. Por otro, conserva bit a bit el efecto de "des-censura" del fine-tune original, que reside en las capas de atención.

Es relevante ahora porque permite desplegar en una única GPU Blackwell de 96 GB un modelo con 262.144 tokens de contexto nativo, razonamiento con etiquetas think, tool calling y visión, manteniendo la fidelidad del ajuste al censurar solo las capas que no dependen de la edición. El repositorio tiene 200 descargas y 5 likes, con última actualización el 28 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Gemma 4, `gemma4_unified`), con 48 capas y módulos de visión y audio |
| Parametros totales | 12B (según nombre del modelo; el tamaño exacto no está verificado en la información disponible) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (contexto nativo verificado en vLLM) |
| Tipos de cuantizacion | NVFP4 (FP4 empaquetado, escalas de bloque FP8 E4M3, escalas de tensor/input FP32, group size 16); atención, embeddings, `lm_head`, normas y módulos multimodales en BF16 |
| Idiomas soportados | Inglés (`en`) según la model card |
| Licencia | Apache 2.0, sujeta a la Gemma 4 License |
| Formato de pesos | Safetensors (NVFP4 empaquetado), librería `transformers`, compatible con vLLM |

## Arquitectura y entrenamiento

El modelo deriva de `google/gemma-4-12B-it`, un transformer multimodal de 12B parámetros con capacidades image-text-to-text y any-to-any (texto, imagen y audio). Sobre esa base, `spellbreak/gemma-4-12B-it-uncensored` aplicó un ajuste fino "uncensored" descrito en la model card como *attention-only*, es decir, la edición del comportamiento se concentra en las proyecciones `self_attn.{q,k,v,o}_proj` de las capas 0 a 47. No se detalla en la información disponible el volumen de datos ni si hubo RLHF o DPO.

La conversión a NVFP4 la realiza `benthecarman` con NVIDIA Model Optimizer 0.47.0, configuración `NVFP4_DEFAULT_CFG`, group size 16 y 512 ventanas de calibración de 512 tokens. Se activó la bandera `--protect-edited`, que deja en BF16 las 184 proyecciones de atención editadas (preservando el efecto del fine-tune bit a bit), además de `lm_head`, embeddings, normas y los módulos `model.vision_embedder*`, `model.embed_vision*` y `model.embed_audio*`. Solo las 144 proyecciones MLP (`gate_proj`, `up_proj`, `down_proj` en las 48 capas) se empaquetan en FP4. El autor indica que la carga en vLLM 0.34.0 sobre Blackwell se verificó sin avisos.

## Capacidades

- Generación de texto en inglés con modo de razonamiento activable (`enable_thinking=True`, con etiquetas think).
- Comprensión multimodal: entrada de imagen y texto (pipeline `any-to-any`), con módulos de visión y audio conservados en BF16.
- Tool calling y function calling, con `--enable-auto-tool-choice` y el parser `--tool-call-parser gemma4` en vLLM.
- Razonamiento multi-paso y uso como agente, gracias al parser de razonamiento `--reasoning-parser gemma4` y al contexto de 262.144 tokens.
- Comportamiento "uncensored": el ajuste fino elimina parte de los filtros de rechazo del modelo base, con las salvedades de la sección de limitaciones.
- Ejecución con contexto largo verificado: 1.305.218 tokens de caché KV y concurrencia de 4,98x con `--limit-mm-per-prompt '{"image": 1}'` en una RTX PRO 6000 Blackwell Max-Q de 96 GB.
- No se documentan explícitamente capacidades de matemáticas, codigo o idiomas distintos del inglés en la información disponible.

## Casos de uso

- Analisis de documentos extensos con imagenes intercaladas: el contexto nativo de 262.144 tokens permite procesar informes, contratos o manuales completos junto con capturas y diagramas en una sola pasada, sin trocear el contenido.
- Atención al cliente con base de conocimiento larga: el modelo sostiene conversaciones multi-turno apoyadas en un corpus de cientos de miles de tokens y admite tool calling para consultar sistemas internos.
- Pipelines de agentes autónomos: el parser de razonamiento y el de tool calling de vLLM permiten orquestar flujos de varios pasos con llamadas a herramientas, aprovechando la decodificación rápida en FP4.
- Procesamiento de formularios y facturas escaneados: la ruta de visión conservada en BF16 extrae campos de imágenes y los devuelve estructurados mediante salida JSON, sin pérdida de precisión en el encoder visual.
- Investigación en seguridad y alineación: al ser una variante "uncensored" con la edición aislada en BF16, sirve para estudiar cómo cambia el comportamiento con y sin filtros comparándola con el modelo base.
- Evaluación comparativa de cuantización: disponer de BF16, FP8, NVFP4 y GGUF del mismo fine-tune permite medir degradación de calidad y latencia entre formatos sobre una misma tarea.
- Despliegue de bajo coste en servidor Blackwell: el formato NVFP4 reduce el peso de los MLP y permite servir varias peticiones concurrentes en una única GPU de 96 GB, útil para demos o entornos internos con presupuesto limitado.
- Clasificación y resumen de contenido audiovisual: los módulos `embed_audio*` conservados en BF16 habilitan transcripción o resumen de audio combinado con texto, aunque la model card solo verifica la prueba de humo de visión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card únicamente reporta datos de despliegue en vLLM 0.34.0 sobre una RTX PRO 6000 Blackwell Max-Q de 96 GB: contexto nativo de 262.144 tokens, 1.305.218 tokens de caché KV y una concurrencia de 4,98x con una imagen por prompt, usando temperatura 1,0, top_p 0,95 y top_k 64. No se indican métricas como MMLU, HumanEval o GSM8K ni comparaciones numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada: no disponible para una cifra exacta. El repositorio ocupa 23,5 GB en disco y la model card verifica la ejecución en una GPU de 96 GB manteniendo 1.305.218 tokens de caché KV con contexto completo. En cuantización NVFP4, con atención y módulos multimodales en BF16, no cabe esperar un tamaño de peso equivalente a 4 bits puros; el dato de VRAM debe considerarse no disponible.
- GPU recomendadas: NVIDIA Blackwell (RTX PRO 6000 Blackwell Max-Q de 96 GB es la verificada; también Series B200/GB200 según los tags `blackwell` y `nvfp4`). Las instrucciones FP4 solo existen en Blackwell, por lo que en Ada o Hopper no es el formato adecuado.
- GPU de consumo: no cabe en GPU de consumo actuales del rango de 24 GB con este formato. Para RTX 4090 o similares, el autor apunta a la versión GGUF (`spellbreak/gemma-4-12B-it-uncensored-GGUF`, con `mmproj-BF16` y `lora-F16`).
- Opciones de despliegue: vLLM (verificado con `--attention-config '{"backend": "TRITON_ATTN"}'`), SGLang y TensorRT-LLM según la model card. Para llama.cpp, Ollama o LM Studio se indica el repo GGUF, no este.
- Latencia y throughput: no disponibles. Solo se reporta concurrencia de 4,98x en la configuración descrita, sin tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| `benthecarman/gemma-4-12B-it-uncensored-NVFP4` | 12B | 262.144 | NVFP4 + BF16 parcial | Apache 2.0 + Gemma 4 License | 200 descargas, 5 likes | Solo Blackwell (vLLM, SGLang, TensorRT-LLM) |
| `spellbreak/gemma-4-12B-it-uncensored` | 12B | 262.144 (heredado) | BF16 completo + LoRA | Apache 2.0 + Gemma 4 License | Repo referenciado en la card | Precisión completa, benchmarks y PEFT LoRA |
| `spellbreak/gemma-4-12B-it-uncensored-FP8` | 12B | 262.144 (heredado) | FP8 | Apache 2.0 + Gemma 4 License | Repo referenciado en la card | Para Ada, Hopper y Blackwell |
| `spellbreak/gemma-4-12B-it-uncensored-GGUF` | 12B | 262.144 (heredado) | GGUF (imatrix, `mmproj-BF16`, `lora-F16`) | Apache 2.0 + Gemma 4 License | Repo referenciado en la card | llama.cpp, Ollama, LM Studio |
| `google/gemma-4-12B-it` | 12B | 262.144 (heredado) | Safetensors BF16 | Gemma 4 License | Modelo base oficial | Versión con filtros y atención sin editar |

El resto de los datos (rendimiento relativo entre formatos, calidad tras cuantización) no está disponible en la información manejada.

## Limitaciones y advertencias

- Formato ligado a hardware: NVFP4 requiere GPU NVIDIA Blackwell. En Ada, Ampere o Hopper hay que usar la variante FP8 o la BF16.
- Comportamiento "uncensored": el ajuste fino reduce los rechazos del modelo base, con el riesgo de generar contenido inapropiado o inseguro. No existe filtro de seguridad en el propio checkpoint.
- Riesgo de alucinación: es un modelo de 12B en inglés; no hay benchmarks publicados que permitan acotar su tasa de error, y la cuantización selectiva puede introducir degradación adicional no medida.
- Idioma: la model card declara únicamente inglés (`en`). No se garantiza calidad en castellano ni en otros idiomas.
- Licencia: Apache 2.0 pero sujeta a la Gemma 4 License, con las restricciones de uso que ese documento imponga. Hay que revisar ambos textos antes de un uso comercial.
- Fidelidad de la cuantización: aunque el autor verifica cero avisos de carga en vLLM y mantiene la edición en BF16, no hay evaluación de calidad frente a la versión FP8 o BF16 del mismo modelo.
- Verificación limitada: la model card sólo menciona pruebas de humo de razonamiento y visión; el audio no aparece probado, pese a conservar los módulos correspondientes en BF16.
- Datos incompletos: no consta el número exacto de parámetros, la distribución de entrenamiento ni el procedimiento de ajuste fino del modelo base `spellbreak`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/benthecarman/gemma-4-12B-it-uncensored-NVFP4
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Fine-tune original: https://huggingface.co/spellbreak/gemma-4-12B-it-uncensored
- Versión FP8: https://huggingface.co/spellbreak/gemma-4-12B-it-uncensored-FP8
- Versión GGUF: https://huggingface.co/spellbreak/gemma-4-12B-it-uncensored-GGUF
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
