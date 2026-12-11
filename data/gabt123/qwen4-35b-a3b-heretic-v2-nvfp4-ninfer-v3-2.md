# Gabt123/Qwen4-35B-A3B-Heretic-V2-NVFP4-Ninfer-V3

## Resumen
Qwen4-35B-A3B-Heretic V2 NVFP4 NInfer V3 es un artefacto de inferencia empaquetado por Gabt123 a partir del checkpoint abliterado synthetic0x/Qwen4-35B-A3B-Heretic, una variante de Qwen4-35B-A3B con los rechazos eliminados mediante búsqueda multiobjetivo tipo Heretic. El modelo base es un transformer MoE multimodal de 35.000 millones de parámetros totales con aproximadamente 3.000 millones activos por token, torre de visión ViT de 27 bloques y anchura 1152, y una longitud de contexto nativa de 1.048.576 tokens.

El repositorio no distribuye pesos en safetensors ni GGUF, sino un contenedor propietario `.ninfer` versión 3 con cuantización NVFP4 para los expertos enrutados, FP8 con escalado por fila para las proyecciones densas y una tabla PLE en NF4. Incluye además el drafter DFlash2 en BF16 para decodificación especulativa y una cabeza de propuesta Q4 de vocabulario completo.

Es relevante porque ejemplifica el empaquetado nativo para GPUs Blackwell (sm_120a, orientado a RTX 5090 de 32 GB) de un modelo MoE multimodal de 35B con contexto de un millón de tokens, algo que en formatos convencionales no cabe en esa clase de VRAM. La licencia es Apache 2.0, aunque el artefacto solo es utilizable con el runtime NInfer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForCausalLM (transformer MoE multimodal con torre ViT) |
| Parametros totales | 35B (aproximado, segun nomenclatura del modelo) |
| Parametros activos | 3B (aproximado, segun nomenclatura A3B) |
| Longitud de contexto | 1.048.576 tokens nativo; 786.432 maximo con KV fp8; 1.048.576 con KV k8v4 |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), FP8 e4m3fn con escalado de fila bf16 (lineales densos, embeddings y cabeza), NF4 (tabla PLE), Q4 (cabeza de propuesta), BF16 (vision y drafter) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor propietario `.ninfer` v3 (no safetensors ni GGUF) |
| Tamano del artefacto | 33.698.574.340 bytes (32 GB + parte de 1,7 GB) |
| Pesos en VRAM | 20,2 GiB |
| Tabla PLE | 10,9 GiB (puede residir en disco o RAM de host) |
| Expertos | 40 capas x 256 expertos, top-8 |
| Torre de vision | ViT de 27 bloques, anchura 1152, proyeccion a 2048 (BF16) |
| Runtime | NInfer (Neroued/ninfer) en commit dc60e8e9 o posterior, build sm_120a |

## Arquitectura y entrenamiento
El modelo base es un transformer con mezcla de expertos: 40 capas con 256 expertos enrutados cada una y enrutamiento top-8, más proyecciones densas compartidas. La nomenclatura del artefacto menciona lineales GDN, QSA y HC junto con expertos compartidos, lo que indica una arquitectura híbrida con atención y componentes de estado recurrente, aunque la model card no detalla su funcionamiento interno. La torre de visión sigue el esquema de Qwen4 (ViT de 27 bloques, anchura 1152, fusión a 2048 en BF16), lo que habilita entrada image-text-to-text.

El ajuste abliterado proviene de Heretic, la herramienta de Philipp Emanuel Weidmann. Tras archivarse el repositorio original, synthetic0x implementó una búsqueda de Pareto multiobjetivo específica para `qwen4_moe` que minimiza rechazos y divergencia KL de forma conjunta. La V2 aplica un LoRA DenseOnly (rango 3, alpha 3.0, escala 1.0) sobre 52 módulos en las capas 8 a 33 (`linear_attn.out_proj`, `mlp.shared_expert.down_proj`, `self_attn.o_proj`), fusionado en FP32 y almacenado en BF16, con un delta relativo por tensor de aproximadamente el 4 %. Los bancos de expertos no se tocan. No se dispone de datos sobre volumen de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO.

La innovación técnica del artefacto es el empaquetado: cuantización mixta NVFP4/FP8/NF4/Q4 para encajar 35B en 32 GB, decodificación especulativa con el drafter DFlash2 (K=7 por defecto) y una cabeza de propuesta de vocabulario completo en Q4.

## Capacidades
- Generación de texto y razonamiento en inglés y chino, con modo de pensamiento activable (etiquetas think).
- Procesamiento de imágenes mediante la torre ViT incluida (pipeline image-text-to-text).
- Capacidades de código y matemáticas heredadas del modelo base Qwen4, aunque no se documentan evaluaciones específicas.
- Decodificación especulativa con DFlash2 para acelerar la generación.
- Contexto extremadamente largo (hasta 1.048.576 tokens) para documentos masivos o conversaciones prolongadas.
- Comportamiento sin rechazos (abliterated, refusal-removed), orientado a usos donde el modelo base declinaría responder.
- No se documenta soporte explícito de tool calling ni de flujos de agentes multi-paso en la información disponible.

