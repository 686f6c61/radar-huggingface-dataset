# asif-chowdhury/Qwen3-4B-GGUF

## Resumen

Qwen3-4B-GGUF es la versión cuantizada en formato GGUF del modelo Qwen3-4B, un transformer causal denso de 4.022 millones de parámetros desarrollado por el equipo Qwen de Alibaba Cloud. Esta variante concreta ha sido empaquetada por el usuario asif-chowdhury para su uso con llama.cpp y Ollama, e incluye los formatos q4_K_M, q5_0, q5_K_M, q6_K y q8_0. El modelo base forma parte de la tercera generación de la familia Qwen, que combina modelos densos y MoE, y está pensado para cargas de razonamiento, generación de código, matemáticas y diálogo general.

La característica diferencial de Qwen3 es la capacidad de alternar entre modo de razonamiento (thinking) y modo directo (non-thinking) dentro del mismo modelo, controlable mediante instrucciones en el prompt o mensajes de sistema. El modelo base declara soporte para más de 100 idiomas y dialectos, con una longitud de contexto nativa de 32.768 tokens ampliable hasta 131.072 mediante escalado RoPE con YaRN. La arquitectura emplea 36 capas con atención GQA (32 cabezas de consulta y 8 de clave-valor), lo que reduce el coste de memoria en KV cache.

La relevancia de esta ficha radica en que ofrece una vía práctica para ejecutar un modelo de 4B en hardware de consumo mediante cuantización GGUF, manteniendo las capacidades de razonamiento y agentes del modelo original. Al estar bajo licencia Apache 2.0, es apto para uso comercial sin restricciones adicionales, lo que lo convierte en una opción atractiva para despliegues locales y prototipado rápido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (decoder-only) con GQA |
| Parametros totales | 4.022.468.096 (4,0B); 3,6B sin embeddings |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens nativos; 131.072 con YaRN |
| Tipos de cuantizacion | q4_K_M, q5_0, q5_K_M, q6_K, q8_0 (GGUF) |
| Idiomas soportados | más de 100 idiomas y dialectos (según model card del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 15,8 GB con múltiples cuantizaciones) |
| Capas | 36 |
| Cabezas de atencion | 32 para Q, 8 para KV (GQA) |
| Etiquetas | gguf, text-generation, conversational, endpoints_compatible |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B es un transformer causal decoder-only de 36 capas con atención de consultas agrupadas (GQA), donde 32 cabezas de consulta comparten 8 cabezas de clave-valor. Esta configuración reduce el tamaño de la KV cache en un factor de 4 respecto a atención multi-cabeza completa, lo que facilita el despliegue en memoria limitada. El modelo pasó por fases de preentrenamiento y postentrenamiento, e incorpora alineación con preferencias humanas orientada a mejorar la escritura creativa, el role-play y el seguimiento de instrucciones multi-turno.

La innovación principal de la familia Qwen3 es el cambio fluido entre modo thinking y non-thinking dentro de un mismo modelo, sin necesidad de cargar pesos distintos. El modo thinking genera etiquetas think para razonamiento explícito antes de la respuesta, mientras que el modo non-thinking responde directamente. El autor recomienda no usar decodificación greedy en modo thinking, ya que puede degradar el rendimiento y provocar repeticiones infinitas. Para contextos largos, el modelo base valida el uso de YaRN con un factor de escala de 4 sobre la ventana nativa de 32.768 tokens, alcanzando 131.072 tokens, aunque se advierte que el escalado estático puede afectar al rendimiento en textos cortos.

## Capacidades

- Generación de texto conversacional y de propósito general en modo non-thinking.
- Razonamiento explícito en modo thinking para lógica, matemáticas y código.
- Generación y comprensión de código, con soporte para tareas de programación.
- Razonamiento matemático y resolución de problemas de sentido común.
- Capacidades de agente: integración con herramientas externas en ambos modos (thinking y non-thinking).
- Soporte de tool calling / function calling para pipelines automatizados.
- Multilingüismo: más de 100 idiomas y dialectos, con traducción e instrucciones multilingües.
- Cambio de modo thinking/non-thinking por turno mediante instrucciones en el prompt o mensaje de sistema.
- Escritura creativa, role-play y diálogo multi-turno alineado con preferencias humanas.
- Compatibilidad con endpoints (tag endpoints_compatible) y con llama.cpp/Ollama.

## Casos de uso

