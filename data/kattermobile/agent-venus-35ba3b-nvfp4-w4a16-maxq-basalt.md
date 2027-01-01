# KatterMobile/Agent-Venus-35BA3B-NVFP4-W4A16-MaxQ-Basalt

## Resumen

Agent-Venus-35BA3B-NVFP4-W4A16-MaxQ-Basalt es un paquete cuantizado en formato `.basalt` del modelo inclusionAI/Agent-Venus-35BA3B, un modelo de lenguaje multimodal de tipo Mixture-of-Experts orientado a agentes, razonamiento, uso de herramientas, function calling y computer use/GUI. Lo publica el usuario KatterMobile en Hugging Face y se distribuye como un único archivo autocontenido de 42,257 GiB que incluye pesos del modelo de lenguaje, tokenizador, torre de visión BF16, capa draft MTP y tabla n-gram PLE en Q8_0.

El modelo base es un Qwen4MoeForConditionalGeneration de 40 capas (30 Gated DeltaNet de atención lineal y 10 capas QSA de atención completa), con 256 expertos enrutados por capa, 8 activos por token más un experto compartido, ventana de contexto nativa de 1.048.576 tokens y torre de visión ViT de 27 capas. Esta build MaxQ aplica cuantización NVFP4 W4A16 con calibración de segundo orden (`local_hessian` con barrido de 128 candidatos de escala FP8 E4M3) y protege en BF16 exacto los componentes críticos: `lm_head`, `embed_tokens`, MTP, visión, PLE, hyper-connections, QKV e indexer.

Su relevancia radica en ofrecer una ruta de despliegue de muy baja precisión (4 bits en pesos, activaciones BF16) para un modelo MoE de gran tamaño y contexto de 1M, con auditoría de cuantización y verificación SHA-256 de los componentes protegidos, lo que facilita la reproducibilidad y el uso en entornos locales con memoria unificada o descarga directa desde SSD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForConditionalGeneration: transformer híbrido MoE con 30 capas Gated DeltaNet (linear attention) y 10 capas QSA (full attention, intervalo 4) |
| Parametros totales | 35B (según el identificador del modelo base) |
| Parametros activos | 8 expertos activos por token de 256 enrutados + 1 experto compartido |
| Longitud de contexto | 1.048.576 tokens (1M nativo) |
| Tipos de cuantizacion | NVFP4 E2M1 W4A16 (block size 16, escala UE4M3 por bloque + weight_scale_2 FP32); componentes protegidos en BF16; tabla PLE/engram en Q8_0 |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (paquete propio de la librería Basalt, 17 secciones, 45.373.380.960 B / 42,257 GiB) |

## Arquitectura y entrenamiento

El modelo base combina atención lineal Gated DeltaNet en 30 de sus 40 capas con atención completa QSA en 10 capas (intervalo 4), una configuración híbrida pensada para sostener contexto de 1M tokens con coste cuadrático limitado. El bloque MoE dispone de 256 expertos enrutados por capa, de los que se activan 8 por token más un experto compartido, con `moe_intermediate_size=512` y `hidden_size=2048`. Incorpora además un mecanismo PLE/engram (`ple_layer_ids=[2]`, `ngram_size=3`, `heads_per_ngram=8`, `split_ngram_parts=128`), hyper-connections, un cabezal draft MTP de una capa híbrida de atención completa (decodificación especulativa) y una torre de visión ViT de 27 capas (`hidden_size=1152`, `patch_size=16`, `spatial_merge_size=2`) con soporte de imagen y vídeo. El vocabulario es de 248.320 entradas con `tie_word_embeddings=false`.

No se dispone de datos sobre el entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) en la información proporcionada. Lo que sí está documentado es el proceso de cuantización: se ejecutó con NVIDIA Model Optimizer (`W4A16_NVFP4`) en una GB10 Blackwell (`sm_120`, 121 GiB de memoria unificada), con calibración de segundo orden `local_hessian` y barrido de 128 candidatas de escala FP8 E4M3 por bloque sobre 64 secuencias sin padding de 6 dominios (code, agentic, cyber, math, en, zh), 42.016 tokens reales. Se activaron 20.700 cuantizadores de pesos, 0 cuantizadores de entrada (W4A16 puro) y se mantuvieron 503/503 componentes protegidos en BF16 con identidad de bytes verificada por SHA-256. El empaquetado se realizó con el convertidor de Basalt (`--ple-q q8_0 --workers 6`) en 191,3 segundos.

## Capacidades

- Generación de texto y razonamiento, con soporte de etiquetas think para modos de razonamiento explícito.
- Razonamiento matemático y generación de código.
- Visión-lenguaje: procesamiento de imagen y vídeo mediante torre ViT integrada.
- Tool calling y function calling.
- Uso como agente con razonamiento multi-paso y computer use / interacción con GUI.
- Capacidades multilingües limitadas a inglés y chino.
- Decodificación especulativa mediante capa draft MTP embebida.
- Contexto largo de 1M tokens nativo, adecuado para documentos extensos y trazas de agente prolongadas.
- Tabla n-gram PLE/engram en Q8_0 con opción de descarga directa desde SSD (`--ple-io direct`).

