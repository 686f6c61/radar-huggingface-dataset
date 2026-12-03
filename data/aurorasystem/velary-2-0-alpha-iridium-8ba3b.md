# AuroraSystem/Velary-2.0-alpha-Iridium-8BA3B

## Resumen

Velary 2.0 Alpha Iridium 8B-A3B es un modelo de lenguaje experimental desarrollado por Aurora System, un laboratorio independiente que publica bajo el paraguas de la familia Velary. Se trata de un ajuste fino del modelo base LiquidAI/LFM2.5-8B-A1B, sobre el que se ha modificado la configuración de enrutamiento de expertos para incrementar los parámetros activos por token de 1B a aproximadamente 3B. El modelo conserva la arquitectura híbrida LFM2 MoE de Liquid AI, que combina capas convolucionales con capas de atención y un mecanismo de mezcla de expertos.

La propuesta del modelo es ofrecer un asistente bilingüe inglés-ruso orientado a tareas técnicas, razonamiento analítico y generación de texto conversacional, con un sistema de "esfuerzo de razonamiento" configurable en cuatro niveles (none, low, medium, high) controlado mediante el system prompt. El entrenamiento se realizó sobre el corpus propietario Ai25 Aurora, compartido con la rama principal Velary 2.0, que en este caso se apoya en LFM2 en lugar de LFM3.

El modelo se distribuye en estado alpha, con pesos en BF16 y safetensors, bajo licencia LFM 1.0, y está pensado para inferencia local mediante Transformers y llama.cpp, incluyendo conversión a GGUF. Su relevancia actual radica en ser una alternativa de código abierto con contexto bilingüe y control explícito de la profundidad de razonamiento, aunque su carácter experimental y la ausencia de benchmarks estándar publicados limitan su adopción en producción sin validación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM2 MoE híbrida (convolucional + atención) |
| Parametros totales | 8.467.856.128 (8,47B) |
| Parametros activos | ~3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (soporta cuantización de pesos y conversión a GGUF) |
| Idiomas soportados | inglés (en), ruso (ru) |
| Licencia | LFM 1.0 (other) |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

Iridium parte de LiquidAI/LFM2.5-8B-A1B y mantiene la arquitectura LFM2 MoE de Liquid AI, que intercala capas convolucionales con capas de atención dentro de un esquema de mezcla de expertos. La modificación principal respecto al modelo base es la ampliación del número de expertos activos por token: de 4 a 12 sobre un total de 32 expertos disponibles, lo que eleva los parámetros activos de aproximadamente 1B a unos 3B. El modelo es de tipo `lfm2_moe` y se distribuye en precisión BF16.

El entrenamiento se realizó sobre el corpus Ai25 Aurora, compartido con la rama principal Velary 2.0, aunque en este caso sobre la arquitectura LFM2 en lugar de LFM3. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se detallan innovaciones adicionales como decodificación especulativa o atención lineal más allá de la propia arquitectura LFM2.

## Capacidades

- Generación de texto conversacional en inglés y ruso.
- Razonamiento analítico y resolución de tareas técnicas.
- Cuatro niveles de esfuerzo de razonamiento configurables mediante el system prompt: none (respuesta directa), low (razonamiento ligero), medium (equilibrado) y high (razonamiento extendido para tareas complejas).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües limitadas a inglés y ruso.
- Capacidades de visión o audio: no disponibles (modalidad exclusivamente texto).
- Modo thinking explícito: no se menciona; el control de razonamiento se realiza mediante niveles de esfuerzo, no mediante etiquetas think.

## Casos de uso

- Asistencia técnica bilingüe inglés-ruso: el modelo puede gestionar consultas técnicas en ambos idiomas gracias a su entrenamiento específico en el corpus Ai25 Aurora, adecuado para equipos con documentación mixta en inglés y ruso.
- Razonamiento analítico con profundidad configurable: en tareas de análisis de datos o diagnóstico de problemas, se puede seleccionar el nivel high para forzar cadenas de razonamiento extendidas y reducir errores en pasos intermedios.
- Generación de documentación técnica: con el nivel none o low, el modelo produce respuestas directas y concisas apropiadas para borradores de documentación, notas de versión o explicaciones de API.
- Chat de soporte interno: su naturaleza conversacional y el control del esfuerzo de razonamiento permiten desplegarlo en asistentes internos donde se prioriza latencia baja (none) frente a precisión (medium).
- Prototipado rápido de pipelines de NLP en ruso: al ser uno de los pocos modelos abiertos con foco explícito en ruso, sirve para experimentar con clasificación, resumen o extracción de información en ese idioma.
- Inferencia local en estaciones de trabajo: gracias a su conversión a GGUF y soporte de llama.cpp, puede ejecutarse en equipos sin GPU dedicada para tareas de generación de texto sin requisitos de latencia estrictos.
- Investigación sobre enrutamiento MoE: la modificación de 4 a 12 expertos activos lo convierte en un caso de estudio útil para analizar el impacto del número de expertos activos en calidad y coste computacional.

