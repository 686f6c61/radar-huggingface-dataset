# inclusionAI/LLaDA3.0-Live

## Resumen
LLaDA3.0-Live es un modelo de voz a voz en modo full-duplex, desarrollado por inclusionAI (grupo de investigación de código abierto de Ant Group, junto con los equipos AntAfu y Venus), que escucha y habla simultáneamente en chino e inglés. El modelo resuelve el problema de la conversación hablada natural: mantiene el turno de palabra a través de pausas o breves interjecciones, se detiene ante interrupciones y permite actualizar peticiones en curso por voz mientras un agente trabaja en segundo plano.

Su arquitectura es un sistema de dos componentes: un Thinker basado en un backbone MoE de 7,9B parámetros con 1,3B activos por token que procesa audio de 16 kHz en bloques de 400 ms y produce texto de conversación, eventos de control y peticiones de delegación; y un Talker que convierte texto en audio de 24 kHz en tramas de 80 ms. Se apoya en decodificación especulativa propia (borrador por difusión en bloques y verificación autorregresiva sobre el mismo backbone) y en enrutado hacia agentes externos.

Es relevante ahora porque combina interacción en tiempo real (respuesta tras interrupción de 990 ms, parada en 600 ms), delegación asíncrona a agentes con un 53,0% Pass@1 en Full-Duplex-Bench v3 y síntesis expresiva, todo en un único checkpoint abierto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sistema Thinker-Talker; Thinker con backbone Mixture-of-Experts (MoE) y decodificación especulativa por difusión en bloques; Talker con predictor temporal y decodificador de forma de onda |
| Parametros totales | 7,9B (Thinker); Talker: no disponible |
| Parametros activos | 1,3B por token (Thinker, MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (checkpoint en safetensors; los ejemplos del Thinker requieren GPU con soporte BF16) |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors (checkpoint de 22,1 GB en dos directorios: `thinker/` y `talker/`, más `router/`) |

## Arquitectura y entrenamiento
El encoder convierte cada bloque de 400 ms de audio mono a 16 kHz en cinco embeddings. El Thinker los procesa con un backbone MoE de 7,9B parámetros que activa 1,3B por token y genera el estado de conversación, el texto de habla y los eventos de control, además de validar y enrutar peticiones de tareas hacia un agente externo. El Talker transforma el texto de respuesta en tramas de audio de 80 ms a 24 kHz mediante un predictor temporal y un decodificador de forma de onda. Durante el streaming, el directorio `router/` mapea los token IDs del Thinker a los del Talker usando ambos tokenizadores.

Una innovación destacable es la decodificación especulativa propia: el Thinker redacta tokens con difusión en bloques y los verifica de forma autorregresiva sobre el mismo backbone, logrando de media 2,63 tokens por pasada forward en la variante autospeculativa. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades
- Conversación full-duplex: sigue hablando durante pausas o interjecciones breves y cede el turno cuando se le interrumpe.
- Voz a voz: entrada de audio de 16 kHz mono (bloques de 400 ms) y salida de audio de 24 kHz en tramas de 80 ms.
- Texto a voz expresivo (Talker): control de tono, velocidad de habla, volumen, emoción, dialecto y sonidos no verbales.
- Delegación asíncrona: actualización de instrucciones por voz mientras un agente (Agent-Venus) trabaja en segundo plano.
- Enrutado a agentes externos mediante el componente `router/`.
- Decodificación especulativa autospeculativa (2,63 tokens por pasada forward).
- Soporte multilingüe limitado a chino e inglés.
- Integración con Transformers (`custom_code`); el Thinker se carga con `AutoProcessor`/`AutoModelForCausalLM` desde `thinker/` y el Talker con `AutoModel` desde `talker/`.

## Casos de uso
- Asistente de voz en tiempo real: el modelo mantiene la conversación aunque el usuario haga pausas o interjecciones, con una respuesta media de 990 ms tras una interrupción, adecuado para atención telefónica o asistentes en movilidad.
- Delegación de tareas a agentes de escritorio: mientras Agent-Venus ejecuta una tarea, el usuario puede decir "mejor comprueba el viernes" y el runtime actualiza la petición por voz; el modelo obtuvo 53,0% Pass@1 en delegación con tres backends.
- Sistemas de atención al cliente con interrupciones frecuentes: la parada de habla en 600 ms evita que el bot pise al cliente, caso que un sistema turn-based no resuelve con la misma fluidez.
- Generación de voz expresiva para contenido: el Talker permite controlar emoción, tono, velocidad y sonidos no verbales, útil para doblaje o avatares con 24 kHz de salida.
- Automatización de escritorio mediante voz: integración con agentes que operan la máquina del usuario y reciben órdenes verbales en paralelo a su ejecución.
- Evaluación y prototipado full-duplex: uso del checkpoint y de Full-Duplex-Bench v1.5/v3 para medir dinámica conversacional (turn-taking, parada, latencia de réplica).
- Investigación en decodificación especulativa: reutilización del esquema de borrador por difusión y verificación autorregresiva sobre el mismo backbone para estudiar latencia en generación.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| Artificial Analysis Intelligence Index – Conversational Dynamics | 94,3/100 |
| Full-Duplex-Bench v1.5 – tiempo medio de turn-taking | 0,73 s |
| Full-Duplex-Bench v1.5 – parada tras inicio de interrupción | 600 ms |
| Full-Duplex-Bench v1.5 – réplica tras fin de interrupción | 990 ms |
| Full-Duplex-Bench v3 – Pass@1 (con Qwen3.5-9B, DeepSeek4.1-Flash y Ling3.2-Flash) | 53,0% con cada backend |
| Tokens por pasada forward (variante autospeculativa) | 2,63 de media |
| Latencia del primer fotograma de audio en síntesis | ~10 ms tras iniciar la síntesis |

Las latencias de API alojadas excluyen el tiempo de ida y vuelta de red medido. No se han publicado en la información disponible resultados de MMLU, HumanEval ni GSM8K para este modelo.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la información proporcionada; el Thinker de 7,9B en BF16 sugiere del orden de 16 GB de VRAM solo para pesos, sin cuantización publicada, pero es una estimación no confirmada por el autor.
- Ejemplos oficiales del Thinker: Linux, Python 3.12, Transformers 5.2 y GPU CUDA con soporte BF16.
- El Talker independiente también puede ejecutarse en CPU.
- Generación de texto de habla desde un WAV: una GPU para el Thinker.
- Despliegue: Transformers; existe guía de "Inference Cookbook" en el repositorio GitHub. No se citan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia: primer fotograma del Talker ~10 ms desde el inicio de la síntesis; parada de habla en 600 ms y réplica en 990 ms en full-duplex.

## Comparativa con modelos similares
No se dispone de datos específicos de modelos comparables en la información proporcionada. La model card menciona baselines en la figura de benchmarks (siete baselines) y backends concretos (Qwen3.5-9B, DeepSeek4.1-Flash, Ling3.2-Flash), pero sin valores desglosados.

| Modelo | Parametros | Contexto | Full-duplex | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LLaDA3.0-Live | 7,9B (1,3B activos) | no disponible | Sí (600 ms parada, 990 ms réplica) | no disponible | Hugging Face, ModelScope, GitHub |
| Baseline 1-7 de la figura 1 | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Idiomas limitados a chino e inglés; no hay soporte declarado para castellano ni otros idiomas.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; debe verificarse antes de producción.
- No hay datos sobre sesgos, aunque el entrenamiento en dos idiomas puede introducir sesgos culturales específicos.
- Riesgo de alucinación no evaluado en la información disponible; las peticiones delegadas validan la tarea pero la precisión del contenido no está garantizada.
- La delegación a agentes depende de un runtime externo y de backends concretos (Qwen3.5-9B, DeepSeek4.1-Flash, Ling3.2-Flash); el Pass@1 de 53,0% implica un 47% de fallos en la delegación.
- El checkpoint es de 22,1 GB y no incluye un `AutoModel` en la raíz: exige cargar `thinker/` y `talker/` por separado con `custom_code`, lo que limita la compatibilidad con runtimes estándar.
- No hay tipos de cuantización publicados ni guías de despliegue para motores de alto rendimiento.
- El modelo tiene 0 descargas y 16 likes en el momento de la consulta: es un lanzamiento muy reciente (creado el 2026-12-28) sin validación de la comunidad.

## Enlaces
- Hugging Face: https://huggingface.co/inclusionAI/LLaDA3.0-Live
- ModelScope: https://modelscope.cn/models/inclusionAI/LLaDA3.0-Live
- GitHub: https://github.com/inclusionAI/LLaDA3.0-Live
- Cookbook de inferencia: https://github.com/inclusionAI/LLaDA3.0-Live/tree/HEAD/docs/cookbook
- Informe técnico (arXiv): https://arxiv.org/abs/2612.44721
- Blog: https://www.inclusion-ai.org/LLaDA-Research/blog/llada3-live/
- Agent-Venus: https://github.com/inclusionAI/Agent-Venus
- Organización en Hugging Face: https://huggingface.co/inclusionAI
- Organización en GitHub: https://github.com/inclusionAI
- Web de inclusionAI: https://www.inclusion-ai.org/
- Acerca de inclusionAI: https://www.inclusion-ai.org/about/
