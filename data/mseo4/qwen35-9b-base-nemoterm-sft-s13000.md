# mseo4/qwen35-9b-base-nemoterm-sft-s13000

## Resumen

`qwen35-9b-base-nemoterm-sft-s13000` es un ajuste fino completo (SFT) del modelo base Qwen3.5-9B-Base, publicado por el usuario mseo4 en Hugging Face. Se trata del paso 13.000 de un entrenamiento supervisado sobre el corpus Nemotron-Terminal-Corpus de NVIDIA, orientado a tareas de terminal, razonamiento interactivo y uso de herramientas en entornos de línea de comandos. El modelo tiene 9.409.813.744 parámetros en bf16 (con 48 tensores preservados en F32) y un tamaño de repositorio de 18,8 GB.

Su relevancia radica en que ejemplifica una tendencia práctica: especializar modelos base de tamaño medio (9B) mediante SFT de alta calidad sobre dominios concretos como terminales y agentes de código. Al heredar la licencia Apache 2.0 del modelo base, permite uso comercial sin restricciones y su despliegue en GPUs de gama alta consumer o profesional única. La ventana de contexto durante el entrenamiento alcanza los 65.536 tokens, lo que lo hace apto para sesiones multiturno largas con historial de comandos y salidas extensas.

No obstante, el modelo presenta señales de escasa tracción pública: cero descargas, cero likes, sin datos de pipeline ni de idiomas declarados. Es un checkpoint de investigación más que un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con capas Gated DeltaNet (24 capas con linear_attn.A_log y linear_attn.norm.weight en F32); configuración detallada no disponible en la información proporcionada |
| Parametros totales | 9.409.813.744 (metadatos del Hub) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 65.536 tokens (longitud máxima durante el SFT) |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16 y F32; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | No disponible en metadatos del modelo (el corpus de entrenamiento es fundamentalmente en inglés por ser Nemotron-Terminal-Corpus) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16 con 48 tensores en F32) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B-Base (commit @68c46c4b del Hub) con una superposición específica de tokenizer y plantilla de chat publicada como `mseo3/qwen35-9b-base-opd-overlay` (@76383896). La arquitectura subyacente combina atención estándar con capas Gated DeltaNet (una variante de atención lineal que mantiene un estado recurrente eficiente para contextos largos), de la que se derivan 24 capas con tensores `linear_attn.A_log` y `linear_attn.norm.weight` conservados en F32. La cabeza MTP (multi-token prediction) no está incluida en el checkpoint publicado (`text_config.mtp_num_hidden_layers = 0`), y no se fija `attn_implementation` en la configuración.

El entrenamiento fue un SFT completo sobre el dataset `mseo3/nemotron-terminal-sft-qwen35-le64k` (@ac877ee2), derivado de nvidia/Nemotron-Terminal-Corpus bajo CC-BY-4.0, con 365.856 filas multiturno, ~6,45B tokens y secuencias de hasta 65.536 tokens. Cada turno del asistente conserva sus etiquetas think. La receta fue diez epochs (28.580 pasos planificados), batch 128, learning rate 2e-5 con decaimiento coseno (ratio mínimo 0,1), 100 pasos de warmup, weight decay 0,01, grad clipping 1,0 y batch dinámico de 65.536 tokens por GPU. El framework utilizado es `verl` (sft_trainer_ray, mopdRL nemoterm-q35 @cb5ee536). Los pasos 1-5000 corrieron sobre 4× H200 con FSDP (DP4), Liger RMSNorm/SwiGLU, FlashAttention-3 y fused linear cross-entropy en Triton. Desde el paso 5001 el entrenamiento se retomó sobre 4× B200 con FlashAttention-2 y cross-entropy estándar, reanudando optimizador, scheduler y orden de datos. Los pesos finales se fusionaron desde los shards FSDP en fp32 y se convirtieron a bf16 salvo los 48 tensores mencionados.

## Capacidades

- Generación de texto multiturno con contexto de hasta 65.536 tokens.
- Razonamiento con etiquetas think conservadas en el formato de entrenamiento.
- Ejecución y razonamiento sobre comandos de terminal (shell), edición de archivos y trabajo en entornos Unix/Linux.
- Trabajo agéntico en interfaces de línea de comandos: interpretación de salidas, recuperación de errores y planificación multiturno.
- Uso de herramientas y flujos multi-step orientados a tareas de terminal.
- Razonamiento de código en el contexto amplio de la línea de comandos y automatización de shell.
- Capacidades multilingües: no declaradas en metadatos; presumiblemente heredadas del modelo base, pero no verificables con la información disponible.

## Casos de uso

