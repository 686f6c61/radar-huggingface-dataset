# cipherxsnier/ocean-blue-blue3-gguf

## Resumen

Ocean Blue Blue-3 es un modelo de lenguaje de 7.615.616.512 parámetros (aproximadamente 7,6 mil millones) publicado por el usuario cipherxsnier bajo licencia Apache-2.0. Se trata de un ajuste fino de Qwen2.5-7B-Instruct, según declara el propio autor en la model card, y se distribuye en este repositorio únicamente como cuantización GGUF de 4 bits (Q4_K_M) para su uso con llama.cpp en CPU. El modelo base original es cipherxsnier/ocean-blue-blue3, del que esta ficha es la versión cuantizada.

La relevancia del modelo reside en la afirmación del autor de que, en su conjunto de evaluación interno de razonamiento, Blue-3 superó a su "modelo profesor" de 72B con un 53,3% frente a un 36,9%. Esta comparación, no obstante, procede exclusivamente de la model card y no se acompaña de la metodología, el conjunto de datos ni los resultados desglosados, por lo que debe tomarse con cautela. No se han publicado resultados en benchmarks estándar reconocidos (MMLU, HumanEval, GSM8K) en la información disponible.

El repositorio tiene un tamaño de 4,7 GB, acumula 342 descargas y 0 likes, y fue creado el 2 de diciembre de 2026 y actualizado el 7 de diciembre de 2026. La model card incluye además enlaces a servicios externos de verificación y pilotos comerciales de pago, que no forman parte de las capacidades técnicas del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen2.5-7B-Instruct) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (4 bits) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a un transformer decoder-only, heredada de Qwen2.5-7B-Instruct, tal como indica la etiqueta qwen2.5 de la model card. El autor describe Blue-3 como el "campeón semilla" de la línea Ocean Blue y menciona un proceso de destilación desde un "profesor" de 72B, aunque no se detalla el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF, DPO o ajuste supervisado. Tampoco se especifican innovaciones técnicas como decodificación especulativa o atención lineal.

La información disponible no permite confirmar la longitud de contexto efectiva del modelo ajustado; la base Qwen2.5-7B-Instruct emplea habitualmente ventanas amplias, pero este dato no se declara en la model card ni en los metadatos del repositorio, por lo que se marca como no disponible. La única información verificable sobre el proceso es la existencia de un conjunto interno de evaluación de razonamiento ("held-out reasoning set") sin publicación de su composición.

## Capacidades

- Generación de texto conversacional en inglés, heredada de la base Qwen2.5-7B-Instruct.
- Razonamiento de múltiples pasos, según la evaluación interna declarada por el autor.
- Ejecución en CPU mediante llama.cpp, al distribuirse exclusivamente en formato GGUF Q4_K_M.
- Compatibilidad con endpoints (etiqueta endpoints_compatible), lo que sugiere uso en infraestructuras de inferencia estándar.
- Capacidades multilingües limitadas: la model card declara únicamente inglés (en).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no confirmadas más allá de la afirmación genérica del autor.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Inferencia en CPU sin GPU: al distribuirse como GGUF Q4_K_M de 4,7 GB, el modelo puede ejecutarse en portátiles y servidores sin acelerador gráfico mediante llama.cpp, lo que lo hace adecuado para prototipos y entornos con hardware limitado.
- Asistentes conversacionales en inglés: su base Qwen2.5-7B-Instruct y su ajuste conversacional permiten gestionar diálogos multi-turno en inglés para atención al cliente o soporte interno.
- Razonamiento supervisado en pipelines offline: para tareas de clasificación, extracción o resumen donde el throughput no es crítico y se prioriza el coste cero de licencia (Apache-2.0).
- Evaluación comparativa de ajustes finos: útil como referencia para estudiar el efecto de la destilación desde un profesor de 72B sobre una base de 7B, dado que el autor publica su linaje en aioceanblue.com/weights/.
- Despliegue en entornos con requisitos de licencia permisiva: Apache-2.0 permite uso comercial y modificación sin restricciones de atribución más allá de las habituales.
- Educación e investigación: modelo ligero para experimentar con cuantización GGUF y medir el impacto de Q4_K_M en tareas de razonamiento frente a la versión original.

## Benchmarks y rendimiento

| Benchmark | Ocean Blue Blue-3 | Profesor 72B (según autor) |
|---|---|---|
| Conjunto interno de razonamiento (held-out) | 53,3% | 36,9% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La única cifra procede de la model card del autor, sin metodología ni desglose publicados, por lo que no es verificable de forma independiente.

## Requisitos de hardware

- VRAM estimada: al ser una cuantización Q4_K_M de un modelo de 7,6B, requiere aproximadamente 4,5-5 GB de memoria para los pesos, más overhead de contexto (KV cache) que puede añadir 1-2 GB según la longitud de contexto.
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM (RTX 3060 Ti, RTX 4060, RTX 4070, RTX 4090, A100, H100). El modelo también funciona en CPU.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más; en 6 GB puede requerir offloading parcial a CPU.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama (importando el GGUF), y servidores compatibles con GGUF; vLLM y TGI no soportan GGUF de forma nativa sin conversión.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|
| Ocean Blue Blue-3 (GGUF Q4_K_M) | 7,6B | no disponible | Apache-2.0 | GGUF | 53,3% en set interno del autor |
| Qwen2.5-7B-Instruct | 7,6B | 32.768 tokens (según documentación pública de Qwen) | Apache-2.0 | safetensors, GGUF | benchmarks públicos en la model card de Qwen |
| Llama 3.1 8B Instruct | 8B | 128.000 tokens | Llama 3.1 Community License | safetensors, GGUF | benchmarks públicos en la model card de Meta |

La comparación con Qwen2.5-7B-Instruct es la más directa, ya que Blue-3 deriva de ella; sin embargo, no se dispone de resultados comparativos en benchmarks estándar que permitan cuantificar la mejora del ajuste fino. Los datos de contexto de los modelos comparables proceden de documentación pública de sus desarrolladores y no de la información proporcionada en esta búsqueda.

## Limitaciones y advertencias

- La única métrica de rendimiento (53,3% frente a 36,9%) procede del autor, sin metodología, conjunto de datos ni desglose publicados; no es verificable de forma independiente.
- El modelo solo declara soporte de inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- La longitud de contexto efectiva no se declara, lo que impide planificar despliegues con ventanas largas.
- Riesgo de alucinación inherente a los modelos de 7B, especialmente en tareas de razonamiento factual.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.
- La model card incluye enlaces a servicios comerciales de pago (verificación y pilotos) que no deben interpretarse como parte de las capacidades técnicas del modelo.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en producción.
- Al ser una cuantización Q4_K_M, existe una pérdida de precisión respecto a los pesos originales en safetensors, no cuantificada en la información disponible.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/cipherxsnier/ocean-blue-blue3-gguf
- Modelo base: https://huggingface.co/cipherxsnier/ocean-blue-blue3
- Linaje de pesos: https://aioceanblue.com/weights/
- Servicio de verificación del autor: https://aioceanblue.com/agentproof/prove/
- Piloto comercial del autor: https://buy.stripe.com/fZu6oG7UH9Nr0cPdosa7E3j
