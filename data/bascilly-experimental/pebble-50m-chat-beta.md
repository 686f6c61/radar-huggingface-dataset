# bascilly-experimental/Pebble-50M-Chat-beta

## Resumen

Pebble-50M-Chat-beta es la versión ajustada para conversación de Pebble-50M-beta, un modelo de lenguaje experimental de aproximadamente 50 millones de parámetros desarrollado por el usuario bascilly-experimental. El objetivo declarado del proyecto es probar cómo se comporta una arquitectura Pebble de mayor tamaño con un vocabulario de 16.384 tokens y una ventana de contexto de 16.384 tokens, sensiblemente superior a la de variantes anteriores de la familia.

El modelo emplea una arquitectura híbrida que combina bloques Mamba2 con bloques de atención Transformer en un patrón repetitivo de 3:1 (tres bloques Mamba2 por cada bloque de atención), con 8 capas totales (6 Mamba2 y 2 de atención), dimensión oculta de 768 y 16.384 tokens de vocabulario BPE a nivel de byte. Fue preentrenado con unos 25.000 millones de tokens y posteriormente ajustado con aproximadamente 250 millones de tokens del dataset Smol-SmolTalk para mejorar el seguimiento de instrucciones y la conversación.

Es relevante ahora como pieza de investigación sobre arquitecturas híbridas eficientes a pequeña escala: el autor reconoce abiertamente que el modelo base rindió por debajo de Pebble-25M e incluso de Pebble-10M en algunas evaluaciones, y que los registros de benchmarks originales se perdieron. Se trata, por tanto, de un artefacto beta orientado a experimentación, no a producción. No requiere la librería mamba-ssm y está pensado para ejecutarse con implementaciones de inferencia estándar basadas en PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba2 / Transformer (patrón 3 bloques Mamba2 : 1 bloque de atención) |
| Parametros totales | 49.334.448 (~50M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no documenta cuantizaciones específicas) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers, custom_code) |

Datos adicionales: dimensión oculta 768, 8 capas (6 Mamba2, 2 de atención), vocabulario de 16.384 tokens (BPE a nivel de byte personalizado), tamaño del repositorio 0,1 GB, optimizador Muon (pesos ocultos 2D) + AdamW (embeddings, normas y escalares), precisión fp32 en pesos maestros con autocast bf16.

## Arquitectura y entrenamiento

La arquitectura es un transformer híbrido en el que la mayor parte de las capas son bloques Mamba2 (modelo de espacio de estados) y solo dos de las ocho capas usan atención. El patrón de repetición es de tres bloques Mamba2 seguidos de uno de atención, lo que reduce el coste cuadrático de la atención a costa de mantener dos capas de atención que aportan capacidad de recuperación exacta sobre el contexto. El vocabulario de 16.384 tokens con BPE a nivel de byte es inusualmente grande para un modelo de este tamaño, lo que el autor justifica como parte del experimento.

El preentrenamiento usó unos 25.000 millones de tokens con la siguiente composición: FineWeb-Edu (7,5 mil millones, 30%), DCLM (5 mil millones, 20%), Cosmopedia-v2 (3,75 mil millones, 15%), FineMath-4+ (3,75 mil millones, 15%), FinePhrase (3 mil millones, 12%) y NPset (2 mil millones, 8%). El ajuste conversacional se hizo con aproximadamente 250 millones de tokens de Smol-SmolTalk. No se documenta el uso de RLHF ni DPO; el ajuste se describe únicamente como fine-tuning supervisado sobre datos conversacionales. El autor no menciona innovaciones adicionales como decodificación especulativa o atención lineal más allá del propio diseño híbrido Mamba2/atención.

## Capacidades

