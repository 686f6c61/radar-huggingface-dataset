# datumsteve/Qwen4-35B-A3B-Unbound-MLX-8bit

## Resumen

Qwen4-35B-A3B-Unbound-MLX-8bit es una cuantización de 8 bits en formato MLX del modelo Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) de 36.342.803.091 parámetros totales desarrollado originalmente por Alibaba Qwen. La variante "Unbound" ha sido sometida a un proceso de abliteración y ajuste de preferencias por nokeep labs para eliminar las capas de rechazo, y este repositorio concreto es un fork quirúrgico de datumsteve que adapta los pesos para que carguen en kapitsa 0.2.43, el servidor nativo para Apple Silicon.

El modelo conserva la torre de visión, la tabla n-gram/PLE y una cabeza MTP (multi-token prediction) para decodificación especulativa, lo que permite servir texto e imagen con contexto de hasta 1M de tokens. Está pensado para ejecutarse en Macs con Apple Silicon de 96-128 GB o más, con un tamaño de repositorio de 60,8 GB y una cuantización mixta de 8,560 bits por peso.

Su relevancia radica en que ofrece una ruta de despliegue nativo en Apple Silicon para un MoE de 35B con visión y contexto largo, algo poco habitual, y en que documenta con detalle las modificaciones de layout (dequantización block_inject, separación de tensores PLE, plantilla de chat) necesarias para que un loader específico acepte los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe / qwen4_exp), con torre de visión y cabeza MTP |
| Parametros totales | 36.342.803.091 |
| Parametros activos | no disponible (etiqueta A3B sugiere ~3B activos, sin confirmar en la informacion) |
| Longitud de contexto | 1M tokens (verificado en kapitsa 0.2.43) |
| Tipos de cuantizacion | 8-bit mixta MLX (8,560 bits/peso, group_size=64, routers MoE a 8-bit) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), con `ple.safetensors` y `mtp.safetensors` separados |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos de la familia Qwen4, con 36.342.803.091 parámetros totales y una designación A3B que sugiere aproximadamente 3B parámetros activos por token, aunque este dato no se confirma explícitamente en la información disponible. Incorpora una torre de visión completa, una tabla n-gram/PLE (397 tensores) y una cabeza MTP para decodificación especulativa con profundidad 2. La cuantización MLX usa group_size=64, bits=8 y preserva los routers MoE a 8-bit.

El ajuste "Unbound" de nokeep labs aplica abliteración y ajuste de preferencias sobre los pesos BF16 verificados de Qwen4-35B-A3B, eliminando las capas de rechazo. Este fork de datumsteve no altera los pesos matemáticamente: solo cambia layouts de almacenamiento (dequantización de 82 tensores block_inject a BF16 plano, separación de los tensores PLE en `ple.safetensors`, restauración de 13 tensores PLE estructurales en el shard principal) y sustituye la plantilla de chat por una compatible con el motor Jinja de kapitsa, manteniendo el manejo de `enable_thinking` y `reasoning_effort`. No se dispone de detalles sobre el número de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento configurable mediante `reasoning_effort` (valores "low" y "high") y etiquetas think.
- Generación de código y resolución de problemas matemáticos, con probetas de razonamiento y código verificadas correctamente en kapitsa.
- Visión: descripción de imágenes (probado con earth.jpg, descripción precisa en 2,2 s).
- Decodificación especulativa mediante cabeza MTP con profundidad 2, autodetectada por kapitsa.
- Contexto largo de hasta 1M tokens y servicio con 4 slots concurrentes.
- Comportamiento sin censura (abliterado): respuestas directas y detalladas ante peticiones que el modelo base rechazaría, sin frases de rechazo.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.

## Casos de uso

- Roleplay y escritura creativa: el modelo está etiquetado para roleplay y, con `reasoning_effort="low"` y temperatura 0,6-0,8, genera narrativa fluida sin las capas de rechazo del modelo base, adecuado para ficción sin restricciones temáticas.
- Asistencia de código en local: con `reasoning_effort="high"` y contexto de 1M tokens, puede analizar repositorios completos y resolver tareas de programación en una máquina Apple Silicon, sin depender de la nube.
- Análisis de imágenes en flujo local: la torre de visión permite describir y razonar sobre imágenes en 2,2 s, útil para catalogación de contenido, accesibilidad o inspección visual automatizada.
- Servidor OpenAI-compatible en Mac: `mlx_vlm.server` expone una API compatible con OpenAI en el puerto 8080, lo que permite integrar el modelo en herramientas existentes y flotas de agentes locales.
- Procesamiento de documentos largos: el contexto de 1M tokens y los 4 slots de servicio permiten resumir o extraer información de contratos, informes o transcripciones extensas en una sola pasada.
- Investigación sobre alineación y seguridad: al ser un modelo abliterado con comportamiento documentado, sirve para estudiar diferencias de rechazo, sesgos y robustez frente al modelo base con capas de seguridad.
- Despliegue en flota de agentes: la decodificación especulativa MTP y el servicio multi-slot permiten atender varias conversaciones concurrentes con latencia aceptable (53-94 tok/s bajo carga).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los únicos datos de rendimiento medidos son de serving en kapitsa 0.2.43 sobre un M3 Ultra (2026-12-11): carga en ~9 s, decodificación de ~53-94 tok/s bajo carga concurrente de flota, visión en 2,2 s y servicio con MTP profundidad 2, visión activa, contexto de 1M y 4 slots.

## Requisitos de hardware

- VRAM/espacio recomendado: 96-128 GB o más de memoria unificada en Apple Silicon (tamaño de repo 60,8 GB; cuantización de 8,560 bits/peso).
- GPU recomendadas: no aplica para este formato; requiere Apple Silicon. Para GPUs NVIDIA/AMD existen los repositorios hermanos FP8 (60,2 GB), NVFP4 (46,9 GB), GGUF y Strata.
- ¿Cabe en GPU consumer? No en el sentido convencional; en Macs con 96 GB o más de memoria unificada sí. Para 16-32 GB de VRAM existen las variantes Strata (strata-q4-lite) y Basalt.
- Opciones de despliegue: mlx-vlm (CLI y servidor OpenAI-compatible), LM Studio (backend MLX), oMLX y kapitsa 0.2.43.
- Latencia y throughput: ~53-94 tok/s en decodificación sobre M3 Ultra bajo carga concurrente; carga en ~9 s; visión en 2,2 s. Las cifras en ventana tranquila están pendientes según el autor.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| datumsteve/Qwen4-35B-A3B-Unbound-MLX-8bit | 36.342.803.091 | 1M | MLX safetensors 8-bit | Apache-2.0 | Hugging Face |
| nokeepai/Qwen4-35B-A3B-Unbound (BF16) | 36.342.803.091 | 1M | safetensors BF16 (106 GB) | Apache-2.0 | Hugging Face |
| nokeepai/Qwen4-35B-A3B-Unbound-FP8 | 36.342.803.091 | 1M | FP8 block-128 (60,2 GB) | Apache-2.0 | Hugging Face |
| nokeepai/Qwen4-35B-A3B-Unbound-GGUF | 36.342.803.091 | 1M | GGUF (imatrix + visión + MTP) | Apache-2.0 | Hugging Face |

Las variantes comparten pesos base idénticos y difieren en formato de cuantización y plataforma objetivo: BF16 y FP8 para vLLM/SGLang en GPU, GGUF para llama.cpp/Ollama/LM Studio, y MLX para Apple Silicon. No se dispone de datos de benchmarks comparativos entre ellas en la información proporcionada.

## Limitaciones y advertencias

- Modelo abliterado sin capa de seguridad: sigue instrucciones dañinas que el Qwen4-35B-A3B original rechaza. No debe desplegarse directamente a usuarios finales sin un sistema de moderación propio.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual en la información disponible; el ajuste de preferencias puede afectar a la calibración.
- Sesgos conocidos: no documentados en la información proporcionada.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingüe.
- Compatibilidad restringida: este fork está modificado específicamente para kapitsa 0.2.43; el layout de tensores (block_inject en BF16, PLE separado en `ple.safetensors`) puede no cargar en otros runtimes MLX sin adaptación.
- Plantilla de chat sustituida: la plantilla original usaba un filtro Jinja no compatible con el motor de kapitsa; el comportamiento de `enable_thinking` y `reasoning_effort` se mantiene, pero conviene validar el formato en integraciones propias.
- En modo `reasoning_effort="low"`, el cliente debe cerrar la etiqueta think alrededor de los 5.000 tokens de pensamiento para evitar respuestas vacías en prompts de código difíciles.
- Licencia Apache-2.0 permite uso comercial, pero la atribución a Qwen, nokeep labs y nace-ai debe conservarse según la sección 4(d).
- Rendimiento medido bajo carga de flota: las cifras de throughput en ventana tranquila no están confirmadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/datumsteve/Qwen4-35B-A3B-Unbound-MLX-8bit
- Modelo base (Unbound BF16): https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Variante FP8: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-FP8
- Variante NVFP4: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-NVFP4
- Variante GGUF: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-GGUF
- Variante Strata: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-Strata
- Variante Basalt: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-Basalt
- Página de nokeep labs: https://nokeep.ai/labs/models/qwen4-unbound/
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
