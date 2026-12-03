# BranchingNLP/Grace-G1-1B-A0.6B-Instruct

## Resumen

Grace-G1-1B-A0.6B-Instruct es la variante ajustada por instrucciones del modelo Grace-G1-1B-A0.6B, desarrollado por BranchingNLP. Se trata de un modelo de lenguaje pequeño de tipo Mixture-of-Experts (MoE), bilingüe italiano-inglés, entrenado desde cero y orientado a conversación. Con 1.000 millones de parámetros totales y 585 millones activos por token (4 expertos, top-2), está pensado para entornos con recursos limitados sin renunciar a una arquitectura moderna.

La arquitectura combina capas de Gated DeltaNet con atención clásica en un patrón 3:1 (esquema GGGA), lo que reduce el coste de atención en secuencias largas. El entrenamiento sigue la metodología Branch-Train-MiX: se parte de una base densa (Grace-350M), se ramifica en cuatro copias especializadas por dominio (italiano, inglés, código y matemáticas) y posteriormente se combinan los FFN de cada rama como expertos, seguido de un ajuste supervisado para instrucciones.

Su relevancia actual reside en que demuestra que es posible construir un MoE bilingüe funcional con un presupuesto de cómputo reducido, publicando pesos, tokenizer y kernels (FlashGDN) bajo licencia Apache 2.0. Es un modelo de investigación, no un asistente de producción para datos factuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con Gated DeltaNet + atención, MoE en FFN (patrón GGGA, 24 capas) |
| Parametros totales | 1.000.108.464 (~1.00B) |
| Parametros activos | ~585M por token (4 expertos, router top-2) |
| Longitud de contexto | 16k tokens (RoPE θ = 500000) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Italiano (it), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea 24 capas con un patrón de 3 bloques Gated DeltaNet por cada bloque de atención (GGGA). La dimensión del modelo es 1024, con 16 cabezas de consulta y 4 de clave-valor (GQA) y RoPE con θ = 500000. El bloque Gated DeltaNet usa 12 cabezas con K = 64 y V = 128. La FFN contiene 4 expertos SwiGLU con dimensión interna 2816 y un router top-2. El vocabulario es de 32.768 tokens con un tokenizer bilingüe italiano-inglés. El entrenamiento del optimizador utiliza Muon.

El proceso de construcción sigue Branch-Train-MiX: (1) base densa Grace-350M (377M parámetros) con contexto extendido a 16k; (2) Branch-Train con 4 copias especializadas en italiano, inglés, código y matemáticas; (3) MiX, donde los FFN de cada rama se convierten en expertos y el resto de matrices se promedian, seguido de un ajuste breve de los routers con loss de balanceo y z-loss; (4) SFT con 57.792 ejemplos durante 2.0 épocas (3.612 pasos, lr 5e-05, máximo 1536 tokens), incluyendo conversaciones IT/EN, reescrituras y correcciones, ejemplos de identidad, matemáticas y código verificados por ejecución, problemas GSM en inglés y ejemplos de recuperación de contexto.

## Capacidades

- Generación de texto conversacional en italiano e inglés, con respuestas sintéticas y presentación de identidad.
- Memoria del contexto de la conversación (nombres, preguntas previas).
- Matemáticas básicas con pasos intermedios: fórmulas, áreas, porcentajes y problemas verbales pequeños.
- Generación de funciones cortas de código (no programas largos).
- Modo de razonamiento explícito: puede emitir `<|thinking|>...<|/thinking|>` antes de la respuesta.
- Plantilla de chat con tokens especiales `<|im_start|>`, `<|system|>`, `<|user|>`, `<|assistant|>`, `<|im_end|>`.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma nativa.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Asistente conversacional bilingüe IT/EN en local: el modelo mantiene el hilo de la conversación y recuerda nombres y preguntas previas, adecuado para prototipos de chat en entornos con poca VRAM.
- Tutor de matemáticas básicas: puede explicar el cálculo de áreas, porcentajes y problemas verbales paso a paso, útil en herramientas educativas donde el coste por inferencia debe ser mínimo.
- Autocompletado de funciones cortas en editores: genera fragmentos de código breves y puede integrarse en asistentes de IDE ligeros, aunque no se recomienda para programas extensos.
- Generación de respuestas sintéticas para clasificación o etiquetado: su tendencia a respuestas concisas lo hace apto para tareas de extracción y reformulación en pipelines de datos.
- Reescritura y corrección de textos en italiano o inglés: el SFT incluye ejemplos de reescritura y corrección, por lo que puede emplearse en herramientas de edición ligera.
- Investigación en arquitecturas híbridas y MoE: al publicar pesos, tokenizer y kernels FlashGDN, sirve como banco de pruebas para estudiar Gated DeltaNet y enrutamiento top-2 en modelos pequeños.
- Despliegue en dispositivos con recursos limitados: con 585M parámetros activos, es viable en GPUs de consumo para demos y experimentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con ~1.00B parámetros en safetensors, en fp16 requiere aproximadamente 2 GB de pesos, más overhead de activaciones y caché KV.
- GPU recomendadas: no especificadas por el autor; por tamaño, cabe en GPUs de consumo como RTX 3060/4060/4090.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 4 GB o más de VRAM en fp16; en cuantizaciones menores, aún menos.
- Opciones de despliegue: el autor proporciona `chat_grace.py` con `transformers` y `safetensors`; en GPU se recomiendan los kernels Triton de `flash-linear-attention` (fla) o los kernels CUDA de FlashGDN; en CPU o sin fla, se usa el GatedDeltaNet en PyTorch puro (`gdn_torch.py`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento comparables publicados en la informacion proporcionada. A continuación se comparan únicamente características estructurales con alternativas de tamaño similar.

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Idiomas |
|---|---|---|---|---|---|
| Grace-G1-1B-A0.6B-Instruct | 1.00B totales / 585M activos | 16k | Híbrido GDN + atención, MoE top-2 | Apache 2.0 | it, en |
| Modelos densos ~1B (p. ej. familia Llama 3.2 1B) | ~1.2B | no disponible en esta ficha | Transformer denso | licencia propia | multilingüe |
| Modelos MoE pequeños tipo Qwen1.5-MoE-A2.7B | ~14B totales / 2.7B activos | no disponible en esta ficha | Transformer MoE | licencia propia | multilingüe |

La comparación de rendimiento no está disponible; los datos de las alternativas deben verificarse en sus fichas oficiales.

## Limitaciones y advertencias

- Modelo de investigación pequeño: no debe usarse para información factual que requiera exactitud sin verificación; puede inventar fechas, nombres y números con seguridad.
- Cálculos con varias cifras: a veces falla el último dígito o trunca en lugar de redondear.
- Código: solo funciones cortas; no es fiable para programas largos.
- Idiomas limitados a italiano e inglés; no hay soporte declarado para castellano.
- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: explícitamente advertido por el autor.
- Licencia Apache 2.0: permite uso comercial, pero el autor desaconseja emplearlo en producción para datos críticos.
- No se documentan cuantizaciones oficiales ni soporte en frameworks de despliegue estándar (vLLM, llama.cpp, Ollama, TGI).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BranchingNLP/Grace-G1-1B-A0.6B-Instruct
- Modelo base: https://huggingface.co/BranchingNLP/Grace-G1-1B-A0.6B
- Organización BranchingNLP: https://huggingface.co/BranchingNLP
- Repositorio FlashGDN: https://github.com/BranchingNLP/FlashGDN
