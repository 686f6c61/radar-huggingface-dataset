# literal-labs/whittle-9b-mlx

## Resumen

Whittle-9b-mlx es la versión cuantizada en formato MLX del modelo Whittle-9b, desarrollado por literal-labs. Se trata de un modelo de lenguaje de aproximadamente 9.333 millones de parámetros (9,3B) diseñado específicamente para ejecución en dispositivo (on-device) sobre Apple Silicon mediante el framework MLX de Apple. Su rasgo más distintivo es el uso de cuantización ternaria (1.58-bit) y de 2 bits, lo que reduce drásticamente el peso del modelo en memoria y lo hace viable en hardware de consumo con memoria unificada.

El modelo parte de la arquitectura Qwen3.5 (etiqueta `qwen3_5`) e incorpora innovaciones como atención híbrida (hybrid-attention) y predicción multi-token (multi-token prediction), orientadas a mejorar la eficiencia de decodificación. Está pensado para generación de texto y conversación en inglés, y su distribución está sujeta a una licencia propietaria (`literal-labs-non-production-1.0`) que restringe el uso en producción.

La relevancia de esta ficha radica en que representa una de las primeras apuestas por pesos ternarios en el ecosistema MLX para modelos de casi 10B, un segmento donde tradicionalmente se requerían GPUs dedicadas. El acceso al repositorio está restringido (gated) y requiere aceptar las condiciones en Hugging Face.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con atención híbrida (hybrid-attention), familia Qwen3.5 |
| Parámetros totales | 9.333.097.984 (9,3B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Ternaria (1.58-bit), 2-bit |
| Idiomas soportados | Inglés (en) |
| Licencia | literal-labs-non-production-1.0 (licencia propietaria, no producción) |
| Formato de pesos | safetensors (formato MLX), repo de 2,7 GB |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen3.5, un transformer con mecanismo de atención híbrida que combina atención estándar con componentes de atención lineal para reducir el coste computacional en secuencias largas. Incorpora además predicción multi-token (multi-token prediction), una técnica que entrena al modelo para predecir varios tokens futuros de forma simultánea, lo que puede acelerar la decodificación y mejorar la coherencia en generación especulativa.

La versión `-mlx` es una cuantización del modelo base `literal-labs/whittle-9b`. Los pesos se almacenan en safetensors en el formato nativo de MLX, con cuantización ternaria (1.58-bit) y de 2 bits, lo que explica que el repositorio ocupe solo 2,7 GB pese a los 9,3B de parámetros. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto y conversación multi-turno en inglés.
- Razonamiento general y respuesta a instrucciones (modelo de tipo instruct/conversacional).
- Ejecución on-device sobre Apple Silicon mediante MLX y Metal.
- Cuantización ternaria y de 2 bits para inferencia con huella de memoria reducida.
- Predicción multi-token para decodificación más eficiente.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según los metadatos.
- Capacidades especiales (visión, audio, thinking mode): no disponible en la información proporcionada.

## Casos de uso

- Asistentes conversacionales locales en Mac: el modelo puede ejecutarse íntegramente en un Mac con Apple Silicon gracias a su formato MLX y su cuantización ternaria, sin necesidad de conexión a la nube ni de GPU dedicada.
- Prototipado rápido de aplicaciones de chat: al ocupar solo 2,7 GB en disco y requerir poca memoria unificada, permite iterar sobre prompts y flujos conversacionales en un portátil.
- Evaluación de técnicas de cuantización extrema: sirve como banco de pruebas para estudiar el impacto de pesos ternarios (1.58-bit) en la calidad de generación frente al modelo base de 9B.
- Investigación en eficiencia de decodificación: la predicción multi-token permite experimentar con decodificación especulativa y medir aceleraciones en hardware Apple.
- Demos y entornos educativos offline: adecuado para talleres y demostraciones donde no se permite enviar datos a servicios externos, siempre respetando la licencia no comercial.
- Pruebas de integración con el ecosistema MLX: útil para desarrolladores que quieran validar pipelines de MLX (mlx-lm) con modelos de casi 10B cuantizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio pesa 2,7 GB en cuantización ternaria/2-bit; la inferencia requiere memoria unificada adicional para el contexto y los estados de atención (no cuantificada en la información disponible).
- GPU recomendadas: Apple Silicon (series M1, M2, M3, M4 y variantes Pro/Max/Ultra) con soporte Metal; no está pensado para GPUs NVIDIA.
- ¿Cabe en hardware de consumo? Sí, en equipos Apple Silicon con memoria unificada suficiente; el tamaño reducido del repo (2,7 GB) lo hace viable en configuraciones de 16 GB o superiores, aunque el requisito exacto no está especificado.
- Opciones de despliegue: MLX (mlx-lm) es el runtime nativo; no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI en la información proporcionada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| literal-labs/whittle-9b-mlx | 9,3B | no disponible | Ternaria (1.58-bit), 2-bit | literal-labs-non-production-1.0 | Gated en Hugging Face |
| literal-labs/whittle-9b (base) | 9,3B | no disponible | Completa (FP/BF16 presumiblemente) | no disponible | no disponible |
| Alternativas MLX de ~9B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Licencia `literal-labs-non-production-1.0`: restringe explícitamente el uso en producción; es imprescindible revisar los términos antes de cualquier despliegue comercial.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que limita la distribución automatizada.
- Solo inglés: los metadatos indican únicamente `en`; no hay garantías de calidad en castellano u otros idiomas.
- Cuantización extrema: los pesos ternarios (1.58-bit) y de 2 bits pueden degradar la calidad respecto al modelo base; no se han publicado evaluaciones comparativas.
- Riesgo de alucinación: inherente a los modelos generativos; no se documentan mitigaciones específicas.
- Sesgos: no se documenta información sobre sesgos conocidos ni sobre la composición del dataset de entrenamiento.
- Longitud de contexto no especificada: no es posible planificar casos de uso con ventanas largas sin verificar la documentación del modelo base.
- Ecosistema limitado: al estar atado a MLX, no es portable a GPUs NVIDIA ni a runtimes habituales como vLLM o llama.cpp.

## Enlaces

- Hugging Face: https://huggingface.co/literal-labs/whittle-9b-mlx
- Modelo base: https://huggingface.co/literal-labs/whittle-9b
- Repositorio MLX: no disponible en la información proporcionada
- Paper: no disponible en la información proporcionada
- Blog o demo: no disponible en la información proporcionada
