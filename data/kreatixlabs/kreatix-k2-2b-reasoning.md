# KreatixLabs/Kreatix-K2-2B-Reasoning

## Resumen

Kreatix K2 2B Reasoning es un checkpoint de investigación publicado por KreatixLabs que consiste en la ampliación por escalado de profundidad y anchura del modelo Kreatix K2 450M Reasoning. La operación se realiza mediante una técnica de cirugía funcional exacta (clonación de capas inicializadas en la identidad y duplicación de matrices con factores 0.5), de modo que en el momento de la inicialización el modelo de 2B reproduce las salidas del modelo de 450M hasta el orden de reducción en coma flotante (~1e-5 en logits fp32). No se ha realizado entrenamiento adicional sobre esta versión.

El modelo emplea una arquitectura híbrida propietaria denominada K2, que combina capas de atención con Gated DeltaNet de estado fijo y un esquema NoPE (sin codificación posicional explícita), lo que permite extrapolación natural de contexto. Incorpora además una torre de visión de aproximadamente 230M de parámetros, lo que lo convierte en un modelo image-text-to-text con capacidad multimodal.

Su relevancia es fundamentalmente metodológica: demuestra que es posible escalar un modelo pequeño a uno cuatro veces mayor preservando exactamente la función original, dejando parámetros "dormidos" (~218M en el LM y ~22M en el ViT) listos para ser activados mediante fine-tuning. No obstante, el propio autor lo posiciona como un checkpoint de investigación para entrenamiento continuado, no como un asistente conversacional listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | K2 híbrida: Gated DeltaNet de estado fijo + atención, NoPE, sin sesgo posicional; torre ViT multimodal |
| Parametros totales | 2.284.122.848 |
| Parametros activos | no disponible (no es MoE; ~218M dormidos en LM y ~22M en ViT) |
| Longitud de contexto | 1.048.576 tokens (`max_seq_len`), con escalado logN de query a partir de ~8k (`attn_logn_base=8192`) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan recetas de cuantización) |
| Idiomas soportados | en, fi |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 9,1 GB) |

## Arquitectura y entrenamiento

La arquitectura K2 parte del modelo de 450M y se escala mediante una receta de cirugía funcional exacta. La profundidad pasa de 24 a 40 capas: las 24 originales se conservan en su orden exacto y se insertan 16 clones inicializados en la identidad con patrón `DDDA` repetido 10 veces, que actúan como no-ops exactos en la inicialización. La anchura oculta se duplica de 1024 a 2048 duplicando columnas de entrada a 0.5 y filas de salida, manteniendo la equivalencia `rms(dup(x)) == rms(x)` para RMSNorm. La MLP SwiGLU crece de 2816 a 5632 duplicando cada neurona con las columnas de `mlp.down` a 0.5. La cabeza de salida se desata (`lm_head = 0.5 * dup(embed cols)`), siguiendo el patrón de la familia para modelos de 2B o más.

La torre de visión se amplía de 512 a 1024 dimensiones ocultas, de 8 a 16 cabezas (manteniendo head_dim 64 para no alterar la rejilla rotatoria 2D), MLP de 1408 a 2816 y profundidad de 8 a 16 con clones identidad, resultando en un ViT de ~230M de parámetros. El modelo incorpora un system prompt de identidad integrado (`kreatix/identity.py`) que se aplica a cada chat salvo que el llamante proporcione el suyo. No se ha realizado entrenamiento posterior a la inicialización: los parámetros añadidos están dormidos y el modelo reproduce el comportamiento del 450M.

## Capacidades

- Generación de texto en inglés y finés con el conocimiento heredado del modelo de 450M.
- Procesamiento de imagen y texto (pipeline image-text-to-text) gracias a la torre ViT ampliada.
- Razonamiento de tipo chain-of-thought heredado del linaje K2 Reasoning del modelo base.
- Contexto largo nominal de hasta 1.048.576 tokens con extrapolación vía Gated DeltaNet de estado fijo y escalado logN de query.
- Identidad Kreatix integrada mediante system prompt por defecto en inglés y finés.
- Capacidad latente de razonamiento y matemáticas que solo se activará tras el fine-tuning de los parámetros dormidos; en el estado actual es la del modelo de 450M (débil e inconsistente).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la información proporcionada.

## Casos de uso

