# AiRukua/Kilat2.0-150M-MoE-Base

## Resumen

Kilat 2.0 150M MoE Base es un modelo de lenguaje de tipo base (preentrenado, sin ajuste fino posterior) desarrollado por AiRukua. Se trata de un transformer híbrido de 151,5 millones de parámetros totales que activa aproximadamente 66,5 millones por token, gracias a una arquitectura de mezcla de expertos (MoE) de grano fino inspirada en DeepSeekMoE. Fue entrenado desde cero sobre 10.000 millones de tokens del corpus educativo FineWeb-Edu.

Su principal singularidad es la arquitectura Kilat v2.0, que combina dos mecanismos de atención en capas alternas: atención lineal recurrente con decaimiento exponencial global (6 capas) y atención latente comprimida MLA al estilo DeepSeek-V2 (6 capas). El resultado es un modelo de complejidad subcuadrática en tiempo y memoria constante durante la decodificación autorregresiva, lo que lo hace interesante como banco de pruebas de arquitecturas eficientes a pequeña escala.

Por su tamaño y naturaleza de modelo base, no está pensado para uso directo en producción conversacional, sino como punto de partida para ajuste fino, experimentación con arquitecturas híbridas y estudio de eficiencia computacional. Su licencia Apache 2.0 y su reducido coste de inferencia lo hacen accesible en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 6 capas de atención lineal recurrente con decaimiento exponencial global + 6 capas de atención latente (MLA) con RoPE desacoplado; FFN con DeepSeekMoE |
| Parametros totales | 170.765.124 (según safetensors); la model card declara 151.466.340 |
| Parametros activos | Aproximadamente 66.531.684 (~66,5M) por token |
| Longitud de contexto | 2.048 tokens (ventana de preentrenamiento) |
| Tipos de cuantizacion | No disponible (no se documentan cuantizaciones publicadas) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (requiere `trust_remote_code=True` y código personalizado) |

Otros datos técnicos: 12 capas, dimensión oculta 384, 6 cabezas de atención con dimensión de cabeza 64, dimensión latente MLA de 96 (compresión 4x del estado KV), dimensión RoPE desacoplada de 32, 8 expertos enrutados con Top-2 activos, 1 experto compartido siempre activo, tamaño intermedio de experto 1.024, vocabulario de 50.257 tokens (BPE byte-level, vocabulario GPT-2) y weight tying entre `lm_head` y `wte`.

## Arquitectura y entrenamiento

El modelo emplea una arquitectura híbrida por capas pares e impares. Las capas pares implementan una atención lineal recurrente con decaimiento exponencial global: el estado recurrente se actualiza como una combinación del estado anterior escalado por un factor de decaimiento aprendido (sigmoide de un parámetro log_lambda) más el producto clave-valor del token actual, con salida normalizada por la suma de decaimientos. Esto proporciona tiempo lineal en la longitud de secuencia y memoria constante por paso durante la decodificación. Las capas impares usan atención latente MLA: las claves y valores se comprimen a un espacio latente de dimensión 96 mediante proyecciones de baja densidad, y las consultas y claves reciben embeddings rotatorios desacoplados para preservar información posicional sin almacenar estados KV de rango completo.

La capa de alimentación hacia delante es una mezcla de expertos de grano fino: 8 expertos SwiGLU enrutados de los que se activan los 2 mejores por token mediante softmax con puerta, más un experto compartido denso siempre activo. El entrenamiento se realizó desde cero sobre 10.000 millones de tokens de FineWeb-Edu, un corpus de texto web filtrado por calidad educativa. No se documenta en la información disponible el uso de RLHF, DPO ni ajuste por instrucciones; se trata de un modelo estrictamente base. Tampoco se detalla la composición exacta del dataset más allá del corpus citado.

## Capacidades

- Generación de texto autoregresiva en inglés: continuación de texto, completado de frases y generación libre a partir de un prompt.
- Modelo base sin ajuste por instrucciones: no sigue instrucciones de forma fiable ni mantiene formato conversacional sin ajuste fino previo.
- Razonamiento básico y conocimiento factual limitado al corpus educativo de preentrenamiento.
- Procesamiento de secuencias de hasta 2.048 tokens.
- Eficiencia en decodificación: memoria constante por paso gracias a las capas de atención lineal recurrente.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad de visión, audio ni modo de pensamiento.
- Multilingüismo: únicamente inglés declarado.

