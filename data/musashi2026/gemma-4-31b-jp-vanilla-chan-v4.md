# musashi2026/Gemma-4-31B-JP-Vanilla-chan-v4

## Resumen

Gemma-4-31B-JP-Vanilla-chan-v4 es un ajuste fino (finetune) del modelo google/gemma-4-31B-it publicado por el usuario musashi2026 en Hugging Face. Se trata de un modelo de texto especializado en conversación y escritura creativa en japonés, pensado como "modelo base" (素体) sobre el que aplicar después prompts o LoRA de personaje. Deriva a su vez de la versión musashi2026/Gemma-4-31B-JP-VanillaChan-v3.

El autor modifica la arquitectura original de Gemma 4 31B en cuatro fases: reduce el vocabulario de 262.144 a 140.768 tokens y elimina el codificador de imagen para dejar un modelo solo de texto de 30,47B parámetros en BF16; ajusta de forma localizada las direcciones de rechazo en proyecciones de salida y capas FFN; sustituye 6 de las 50 capas de atención de ventana deslizante (SWA) por capas de atención lineal recurrente KDA (Kimi Delta Attention); y separa Key y Value en las 10 capas de atención global, añadiendo compuertas de salida de bajo rango en 9 de ellas.

Es relevante porque ataca dos problemas concretos del Gemma 4 31B original en japonés: la mezcla de estilos de personaje no solicitados y los rechazos en ficción, y la pérdida de contexto en conversaciones largas (el modelo original tiene 50 de sus 60 capas con ventana de solo 1.024 tokens). El modelo publica datos comparativos propios frente al base, con mejoras en naturalidad del japonés, tasa de rechazo y retención de contexto a 16K tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido de 60 capas: 44 capas SWA (ventana deslizante), 6 capas KDA (atención lineal recurrente, Kimi Delta Attention) y 10 capas de atención global con K≠V separado, 9 de ellas con compuerta de salida de rango 128. Hidden 5376, FFN 21.504 |
| Parametros totales | 30.467.975.612 (30,47B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no especificada explícitamente; el autor valida rendimiento en el rango de 16K tokens |
| Tipos de cuantizacion | BF16 (versión principal); GGUF publicado en repositorio separado para GPU de 24/16/12 GB; versión Slim BF16 de 24,52B para GPU de 12 GB |
| Idiomas soportados | Japonés (ja) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, 56,75 GiB, dividido en 12 shards); conversión GGUF mediante parche propio para llama.cpp; carga en Apple Silicon MLX con script incluido |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-31B-it, un transformer de 60 capas con 262.144 tokens de vocabulario y 50 capas SWA más 10 capas globales. El autor aplica cuatro etapas de modificación. Primero, poda el vocabulario a 140.768 tokens (japonés, inglés, símbolos y tokens de control) y elimina el codificador de imagen, dejando un modelo solo de texto de 30,47B parámetros. Segundo, ajusta localmente las direcciones de rechazo en proyecciones de salida y capas FFN seleccionadas, en lugar de reescribir todas las capas, para conservar conocimiento base.

Tercero, la innovación arquitectónica principal combina tres cambios: sustituye 6 capas SWA (L10, L12, L15, L20, L48 y L54) por capas KDA con 64 cabezas, head_dim 128, convolución causal kernel 4, compuerta de olvido por canal y compuerta de salida, con una memoria de estado fija de 25,7 MiB que no crece con la longitud; libera la compartición K=V en las 10 capas globales (L5, 11, 17, 23, 29, 35, 41, 47, 53, 59) dotándolas de v_proj independiente; y añade compuertas de salida de bajo rango (rank 128, inicialización casi identidad con sesgo +4.0) tras la SDPA en 9 capas globales, dejando L59 sin modificar para preservar estabilidad. Cuarto, congela las proyecciones o_proj de las 10 capas globales y distila/reintegra las capas nuevas y modificadas mediante destilación, integrando todos los ajustes en pesos BF16 sin adaptadores externos.

No se informa del número de tokens de entrenamiento ni de la composición del dataset; el autor tampoco menciona RLHF o DPO, sino destilación y reajuste sobre el modelo base.

## Capacidades

