# muslimanim/Qwen4-35B-A3B-Fable5-Uncensored-Tiiny-256K

## Resumen

Qwen4-35B-A3B-Fable5-Uncensored-Tiiny-256K es un paquete de inferencia empaquetado por el usuario muslimanim sobre el modelo base Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de 35.000 millones de parametros totales y 3.000 millones activos con capacidad multimodal texto-vision. El paquete integra un LoRA de codigo Fable-5 fusionado en BF16 (rango 32, alfa 32), una tecnica de abliteracion ortogonal proyectada sobre las capas 6 a 35 y un LoRA SimPO de post-entrenamiento anti-bucle (paso 18) orientado a eliminar repeticiones en razonamiento de alta profundidad.

La particularidad principal es que no se distribuye como pesos estandar de Hugging Face, sino como un paquete autocontenido para Tiiny Pocket, un ordenador personal de IA con una NPU XH2 de 48 GB que ejecuta TiinyOS. Incluye pesos compilados en formato Craft `.hmm`, tokenizador, una tabla PLE Q4_0 mapeada en memoria de 11,52 GB y un runtime ARM64 (`image.tar.zst`, 413 MiB) con API compatible con OpenAI, vision, razonamiento con etiquetas think y tool calling XML de Qwen4.

Su relevancia radica en que demuestra un flujo de despliegue local completo de un MoE multimodal de 35B en hardware de bajo consumo (48% de uso de NPU, carga en frio de 18,4 s) con contexto de 262.144 tokens, algo poco habitual fuera de infraestructura de servidor. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales conocidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (texto + vision), base Qwen4-35B-A3B con LoRA de codigo fusionado y abliteracion ortogonal proyectada en capas 6-35 |
| Parametros totales | 35B (aproximado, segun el nombre del modelo base) |
| Parametros activos | 3B (aproximado, segun el nombre del modelo base) |
| Longitud de contexto | 262.144 tokens (256K, cache KV HMFP8) |
| Tipos de cuantizacion | 4-bit SSFP para el LLM MoE, 8-bit dinamico para el ViT, tabla PLE Q4_0 mmap de 11,52 GB; pesos compilados en formato Craft `.hmm` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Craft `.hmm` compilado (no safetensors ni GGUF), mas runtime ARM64 `image.tar.zst` |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un MoE de 35B parametros totales con 3B activos por token y capacidad multimodal texto-vision (pipeline `image-text-to-text`). Sobre esa base, el autor aplica tres modificaciones: un LoRA de codigo Fable-5 en BF16 con rango 32 y alfa 32 fusionado en los pesos; una abliteracion ortogonal proyectada en BF16 consciente de Hyper-Connection aplicada a las capas 6 a 35 para eliminar direcciones de rechazo; y un LoRA SimPO de comportamiento terminal (step_18) entrenado para suprimir bucles de razonamiento, con resultado declarado de 4/4 en evaluacion con `reasoning_effort="high"` y 0 bucles.

El paquete se compila especificamente para la NPU XH2 de 48 GB de Tiiny Pocket: el LLM MoE se cuantiza a 4-bit SSFP, el codificador visual ViT a 8-bit dinamico y la tabla de embeddings PLE se almacena en Q4_0 con mmap (11,52 GB). El runtime incluido (`tiiny-craft-runtime:v4`, ARM64) expone API compatible con OpenAI para chat, vision, razonamiento con etiquetas think y tool calling XML de Qwen4 con streaming y multi-turno. No se dispone de datos sobre el numero de tokens de entrenamiento del modelo base ni sobre la composicion del dataset.

## Capacidades

- Generacion de texto multimodal: procesa imagenes y texto conjuntamente (pipeline `image-text-to-text`), con descripcion verificada de formas, colores y posiciones en imagenes sinteticas.
- Razonamiento con modo thinking: soporta `enable_thinking=True` y `reasoning_effort="high"`, con etiquetas think en la salida.
- Generacion de codigo: el LoRA Fable-5 fusionado esta orientado a codigo; en la prueba `csv2json.py` genera Python valido que pasa `ast.parse`.
- Tool calling y function calling: soporta el formato XML de Qwen4 con streaming y argumentos JSON validos, con `finish_reason="tool_calls"`.
- Agentes multi-paso: verificado con llamadas a `write_file` y un segundo turno de resumen conciso.
- Anti-bucle: el LoRA SimPO de comportamiento terminal reduce repeticiones en razonamiento largo (0 bucles en la evaluacion declarada).
- Multilingue: no disponible (el model card no especifica idiomas).
- Vision: codificador ViT en 8-bit dinamico con inferencia en 2,53 s y 1,57 s de TTFT en la NPU.

## Casos de uso

- Asistente de codigo local en escritorio: el modelo puede generar scripts Python validos con razonamiento activado (15,50 tok/s y 1,58 s de TTFT en Tiiny Pocket), util para entornos con requisitos de privacidad donde no se quiere enviar codigo a la nube.
- Agente de automatizacion de archivos: el soporte de tool calling XML con streaming permite encadenar llamadas como `write_file` con argumentos JSON validos y un turno posterior de resumen, adecuado para flujos de gestion documental local.
- Descripcion y analisis de imagenes en dispositivo: con el ViT en 8-bit y 2,53 s de latencia, puede etiquetar imagenes, describir capturas o extraer informacion visual en un dispositivo de bajo consumo.
- Razonamiento de contexto largo (256K): la ventana de 262.144 tokens permite analizar repositorios completos, contratos extensos o registros de conversacion largos sin trocear, con cache KV HMFP8.
- Generacion de codigo sin censura para tareas de seguridad ofensiva o analisis de malware: la abliteracion en capas 6-35 elimina direcciones de rechazo, lo que resulta util en entornos de investigacion controlada donde los filtros estandar bloquean contenido legitimo.
- Despliegue en hardware dedicado sin GPU: el paquete autocontenido para Tiiny Pocket (48% de NPU, 18,4 s de carga en frio) permite ejecutar un MoE de 35B en un equipo de bajo consumo con API compatible con OpenAI, sin Docker ni descargas adicionales.
- Prototipado de pipelines multimodales con API OpenAI: al exponer `/v1/models` y chat/vision/tools con el mismo esquema que OpenAI, se puede integrar en clientes existentes sin adaptadores.

