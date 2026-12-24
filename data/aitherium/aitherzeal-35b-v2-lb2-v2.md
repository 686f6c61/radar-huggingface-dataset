# Aitherium/AitherZeal-35B-v2-LB2-v2

## Resumen

AitherZeal-35B-v2-LB2-v2 es una cuantización sub-1-bit de un modelo de mezcla de expertos (MoE) de 35.000 millones de parámetros desarrollado por Aitherium a partir de Qwen/Qwen4-35B-A3B (licencia Apache-2.0). Su propósito no es ofrecer la máxima fidelidad numérica, sino comprimir el modelo hasta 5,207 GiB (5.591.492.480 bytes) con un formato propio denominado LB2 v2 (TYPE_LB2_BIN, tipo GGUF 150) a 0,787 bits por parámetro, de modo que pueda ejecutarse íntegramente dentro de una pestaña de un navegador de escritorio mediante WebGPU.

La propuesta es una arquitectura MoE con 40 capas y 256 expertos por capa, de los cuales 32,21 mil millones de parámetros corresponden a pesos de expertos enrutados (2,950 GiB en el fichero). El checkpoint está pensado para streaming por rangos de bytes desde Cloudflare R2 y para la emisión per-layer de embeddings (PLE) desde el servicio ple.a30.services, lo que reduce el tráfico de red a unos 1.408 bytes por token. El autor reporta 20,88 tokens por segundo con PLE en caché sobre una GPU de portátil de 12 GB y entre 3,31 y 4,03 tokens por segundo con PLE servido por WAN.

Es relevante porque explora un punto extremo del espacio de cuantización (por debajo de 1 bit por parámetro) aplicado a un MoE que, en otras versiones de la familia, ocupa 8,81 GiB. Aitherium advierte explícitamente en la model card de que esta edición está especializada para navegador y que, para inferencia local en GPU de 12 a 32 GB, debe usarse la variante AitherZeal-35B-Orchestrator-v2-PTQ1_0-MoTE, que según ellos obtiene 20,7 puntos más de precisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) de 40 capas × 256 expertos, derivada de Qwen/Qwen4-35B-A3B |
| Parametros totales | 35B (metadatos del Hub: 5.992.756.352 parámetros de pesos completos; 32,21B en pesos de expertos enrutados) |
| Parametros activos | no disponible (el modelo base es A3B; el número exacto de activos en este checkpoint no se indica) |
| Longitud de contexto | no disponible para este checkpoint (la variante Orchestrator de la misma familia declara 1M) |
| Tipos de cuantizacion | LB2 v2 sub-1-bit (TYPE_LB2_BIN, GGUF tipo 150), 0,787 bpp global, 0,7866 bpp en expertos enrutados, mixta de rango variable ponderada por importancia |
| Idiomas soportados | en |
| Licencia | other (orrl-1.0) |
| Formato de pesos | GGUF, con streaming por rangos de bytes y PLE per-layer; librería gguf |

## Arquitectura y entrenamiento

El checkpoint es una cuantización del modelo base Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos con 40 capas y 256 expertos por capa, cuya rama de expertos enrutados acumula 32,21 mil millones de parámetros. Aitherium aplica una cuantización «clean-room» de rango mixto ponderada por importancia, con un tipo propio de tensor (TYPE_LB2_BIN, código 150 en GGUF) que comprime los 32,21B de pesos de expertos en 2,950 GiB, alcanzando 0,787 bits por parámetro en la media y 0,7866 pesos por parámetro en los expertos. El repositorio completo ocupa 5,6 GB, y el autor indica 5.207 GiB (5.591.492.480 bytes) de carga en el formato principal.

No se detalla en la información disponible el corpus de entrenamiento del modelo base (tokens, composición del dataset, uso de RLHF o DPO) ni si esta cuantización se apoya en un proceso de quantization-aware training distinto del etiquetado «qat» que aparece en las etiquetas del Hub. Sí se describe el mecanismo de ejecución: enrutamiento de pesos por rangos de bytes servidos desde Cloudflare R2, junto con streaming de embeddings per-layer (PLE) a razón de aproximadamente 1.408 bytes por token, emitiéndose cada capa a medida que se necesita. El autor declara una paridad exacta de 44/44 tokens en decodificación voraz (greedy) frente al runtime nativo CUDA awzeal-core v1.5.0+, lo que sugiere que la cuantización se calibra para reproducir las trayectorias de inferencia del runtime de referencia.

