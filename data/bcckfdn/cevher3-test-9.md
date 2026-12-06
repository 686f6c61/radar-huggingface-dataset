# bcckfdn/cevher3-test-9

## Resumen

cevher3-test-9 es un modelo de lenguaje de tipo decoder-only con arquitectura derivada de Gemma 3 (variante con atención de ventana deslizante, "SWA") y 1.256.312.832 parámetros totales. Lo publica el usuario bcckfdn en Hugging Face bajo licencia Apache 2.0 y está orientado a generación de texto conversacional en turco e inglés. Se trata de un modelo de escala pequeña (entorno a 1,25 B de parámetros), lo que lo sitúa en la franja de modelos desplegables en hardware de consumo.

El modelo se ha entrenado sobre 17.097 millones de tokens (17,097 B) según la model card, con una pérdida de validación de 2,8047. La arquitectura replica el esquema de Gemma 3 con 34 capas, dimensión oculta de 1792, 28 cabezas de atención para query y 4 para key/value, vocabulario de 65.536 tokens y una ventana de contexto de 8.192 tokens.

Su relevancia es limitada pero concreta: es un modelo pequeño, de licencia permisiva y con soporte nativo de transformers, útil como base para fine-tuning en turco o para experimentación con arquitecturas tipo Gemma 3 en entornos con recursos restringidos. No dispone de benchmarks publicados ni de documentación técnica detallada más allá de la tabla de la model card.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only derivada de Gemma 3 con atención de ventana deslizante (SWA) |
| Parámetros totales | 1.256.312.832 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantización | no disponible (pesos en safetensors; no se documentan cuantizaciones publicadas) |
| Idiomas soportados | turco (tr), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Capas | 34 |
| Dimensión oculta | 1792 |
| Cabezas de atención (Q/KV) | 28 / 4 |
| Vocabulario | 65.536 tokens |
| Tokens de entrenamiento | 17.097 millones |
| Pérdida de validación | 2,8047 |
| Tamaño del repositorio | 12,6 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Gemma 3 en su variante `gemma3_text`, es decir, un transformer decoder-only con atención de ventana deslizante (sliding window attention) que limita el coste computacional de la atención a una ventana local. La configuración concreta es de 34 capas, dimensión oculta 1792, 28 cabezas de query y 4 de key/value (atención agrupada, GQA), y un vocabulario de 65.536 tokens. La ventana de contexto declarada es de 8.192 tokens.

En cuanto al entrenamiento, la model card indica 17.097 millones de tokens procesados y una pérdida de validación final de 2,8047. No se detalla la composición del dataset, la proporción entre turco e inglés, ni si se aplicaron fases de alineación como RLHF o DPO. Tampoco se documentan innovaciones adicionales como decodificación especulativa o mecanismos de atención lineal más allá del propio esquema SWA heredado de Gemma 3.

## Capacidades

- Generación de texto en turco e inglés, con orientación conversacional según la model card.
- Razonamiento y generación de texto general a escala de 1,25 B de parámetros (capacidad limitada en comparación con modelos de mayor tamaño).
- Soporte de tool calling / function calling: no disponible en la documentación.
- Soporte de agentes y razonamiento multi-paso: no disponible en la documentación.
- Capacidades multilingües: limitadas a turco e inglés.
- Capacidades especiales (modo thinking, visión, audio): no disponibles; el modelo es solo de texto.
- Integración con text-generation-inference y endpoints compatibles, según los tags del repositorio.

## Casos de uso

- Fine-tuning para turco conversacional: al ser un modelo pequeño con licencia Apache 2.0 y pesos en safetensors, sirve como base para ajustar un asistente conversacional en turco con datasets propios, sin restricciones de uso comercial.
- Experimentación con arquitecturas Gemma 3: permite reproducir y estudiar el comportamiento de la atención de ventana deslizante en un modelo de 1,25 B, útil para investigación académica con recursos limitados.
- Prototipado rápido de aplicaciones de texto: con 12,6 GB de pesos en precisión completa, puede cargarse en una GPU de consumo y usarse para validar pipelines de generación antes de escalar a modelos mayores.
- Generación de texto en inglés y turco en entornos de baja latencia: el tamaño reducido permite respuestas rápidas en CPU o GPU modesta para tareas de completado y resumen breve.
- Base para destilación o evaluación comparativa: sirve como modelo de referencia de bajo coste en experimentos que comparen arquitecturas derivadas de Gemma 3.
- Despliegue con text-generation-inference: los tags indican compatibilidad con TGI y endpoints, lo que facilita integrarlo en infraestructuras de inferencia existentes.
- Educación y demostraciones: adecuado para talleres o tutoriales sobre entrenamiento y despliegue de modelos de lenguaje pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta la pérdida de validación (2,8047) y el número de tokens de entrenamiento (17.097 millones), sin métricas como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 2,5 GB solo para pesos, más memoria para activaciones y caché KV (con contexto de 8.192 tokens, el caché KV añade varios cientos de MB).
- VRAM estimada en cuantización de 8 bits: en torno a 1,3 GB para pesos; en 4 bits, en torno a 0,7 GB para pesos.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM (RTX 3060, RTX 4060, RTX 4090, A100, H100) puede ejecutar el modelo en fp16 con contexto completo.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en fp16, y en tarjetas con 4-6 GB usando cuantización.
- Opciones de despliegue: transformers (soporte nativo), text-generation-inference (según tags), y previsiblemente llama.cpp/Ollama si se generan conversiones GGUF (no publicadas en el repositorio).
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Benchmarks publicados |
|---|---|---|---|---|---|
| cevher3-test-9 | 1,25 B | 8.192 | tr, en | Apache 2.0 | no |
| Gemma 3 1B (Google) | ~1 B | 32.768 | multilingüe | Gemma license | sí |
| Qwen2.5 1.5B | 1,5 B | 32.768 | multilingüe | Apache 2.0 | sí |
| Llama 3.2 1B | 1,2 B | 128.000 | multilingüe | Llama license | sí |

La comparativa se basa en datos públicos de los modelos alternativos; para cevher3-test-9 no hay benchmarks publicados que permitan una comparación de rendimiento directa. Frente a Gemma 3 1B, comparte arquitectura pero con contexto menor (8.192 frente a 32.768) y sin datos de rendimiento. Frente a Qwen2.5 1.5B y Llama 3.2 1B, tiene menos parámetros y contexto más corto, aunque su licencia Apache 2.0 es más permisiva que la de Llama.

## Limitaciones y advertencias

- No se han publicado evaluaciones de sesgo, toxicidad o robustez; se desconoce el comportamiento del modelo en dominios sensibles.
- Riesgo de alucinación elevado por el tamaño reducido (1,25 B) y la falta de datos sobre alineación (RLHF/DPO).
- Contexto limitado a 8.192 tokens, inferior al de modelos contemporáneos de tamaño similar.
- Soporte lingüístico restringido a turco e inglés; no se garantiza calidad en otros idiomas.
- No hay información sobre la composición del dataset de entrenamiento, lo que impide evaluar sesgos de dominio o de idioma.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; el modelo se publica como "test" y su madurez es incierta.
- No se han publicado conversiones GGUF ni cuantizaciones oficiales, lo que limita el despliegue en entornos de bajos recursos sin trabajo adicional.
- El nombre del repositorio ("test-9") sugiere un estado experimental; conviene verificar la estabilidad antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/bcckfdn/cevher3-test-9
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