## Casos de uso

- Agentes de automatización de navegador y escritorio: el modelo puede interpretar capturas de pantalla y decidir acciones sobre interfaces GUI gracias a su torre de visión y a las capacidades de computer use; la ventana de 1M tokens permite mantener el historial completo de una sesión larga sin truncar.
- Atención al cliente multi-turno: con 1M tokens de contexto puede absorber manuales, políticas y conversaciones previas completas, y usar tool calling para consultar sistemas internos.
- Generación de código asistida en producción: soporta function calling, lo que facilita integrarlo en pipelines de CI/CD o en asistentes de IDE que invocan herramientas externas (ejecución de tests, linters, gestores de repositorios).
- Análisis de documentos extensos con imágenes: informes financieros, contratos con anexos escaneados o documentación técnica con diagramas, aprovechando la entrada image-text-to-text y el contexto de 1M.
- Orquestación de agentes con razonamiento multi-paso: el modo de razonamiento y la decodificación especulativa MTP reducen latencia en bucles de planificación-acción típicos de agentes.
- Procesamiento de vídeo para tareas de supervisión o descripción: la torre de visión admite entrada de vídeo y puede usarse para resumir secuencias, detectar eventos o etiquetar contenido.
- Despliegue local en estaciones con GPU consumer o memoria unificada: la cuantización W4A16 NVFP4 reduce el peso a 42,257 GiB, lo que permite ejecutar un MoE de 35B en hardware de gama alta consumer con suficiente VRAM o en sistemas con memoria unificada como GB10.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el paquete `.basalt` ocupa 42,257 GiB en disco; en memoria, los expertos NVFP4 suman 16,875 GiB y el resto de secciones (GGUF, visión, dense, hyper-connections, MTP, metadatos y tokenizador) añaden aproximadamente 25,4 GiB. La tabla PLE/engram en Q8_0 puede descargarse desde SSD con `--ple-io direct`, lo que reduce la huella en memoria.
- GPU recomendadas: NVIDIA GB10 (Blackwell `sm_120`, 121 GiB de memoria unificada) fue el hardware usado para la cuantización y es un objetivo natural de despliegue; GPUs de datacenter como H100 (80 GB) o A100 (80 GB) son compatibles con NVFP4 solo en el caso de H100/Blackwell (NVFP4 requiere arquitectura Blackwell para aceleración nativa; en otras GPUs se requiere emulación o conversión).
- GPU consumer: el tamaño total de 42 GiB no cabe en RTX 4090 (24 GB) ni en RTX 5090 (32 GB) sin descarga de la tabla PLE a SSD y sin offloading adicional; con `--ple-io direct` y offloading parcial podría ser viable en GPUs de 32 GB o superiores.
- Opciones de despliegue: el formato `.basalt` requiere la librería Basalt (https://github.com/jesdga95/basalt); no se indica soporte en la información proporcionada para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Agent-Venus-35BA3B-NVFP4-W4A16-MaxQ-Basalt | 35B (MoE) | 1M | Apache 2.0 | `.basalt` | Cuantización NVFP4 W4A16 con componentes BF16 protegidos; multimodal imagen/vídeo; orientado a agentes |
| inclusionAI/Agent-Venus-35BA3B (base) | 35B (MoE) | 1M | Apache 2.0 | safetensors (BF16) | Checkpoint original BF16 de ~106 GiB; misma arquitectura y capacidades |
| Modelos MoE de ~30-35B con contexto largo | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- Idiomas: solo inglés y chino; el rendimiento en castellano u otros idiomas no está documentado y probablemente sea inferior.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni benchmarks que permitan acotar el riesgo; como todo modelo generativo, puede producir contenido incorrecto.
- Sesgos: no se documentan análisis de sesgo en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las obligaciones de atribución y las condiciones del modelo base inclusionAI/Agent-Venus-35BA3B.
- Formato propietario: el paquete `.basalt` requiere la librería Basalt, lo que limita la portabilidad frente a GGUF o safetensors.
- Cuantización NVFP4: la aceleración nativa requiere hardware Blackwell; en otras arquitecturas el rendimiento puede degradarse o requerir conversión.
- Verificación de integridad: es imprescindible ejecutar `sha256sum -c sha256.txt` tras la descarga, ya que el archivo es único y cualquier corrupción invalida el paquete.
- Memoria: 42 GiB de paquete superan la VRAM de la mayoría de GPUs consumer; el despliegue exige memoria unificada, GPUs de datacenter o descarga directa de la tabla PLE desde SSD.
- El modelo fue cuantizado con solo 42.016 tokens de calibración, lo que puede afectar la fidelidad en dominios no representados en esa muestra.

## Enlaces

- Hugging Face: https://huggingface.co/KatterMobile/Agent-Venus-35BA3B-NVFP4-W4A16-MaxQ-Basalt
- Modelo base: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B
- Librería Basalt: https://github.com/jesdga95/basalt