## Capacidades

- Generación de texto conversacional en inglés, con pipeline declarado text-generation.
- Ejecución de un MoE de 35B en entornos restringidos: inferencia dentro de una pestaña de navegador Chromium con WebGPU, con GPU de portátil de 12 GB.
- Streaming de estado y de pesos: carga parcial por rangos de bytes desde almacenamiento remoto (Cloudflare R2) y emisión per-layer de embeddings (PLE), lo que permite usar el modelo sin descargar el 100 % de los pesos en disco.
- Paridad de tokens documentada con el runtime nativo CUDA awzeal-core v1.5.0+ en decodificación greedy (44/44).
- Compatibilidad declarada con endpoints de inferencia (etiqueta endpoints_compatible).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible para este checkpoint.
- Visión, audio o modo "thinking": no disponible para este checkpoint (la variante Orchestrator de la familia declara visión y MTP).

## Casos de uso

- Demos de IA generativa en el navegador: es el caso de uso declarado. Un MoE de 35B puede cargarse y ejecutarse en una pestaña de Chromium con WebGPU sobre una GPU de portátil de 12 GB, a unos 20,88 tok/s con PLE en caché, sin instalar Python ni PyTorch en la máquina del usuario.
- Evaluación rápida de modelos MoE grandes en portátiles de poca VRAM: engineers que quieren medir comportamiento de un 35B sin disponer de 16-32 GB de VRAM pueden usar esta edición, aunque el autor recomienda la variante PTQ1_0-MoTE para uso local de producción.
- Despliegue con huella de disco mínima: el repositorio ocupa 5,6 GB y el fichero principal 5,207 GiB, por lo que encaja en contenedores, imágenes de Docker o entornos edge con almacenamiento limitado donde un 35B en formatos GPFQ o GGUF estándar no cabría.
- Streaming de pesos sobre red de área amplia: el diseño por rangos de bytes y PLE permite servir el modelo desde un bucket remoto a clientes con disco reducido, a costa de latencia; el autor reporta 3,31-4,03 tok/s con PLE servido por WAN.
- Inferencia de bajo coste con presupuesto de memoria en cliente: útil en aplicaciones de escaparate o demos públicas donde el coste de GPU por usuario es cero y el modelo residen en el navegador del visitante.
- Conmutación de versiones en una misma pipeline: al compartir base Qwen4-35B-A3B con el resto de la familia AitherZeal, permite comparar trayectorias de inferencia (paridad greedy frente a awzeal-core) entre cuantizaciones de la misma estirpe.
- Experimentación en investigación sobre cuantización sub-1-bit: el checkpoint expone un tipo de tensor propio (150) con rango mixto ponderado por importancia e imatrix, interesante para quien estudie límites de compresión en MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta métricas de ejecución (20,88 tok/s con PLE en caché y 3,31-4,03 tok/s con PLE por WAN; paridad 44/44 de tokens greedy frente a awzeal-core v1.5.0+). Como referencia indirecta, el autor indica que la variante AitherZeal-35B-v2-128E obtiene un 66,7 % en AitherBench y que la Orchestrator-v2-PTQ1_0-MoTE logra 73,8 % / 0,8735 con k=16, describiendo esta versión sub-1-bit como unos 13,6 puntos por debajo de la variante 128E, pero no se reporta una puntuación propia de este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: 5,207 GiB (5.591.492.480 bytes) de carga, alcanzando el hito de 5,21 GiB en WebGPU; el autor la prueba en una GPU de portátil de 12 GB.
- GPU recomendadas: no se enumeran modelos concretos; se menciona una GPU de portátil de 12 GB como objetivo principal. Para 12-32 GB el autor recomienda en su lugar AitherZeal-35B-Orchestrator-v2-PTQ1_0-MoTE (8,81 GiB).
- Cabe en GPU de consumo: sí, según el autor, en tarjetas de 12 GB o superiores, siempre que soporten WebGPU en un navegador Chromium.
- Opciones de despliegue: navegador Chromium con WebGPU; runtime awzeal-core v1.5.0+ (CUDA); streaming de pesos desde Cloudflare R2 y PLE desde ple.a30.services. Compatibilidad con vLLM, llama.cpp, Ollama o TGI no está confirmada en la información disponible, y el autor advierte que, para llama.cpp estándar / ocak sobre Mistral 5, debe recurrirse a MXFP4 o IQ2_M.
- Latencia y throughput: 20,88 tok/s en decodificación con PLE en caché sobre GPU de portátil de 12 GB; 3,31-4,03 tok/s con PLE servido por WAN. Latencia de primer token (TTFT) no disponible para esta variante.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento declarado | Footprint | Licencia y disponibilidad |
|---|---|---|---|---|---|
| AitherZeal-35B-v2-LB2-v2 (este) | 35B MoE, 0,787 bpp | no disponible | 20,88 tok/s en navegador WebGPU (12 GB) | 5,207 GiB | orrl-1.0, Hub + navegador vía streaming |
| AitherZeal-35B-v2-128E | 35B MoE | no disponible | 66,7 % AitherBench | 5,49 GiB | disponibilidad vía GitHub releases + runtime propio |
| AitherZeal-35B-Orchestrator-v2-PTQ1_0-MoTE | 35B MoE, 128E | 1M | 73,8 % / 0,8735 con k=16; 148-179 tok/s en RTX 5090 | 8,81 GiB (variante laptop 5,49 GiB) | licencia no detallada; disponible en Hub |
| Qwen/Qwen4-35B-A3B (base) | 35B MoE | no disponible | no disponible | no disponible | Apache-2.0, disponible en Hub |