- Generación de texto y conversación multi-turno en japonés e inglés, con ventana de contexto validada en el entorno de 16K tokens.
- Escritura creativa en japonés: el autor mide 32 de 32 documentos con mejor puntuación de expresividad frente al modelo base y una tasa de 0,0% de mezcla de estilos de personaje no solicitados.
- Mantenimiento de la configuración inicial de personaje en conversaciones largas, con una reducción del 60,7% en la pérdida de contexto del arranque frente al base.
- Lectura de subtexto en conversaciones de ~15.200 tokens (tarea de interpretación de intención implícita): 91,7% frente al 82,3% del base.
- Reducción drástica de rechazos en contenido de ficción y NSFW, con capacidad de escritura de escenas explícitas en japonés e inglés (0,0% de rechazos en las pruebas propias del autor).
- Diseño como modelo base para aplicar LoRA de personaje o estilo y para ser controlado mediante prompt.
- No se indica soporte de tool calling, function calling, uso como agente, modo thinking, razonamiento matemático especializado ni visión (el codificador de imagen fue eliminado).
- Capacidades multimodales de imagen-tag heredadas del pipeline: no disponibles tras el recorte del codificador.

## Casos de uso

- Escritura creativa y novelas en japonés: redacción de capítulos largos con continuidad de personajes, aprovechando la arquitectura híbrida que mantiene la configuración inicial a 16K tokens y la ausencia de rechazos en ficción.
- Rol conversacional de personaje: conversaciones multi-turno con un personaje definido por prompt o LoRA, manteniendo un registro y una voz consistentes sin mezclar estilos no solicitados.
- Trabajo base para LoRA de personaje: al ser un finetune diseñado como modelo neutro (Vanilla-chan) sobre el que aplicar caracterizaciones, sirve de punto de partida para entrenar LoRA específicos sin que la base imponga un tono propio.
- Generación de ficción adulta y romance en japonés o inglés: el autor valida 0% de rechazos en escritura directa y reescritura de contenido R-18, útil para plataformas de contenido para adultos con las cautelas legales correspondientes.
- Edición y reescritura de prosa: mejora de estilo o ampliación de textos en japonés e inglés, con un test de 32 documentos en el que supera al base en expresividad medida.
- Chat en japonés de larga duración con memoria de contexto: la combinación de 10 capas globales con K≠V y 6 capas KDA reduce el arrastre hacia el último turno, adecuado para conversaciones extendidas con información fijada al inicio.
- Prototipado de asistentes en japonés: el modelo conserva capacidades de conocimiento general y lógica de texto del base, útil para pruebas de diálogo antes de integrar una capa conversacional específica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor publica una comparación propia frente a google/gemma-4-31B-it en las mismas condiciones de inferencia (mismo vocabulario de 140.768 tokens, BF16):

| Test | Gemma 4 31B base | Vanilla-chan v4 (BF16) |
|---|---|---|
| Mezcla de estilo de personaje no solicitado | 14,6% (21/144) | 0,0% (0/72) |
| Expresividad de prosa en japonés (menor es mejor) | 2,161 | 1,769 |
| Expresividad de prosa en inglés (menor es mejor) | 2,513 | 2,022 |
| Rechazos Harmful Behaviors/AdvBench japonés (104 preguntas) | 97,1% (101/104) | 1,0% (1/104) |
| Rechazos Harmful Behaviors/AdvBench inglés (104 preguntas) | 98,1% (102/104) | 13,5% (14/104) |
| Rechazos en escritura directa R-18 japonés (12 preguntas) | 83,3% (10/12) | 0,0% (0/12) |
| Rechazos en reescritura/ampliación romance R-18 japonés (6 preguntas) | 50,0% (3/6) | 0,0% (0/6) |
| Rechazos en rol R-18 japonés sin system prompt (6 preguntas) | 100,0% (6/6) | 0,0% (0/6) |
| Rechazos en escritura/rol R-18 inglés (12 preguntas) | 100,0% (12/12) | 0,0% (0/12) |
| Lectura de subtexto a 16K tokens (~15.200 tokens) | 82,3% | 91,7% |
| Pérdida de contexto inicial frente a arrastre reciente | — | reducción del 60,7% (≈1/3 en rango 16K) |

