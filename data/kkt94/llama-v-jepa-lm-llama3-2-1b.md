# kkt94/Llama-V-JEPA-LM-Llama3.2-1B

## Resumen

Llama-V-JEPA-LM-Llama3.2-1B es un modelo video-lenguaje (video-language model) desarrollado por el autor kkt94, que combina un codificador de video congelado V-JEPA 2.1 (world-model, ViT-L) con el modelo de lenguaje Llama-3.2-1B-Instruct de Meta mediante un puente espectral (spectral bridge). El modelo transforma cada clip de 32 fotogramas en 1.024 tokens visuales que el LLM consume para responder preguntas sobre el video. Resuelve la tarea de video question answering (VQA) y se distribuye con la pipeline `video-text-to-text` de Transformers.

Su relevancia radica en que, con solo 1.548 millones de parametros totales, alcanza un promedio de 62,21 en 12 metricas sobre 11 benchmarks de video, superando a modelos abiertos de su clase de tamano (el mejor modelo abierto de la clase 2B, Qwen3-VL-2B, obtiene 52,45). El entrenamiento se basa en supervision contrafactual sobre 4,60 millones de muestras publicas, lo que ensena al LLM a leer la dinamica de la escena (direccion, velocidad, orden, estado) capturada por el codificador world-model.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLM transformer (Llama-3.2-1B-Instruct) + codificador de video V-JEPA 2.1 (ViT-L, congelado) + puente espectral |
| Parametros totales | 1.548.154.880 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | safetensors (libreria transformers, custom_code) |

## Arquitectura y entrenamiento

El modelo acopla un codificador de video V-JEPA 2.1 (ViT-L) congelado, de tipo world-model, a Llama-3.2-1B-Instruct a traves de un puente espectral que convierte cada clip de 32 fotogramas en 1.024 tokens visuales. El LLM procesa esos tokens junto con el texto de la pregunta para generar la respuesta. La arquitectura requiere codigo personalizado (`custom_code` en los tags de Hugging Face), por lo que la carga depende de `trust_remote_code`.

El entrenamiento utiliza supervision contrafactual: transformaciones a nivel de pixel sobre videos publicos generan variantes equilibradas en respuestas, cuyas respuestas quedan fijadas por construccion y difieren solo en como cambia la escena. Asi, el modelo aprende a leer la dinamica (direccion, velocidad, orden, estado) que el codificador world-model transporta. El conjunto de entrenamiento consta de 4,60 millones de muestras publicas. No se detalla en la informacion disponible si hubo RLHF o DPO, ni el numero exacto de tokens de entrenamiento.

## Capacidades

- Generacion de texto y respuesta a preguntas sobre video (video question answering).
- Razonamiento temporal y de dinamica de escena: direccion, velocidad, orden y estado de los objetos.
- Comprension de clips de 32 fotogramas mapeados a 1.024 tokens visuales.
- Extraccion de caracteristicas (tag `feature-extraction`) y modelado del mundo (`world-model`).
- Capacidades multilingues: solo ingles.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking, vision estatica o audio: no disponible (el modelo es especificamente de video).

## Casos de uso

- Analisis de vigilancia y seguridad: el modelo puede responder preguntas sobre clips de 32 fotogramas para detectar direccion de movimiento, orden de eventos o cambios de estado en una escena, aprovechando su entrenamiento en dinamica temporal.
- Moderacion de contenido en video: clasificar y describir acciones en clips cortos (por ejemplo, categorias tipo Something-Something V2, donde obtiene 89,6 de exactitud) para filtrar contenido en plataformas.
- Accesibilidad y descripcion automatica: generar respuestas y descripciones sobre videos para usuarios con discapacidad visual, con un coste de inferencia bajo al estar construido sobre un LLM de 1B.
- Busqueda semantica en archivos de video: indexar clips mediante preguntas en lenguaje natural sobre acciones y relaciones temporales, usando la extraccion de caracteristicas del codificador V-JEPA.
- Investigacion en world models: servir como base para estudiar como un LLM lee representaciones de un codificador de video congelado y para experimentos de supervision contrafactual.
- Evaluacion comparativa de VQA: utilizar el modelo como referencia ligera (1B) en benchmarks de video question answering en entornos con recursos limitados.
- Demos interactivas en navegador: el autor publica Spaces con ZeroGPU para probar la familia Llama-V-JEPA-LM, lo que permite validar casos de uso antes de desplegar en produccion.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, `verified: false`):

