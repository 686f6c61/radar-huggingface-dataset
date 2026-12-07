# bascilly-ai/Pebble-10M

## Resumen

Pebble-10M es un modelo de lenguaje autorregresivo de tipo base, desarrollado por bascilly-ai, que combina bloques de espacio de estados (Mamba2) con bloques de atención en una arquitectura híbrida. Con aproximadamente 11 millones de parámetros reales (11.068.176 según los pesos en safetensors), está diseñado como un modelo experimental de escala muy reducida que explora la eficiencia de los modelos de espacio de estados frente a la atención pura.

El modelo sigue un patrón de bloques de 3 Mamba2 por cada bloque de atención (repetido), con 8 capas en total (6 Mamba2 y 2 de atención), dimensión oculta de 384 y un vocabulario de 2048 tokens mediante BPE byte-level personalizado. Se entrenó sobre unos 25.000 millones de tokens, una cifra notablemente alta para su tamaño, lo que sugiere un enfoque de sobreentrenamiento típico de los modelos pequeños actuales.

Su relevancia radica en ser un banco de pruebas abierto (licencia Apache 2.0) para arquitecturas híbridas Mamba2/Transformer a escala mínima, útil para investigadores que quieran estudiar el comportamiento de estos bloques sin grandes costes de cómputo. No obstante, sus capacidades son muy limitadas: supera el azar en algunas pruebas de sentido común y aritmética, pero falla en otras, y su contexto es de solo 512 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba2 / Transformer (patrón 3 Mamba2 : 1 atención) |
| Parametros totales | 11.068.176 (~11M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | No disponible (pesos en fp32/bf16; no se documentan cuantizaciones GGUF/INT8) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (código de arquitectura personalizado, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer híbrido que intercala bloques de espacio de estados Mamba2 con bloques de atención clásica según un patrón repetido de 3:1. En total hay 8 capas: 6 bloques Mamba2 y 2 bloques de atención. La dimensión oculta es 384 y el vocabulario es de 2048 tokens con un tokenizador BPE byte-level personalizado. La implementación de Mamba2 depende de kernels CUDA/Triton (paquetes `causal-conv1d` y `mamba-ssm`), por lo que la inferencia está pensada para GPU con arquitectura Ampere o superior.

El entrenamiento utilizó unos 25.000 millones de tokens, una proporción de tokens por parámetro extremadamente alta (más de 2000 tokens por parámetro), lo que indica un régimen de sobreentrenamiento. La mezcla de datos fue: FineWeb-Edu (30%, 7,5B), DCLM (20%, 5B), Cosmopedia-v2 (15%, 3,75B), FineMath-4+ (15%, 3,75B), FinePhrase (12%, 3B) y NPset (8%, 2B). El optimizador es una combinación personalizada de Muon (para pesos 2D ocultos) y AdamW (para embeddings, normalizaciones y escalares), con pesos maestros en fp32 y autocast en bf16. No se documenta RLHF ni DPO; es un modelo base sin ajuste por preferencias.

## Capacidades

- Generación de texto autorregresiva a partir de prompts en inglés.
- Razonamiento básico de sentido común y aritmética muy limitado (por encima del azar en algunas pruebas, por debajo en otras).
- Modelo base: no está ajustado para instrucciones, diálogo ni formato conversacional.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo inglés.
- Capacidades especiales (thinking mode, visión, audio): no disponible.
- Ventana de contexto muy corta (512 tokens), adecuada solo para fragmentos breves.

## Casos de uso

- Investigación sobre arquitecturas híbridas Mamba2/Transformer: sirve como banco de pruebas de bajo coste para estudiar cómo se comportan los bloques de espacio de estados frente a la atención en un modelo pequeño y reproducible.
- Experimentos de tokenización con vocabulario reducido: su tokenizador BPE byte-level de 2048 tokens permite analizar el impacto de vocabularios pequeños en la calidad de generación.
- Docencia y divulgación: modelo lo bastante pequeño para entrenar o ejecutar en una sola GPU consumer, útil para explicar conceptos de SSM y atención híbrida.
- Pruebas de pipelines de inferencia con código personalizado: sirve para validar integraciones con `trust_remote_code`, kernels Triton y `mamba-ssm` en entornos CUDA.
- Generación de texto de relleno o completado de fragmentos cortos en inglés, siempre con revisión humana, dado su limitado rendimiento.
- Estudio de regímenes de sobreentrenamiento: con 25B tokens para 11M de parámetros, es un caso de análisis de curvas de escalado y eficiencia de datos.
- Base para fine-tuning experimental en tareas muy acotadas (clasificación de texto corto, completado de plantillas) dentro de investigación.

## Benchmarks y rendimiento

Resultados publicados en la model card (evaluación zero-shot de opción múltiple, sin fine-tuning específico):

| Benchmark | Precisión | Línea base aleatoria |
|---|---|---|
| PIQA | 58,43% | 50,00% |
| ARC-Easy | 37,29% | 25,00% |
| ARC-Challenge | 18,60% | 25,00% |
| HellaSwag | 26,81% | 25,00% |
| ArithMark-2.0 | 27,64% | 25,00% |
| ArithMark-3.0 | 32,80% | 25,00% |

Notas de evaluación: PIQA, ARC-Easy, ARC-Challenge y HellaSwag se evaluaron en sus splits de test; ArithMark-2.0 y ArithMark-3.0 se evaluaron en el split de entrenamiento por falta de test adecuado. En ARC-Challenge el modelo queda por debajo del azar (18,60% frente a 25%), lo que indica un rendimiento muy limitado en tareas de razonamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con ~11M de parámetros en fp32 los pesos ocupan del orden de 44 MB, más el estado de activaciones y kernels, por lo que cabe holgadamente en cualquier GPU moderna.
- GPU recomendadas: se requieren arquitecturas Ampere o superiores por los kernels CUDA/Triton de Mamba2 (por ejemplo, A100, H100, RTX 30xx/40xx). GPUs más antiguas pueden no ser compatibles.
- Cabe en GPU consumer: sí, en RTX 3060/4060 y superiores; también en GPUs de portátil con soporte Ampere.
- Opciones de despliegue: carga mediante `transformers` con `trust_remote_code=True` y dependencias `causal-conv1d` y `mamba-ssm`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (el código personalizado y los kernels Triton limitan estas alternativas).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pebble-10M | ~11M | 512 | Híbrida Mamba2/Transformer | Apache 2.0 | Hugging Face |
| Modelos tipo Pythia-14M | ~14M | 2048 | Transformer | Apache 2.0 | Hugging Face |
| Modelos tipo TinyLlama (1.1B) | ~1,1B | 2048 | Transformer | Apache 2.0 | Hugging Face |

La comparación cuantitativa de rendimiento con alternativas no está disponible en la información proporcionada; los modelos citados se incluyen solo como referencia de categoría (modelos pequeños de investigación). Pebble-10M destaca por su arquitectura híbrida y su contexto reducido frente a transformers pequeños convencionales.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no sigue instrucciones ni mantiene diálogos de forma fiable.
- Rendimiento muy limitado: por debajo del azar en ARC-Challenge y apenas por encima en HellaSwag y aritmética.
- Riesgo elevado de alucinación y de generar texto incoherente, especialmente fuera de dominios vistos en entrenamiento.
- Contexto muy corto (512 tokens): inadecuado para documentos largos o conversaciones multi-turno.
- Solo inglés; sin capacidades multilingües.
- Requiere código personalizado (`trust_remote_code=True`), lo que implica revisar el código remoto antes de ejecutarlo en producción.
- Dependencia de kernels CUDA/Triton (Ampere o superior); no funciona de forma trivial en CPU ni en GPUs antiguas.
- Aunque la licencia Apache 2.0 permite uso comercial, sus capacidades no lo hacen apto para aplicaciones de producción reales sin un fine-tuning muy específico y supervisión humana.
- No se documentan sesgos concretos, pero al entrenarse sobre FineWeb-Edu, DCLM y otros corpus web, puede heredar sesgos presentes en esos datos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bascilly-ai/Pebble-10M
- Repositorio de dependencias Mamba: https://github.com/state-spaces/mamba
- Repositorio de causal-conv1d: https://github.com/Dao-AILab/causal-conv1d
- Paper de Mamba2: no disponible en la información proporcionada
- Blog o demo del autor: no disponible en la información proporcionada
