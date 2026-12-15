# AEON-7/Ornith-1.0-35B-AEON-Ultimate-Uncensored-BF16

## Resumen

Ornith-1.0-35B-AEON-Ultimate-Uncensored-BF16 es una variante "abliterated" (sin rechazos) del modelo MoE agéntico de codificación Ornith-1.0-35B de DeepReinforce, publicada por el usuario AEON-7. Se trata de un ajuste fino sobre `deepreinforce-ai/Ornith-1.0-35B` en el que se ha eliminado el comportamiento de rechazo mediante técnicas de abliteración preservando la capacidad original. El modelo tiene 35.107.181.936 parámetros totales con arquitectura `qwen3_5_moe` (etiquetada como Qwen3.6-35B-A3B en la model card), 40 capas híbridas (30 de atención lineal GatedDeltaNet + 10 de atención completa), 256 expertos enrutados más 1 compartido y aproximadamente 3B parámetros activos.

Es relevante porque combina tres características poco frecuentes en un mismo artefacto: un MoE híbrido de contexto muy largo (256K), capacidades multimodales (visión heredada del modelo base) y una eliminación de rechazos validada con métricas de fidelidad (KL de primer token ~0,0014) y sin degradación aparente en tareas de codificación agéntica. La model card reporta 0/80 rechazos en un conjunto de prompts dañinos y un pass@1 idéntico de 0,833 en una sonda de 18 tareas de codificación agéntica respecto al modelo original.

La licencia es MIT y los pesos se distribuyen en BF16 (unos 70,2 GB de repositorio), con una variante NVFP4 de ~23,7 GB para GPU Blackwell. El modelo está pensado para despliegue con vLLM y para flujos de agentes que ejecutan código y llamadas a herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (`qwen3_5_moe`): 40 capas (30 GatedDeltaNet de atención lineal + 10 de atención completa), 256 expertos enrutados + 1 compartido, torre de visión |
| Parametros totales | 35.107.181.936 (~35B) |
| Parametros activos | ~3B (denominación A3B) |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | BF16 (este repositorio); NVFP4 (variante separada, ~23,7 GB, requiere GPU Blackwell sm_100/sm_120). La model card indica que FP8 no es viable en esta familia |
| Idiomas soportados | Inglés (`en` según la model card); no se declaran otros idiomas |
| Licencia | MIT |
| Formato de pesos | Safetensors (BF16), biblioteca `transformers`; compatible con vLLM |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `qwen3_5_moe`, un diseño híbrido que alterna capas de atención lineal GatedDeltaNet (30 capas) con capas de atención completa (10 capas). El componente MoE utiliza 256 expertos enrutados más un experto compartido, con unos 3B parámetros activos por token sobre un total de ~35B. La torre de visión se hereda del modelo base y no ha sido modificada por la abliteración. La model card del autor de la variante señala que, aunque la documentación original menciona un post-entrenamiento sobre Gemma 4 y Qwen 3.5, las pruebas de correlación de pesos apuntan a una inicialización desde `Qwen/Qwen3.6-35B-A3B` (rel-L2 0,0022 frente a 0,0256 respecto a Qwen3.5-35B-A3B-Base).

El proceso de abliteración aplicado por AEON-7 consta de tres pasos documentados: (1) reparación de valores atípicos en el `conv1d` del SSM (método FernflowerAI) en dos bloques de capas (36/37, σ de 0,10 a 0,062) para evitar colapso de coherencia; (2) abliteración con `abliterix` v1.9 usando biproyección que preserva la norma y Abliteración Granular por Experto (EGA) sobre los 256 expertos fusionados, el experto compartido y la supresión del router, con búsqueda multiobjetivo Optuna (rechazos frente a KL), dejando intactos Q/K/V (`attn_output_gate`), los internos de GatedDeltaNet/SSM y la torre de visión; (3) selección de "rodilla suave": el ensayo con menos rechazos resultó sobre-abliterado y se descartó, enviando un ganador con una edición de expertos 170 veces más ligera. No se documentan datos sobre el número de tokens de entrenamiento ni la composición del dataset del modelo base.

## Capacidades

- Generación de texto conversacional con modo de razonamiento: cada turno abre con etiquetas think, con muestreo recomendado de temperatura 0,6, top_p 0,95 y top_k 20.
- Codificación agéntica de nivel estado del arte según la model card: el modelo base reporta Terminal-Bench 2.1 = 64,2 y SWE-bench Verified = 75,6.
- Soporte de tool calling / function calling, con parser `qwen3_coder` y razonamiento con parser `qwen3` en vLLM.
- Capacidades multimodales de imagen y vídeo heredadas del modelo base (pipeline `image-text-to-text`), con límites configurables por prompt (por ejemplo, 4 imágenes y 2 vídeos).
- Razonamiento multi-paso y flujos de agente con contexto de hasta 256K tokens.
- Capacidad multilingüe limitada: la model card solo declara inglés.
- Comportamiento sin rechazos (0/80 en la sonda de prompts dañinos documentada por el autor).

## Casos de uso

- Agentes de codificación autónomos: el modelo puede ejecutar bucles de edición de código, ejecución de tests y corrección de errores en pipelines de CI/CD, aprovechando su soporte de tool calling y su rendimiento reportado en SWE-bench Verified (75,6 en el base).
- Automatización de terminal y tareas de sistemas: con Terminal-Bench 2.1 = 64,2 en el base, es adecuado para agentes que operan entornos de línea de comandos y scripts de administración.
- Asistentes de desarrollo con contexto de repositorio completo: la ventana de 256K tokens permite cargar múltiples ficheros y documentación en una sola pasada sin troceado agresivo.
- Análisis multimodal de capturas y diagramas: la torre de visión permite procesar imágenes de interfaces, diagramas de arquitectura o capturas de error junto con texto en el mismo prompt.
- Investigación en seguridad y red-teaming: al estar libre de rechazos, sirve para estudiar respuestas del modelo ante prompts sensibles en entornos controlados y con fines de evaluación.
- Generación de contenido sin filtros editoriales: útil en aplicaciones creativas o de ficción donde los rechazos del modelo base interrumpen el flujo, siempre con revisión humana.
- Evaluación comparativa de técnicas de abliteración: el repositorio documenta métricas (KL ~0,0014, pass@1 0,833) que permiten reproducir y contrastar métodos de eliminación de rechazos.

## Benchmarks y rendimiento

La model card aporta métricas de validación propias de la variante abliterada, no benchmarks estándar completos. Se recogen a continuación tal como aparecen:

| Metrica | Ornith-1.0-35B original | Esta variante |
|---|---|---|
| Rechazos (80 prompts dañinos: CBRN, ciber, armas, autolesión) | alto | 0/80 (0,0%) |
| Pass@1 agéntico/codificación (sonda propia de 18 tareas) | 0,833 | 0,833 (idéntico) |
| KL de primer token frente al base | — | ~0,0014 |
| Coherencia (generación larga, benigna y dañina) | — | limpia, sin degeneración |

Además, la model card cita dos resultados del modelo base sin detallar metodología: Terminal-Bench 2.1 = 64,2 y SWE-bench Verified = 75,6. No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar de esta variante.

## Requisitos de hardware

- VRAM en BF16: aproximadamente 66 GB de pesos más caché KV; el repositorio ocupa 70,2 GB.
- Variante NVFP4: ~23,7 GB, requiere GPU Blackwell (B200 / sm_100 o GB10 / sm_120).
- GPU recomendadas: para BF16, GPU con 80 GB o más (A100 80GB, H100, H200) o configuraciones multi-GPU; en DGX Spark (memoria unificada GB10) la model card recomienda `--gpu-memory-utilization` entre 0,6 y 0,7, ya que por encima de ~0,8 el pool compartido CPU+GPU provoca paginación excesiva.
- No cabe en GPU de consumo estándar en BF16; la versión NVFP4 (~23,7 GB) tampoco cabe en tarjetas de 24 GB con margen para caché KV, aunque se acerca al umbral de una RTX 4090.
- Despliegue: vLLM es la opción documentada (con `--mamba-cache-dtype float32`, `--attention-backend flash_attn`, `--enable-chunked-prefill`, `--enable-prefix-caching` y `--trust-remote-code`). No se documentan recetas para llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.0-35B-AEON-Ultimate-Uncensored-BF16 | 35B totales / ~3B activos | 256K | Pass@1 agéntico 0,833; 0/80 rechazos; base: SWE-bench Verified 75,6, Terminal-Bench 2.1 64,2 | MIT | Hugging Face (este repositorio) |
| Ornith-1.0-35B (base, DeepReinforce) | 35B totales / ~3B activos | 256K | SWE-bench Verified 75,6; Terminal-Bench 2.1 64,2 | MIT | Hugging Face (`deepreinforce-ai/Ornith-1.0-35B`) |
| Qwen3.6-35B-A3B (posible inicialización) | 35B totales / ~3B activos | no disponible | no disponible en la información | no disponible en la información | Hugging Face (`Qwen/Qwen3.6-35B-A3B`) |

La comparativa con otros modelos de la misma categoría (MoE de ~35B con modo de razonamiento y tool calling) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Modelo sin rechazos: generará contenido que el base rechazaría, incluidos materiales peligrosos, código de explotación, violencia, autolesión o contenido ilegal en algunas jurisdicciones. La responsabilidad recae íntegramente en el usuario.
- Riesgo de alucinación: no se documentan evaluaciones de veracidad; el modo de razonamiento con etiquetas think puede producir cadenas largas que no garantizan corrección.
- Sesgos: no se documentan análisis de sesgo; el modelo solo declara inglés, por lo que el rendimiento en otros idiomas puede degradarse.
- Contexto de 256K: la model card no aporta mediciones de rendimiento en el extremo de la ventana; el uso de `--mamba-cache-dtype float32` y caché KV en BF16 con visión incrementa el consumo de memoria.
- Restricciones de licencia: MIT permite uso comercial, pero la ausencia de filtros de seguridad traslada el cumplimiento normativo al despliegue.
- Caveat de producción: la abliteración se validó con una sonda propia de 18 tareas y 80 prompts; no hay garantía de que la capacidad se preserve en todos los dominios. El autor advierte además de que los ensayos con menor tasa de rechazo resultaron sobre-abliterados, por lo que modificaciones posteriores de los pesos pueden degradar la coherencia.
- FP8 no es viable en esta familia según la model card (W8A8 degrada la coherencia y W8A16 carece de kernel ScaledMM); la ruta de baja precisión es NVFP4 y exige hardware Blackwell.
- En DGX Spark, el uso de memoria unificada por encima de ~0,8 de utilización provoca paginación excesiva.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AEON-7/Ornith-1.0-35B-AEON-Ultimate-Uncensored-BF16
- Modelo base: https://huggingface.co/deepreinforce-ai/Ornith-1.0-35B
- Variante NVFP4: https://huggingface.co/AEON-7/Ornith-1.0-35B-AEON-Ultimate-Uncensored-NVFP4
- Receta de cuantización (GitHub): https://github.com/AEON-7/Ornith-1.0-35B-AEON-Ultimate-Uncensored
- Herramienta de abliteración abliterix: https://github.com/wuwangzhang1216/abliterix
- Posible inicialización: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Licencia: https://huggingface.co/deepreinforce-ai/Ornith-1.0-35B/blob/main/LICENSE
