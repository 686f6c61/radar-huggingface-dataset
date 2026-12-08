# AxiomicLabs/GPT-S3.1-3M

## Resumen

GPT-S3.1-3M es un modelo de lenguaje de 2.973.666 parámetros desarrollado por AxiomicLabs, un laboratorio que experimenta con arquitecturas híbridas de atención lineal. Se trata de la segunda iteración de la arquitectura GPT-S3, reentrenada desde cero sobre una nueva mezcla de datos de 26.000 millones de tokens manteniendo el mismo diseño: una combinación de Gated DeltaNet-2 (atención lineal con compuertas) en seis capas y GQA con compuertas en dos capas, más un esquema de residuales denominado Full Attention Residuals.

El modelo es relevante como banco de pruebas de arquitecturas alternativas al transformer denso clásico a una escala extremadamente reducida. Con 144 dimensiones ocultas, 8 capas y una ventana de contexto de 1.024 tokens, su interés no es la utilidad práctica en producción sino la validación de componentes como GDN-2, QK-norm, RoPE parcial o el optimizador Muon en un régimen de cómputo mínimo.

Su tokenizador personalizado (BPE byte-level con separación de dígitos y vocabulario de 4.096 entradas) y su licencia Apache 2.0 lo hacen fácilmente reproducible e inspeccionable. Está publicado únicamente en inglés y su tamaño de repositorio es prácticamente nulo (menos de 0,1 GB), lo que refleja su naturaleza de modelo de investigación más que de despliegue real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: Gated DeltaNet-2 (atención lineal) + GQA con compuertas; transformer de 8 capas |
| Parametros totales | 2.973.666 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantización no documentada) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura combina dos mecanismos de mezcla de tokens en un patrón repetido dos veces: tres bloques GDN-2 seguidos de un bloque de GQA con compuertas (capas 4 y 8). GDN-2 emplea 3 cabezas de dimensión 48 con compuertas de borrado y escritura por canal, proyecciones de decaimiento y de salida de rango completo, una convolución causal corta de kernel 4 y normalización L2 en q/k. La atención GQA usa 3 cabezas de consulta por 1 de clave-valor, dimensión de cabeza 48, QK-norm y compuerta de salida sigmoide. La codificación posicional es RoPE parcial sobre 24 de las 48 dimensiones de atención (theta 10.000); las capas GDN-2 no requieren codificación posicional.

El flujo residual utiliza Full Attention Residuals, con 17 agregaciones softmax aprendidas en profundidad. La normalización es RMSNorm con upcast a float32 y el bloque feed-forward es SwiGLU con dimensión intermedia de 352 (factor 2,44x). El embedding está atado a la cabeza LM. El entrenamiento se realizó desde cero con la herramienta interna TrainWork sobre 26.000 millones de tokens y el optimizador Muon; la model card no detalla la composición del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de texto autoregresiva en inglés con contexto de hasta 1.024 tokens.
- Razonamiento básico de secuencias cortas, limitado por su escala de 2,97M de parámetros.
- Tokenizador byte-level con separación de dígitos, orientado a tareas aritméticas simples (evaluado con ArithMark-4).
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso.
- Sin capacidades de visión, audio ni modo de razonamiento explícito.
- Multilingüismo limitado al inglés.

## Casos de uso

- Investigación en arquitecturas híbridas: sirve para reproducir y ablacionar el comportamiento de GDN-2 frente a atención cuadrática en un entorno de cómputo mínimo, comparando curvas de pérdida y métricas de elección múltiple.
- Docencia y divulgación: su reducido tamaño permite inspeccionar el flujo completo de un modelo con atención lineal en una sola GPU o incluso en CPU, mostrando cómo funcionan las compuertas y los residuales aprendidos.
- Pruebas de tokenizadores personalizados: útil para validar pipelines de tokenización BPE byte-level con separación de dígitos antes de escalarlos a modelos mayores.
- Benchmarking de infraestructura: al ser un modelo diminuto con código personalizado, sirve para verificar integraciones de transformers, carga de safetensors y kernels de atención lineal en entornos nuevos.
- Generación de texto de dominio muy restringido: con ajuste fino podría emplearse en tareas de completado de plantillas o clasificación de frases cortas donde el contexto no supere 1.024 tokens.
- Evaluación de técnicas de entrenamiento: permite experimentar con el optimizador Muon y con esquemas de residuales profundos en ciclos de entrenamiento rápidos y de bajo coste.

## Benchmarks y rendimiento

Resultados publicados en la model card (evaluación interna, categoría <3M del Open SLM Leaderboard):

| Modelo | Params | Int Index | HellaSwag | ARC-Easy | ARC-Challenge | PIQA | ArithMark-4 |
|---|---:|---:|---:|---:|---:|---:|---:|
| GPT-S3.1-3M | 2,97M | 7,83 | 28,25% | 38,09% | 22,61% | 59,19% | 24,53% |
| GPT-S3-3M | 2,97M | 6,22 | 27,71% | 34,55% | 23,12% | 57,13% | 25,34% |

No se han publicado resultados adicionales de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (unos 12 MB de pesos) y por debajo de 200 MB contando activaciones y overhead del runtime.
- GPU recomendadas: cualquier GPU moderna sirve; no requiere A100 ni H100. Funciona en RTX 4090, RTX 3060, T4 e incluso en CPU.
- Cabe holgadamente en cualquier GPU de consumo, incluidas integradas con suficiente memoria compartida.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requiere el código personalizado del repositorio). No hay confirmación de soporte en vLLM, llama.cpp, Ollama o TGI, dado que la arquitectura es personalizada y no está integrada en esos motores.
- Latencia y throughput: no disponibles en la información proporcionada; por escala se espera un throughput muy alto y latencia de milisegundos en GPU.

## Comparativa con modelos similares

| Modelo | Params | Contexto | Licencia | Notas |
|---|---:|---:|---|---|
| GPT-S3.1-3M | 2,97M | 1.024 | Apache 2.0 | Híbrido GDN-2 + GQA, tokenizador propio |
| GPT-S3-3M | 2,97M | 1.024 | Apache 2.0 | Versión previa, misma arquitectura y distinta mezcla de datos |
| Modelos tipo TinyStories (<10M) | 1–10M | 512–2.048 | variable | Referencia habitual en esta escala; no disponible comparación directa de benchmarks |

No se dispone de comparaciones con alternativas externas en la información proporcionada.

## Limitaciones y advertencias

- Escala muy reducida (2,97M de parámetros): la calidad del texto generado será muy baja y no es apta para aplicaciones de usuario final.
- Ventana de contexto de solo 1.024 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Entrenado exclusivamente en inglés; el rendimiento en castellano u otros idiomas será deficiente.
- Riesgo elevado de alucinación y de incoherencia factual, inherente a su tamaño.
- Sesgos potenciales derivados del corpus de entrenamiento, no documentados en la model card.
- Requiere `trust_remote_code=True`: el código personalizado debe auditarse antes de ejecutarlo en producción.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de garantías y la baja calidad desaconsejan su uso en producción más allá de experimentación.
- No hay información sobre composición del dataset ni sobre fases de alineación, lo que dificulta evaluar riesgos de contenido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AxiomicLabs/GPT-S3.1-3M
- Open SLM Leaderboard: https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard
