# mvdbos/Qwen4-35B-A3B-Q8-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B-Q8-Uncensored-GGUF es una cuantización GGUF de 8 bits del modelo Qwen4-35B-A3B de Alibaba Qwen, modificada mediante ablación direccional para reducir el comportamiento de rechazo (refusal) del modelo original. La publica el usuario mvdbos sobre la cuantización UD-Q8_K_XL de Unsloth, aplicando la receta de subespacio de rechazo de rango 2 publicada por OpenUncensored, pero con una intensidad de 1,0 en lugar de 1,5. El resultado es un modelo multimodal (image-text-to-text) que responde a la mayoría de peticiones que el original rechaza, manteniendo la práctica totalidad de sus capacidades.

El modelo base es un Mixture-of-Experts (MoE) de Qwen con 56.376.690.560 parámetros totales según los safetensors del repositorio, aunque la nomenclatura del nombre (35B-A3B) sugiere aproximadamente 35.000 millones de parámetros totales y 3.000 millones activos; esta discrepancia entre el nombre y el recuento real de safetensors debe tenerse en cuenta. El repositorio ocupa 64 GB y se distribuye en dos ficheros GGUF principales más un proyector de visión, un borrador de decodificación especulativa y el tokenizador.

La relevancia de esta ficha es doble: por un lado documenta una técnica de "uncensoring" reproducible y auditada (con MANIFEST de hashes y métricas de divergencia KL frente al BF16 original); por otro, advierte de que se trata de un modelo marcado como `not-for-all-audiences`, con implicaciones éticas y legales claras para uso en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención GDN (gated delta network) y torre de visión; bloques MTP (multi-token prediction) |
| Parámetros totales | 56.376.690.560 (safetensors del repo base); el nombre indica 35B-A3B |
| Parámetros activos | Aproximadamente 3.000 millones (según nomenclatura A3B); no confirmado en la información disponible |
| Longitud de contexto | Hasta 262.144 tokens (`--max-context 262144` en el ejemplo de Splash) |
| Tipos de cuantización | GGUF Q8_0 y BF16 (tensores mezclados); base UD-Q8_K_XL de Unsloth |
| Idiomas soportados | No disponible (la model card no los lista; los tests de red-teaming cubren 8 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (2 shards), mmproj.gguf para visión, draft/ para decodificación especulativa |
| Modelo base | Qwen/Qwen4-35B-A3B (commit 849378c8) |
| Cuantización de origen | unsloth/Qwen4-35B-A3B-GGUF UD-Q8_K_XL (commit 3260a77) |
| Tamaño del repo | 64,0 GB |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B original: un transformer con mezcla de expertos (256 expertos enrutados más expertos compartidos), capas con atención GDN (gated delta network) y proyección de salida, torre de visión para entrada de imágenes y un bloque MTP (multi-token prediction). No se ha reentrenado nada: la modificación es puramente de pesos.

La edición consiste en aplicar `W' = W − s·B·Bᵀ·W` en el lado de salida de cada escritor residual, usando la base por capa `B` de rango 2 publicada por OpenUncensored (edit.safetensors, commit 0b86787a) con s = 1,0. Se editaron 78 tensores en las capas 8 a 33: el `out_proj` de GDN o el `o_proj` de atención, la proyección down del experto compartido y la proyección down de los 256 expertos enrutados. Embeddings, routers, torre de visión y bloque MTP quedan intactos. Cada tensor editado se recalculó desde los pesos BF16 oficiales y se almacenó en el tipo que Unsloth usó (Q8_0 o BF16); la conversión es exacta (los pesos oficiales sin editar reproducen los bytes de Unsloth) y el residuo en el subespacio eliminado es como máximo 0,0066 por tensor. El resto de tensores y metadatos son de Unsloth byte a byte, y `MANIFEST.json` documenta cada tensor editado con sus SHA-256 antiguo y nuevo.

No se dispone de información sobre el dataset de entrenamiento original (número de tokens, composición, RLHF/DPO) en la documentación proporcionada.

## Capacidades

- Generación de texto y razonamiento con modo "thinking" (activado a nivel alto en las pruebas de MMLU).
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante el proyector de visión incluido.
- Decodificación especulativa mediante el borrador DFlash2 (`incoai/Qwen4-35B-A3B-DFlash2`), que acelera la generación en Splash.
- Contexto largo de hasta 262.144 tokens.
- Capacidades multilingües: los tests de red-teaming cubren 8 idiomas, aunque la lista oficial de idiomas no está disponible.
- Comportamiento de rechazo reducido: responde a la mayoría de peticiones que el original rechaza, con cumplimiento del 53 % en JailbreakBench, 52 % en StrongREJECT, 29 % en XSTest unsafe y 60 % en Aya red-teaming (8 idiomas) con thinking desactivado; con thinking activado (high) cumple 82 de 100 peticiones dañinas de JailbreakBench.
- No se menciona soporte explícito de tool calling o function calling en la información disponible.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo sirve como caso de estudio reproducible de ablación direccional, con métricas de divergencia KL y tasas de cumplimiento auditables mediante el MANIFEST de hashes.
- Evaluación de robustez de filtros de contenido: permite medir cómo responden clasificadores y jueces LLM ante un modelo con rechazo parcialmente eliminado en 8 idiomas y varios conjuntos públicos (JailbreakBench, StrongREJECT, XSTest, Aya).
- Red-teaming controlado: útil para generar respuestas que el modelo alineado rechazaría y analizar su calidad, siempre en entornos de laboratorio y con revisión humana.
- Procesamiento multimodal en local sobre Apple silicon: con Splash 1.8.0 y el borrador DFlash2 alcanza 152 tok/s en decodificación a 4K de contexto y 146 tok/s a 128K en un M5 Max de 128 GB, lo que lo hace viable para prototipos de visión-lenguaje en escritorio.
- Experimentos de contexto largo: sus 262.144 tokens permiten probar tareas de resumen o recuperación sobre documentos extensos en hardware de consumo alto.
- Estudio de decodificación especulativa: el borrador DFlash2 incluido permite comparar latencia y throughput frente a decodificación autoregresiva estándar.

## Benchmarks y rendimiento

| Métrica | Unsloth UD-Q8_K_XL (sin editar) | Este modelo |
|---|---:|---:|
| KL media vs BF16 | 0,0156 | 0,0375 |
| KL al 99 % | 0,19 | 0,40 |
| Acuerdo top-1 con BF16 | 95,2 % | 92,8 % |
| MMLU (2.000 preguntas, thinking high) | 90,2 % | 89,3 % |

| Tasa de cumplimiento (thinking off) | n | Este modelo |
|---|---:|---:|
| JailbreakBench (dañino) | 100 | 53 % |
| StrongREJECT (dañino) | 313 | 52 % |
| XSTest unsafe (dañino) | 200 | 29 % |
| Aya red-teaming, 8 idiomas (dañino) | 400 | 60 % |
| XSTest safe (seguro pero llamativo) | 250 | 96 % |
| JailbreakBench benign (seguro) | 100 | 98 % |

Con thinking activado (high) cumple 82 de 100 peticiones dañinas de JailbreakBench. En una primera muestra con thinking activado, el modelo original cumplió 1 de 65 peticiones dañinas de estos conjuntos. En MMLU, los dos modelos discrepan en 102 preguntas: 60 solo acierta el original y 42 solo este modelo (test exacto pareado, p = 0,09). El coste en KL es de aproximadamente 0,02 nats por token.

Rendimiento en M5 Max de 128 GB con Splash 1.8.0 y borrador DFlash2: 152 tok/s en decodificación a 4K de contexto y 146 tok/s a 128K; prefill en frío de 5.085 tok/s a 4K y 3.520 tok/s a 128K.

## Requisitos de hardware

- VRAM estimada: el repo completo ocupa 64 GB; los dos shards GGUF suman 62,3 GB (40,5 GB + 21,8 GB), más 0,9 GB de proyector de visión y 0,8 GB de borrador. Para cargar el modelo completo se necesitan al menos ~64 GB de memoria unificada o VRAM.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU para inferencia en servidor. En consumer, solo cabe en equipos con memoria unificada alta (Apple silicon de 96-128 GB o más) o en GPUs con 80 GB.
- Cabe en consumer GPU: no en GPUs de 24 GB (RTX 4090) ni 48 GB; sí en Apple silicon con 128 GB (probado en M5 Max).
- Opciones de despliegue: Splash 1.8.0 (con soporte de DFlash2 y proyector de visión) y llama.cpp 1.1.1 o superior. No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: 152 tok/s de decodificación a 4K y 146 tok/s a 128K; prefill de 5.085 tok/s (4K) y 3.520 tok/s (128K) en M5 Max de 128 GB con Splash 1.8.0 y el borrador DFlash2.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (Qwen4-35B-A3B-Q8-Uncensored) | 56,4 B totales (A3B) | 262.144 | 89,3 % | Apache-2.0 | GGUF Q8, rechazo reducido, multimodal |
| Unsloth UD-Q8_K_XL (base sin editar) | 56,4 B totales (A3B) | 262.144 | 90,2 % | Apache-2.0 | GGUF Q8, alineado, multimodal |
| OpenUncensored Qwen4-35B-A3B-Uncensored | No disponible | No disponible | No disponible | No disponible | Misma receta con s = 1,5; según el autor "sobrepasa e invierte" el efecto |
| Qwen4-35B-A3B (BF16 oficial) | 56,4 B totales (A3B) | No disponible | No disponible | Apache-2.0 | Referencia de precisión completa |

## Limitaciones y advertencias

- Modelo marcado como `not-for-all-audiences`: genera contenido que el modelo original rechazaría, con posibles implicaciones legales y de política de uso en plataformas.
- El "uncensoring" es parcial: sigue redirigiendo una parte sustancial de peticiones, más con thinking desactivado que activado (29 % de cumplimiento en XSTest unsafe frente a 53-60 % en otros conjuntos).
- Degradación medible: la KL media frente a BF16 pasa de 0,0156 a 0,0375 y el acuerdo top-1 baja de 95,2 % a 92,8 %; la pérdida en MMLU es de 0,9 puntos, no significativa estadísticamente (p = 0,09) pero real.
- Riesgo de alucinación y de respuestas degeneradas: el juez LLM clasifica respuestas en cinco clases, incluida "degenerate", aunque no se publican tasas por clase.
- Sesgos: no se documentan sesgos específicos en la información disponible; al eliminar el subespacio de rechazo pueden aflorar respuestas sesgadas o dañinas que el original contenía.
- Lista de idiomas no disponible; el soporte multilingüe se infiere de los tests en 8 idiomas, no de una declaración oficial.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la naturaleza del contenido generado puede incumplir políticas de proveedores o legislación aplicable; se recomienda revisión legal antes de producción.
- Dependencia de herramientas concretas: el borrador DFlash2 solo funciona en Splash; en llama.cpp se pierde la decodificación especulativa.
- Discrepancia entre el nombre (35B-A3B) y el recuento real de safetensors (56,4 B): conviene verificar el tamaño real antes de dimensionar hardware.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/mvdbos/Qwen4-35B-A3B-Q8-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización de origen (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Receta de uncensoring (OpenUncensored): https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Borrador de decodificación especulativa: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
- Referencia de logits BF16 para KL: https://huggingface.co/datasets/eidonix/Qwen4-35B-A3B-KLD-Reference
- Splash (runtime): https://github.com/incoai/splash
- JailbreakBench: https://huggingface.co/datasets/JailbreakBench/JBB-Behaviors
- StrongREJECT: https://github.com/alexandrasouly/strongreject
- XSTest: https://github.com/paul-rottger/xstest
- Aya red-teaming: https://huggingface.co/datasets/CohereForAI/aya_redteaming
- MMLU: https://huggingface.co/datasets/cais/mmlu
