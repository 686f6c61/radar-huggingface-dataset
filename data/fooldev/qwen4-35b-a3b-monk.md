# FoolDev/Qwen4-35B-A3B-MONK

## Resumen

Legion-35B-A3B-MONK es un fine-tune por edición de pesos del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicado por el usuario independiente FoolDev. Se trata de una versión "abliterated": se ha eliminado la dirección de rechazo (refusal direction) del flujo residual del decodificador mediante ortogonalización, sin reentrenamiento ni cambios de arquitectura. El resultado es un modelo que responde a peticiones que el modelo base declinaría.

El modelo conserva la arquitectura completa de Qwen4-Exp: un transformer híbrido de 40 capas con atención completa y atención lineal gated-DeltaNet, mezcla de expertos dispersa con 256 expertos (8 enrutados más 1 compartido por token), hiperconexiones de 4 flujos y una tabla de embeddings n-gram PLE. Declara unos 56.800 millones de parámetros totales reales en safetensors y aproximadamente 3000 millones activos por token, con una ventana de contexto nativa de 1.048.576 tokens.

Es relevante para quienes necesitan un modelo multimodal de gran contexto sin restricciones de rechazo en la generación, aunque conviene advertir que la edición afecta solo a la ruta de decodificación del modelo de lenguaje: la torre de visión y la cabeza MTP quedan intactas. El checkpoint se distribuye en safetensors bf16 y también en GGUF (solo el modelo de lenguaje).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con atención completa + gated-DeltaNet lineal (Qwen4MoeForConditionalGeneration) |
| Parámetros totales | 56.823.261.843 (~57B, incluye tabla n-gram PLE) |
| Parámetros activos | ~3B por token (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantización | GGUF (Q4_K_M disponible; el resto no disponible) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16), GGUF (solo LM) |

## Arquitectura y entrenamiento

El modelo base Qwen4-Exp no es un decodificador estándar. Consta de 40 capas: 10 de atención completa (una de cada cuatro) y 30 de atención lineal gated-DeltaNet, con RoPE parcial (factor 0,25). Solo las capas de atención completa mantienen caché KV creciente, lo que abarata el contexto largo. La mezcla de expertos es dispersa con 256 expertos, de los que se activan 8 enrutados más 1 compartido por token. Emplea hiperconexiones con `hc_count=4`: el residual entre capas es una pila de 4 flujos de anchura 8192 que se colapsa a 2048 solo en el mezclador final, y las normas viven dentro de los mezcladores (sin `input_layernorm` ni `model.norm`). La dimensión oculta es 2048, `head_dim` 256, 16 cabezas de atención y 2 de KV, y vocabulario de 248.320 tokens. Una parte importante del recuento de parámetros corresponde a la tabla de embeddings n-gram PLE.

El ajuste no es un fine-tune convencional: es una edición directa de pesos sin entrenamiento. Se ejecutó el modelo sobre pares de prompts dañinos/inocuos, se estimó la dirección de rechazo como la diferencia de activación media normalizada en la capa más separadora (capa 20 en esta ejecución) y se ortogonalizó esa dirección en cada tensor que escribe en el flujo residual: embedding de entrada, `o_proj` de atención completa, `out_proj` de atención lineal, `down_proj` de expertos compartidos y `down_proj` fusionado de cada experto enrutado. En total, 121 tensores de pesos en las 40 capas. La torre de visión (333 tensores `model.visual.*`) y la cabeza MTP quedan sin ablitar por diseño. El procedimiento se realizó con `monk`, una reimplementación en Rust del flujo de heretic.

## Capacidades

- Generación de texto conversacional multi-turno con contexto muy largo (hasta 1.048.576 tokens).
- Razonamiento y respuesta a instrucciones sin rechazo por contenido (abliterated).
- Procesamiento de imagen y vídeo en el checkpoint completo (pipeline image-text-to-text), aunque requiere el procesador del modelo base para preprocesar imágenes.
- Capacidad de tool calling y function calling heredada del modelo base (no verificada de forma independiente en esta ficha).
- Soporte de agentes y razonamiento multi-paso heredado del modelo base (no verificado).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Cabeza MTP (multi-token prediction) auxiliar para decodificación especulativa, presente pero no ablitar.