- Generación de texto y conversación multi-turno en inglés, tras el ajuste sobre Smol-SmolTalk.
- Seguimiento de instrucciones básico, mejorado respecto al modelo base según el autor.
- Manejo de contexto de hasta 16.384 tokens, adecuado para conversaciones y documentos de longitud media.
- Capacidad matemática potencial derivada de la inclusión de FineMath-4+ en el preentrenamiento, aunque sin benchmarks publicados que la cuantifiquen.
- Inferencia sin dependencia de la librería mamba-ssm: funciona con implementaciones estándar de PyTorch.
- Ejecución posible en GPU CUDA, GPU AMD, GPU Intel y CPU, según el framework y la aceleración disponible.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Experimentación con arquitecturas híbridas Mamba2/Transformer: el modelo sirve como banco de pruebas a pequeña escala para estudiar el equilibrio entre bloques SSM y de atención en un contexto de 16.384 tokens, con un coste de cómputo muy bajo.
- Investigación sobre tokenizadores de vocabulario grande en modelos pequeños: permite analizar el efecto de un vocabulario de 16.384 tokens en un modelo de 50M de parámetros, un régimen poco habitual.
- Prototipado de chatbots en inglés en entornos con recursos mínimos: al ocupar 0,1 GB en safetensors, cabe en cualquier máquina y permite iterar sobre prompts y flujos conversacionales sin infraestructura dedicada.
- Docencia y aprendizaje: útil para demostrar el ajuste supervisado de un modelo conversacional pequeño, comparar el comportamiento base frente al ajustado y estudiar el efecto del fine-tuning en modelos de menos de 100M de parámetros.
- Pruebas de pipelines de inferencia en CPU y GPU de gama baja: sirve para validar integraciones con frameworks de PyTorch en hardware heterogéneo (CUDA, AMD, Intel, CPU) antes de escalar a modelos mayores.
- Evaluación de metodologías de entrenamiento: el uso combinado de Muon y AdamW y de pesos maestros en fp32 con autocast bf16 puede reproducirse y compararse en este modelo como caso de estudio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica que los registros originales de evaluación del modelo base se perdieron y que el modelo conversacional no debería compararse directamente con el base sin tener en cuenta el efecto del fine-tuning.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp16/bf16 (los pesos ocupan unos 0,1 GB); en fp32, alrededor de 0,2 GB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con soporte PyTorch, incluidas RTX 4090, RTX 3060, GPUs integradas y aceleradores AMD e Intel; también funciona en CPU.
- Cabe en GPU consumer: sí, en todas las GPU consumer actuales e incluso en sistemas sin GPU dedicada.
- Opciones de despliegue: transformers con PyTorch (soporte custom_code); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y la arquitectura híbrida Mamba2 puede requerir soporte específico en algunos frameworks.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Arquitectura | Licencia | Notas |
|---|---|---|---|---|---|
| Pebble-50M-Chat-beta | ~49,3M | 16.384 | Híbrida Mamba2/Transformer | Apache 2.0 | Beta experimental; sin benchmarks publicados |
| Pebble-25M (familia Pebble) | ~25M | no disponible | Híbrida Mamba2/Transformer | no disponible | Según el autor, superó al modelo base de 50M en algunas evaluaciones |
| Pebble-10M (familia Pebble) | ~10M | no disponible | Híbrida Mamba2/Transformer | no disponible | Según el autor, superó al modelo base de 50M en algunas evaluaciones |
| SmolLM-135M | 135M | 2.048 | Transformer denso | Apache 2.0 | Alternativa pequeña de referencia, con benchmarks públicos; contexto menor |

La comparación con modelos de la misma categoría fuera de la familia Pebble no está disponible en la información proporcionada; los datos de Pebble-25M y Pebble-10M proceden únicamente de la afirmación cualitativa del autor.

## Limitaciones y advertencias

- Modelo beta/experimental: el propio autor lo describe como destinado a investigación y experimentación, no a producción.
- El modelo base rindió por debajo de Pebble-25M e incluso de Pebble-10M en algunas evaluaciones, lo que sugiere un rendimiento limitado que el fine-tuning conversacional no corrige necesariamente.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad, y los registros de evaluación del base se perdieron.
- Solo inglés: no hay soporte documentado de otros idiomas, incluido el castellano.
- Riesgo de alucinación elevado por el tamaño reducido (50M de parámetros) y por el volumen limitado de datos de ajuste (250M de tokens).
- Sesgos desconocidos: no se documenta ninguna evaluación de sesgos ni de seguridad.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el estado experimental del modelo desaconseja su uso en aplicaciones reales sin validación adicional.
- Requiere custom_code de transformers: la carga del modelo depende de código personalizado del repositorio, lo que implica revisar y confiar en dicho código.
- Compatibilidad de despliegue limitada: no se documenta soporte en frameworks de inferencia de alto rendimiento como vLLM o llama.cpp.

## Enlaces

- Hugging Face: https://huggingface.co/bascilly-experimental/Pebble-50M-Chat-beta