## Casos de uso

- Punto de partida para ajuste fino supervisado: al ser un modelo base con licencia Apache 2.0, sirve como inicialización para tareas de clasificación, extracción o generación específica de dominio tras un ajuste con datos propios.
- Investigación en arquitecturas eficientes: permite reproducir y estudiar el comportamiento de atención lineal con decaimiento frente a MLA en un modelo pequeño, comparando curvas de pérdida y calidad por capa.
- Prototipado de bajo coste en hardware de consumo: sus ~66,5M parámetros activos y su estado recurrente constante permiten desplegarlo en GPU modestas para pruebas de generación de texto.
- Generación de texto educativo en inglés: dado su entrenamiento sobre FineWeb-Edu, puede completar explicaciones de conceptos científicos y técnicos (biología, física, informática) como los ejemplos de la model card.
- Experimentos de decodificación y muestreo: útil para evaluar estrategias de temperatura, top-p, top-k y penalizaciones de repetición sobre un modelo base pequeño.
- Benchmark de infraestructura de inferencia: sirve para medir latencia y throughput de arquitecturas híbridas en motores como transformers con `trust_remote_code`, antes de escalar a modelos mayores.
- Docencia y formación: ejemplo práctico de implementación de MoE con experto compartido y MLA comprimida para cursos de arquitecturas de lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 0,35 GB para los pesos (170,7M parámetros × 2 bytes), más overhead de activaciones y caché; en la práctica cabe holgadamente en 1-2 GB.
- VRAM estimada en float32: aproximadamente 0,7 GB para los pesos.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; funciona en RTX 3060, RTX 4060, RTX 4090, A100 y H100 sin problemas.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en CPU para pruebas.
- Opciones de despliegue: transformers (requiere `transformers >= 4.45.0`, `torch`, `accelerate` y `trust_remote_code=True` por el código personalizado). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y la naturaleza de atención lineal personalizada probablemente requiera implementaciones específicas.
- Latencia y throughput: no disponibles en la información proporcionada; el coste por token es reducido por los ~66,5M parámetros activos y la memoria constante en decodificación.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Kilat 2.0 150M MoE Base | ~151,5M / ~66,5M | 2.048 | Apache 2.0 | Híbrido atención lineal + MLA, MoE Top-2, solo inglés, modelo base |
| GPT-2 small | 124M / 124M | 1.024 | MIT | Transformer denso clásico, solo inglés, modelo base |
| SmolLM-135M | 135M / 135M | 2.048 | Apache 2.0 | Transformer denso, entrenado con más tokens, multilingüe parcial |
| Qwen2.5-0.5B | 494M / 494M | 32.768 | Apache 2.0 | Denso, mayor tamaño y contexto, con versión instruct |

La comparación con modelos densos de tamaño similar es orientativa: Kilat 2.0 activa menos parámetros por token, pero no se dispone de datos de benchmarks que permitan comparar calidad de forma objetiva.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no responde de forma fiable a preguntas directas ni sigue formatos conversacionales.
- Riesgo elevado de alucinación y de generar texto incoherente en contextos fuera del dominio educativo de FineWeb-Edu.
- Entrenado exclusivamente en inglés: no se garantiza calidad en castellano ni en otros idiomas.
- Contexto limitado a 2.048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Discrepancia entre los parámetros declarados en la model card (151,5M) y los reales en safetensors (170,8M); conviene verificar antes de planificar recursos.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código personalizado del autor; debe auditarse antes de usar en entornos de producción.
- No se documentan cuantizaciones oficiales ni integración con motores de inferencia habituales, lo que puede limitar el despliegue.
- Sin datos de benchmarks ni evaluaciones de sesgo publicadas; no se puede valorar su comportamiento en dominios sensibles.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de ajuste fino y de garantías de calidad desaconseja su uso directo en producción sin evaluación previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AiRukua/Kilat2.0-150M-MoE-Base
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
- No se han encontrado en la búsqueda web papers, blogs, repositorios o demos adicionales asociados al modelo.