## Benchmarks y rendimiento

Los unicos datos publicados son mediciones en vivo sobre Tiiny Pocket 48G XH2 NPU (TiinyOS 0.1.62, `tiiny-craft-runtime:v4`, contexto 256K):

| Prueba | Configuracion | Latencia / velocidad | Resultado |
|---|---|---|---|
| Carga en frio | 48% NPU (23.040 MB), PLE Q4_0 mmap de 11,5 GB | 18,4 s | Listo en `/v1/models` |
| Codigo + razonamiento alto (`csv2json.py` CLI) | `enable_thinking=True`, `reasoning_effort="high"` | 15,50 tok/s (TTFT 1,58 s, 787 tokens) | Razonamiento conciso en vinetas (1.041 caracteres), 0 bucles, Python valido (`ast.parse`) |
| Tool calling agentico con streaming (`write_file` + turno 2) | `tools` de OpenAI + `enable_thinking=True` | 21,66 s turno 1 / 5,99 s turno 2 | `finish_reason="tool_calls"` limpio, JSON y Python validos (`ast.parse`), resumen conciso en turno 2 |
| Vision (ViT 8-bit) | PNG de formas sinteticas, thinking desactivado | 2,53 s (TTFT 1,57 s) | Descripcion correcta de forma, color y posicion |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/NPU estimada: el paquete esta compilado para la NPU XH2 de 48 GB de Tiiny Pocket, con un uso del 48% de la NPU (23.040 MB) y una tabla PLE Q4_0 mmap de 11,52 GB. El repositorio ocupa 32,8 GB en disco.
- GPU recomendadas: no disponible. El paquete esta disenado exclusivamente para la NPU XH2 de Tiiny Pocket; no se documenta soporte para A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: no disponible. Los pesos en formato Craft `.hmm` no son directamente cargables en llama.cpp, vLLM ni Ollama.
- Opciones de despliegue: TiinyOS Local Import API (endpoints `inspect` y `import` con API key), runtime ARM64 `tiiny-craft-runtime:v4` incluido en `image.tar.zst` (413 MiB), API compatible con OpenAI y dashboard de Tiiny AI. No se documenta despliegue en vLLM, TGI, llama.cpp ni Ollama.
- Latencia y throughput: 15,50 tok/s con razonamiento alto y 1,58 s de TTFT en generacion de codigo; 2,53 s (1,57 s TTFT) en vision; 18,4 s de carga en frio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Fable5-Uncensored-Tiiny-256K | 35B MoE (3B activos) | 256K | Si (texto + vision) | Apache 2.0 | Solo paquete Tiiny Pocket (Craft `.hmm`) |
| Qwen/Qwen4-35B-A3B (base) | 35B MoE (3B activos) | no disponible | Si (texto + vision) | no disponible | Pesos estandar en Hugging Face |
| Qwen4-35B-A3B-Fable5-EfficientThink-SimPO-LoRA | LoRA sobre 35B MoE | no disponible | Si (heredada del base) | no disponible | LoRA en Hugging Face (autor muslimanim) |

La comparativa se limita a variantes del mismo modelo base, ya que no se dispone de datos de modelos alternativos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Censura eliminada: la abliteracion en capas 6-35 suprime direcciones de rechazo, lo que aumenta el riesgo de generar contenido danino, ilegal o inseguro sin filtros; no es apto para aplicaciones orientadas al publico sin moderacion adicional.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual ni de tasas de alucinacion; el modelo base es un MoE de 3B activos, con la capacidad limitada que ello implica frente a modelos densos de mayor tamano activo.
- Formato propietario: los pesos Craft `.hmm` y el runtime ARM64 solo funcionan en Tiiny Pocket con TiinyOS; no hay portabilidad documentada a GPU estandar ni a otros runtimes.
- Idiomas: no se especifican los idiomas soportados; no hay garantia de rendimiento multilingue fuera del ingles.
- Dependencia de hardware: el despliegue requiere una NPU XH2 de 48 GB y TiinyOS 0.1.62 o compatible; el uso de NPU del 48% deja margen limitado para cargar otros modelos simultaneamente.
- Datos de entrenamiento no disponibles: se desconoce el numero de tokens, la composicion del dataset y el proceso de RLHF/DPO del modelo base, lo que dificulta evaluar sesgos.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, sin comunidad que haya validado los resultados declarados.
- Licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; la responsabilidad legal del uso de un modelo sin censura recae en el desplegador.

## Enlaces

- Hugging Face: https://huggingface.co/muslimanim/Qwen4-35B-A3B-Fable5-Uncensored-Tiiny-256K
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- LoRA SimPO referenciado: https://huggingface.co/muslimanim/Qwen4-35B-A3B-Fable5-EfficientThink-SimPO-LoRA
- Tiiny AI: https://tiiny.ai
- Documentacion para desarrolladores de Tiiny: https://dev.tiiny.ai