- Investigación en escalado de modelos: sirve como banco de pruebas para estudiar cómo se activan parámetros dormidos tras la clonación de capas y la duplicación de matrices, comparando el comportamiento antes y después del fine-tuning con los logs públicos del run T4.
- Fine-tuning supervisado de razonamiento: al ser un checkpoint pre-entrenado con función preservada, es un punto de partida directo para SFT y DPO con datasets de razonamiento, aprovechando los ~218M de parámetros latentes del LM.
- Entrenamiento de contexto largo: el diseño NoPE + Gated DeltaNet y el `max_seq_len` de 1.048.576 lo hacen adecuado para experimentos de extensión de ventana con escalado logN, midiendo degradación por tramos.
- Investigación multimodal: la torre ViT de ~230M con clones identidad permite estudiar la transferencia de capacidades visión-lenguaje tras el fine-tuning, partiendo de una función exacta verificada en texto e imagen.
- Reproducibilidad y auditoría de recetas de escalado: útil para validar la equivalencia numérica (~1e-5 en logits fp32) entre el modelo pequeño y el grande en distintas plataformas y precisiones.
- Desarrollo de modelos pequeños para entornos restringidos: el linaje de 450M y 2B apunta a despliegues en CPU o GPUs de gama baja una vez entrenado, con una referencia de ~5 tok/s de prefill y ~0,6 tok/s de decode en CPU fp32 con 8 hilos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repo de safetensors ocupa 9,1 GB, lo que sugiere pesos en fp32 (2,28B parámetros × 4 bytes ≈ 9,1 GB). En bf16 serían ~4,6 GB y en int8 ~2,3 GB, aunque no se documentan recetas de cuantización.
- GPU recomendadas: el autor menciona las B300 como runtime objetivo del entrenador K2; no se especifican GPUs de inferencia recomendadas.
- GPU de consumo: no confirmado. Por tamaño, un modelo de 2,28B en bf16 (~4,6 GB) cabría en GPUs de consumo con 8 GB o más, pero no hay validación publicada.
- Opciones de despliegue: el autor proporciona `scripts/generate.py` con `--device cpu`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y la librería propietaria `k2` sugiere que no hay soporte estándar en esos motores.
- Latencia y throughput: referencia del autor en CPU fp32 con 8 hilos, ~5 tok/s de prefill y ~0,6 tok/s de decode. El serving en GPU es el runtime previsto, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Estado |
|---|---|---|---|---|---|
| Kreatix K2 2B Reasoning | 2,28B | 1.048.576 | Sí (ViT ~230M) | Apache 2.0 | Checkpoint de investigación sin entrenar tras el escalado |
| Kreatix K2 450M Reasoning (base) | ~450M | no disponible | no disponible | Apache 2.0 | Modelo base del que hereda el comportamiento |
| Kreatix K2 750M | no disponible | no disponible | no disponible | no disponible | Mencionado como referencia de equivalencia en la model card |

No se dispone de datos de benchmarks ni de comparativas con modelos de terceros en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint de investigación sin entrenamiento posterior al escalado: hereda íntegramente las limitaciones del 450M, incluyendo errores factuales, bucles de repetición, seguimiento de instrucciones débil y aritmética poco fiable.
- No debe tratarse como asistente conversacional en producción; el propio autor lo desaconseja explícitamente.
- Los ~218M de parámetros dormidos del LM y ~22M del ViT no aportan capacidad hasta que se entrenen; el rendimiento efectivo es el del modelo de 450M.
- Idiomas limitados a inglés y finés; no hay soporte documentado de castellano ni de otros idiomas.
- La ventana de 1.048.576 tokens es nominal y no está validada empíricamente más allá de la extrapolación teórica del diseño NoPE + Gated DeltaNet.
- Riesgo de alucinación elevado por el estado de entrenamiento y el tamaño efectivo del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero el estado del checkpoint hace inviable su uso comercial directo sin un fine-tuning previo.
- No se documentan sesgos específicos ni evaluaciones de seguridad.
- La librería `k2` es propietaria y no se indica compatibilidad con motores de inferencia estándar, lo que puede complicar el despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KreatixLabs/Kreatix-K2-2B-Reasoning
- Modelo base: https://huggingface.co/KreatixLabs/Kreatix-K2-450M-Reasoning
- Run de fine-tuning T4: https://huggingface.co/KreatixLabs/Kreatix-K2-2B-T4-run
- Sección de limitaciones del modelo base: https://huggingface.co/KreatixLabs/Kreatix-K2-450M-Reasoning#limitations
- Paper, blog, repositorio o demo adicionales: no disponible en la información proporcionada.