## Casos de uso
- Análisis de repositorios completos: con hasta 1.048.576 tokens de contexto y KV en k8v4, se puede cargar un monorepo entero o una base de código extensa para responder preguntas de arquitectura y localizar dependencias entre módulos.
- Procesamiento de documentación técnica masiva: ingesta de manuales, normativas o expedientes de cientos de miles de tokens en una sola pasada, útil para auditoría documental o resumen estructurado.
- Asistencia multimodal sobre capturas y diagramas: la torre ViT permite describir interfaces, extraer texto de diagramas de arquitectura o interpretar gráficos junto a preguntas en lenguaje natural.
- Investigación sobre alineación y abliteration: el artefacto sirve para reproducir y medir el efecto del LoRA V2 sobre la tasa de rechazos en inglés y chino, comparándolo con la V1 empaquetada en el repositorio hermano.
- Despliegue local en estación de trabajo con RTX 5090: un único equipo de 32 GB puede servir el modelo con contexto de 16 K y especulación activada, adecuado para prototipos internos sin depender de la nube.
- Generación bilingüe inglés-chino: traducción y redacción técnica entre ambos idiomas, los únicos declarados por el modelo.
- Evaluación de cuantización NVFP4: comparar la calidad de los expertos en NVFP4 frente a los formatos FP8/GGUF del modelo base para decidir el formato de producción.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card solo documenta una prueba de humo (`17*23` → `391` con pensamiento desactivado) y mediciones de carga: conversión en 225,6 s en una RTX PRO 4500 Blackwell y arranque del motor en 25,6 s con pesos de 20,2 GiB. La puntuación de tool-eval y la tasa de aceptación de DFlash2 no se midieron en este artefacto; para la V1 se citan 88,7 y 89,7 en una métrica no especificada, sin que se hayan revalidado para la V2.

## Requisitos de hardware
- VRAM: 20,2 GiB de pesos más la arena KV; se requiere una GPU de clase 32 GB. La tabla PLE de 10,9 GiB puede colocarse en disco (`--ple-placement disk`) o en RAM de host.
- GPU objetivo: Blackwell sm_120a, validado en RTX PRO 4500 (32 GiB) y orientado a RTX 5090. No se documenta soporte para A100, H100 ni GPUs consumer de 24 GB.
- Contexto máximo viable: 786.432 tokens con KV fp8 y 1.048.576 con KV k8v4; con fp8 y 1.048.576 el planificador agota el presupuesto de dispositivo y el build rechaza el fallback a CPU.
- Despliegue: exclusivamente mediante `ninfer-serve` del runtime NInfer (commit dc60e8e9 o posterior). No hay soporte de vLLM, llama.cpp, Ollama ni TGI para este formato.
- Contenedores: el modo de PLE en disco requiere `io_uring`, por lo que hace falta `--security-opt seccomp=unconfined`.
- Latencia y throughput: no disponibles. La especulación DFlash2 con 7 tokens de borrador está activada por defecto para reducir la latencia, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Heretic V2 NVFP4 NInfer V3 (este) | 35B totales / 3B activos | 1.048.576 | `.ninfer` v3, solo NInfer | Apache 2.0 | 535 descargas, runtime propietario |
| Qwen4-35B-A3B-Heretic NVFP4 NInfer V3 (V1, mismo autor) | 35B totales / 3B activos | 1.048.576 | `.ninfer` v3 | Apache 2.0 | Checkpoint V1 sin fusionar; rechazos del 50,0 % en `en_off` y 37,5 % en `ru_off` según medición de synthetic0x |
| synthetic0x/Qwen4-35B-A3B-Heretic (base del artefacto) | 35B totales / 3B activos | no disponible | safetensors (probable, no confirmado) | Apache 2.0 | Modelo de referencia para el abliteration |
| Qwen4-35B-A3B original | 35B totales / 3B activos | no disponible | safetensors y GGUF | no disponible | Modelo base sin abliterar |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias
- El artefacto solo funciona con NInfer compilado para sm_120a; no es portable a otros runtimes ni a GPUs no Blackwell, lo que limita su uso en producción a hardware muy concreto.
- La model card no reclama ninguna tasa de rechazo para esta V2: las cifras de mejora son mediciones de synthetic0x sobre el adaptador, no revalidadas aquí.
- El abliteration puede degradar la coherencia y la calidad en tareas sensibles, y elimina salvaguardas frente a contenido dañino; no es adecuado para aplicaciones orientadas al público sin filtros adicionales.
- Idiomas limitados a inglés y chino; no hay soporte declarado de castellano.
- La cuantización NVFP4 de los expertos y el KV k8v4 (valores truncados a 4 bits) introducen pérdida de precisión que no se ha cuantificado en benchmarks.
- El contexto máximo real depende del tipo de KV y del presupuesto de VRAM; solicitar 1.048.576 tokens con fp8 impide el arranque.
- Riesgo de alucinación inherente al modelo base, agravado por la falta de evaluaciones publicadas en este empaquetado.
- La licencia Apache 2.0 cubre los pesos, pero el uso práctico queda condicionado por la disponibilidad y el soporte del runtime NInfer.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Gabt123/Qwen4-35B-A3B-Heretic-V2-NVFP4-Ninfer-V3
- Repositorio hermano con la V1 sin fusionar: https://huggingface.co/Gabt123/Qwen4-35B-A3B-Heretic-NVFP4-NInfer-V3
- Modelo base: https://huggingface.co/synthetic0x/Qwen4-35B-A3B-Heretic
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Runtime NInfer: https://github.com/Neroued/ninfer
- Heretic (herramienta de abliteration): https://github.com/p-e-w/heretic