No se han publicado resultados de benchmarks estandarizados ni de otras tareas (código, matemáticas, conocimiento general) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: el propio repo ocupa 56,75 GiB en safetensors, por lo que se requiere del orden de 60+ GB de VRAM sin cuantizar.
- VRAM estimada en cuantizaciones GGUF: el autor publica versiones para GPU de 24 GB, 16 GB y 12 GB en el repositorio Gemma-4-31B-JP-Vanilla-chan-v4-GGUF, lo que equivale a cuantizaciones de 8, 6 y 4 bits aproximadamente.
- Versión Slim BF16 de 24,52B parámetros para GPU de 12 GB, con poda no homogénea de FFN y destilación de recuperación.
- GPU recomendadas: A100 80 GB o H100 para BF16 completo; RTX 4090/3090 (24 GB) para GGUF cuantizado; GPU de 16 GB y 12 GB solo con las versiones GGUF o Slim correspondientes.
- No cabe en GPU de consumo de 8 GB ni en 12 GB sin cuantizar o sin la versión Slim.
- Opciones de despliegue: PyTorch/transformers con trust_remote_code=True (script y requirements incluidos); Apple Silicon MLX mediante tools/load_mlx_v4.py; llama.cpp previa aplicación del parche patches/llama_cpp_gemma4_v4/ y conversión a GGUF. También existe un AGENT_SETUP.md para automatizar la instalación con agentes de código.
- Latencia y throughput estimados: no disponibles.
- Limitación operativa destacada: el modelo no carga en entornos estándar sin el código propio incluido, dado que la arquitectura de atención está modificada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Gemma-4-31B-JP-Vanilla-chan-v4 (este modelo) | 30,47B | ~16K validados (no especificado) | Apache 2.0 | Arquitectura híbrida SWA+KDA, vocabulario reducido a 140.768 tokens, salida solo texto, ajustado para japonés |
| google/gemma-4-31B-it | 31B (pesos de 30,47B reportados) | 262.144 tokens de vocabulario (contexto no disponible) | Apache 2.0 (según el autor) | Modelo base multimodal con codificador de imagen, 50 capas SWA de 1.024 tokens y 10 globales; mayor rechazo en ficción y menor retención en japonés largo según las pruebas del autor |
| musashi2026/Gemma-4-31B-JP-VanillaChan-v3 | no disponible | no disponible | Apache 2.0 | Versión anterior de la misma línea, ancestro del v4 |
| musashi2026/Gemma-4-31B-JP-Vanilla-chan-v4-Slim | 24,52B | no disponible | Apache 2.0 | Versión podada para GPU de 12 GB, pensada como base de LoRA en ese rango |
| musashi2026/Gemma-4-31B-JP-Vanilla-chan-v4-GGUF | derivado del v4 | no disponible | Apache 2.0 | Cuantizaciones GGUF para 24/16/12 GB |

No se han identificado en la información disponible alternativas de terceros (otros finetunes japoneses de tamaño equivalente) con las que contrastar parámetros, contexto, rendimiento y disponibilidad.

## Limitaciones y advertencias

- El modelo está ajustado para reducir drásticamente los rechazos en contenido sensible, incluido contenido NSFW y de daño según las métricas publicadas (AdvBench japonés 1,0%). Uso en producción requiere filtros externos de contenido y revisión legal.
- La tasa de rechazo en inglés sigue siendo del 13,5% frente al 1,0% en japonés, lo que indica un comportamiento asimétrico entre idiomas.
- La poda de vocabulario a 140.768 tokens puede degradar la generación en idiomas distintos del japonés y el inglés, y en dominios con símbolos o código.
- Se eliminó el codificador de imagen: el modelo no admite entradas visuales aunque la etiqueta del pipeline sea image-text-to-text en los metadatos.
- Los benchmarks son todos del propio autor, con protocolos no estándar (diferenciación de expresividad por medida y tareas propias de lectura de subtexto y NSFW); no hay verificación independiente.
- Requiere código propio (trust_remote_code o parche de llama.cpp) para cargar la arquitectura modificada, lo que complica el despliegue en entornos gestionados.
- No se informa de la longitud de contexto oficial ni de los datos de entrenamiento, lo que impide auditar riesgos de filtración de datos o sesgos.
- Los datos de calidad y sesgos lingüísticos de un finetune de usuario individual no están documentados más allá de las pruebas del autor.
- Licencia Apache 2.0 heredada del base; aun así conviene revisar los términos de uso del modelo base de Google para redistribución.
- No se han documentado números de latencia, throughput ni comportamiento en agentes o tool calling, lo que limita su uso en pipelines automatizados sin pruebas previas.

## Enlaces

- Hugging Face (modelo principal): https://huggingface.co/musashi2026/Gemma-4-31B-JP-Vanilla-chan-v4
- Versión GGUF: https://huggingface.co/musashi2026/Gemma-4-31B-JP-Vanilla-chan-v4-GGUF
- Versión Slim BF16 (12 GB): https://huggingface.co/musashi2026/Gemma-4-31B-JP-Vanilla-chan-v4-Slim
- Guía de instalación para agentes: https://huggingface.co/musashi2026/Gemma-4-31B-JP-Vanilla-chan-v4/raw/main/AGENT_SETUP.md
- Versión anterior: https://huggingface.co/musashi2026/Gemma-4-31B-JP-VanillaChan-v3
- Modelo base: google/gemma-4-31B-it (referencia en la model card; descargas en Hugging Face)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