## Limitaciones y advertencias

- Es una cuantización sub-1-bit (0,787 bpp): el propio autor cuantifica la pérdida de precisión frente a su variante 128E en una diferencia de unos 13,6 puntos en AitherBench, y frente a la Orchestrator PTQ1_0 en 20,7 puntos. No debe usarse para tareas donde la fidelidad numérica exacta sea crítica.
- La model card recomienda explícitamente no usarla en GPU local de 12-32 GB, sino la variante Orchestrator PTQ1_0-MoTE o la 128E.
- Idioma: la model card declara únicamente inglés («en»), sin evidencia de soporte multilingüe; el castellano no está cubierto oficialmente.
- Licencia ORRL-1.0 (etiquetada como «other»): las condiciones de uso comercial no están detalladas en la información disponible, por lo que hay que revisar el fichero LICENSE antes de producción.
- Requiere infraestructura asociada: el rendimiento de 20,88 tok/s depende de streaming desde Cloudflare R2 y del servicio ple.a30.services; con PLE por WAN el throughput baja a 3,31-4,03 tok/s.
- Dependencia de runtime propio: la ejecución en navegador y la paridad de tokens citada se apoyan en awzeal-core (v1.5.0+) y en el tipo de tensor 150; el soporte en herramientas estándar (llama.cpp, vLLM) no está confirmado.
- Riesgo de alucinación: no cuantificado en la información disponible, y la degradación por cuantización extrema puede amplificarlo.
- Contexto: pese a que la variante Orchestrator declara 1M, este checkpoint no publica longitud de contexto propia; no debe asumirse.
- Sesgos del modelo base: no documentados en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aitherium/AitherZeal-35B-v2-LB2-v2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante recomendada para GPU local (12-32 GB): https://huggingface.co/Aitherium/AitherZeal-35B-Orchestrator-v2-PTQ1_0-MoTE
- Variante Engineer v1: https://huggingface.co/Aitherium/AitherZeal-35B-Engineer-v1-Mixed
- Variante 35B v2 128E (release GitHub): https://github.com/Aitherium/aitherkvcache/releases/tag/aitherzeal-35b-v2-128e-ptq1-mote
- Runtime awzeal-core: https://github.com/Aitherium/awzeal-core
- Servicio PLE: https://ple.a30.services
- Blog técnico de Aitherium: https://blog.aitherium.com/blog/sleep-wake-spine-consolidation-and-world-model-halting/
- Forja de modelos Aither: https://app.aitherium.com/forge/models