- Automatización de operaciones en servidores Linux: el modelo puede recibir el estado de un host (salida de `ps`, `df`, `journalctl`, etc.) y proponer o encadenar comandos de diagnóstico y remediación, aprovechando la ventana de 65.536 tokens para mantener todo el historial de la sesión.
- Agentes de terminal para tareas de administración de sistemas: la naturaleza multiturno del entrenamiento (365.856 filas) y el contexto largo permiten construir agentes capaces de planificar secuencias de comandos y corregir errores tras leer la salida real.
- Copiloto de shell interactivo para desarrolladores: sugerencias de comandos seguros en un REPL de bash/zsh, con capacidad de razonar sobre el historial previo y las últimas salidas del shell.
- Depuración de pipelines de CI/CD: el modelo puede analizar logs extensos (hasta 64k tokens) de un job fallido y proponer cambios concretos en scripts o comandos.
- Enseñanza asistida de línea de comandos: generar explicaciones razonadas de comandos complejos (por ejemplo, combinaciones de `find`, `xargs`, `awk`) con el modo think activado para exponer el proceso de razonamiento.
- Automatización de refactorización de scripts Bash: interpretar un script de varias decenas de KB y proponer mejoras estructurales manteniendo el comportamiento.
- Generación de scripts de infraestructura con verificación: encadenar la escritura del script con una simulación mental del `--dry-run` y correcciones sobre la marcha.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada en bf16: alrededor de 19-21 GB para los pesos (9,4B × 2 bytes), más overhead de KV cache. Con 65.536 tokens de contexto la caché puede añadir varios GB dependiendo del tamaño del lote; se recomienda reservar 40-48 GB para uso cómodo a contexto máximo.
- Cuantizado en 8 bits: ~10 GB de pesos, con margen de 16-20 GB totales para contextos moderados.
- Cuantizado en 4 bits (si se generasen GGUF/AWQ, no publicadas por el autor): ~5-6 GB de pesos, apto para GPUs de 12 GB con contexto reducido.
- GPUs recomendadas: H100 80GB, H200, B200 o A100 80GB para servido de larga duración y contexto completo; A100 40GB, L40S 48GB o RTX 6000 Ada como opciones intermedias.
- GPUs consumer: RTX 4090 24GB permite bf16 con contexto moderado (16k-32k según batch); RTX 3090 24GB ídem; en 4 bits cabría en RTX 4080 16GB o 4070 Ti 12GB.
- Opciones de despliegue: vLLM y TGI con soporte para arquitecturas híbridas de Qwen3.5 (verificar); llama.cpp y Ollama requerirían conversión a GGUF y soporte de las capas Gated DeltaNet, no garantizado.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen35-9b-base-nemoterm-sft-s13000 | 9,4B | 65.536 tokens (SFT) | No publicado | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3.5-9B-Base | 9,4B (arquitectura base) | No especificado en la información | No disponible aquí | Apache 2.0 | Público en HF |
| Otros SFT de Nemotron-Terminal-Corpus | No disponible | Hasta 64k habituales en variantes `-le64k` | No disponible | Depende de la base (Apache 2.0 si es Qwen) | No disponible |

La comparativa con modelos de referencia de la categoría (por ejemplo, otras variantes de Qwen3.5-9B con SFT sobre terminal o modelos orientados a agentes CLI como OpenHands/Qwen-Coder de similares características) no puede completarse con datos verificables en la información disponible.

## Limitaciones y advertencias

- Sesgo de dominio: entrenado exclusivamente sobre Nemotron-Terminal-Corpus, por lo que su conocimiento general fuera de tareas de terminal puede degradarse respecto al modelo base.
- Idioma: metadatos sin declaración de idiomas; el corpus de entrenamiento es probablemente en inglés, por lo que el rendimiento en castellano y otras lenguas no está garantizado.
- Riesgo de alucinación en comandos: en un dominio como shell, un comando incorrecto puede ser destructivo; para producción se recomienda interponer validación o ejecución en sandbox.
- Etiquetas think conservadas: el modelo ha aprendido a emitir etiquetas think en cada turno; esto puede traer consumo extra de tokens y requerir filtrado en inferencia según el caso de uso.
- Sin métricas publicadas: no hay benchmarks, evaluaciones de seguridad ni cartas de evaluación; el uso en producción requiere evaluación propia.
- MTP head ausente: si el pipeline de despliegue espera decodificación especulativa basada en MTP, hay que configurar el modelo sin ella.
- Tensores F32 residuales en las capas Gated DeltaNet: los frameworks de inferencia deben soportar la mezcla bf16/F32 tensor a tensor; algunas herramientas de cuantización pueden tropezar con esto.
- Licencia Apache 2.0 sin restricciones comerciales aparentes, pero la base y el dataset tienen sus propias atribuciones (Nemotron-Terminal-Corpus es CC-BY-4.0); conviene citar correctamente en derivados.
- Tracción nula: 0 descargas y 0 likes; sin evidencia de uso en la comunidad, no contrastada por terceros.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/mseo4/qwen35-9b-base-nemoterm-sft-s13000
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Overlay de tokenizer/plantilla: https://huggingface.co/mseo3/qwen35-9b-base-opd-overlay
- Dataset SFT: https://huggingface.co/datasets/mseo3/nemotron-terminal-sft-qwen35-le64k
- Dataset de origen: https://huggingface.co/datasets/nvidia/Nemotron-Terminal-Corpus