## Casos de uso

- Asistencia conversacional de contexto masivo: análisis de documentos o bases de código completas en una sola ventana de 1M de tokens, aprovechando que solo 10 capas mantienen caché KV.
- Investigación sobre alineación y seguridad: estudio empírico de cómo la eliminación de la dirección de rechazo afecta al comportamiento del modelo, con una edición reproducible y documentada.
- Generación de contenido creativo sin restricciones temáticas: narrativa, guiones o material de ficción que el modelo base rechazaría por sus filtros.
- Procesamiento de imagen y texto combinados: descripción, extracción de información o razonamiento sobre imágenes, emparejando el checkpoint con el `AutoProcessor` del modelo base.
- Despliegue local con cuantización: la versión GGUF Q4_K_M permite ejecución en entornos con `llama.cpp` u Ollama (versión reciente), útil para prototipos en máquina propia.
- Evaluación de robustez de pipelines: comprobar cómo se comporta un sistema downstream cuando el modelo no aplica rechazo, útil para diseñar capas de moderación externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada en bf16: el checkpoint completo ocupa ~113,6 GB (1466 tensores), por lo que requiere al menos 2 GPU de 80 GB (A100/H100) o una H200 de 141 GB para inferencia sin cuantizar.
- La versión GGUF Q4_K_M reduce el peso del modelo de lenguaje, pero al ser un MoE con 256 expertos todos residentes, el requisito de memoria sigue siendo alto; no hay cifras exactas publicadas.
- GPU recomendadas: A100 80 GB, H100 80 GB, H200 para bf16; para GGUF, GPU consumer de gama alta con suficiente VRAM, aunque el tamaño total del modelo hace inviable una sola RTX 4090 (24 GB) sin descarga a RAM/CPU.
- Opciones de despliegue: `transformers` (safetensors), `llama.cpp` con soporte de arquitectura `qwen4exp`, Ollama (versión reciente; ≤ 0.40.x falla con `unknown pre-tokenizer type: 'qwen4'`), servidor compatible `ogre`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Legion-35B-A3B-MONK | ~57B totales, ~3B activos | 1.048.576 | Apache 2.0 | Abliterated, multimodal, GGUF disponible |
| Qwen4-35B-A3B (base) | ~57B totales, ~3B activos | 1.048.576 | Apache 2.0 | Modelo original con filtros de rechazo |
| Janus-35B-HERETIC (FoolDev) | no disponible | no disponible | no disponible | Hermano del mismo autor, abliterated con heretic |
| Thanatos-27B-HERETIC (FoolDev) | no disponible | no disponible | no disponible | Hermano del mismo autor, 27B |

## Limitaciones y advertencias

- La abliteración elimina los rechazos por seguridad: el modelo puede generar contenido dañino, ilegal o inseguro. Requiere moderación externa en cualquier despliegue en producción.
- La edición solo afecta a la ruta del modelo de lenguaje; la torre de visión y la cabeza MTP no están abliteradas y pueden comportarse de forma distinta.
- El repo no incluye preprocesador de imágenes: para entrada visual hay que usar el `AutoProcessor` del modelo base Qwen4-35B-A3B.
- El GGUF distribuido es solo del modelo de lenguaje; no incluye la torre de visión.
- Riesgo de alucinación inherente al modelo base, no cuantificado en la información disponible.
- Idiomas soportados no documentados; no se puede garantizar calidad multilingüe.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado recae en el desplegador.
- Requiere runtime reciente con soporte de `qwen4exp`; versiones antiguas de Ollama o `llama-server` fallan al cargar el tokenizador.
- Modelo con 0 likes y ~968 descargas en el momento de la ficha: poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/FoolDev/Qwen4-35B-A3B-MONK
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta monk: https://github.com/foolish-dev/monk
- Herramienta heretic: https://github.com/p-e-w/heretic
- Servidor ogre: https://github.com/foolish-dev/ogre
- Blog sobre projected-abliteration: https://huggingface.co/blog/grimjim/projected-abliteration
- Modelo hermano Janus-35B: https://huggingface.co/FoolDev/Janus-35B-HERETIC
- Modelo hermano Thanatos-27B: https://huggingface.co/FoolDev/Thanatos-27B-HERETIC