- Asistencia al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con hasta 32.768 tokens de contexto nativo, suficiente para hilos largos con historial e instrucciones de sistema, y alternar a modo non-thinking para respuestas rápidas en consultas simples.
- Generación de código en local: con cuantización q4_K_M o q5_K_M cabe en GPUs de consumo, permitiendo autocompletado y explicación de código sin enviar datos a la nube; el modo thinking mejora tareas de depuración compleja.
- Razonamiento matemático asistido: activando el modo thinking se obtienen cadenas de razonamiento paso a paso útiles para tutoría o verificación de cálculos, con la posibilidad de desactivarlo para respuestas directas.
- Agentes con tool calling: integración en flujos que requieren llamadas a APIs externas, ya que el modelo soporta function calling en ambos modos y puede encadenar pasos multi-step.
- Traducción y procesamiento multilingüe: aprovechando el soporte de más de 100 idiomas para traducción automática o atención al cliente en varios idiomas desde un único despliegue.
- Prototipado y experimentación en investigación: al ser Apache 2.0 y estar disponible en GGUF, permite iterar rápidamente en local con llama.cpp u Ollama sin costes de API ni restricciones de licencia.
- Procesamiento de documentos largos: con YaRN activado hasta 131.072 tokens, se pueden resumir o analizar contratos, informes o transcripciones extensas en una sola pasada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del modelo base remite al blog y la documentación de Qwen para obtener métricas de evaluación, pero no incluye cifras concretas en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GB para q4_K_M, 3-3,5 GB para q5_K_M, 3,5-4 GB para q6_K y 4,5-5 GB para q8_0 (estimaciones orientativas según el tamaño de pesos de un modelo de 4B; no confirmadas en la información proporcionada).
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para cuantizaciones bajas; RTX 3060, RTX 4060, RTX 4090 para consumo; A100 o H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: sí, en modelos con 6 GB o más de VRAM usando q4_K_M o q5_K_M; también puede ejecutarse en CPU con llama.cpp, aunque con mayor latencia.
- Opciones de despliegue: llama.cpp (comando de ejemplo con `-ngl 99 -fa`), Ollama (`ollama run hf.co/Qwen/Qwen3-4B-GGUF:Q8_0`), y frameworks compatibles con endpoints.
- Latencia y throughput: no disponible en la información proporcionada.
- Para contexto largo con YaRN se recomienda `-c 131072 --rope-scaling yarn --rope-scale 4 --yarn-orig-ctx 32768` en llama.cpp, lo que incrementa el uso de memoria de la KV cache.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3-4B (este, GGUF) | 4,0B | 32.768 nativo / 131.072 con YaRN | Apache 2.0 | GGUF | Modo thinking/non-thinking, más de 100 idiomas |
| Qwen2.5-4B | 4,0B aprox. | 32.768 (según familia Qwen2.5) | Apache 2.0 | safetensors, GGUF | Generación anterior, sin modo thinking |
| Llama 3.2 3B | 3,2B | 128.000 | Llama 3.2 Community License | safetensors, GGUF | Contexto mayor nativo, licencia con restricciones |
| Gemma 2 2B | 2,6B | 8.192 | Gemma Terms of Use | safetensors, GGUF | Menor contexto, licencia con condiciones |

Los datos de Qwen2.5-4B, Llama 3.2 3B y Gemma 2 2B provienen de conocimiento general de sus familias y no de la información proporcionada en esta búsqueda; se incluyen como referencia orientativa y deben verificarse en sus fichas oficiales.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información proporcionada; como todo modelo entrenado con datos web, puede reproducir sesgos presentes en el corpus.
- Riesgo de alucinación: presente en modelos de esta escala; el modo thinking puede mitigar parcialmente errores de razonamiento, pero no los elimina.
- Limitaciones de contexto: el contexto nativo es de 32.768 tokens; superarlo requiere YaRN, cuyo escalado estático puede degradar el rendimiento en textos cortos si se deja activado permanentemente.
- Repeticiones en decodificación greedy: el autor advierte explícitamente de no usar greedy decoding en modo thinking; se recomienda temperature 0.6, top_p 0.95, top_k 20 y presence_penalty 1.5.
- Modelo cuantizado: las cuantizaciones GGUF pueden reducir ligeramente la calidad respecto a los pesos originales en safetensors; se recomienda presence_penalty de 1.5 para suprimir repeticiones en modelos cuantizados.
- Licencia: Apache 2.0 permite uso comercial sin restricciones adicionales, pero conviene revisar la licencia del modelo base en el enlace indicado.
- Repo con muy pocas descargas (1) y sin likes: no hay evidencia de validación comunitaria de esta cuantización concreta; para producción se recomienda contrastar con la cuantización oficial de Qwen.
- Idiomas: aunque el modelo base declara más de 100 idiomas, no se han publicado evaluaciones específicas por idioma en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/asif-chowdhury/Qwen3-4B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Cuantización oficial GGUF de Qwen: https://huggingface.co/Qwen/Qwen3-4B-GGUF
- Licencia: https://huggingface.co/Qwen/Qwen3-4B-GGUF/blob/main/LICENSE
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentación de Qwen: https://qwen.readthedocs.io/en/latest/
- Guía de llama.cpp: https://qwen.readthedocs.io/en/latest/run_locally/llama.cpp.html
- Guía de Ollama: https://qwen.readthedocs.io/en/latest/run_locally/ollama.html
- Chat de Qwen: https://chat.qwen.ai/
- Paper de YaRN: https://arxiv.org/abs/2309.00071
- Paper referenciado en tags: https://arxiv.org/abs/2505.09388