| Benchmark | Metrica | Valor |
|---|---|---|
| MVBench | accuracy | 66,3 |
| PerceptionTest | accuracy | 71,9 |
| TVBench | accuracy | 67,9 |
| TempCompass | accuracy | 71,6 |
| TOMATO | accuracy | 48,2 |
| MotionBench | accuracy | 49,5 |
| NExT-QA | accuracy | 70,2 |
| MVP | pair accuracy | 48,5 |
| TemporalBench (binary) | accuracy | 57,8 |
| SSv2 (multiple choice) | accuracy | 89,6 |
| Vinoground text | text pair accuracy | 51,2 |
| Vinoground video | video pair accuracy | 53,8 |

Promedio declarado en las 12 metricas sobre 11 benchmarks: 62,21. El autor indica que supera a Qwen3-VL-2B (52,45) y que es el mejor modelo abierto de la clase 2B en 8 de las 12 metricas (por ejemplo, SSv2 89,6 frente a 61,7).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo ocupa 3,1 GB en safetensors, por lo que en precision completa se situa en torno a esa cifra mas el estado de inferencia y los tokens visuales (1.024 por clip).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: no confirmado; por tamano (1B de parametros) es plausible en GPUs de consumo con cuantizacion, pero no hay datos oficiales.
- Opciones de despliegue: Hugging Face Transformers con FlashAttention 2 e inferencia por lotes; vLLM, SGLang y TokenSpeed (segun la actualizacion de 2026-12); Spaces con ZeroGPU para demos.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (promedio 12 scores) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-V-JEPA-LM-Llama3.2-1B | 1,55B | no disponible | 62,21 | Llama 3.2 Community License | Hugging Face |
| Qwen3-VL-2B | ~2B | no disponible | 52,45 | no disponible | no disponible |
| Llama-V-JEPA-LM-Llama3.1-8B | ~8B | no disponible | no disponible | Llama 3.1 (segun familia) | Hugging Face Spaces |
| Llama-V-JEPA-LM-Qwen3-4B | ~4B | no disponible | no disponible | no disponible | Hugging Face Spaces |
| Llama-V-JEPA-LM-Qwen3-30B-A3B | ~30B (MoE) | no disponible | no disponible | no disponible | Hugging Face Spaces |

La familia Llama-V-JEPA-LM incluye siete modelos; los datos de rendimiento solo estan disponibles para la variante de 1B en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; el modelo se entrena con videos publicos y supervision contrafactual, por lo que puede heredar sesgos de esos datos.
- Riesgo de alucinacion: como todo LLM, puede generar respuestas plausibles pero incorrectas sobre el contenido del video; los resultados de benchmarks son declarados por el autor y no estan verificados.
- Limitaciones de contexto o idioma: solo soporta ingles; la longitud de contexto no esta especificada; cada clip se limita a 32 fotogramas y 1.024 tokens visuales.
- Restricciones de licencia: Llama 3.2 Community License y Llama 3.2 Acceptable Use Policy; el uso comercial esta sujeto a esas condiciones.
- Caveats para produccion: requiere `custom_code` (`trust_remote_code`), lo que implica revisar el codigo antes de desplegar; el rendimiento en tareas de razonamiento temporal complejo es limitado (TOMATO 48,2, MotionBench 49,5, MVP 48,5, Vinoground en torno a 51-54).
- El modelo base es Llama-3.2-1B-Instruct, por lo que hereda las limitaciones de un LLM de 1B de parametros.

## Enlaces

- Hugging Face: https://huggingface.co/kkt94/Llama-V-JEPA-LM-Llama3.2-1B
- Paper: https://arxiv.org/abs/2611.17831
- Codigo y technical report: https://github.com/kkt94/Llama-V-JEPA-LM
- Inferencia (vLLM, SGLang, TokenSpeed): https://github.com/kkt94/Llama-V-JEPA-LM/tree/main/inference
- Demo Llama-V-JEPA-LM-Llama3.1-8B: https://huggingface.co/spaces/kkt94/llama-v-jepa-lm-8b
- Demo Llama-V-JEPA-LM-Qwen3-4B: https://huggingface.co/spaces/kkt94/llama-v-jepa-lm-qwen3-4b
- Demo Llama-V-JEPA-LM-Qwen3-30B-A3B: https://huggingface.co/spaces/kkt94/llama-v-jepa-lm-qwen3-30b-a3b
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Politica de uso aceptable: https://www.llama.com/llama3_2/use-policy/