## Benchmarks y rendimiento

El autor publica resultados únicamente sobre ABench75, un conjunto de 375 tareas con verificación automática de respuestas. No se han publicado resultados en benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible.

| Split | Tareas | Precisión |
|---|---:|---:|
| Público | 300 | 91,0% |
| Privado | 75 | 94,7% |
| Combinado | 375 | 91,7% |

No se dispone de comparación con otros modelos en estos mismos benchmarks, ni de la metodología detallada de ABench75, por lo que los resultados deben interpretarse con cautela.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 17 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda al menos 24 GB para un uso cómodo.
- VRAM estimada en cuantización de 8 bits: alrededor de 9-10 GB; en 4 bits: alrededor de 5-6 GB (estimaciones basadas en el tamaño de parámetros, no confirmadas por el autor).
- GPU recomendadas: A100 40GB, H100, L40S o RTX 4090 (24 GB) para BF16; RTX 3090/4090 o GPUs de 16 GB para cuantizaciones de 8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 en BF16 con margen ajustado, y en GPUs de 12-16 GB con cuantización.
- Opciones de despliegue: Transformers, llama.cpp y conversión a GGUF según la model card; vLLM, TGI u Ollama no se mencionan explícitamente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Velary 2.0 Alpha Iridium 8B-A3B | 8,47B | ~3B | no disponible | LFM 1.0 | Hugging Face |
| LiquidAI/LFM2.5-8B-A1B (base) | ~8B | ~1B | no disponible | LFM 1.0 | Hugging Face |
| Mistral 7B | 7,3B | 7,3B (denso) | 32K | Apache 2.0 | Hugging Face |
| Qwen2.5-7B | 7,6B | 7,6B (denso) | 128K | Apache 2.0 | Hugging Face |

La comparación con modelos densos de tamaño similar es aproximada: Iridium activa solo ~3B parámetros por token, lo que en teoría reduce el coste de inferencia frente a un denso de 7-8B, a costa de una mayor complejidad de enrutamiento. No se dispone de datos de rendimiento comparativos en benchmarks estándar.

## Limitaciones y advertencias

- Estado alpha experimental: el propio autor advierte de posibles inexactitudes factuales o lógicas en las salidas.
- Ausencia de benchmarks estándar: solo se publica ABench75, sin comparación con MMLU, HumanEval, GSM8K u otros, lo que impide evaluar su calidad relativa.
- Riesgo de alucinación elevado en un modelo alpha sin validación independiente publicada.
- Cobertura lingüística limitada a inglés y ruso; no se garantiza un rendimiento aceptable en castellano u otros idiomas.
- Longitud de contexto no especificada, lo que dificulta planificar casos de uso con documentos largos.
- Licencia LFM 1.0: es una licencia "other" con posibles restricciones para uso comercial; debe revisarse el texto completo antes de desplegarlo en producción.
- Modificación no estándar del enrutamiento MoE (12 expertos activos frente a 4 del base): puede requerir versiones específicas de llama.cpp o Transformers y complicar la conversión a GGUF.
- Sin soporte documentado de tool calling ni de modo agente, lo que limita su uso en pipelines automatizados complejos.
- Sesgos: no se documentan evaluaciones de sesgo ni de seguridad; al entrenarse sobre un corpus propietario no descrito, el riesgo de sesgos no cuantificados es relevante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AuroraSystem/Velary-2.0-alpha-Iridium-8BA3B
- Perfil del autor en Hugging Face: https://huggingface.co/AuroraSystem
- Modelo base LiquidAI/LFM2.5-8B-A1B: https://huggingface.co/LiquidAI/LFM2.5-8B-A1B
- Licencia LFM 1.0: https://huggingface.co/LiquidAI/LFM2.5-8B-A1B/blob/main/LICENSE
