# kunal0011/omni-7b-instruct

## Resumen

Omni-7B Instruct es la versión post-entrenada del modelo Omni-7B (7.243B parámetros totales) publicado por el usuario kunal0011 en Hugging Face. Se trata de un modelo de generación de texto con arquitectura híbrida poco convencional: un transformer con núcleo iterativo (looped transformer), Mixture-of-Experts disperso emparejado (16 expertos SwiGLU por capa) y un mecanismo de memoria condicional por n-gramas denominado Engram, con las tablas de memoria descargadas a RAM de host (5.12B parámetros) y solo 2.123B parámetros residentes en GPU.

La relevancia del modelo radica en su enfoque de entrenamiento: las tres etapas de post-entrenamiento (SFT, DPO y GRPO verificable) se ejecutaron íntegramente en local sobre un Apple M4 Pro de 24 GB de RAM unificada mediante un runtime MLX QLoRA propio, sin unidades de cómputo en la nube, y los adaptadores se fusionaron de vuelta al checkpoint base en bfloat16. Incluye soporte nativo de ChatML sin modo de razonamiento y de tool calling con formato Hermes y MCP.

El modelo tiene 24 capas físicas (6 de preludio, 12 de núcleo iterativo y 6 de coda) con hasta 3 pasadas lógicas por capa, y una ventana de contexto máxima de 32.768 tokens según la configuración de RoPE.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Looped transformer con MoE disperso emparejado (16 expertos SwiGLU) y memoria Engram de n-gramas descargada a host |
| Parámetros totales | 7.243B (2.123B en GPU + 5.120B en tablas Engram en RAM de host) |
| Parámetros activos | 537.73M en GPU por token con 1 pasada lógica; 915.67M efectivos con 3 pasadas lógicas |
| Longitud de contexto | 32.768 tokens (`max_position_embeddings`) |
| Tipos de cuantización | Bloom bfloat16 (repo principal); bundle MLX 4-bit + INT8 disponible en otro repo (5.9 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16) + tablas Engram en `engram_tables.safetensors` (9.54 GiB) |

## Arquitectura y entrenamiento

La arquitectura combina tres componentes. Primero, un looped transformer con 24 capas físicas organizadas en 6 de preludio, 12 de núcleo iterativo y 6 de coda, que se ejecuta con 1, 2 o 3 pasadas lógicas sobre el núcleo (24, 36 o 48 pasos lógicos respectivamente) mediante condicionamiento `h = h + loop_embed[k]` y una compuerta `tanh(loop_gate[k, i])` con bypass exacto en `k = 0`. Segundo, atención híbrida con GQA (16 cabezas Q, 8 KV, `head_dim = 128`), QK-Norm con RMSNorm (`eps = 1e-6`), RoPE con `theta = 1e6` y ventana máxima de 32.768 tokens, con atención causal global cada cuatro capas (`layer_idx % 4 == 3`) y atención local deslizante de ventana 1024 en el resto. Tercero, un MoE disperso emparejado de 16 expertos SwiGLU sin sesgo (`d_exp = 1536`) divididos en dos grupos de 8 con enrutamiento `top-(1+1)` por sigmoide más sesgo por experto, sin pérdida auxiliar, con z-loss en el router (`coef = 1e-4`). Adicionalmente, la memoria Engram se inyecta en las capas 1 y 5 con órdenes de n-grama 2 y 3, 16 tablas de primos entre 2.500.009 y 2.500.213 de dimensión `d_mem = 128`, hash rodante XOR multiplicativo y fusión condicionada por contexto con convolución causal `Conv1d(k=4)`.

El entrenamiento se dividió en tres etapas. El preentrenamiento continuado (modelo base `kunal0011/omni-7b-base`) consistió en un upcycling disperso emparejado desde un checkpoint denso GQA de 0.6B y 28 capas con licencia Apache 2.0, durante 2.951 pasos (773.6M tokens, `seq_len = 2048`, batch global 262.144) en A100-SXM4 de 80 GB y 40 GB, con pérdida descendente de 4.2005 a 2.1895. El post-entrenamiento se ejecutó en Apple M4 Pro mediante QLoRA (rango 16, alfa 32.0) sobre las proyecciones `q_proj, k_proj, v_proj, o_proj, w_k, w_v` y escalares arquitectónicos, con 4.459.582 parámetros entrenables por etapa: SFT (200 pasos, 1.64M tokens, pérdida 2.2541 a 1.7115), DPO (60 pasos, 240 pares, `beta = 0.1`, margen de 0.0125 a 0.7647) y GRPO verificable (40 pasos, 160 rollouts, `G = 4`, `kl_coef = 0.02`, verificadores deterministas de matemáticas con sympy y de esquemas de herramientas MCP, con recompensa exacta en 4 de 40 prompts).

## Capacidades

- Generación de texto conversacional en formato ChatML sin modo de razonamiento (`<|im_start|>`, `<|im_end|>`).
- Tool calling y function calling con formato Hermes (`<tools>`, `<tool_call>`, `<tool_response>`) y espacio de nombres `mcp__<servidor>__<herramienta>`.
- Integración con MCP (Model Context Protocol) y ejemplos de enrutamiento de habilidades mezclados durante SFT y GRPO.
- Razonamiento matemático verificable, entrenado con verificación determinista mediante sympy.
- Capacidad multilingüe: no disponible en la información proporcionada.
- Capacidad de visión o audio: no disponible.
- Modo de razonamiento explícito: no disponible (el modelo es de modo no-thinking por defecto).

## Casos de uso

- Automatización de agentes con MCP: el modelo emite llamadas con espacio de nombres `mcp__servidor__herramienta` que un orquestador puede enrutar directamente a servidores MCP, aprovechando que su SFT y su GRPO incluyeron ese formato.
- Asistentes conversacionales con contexto largo: su ventana de 32.768 tokens permite mantener conversaciones multi-turno extensas o procesar documentos largos sin truncado agresivo.
- Verificación simbólica de problemas matemáticos: la etapa de GRPO entrenó con verificadores sympy, lo que lo hace adecuado en pipelines donde las respuestas matemáticas se validan automáticamente.
- Despliegue en portátiles Apple Silicon: el bundle MLX 4-bit + INT8 de 5.9 GB permite ejecutar inferencia local en un Mac con 16 GB o más de RAM unificada.
- Prototipado de investigación sobre arquitecturas eficientes: al ser de código abierto con Apache 2.0 y disponer del código y configuraciones del trainer MLX, sirve como base para estudiar looped transformers, MoE disperso y memoria Engram.
- Evaluación comparativa de enrutamiento de herramientas: con formato Hermes y MCP, puede usarse para medir precisión de selección de herramienta en un banco de pruebas propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de entrenamiento (pérdidas y recompensas de GRPO), no evaluaciones estandarizadas como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 4.3 GB para los pesos GPU (2.123B parámetros) más la caché KV, además de unos 9.54 GiB de tablas Engram mapeadas en RAM de host.
- Bundle MLX 4-bit + INT8: 5.9 GB totales, ejecutable en Apple Silicon con 24 GB de RAM unificada (el propio autor lo entrenó en un M4 Pro de 16 núcleos GPU y 24 GB).
- GPU recomendadas: el preentrenamiento usó A100-SXM4 de 80 GB y 40 GB; para inferencia del checkpoint bfloat16 cualquier GPU con al menos 8 GB de VRAM puede servir, aunque no se han publicado mediciones oficiales.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (el repo usa `custom_code`); bundle MLX para Apple Silicon (repo separado); no se indica soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de benchmarks ni de rendimiento frente a modelos comparables de su categoría (7B dense o MoE).

## Limitaciones y advertencias

- El contador de parámetros aparece sin verificar según la propia ficha de Hugging Face; conviene validar la configuración antes de asumir el tamaño real.
- No hay información sobre idiomas soportados; no se puede asumir cobertura multilingüe más allá del inglés del entrenamiento.
- Riesgo de alucinación no evaluado: al no haber benchmarks publicados, no hay evidencia cuantitativa de fiabilidad en tareas generales.
- La recompensa de GRPO solo se alcanzó en 4 de 40 prompts (media 0.10), lo que indica que el razonamiento verificado aún es limitado y no debe asumirse como fiable en producción sin validación propia.
- Uso comercial permitido bajo licencia Apache 2.0, pero el modelo depende de un checkpoint base denso de 0.6B del que solo se indica licencia Apache 2.0 sin más detalles de procedencia.
- El formato de plantilla ChatML es no-thinking: no se debe esperar salida de cadena de razonamiento explícita.
- Las tablas Engram requieren 9.54 GiB de memoria adicional en host, lo que puede ser problemático en entornos con RAM restringida o contenedores sin `mmap` disponible.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código personalizado del autor al cargar el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kunal0011/omni-7b-instruct
- Checkpoint base: https://huggingface.co/kunal0011/omni-7b-base
- Bundle MLX 4-bit + INT8: https://huggingface.co/kunal0011/omni-7b-instruct-mlx-4bit
- Código fuente, configuraciones y trainer MLX: https://github.com/kunal0011/omni-llm
