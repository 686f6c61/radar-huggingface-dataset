# Convergent-ch/Quasar-Fling4.0

## Resumen

Quasar-Fling4.0 es un modelo de lenguaje conversacional en inglés desarrollado por Convergent, un laboratorio independiente con sede en Suiza, y entrenado desde cero. Se trata de un transformer con arquitectura de mezcla de expertos (MoE) al estilo Mixtral, con cuatro capas, tamaño oculto de 48 y 16 expertos por capa de los cuales se activan dos por token. El recuento total de parámetros es de 498.096, con aproximadamente 111.024 activos por token, y una ventana de contexto de 512 tokens.

Su principal rasgo diferencial es la escala: con unos 2 MB de pesos, está diseñado para ejecutarse en cualquier CPU sin GPU y en entornos on-device o de IA local. Fue entrenado en FP8 real (pesos y activaciones en e4m3, gradientes en e5m2), un enfoque poco común en modelos de este tamaño. Es relevante para la comunidad como experimento sobre cuánto rendimiento conversacional y aritmético puede alcanzar un modelo diminuto entrenado íntegramente desde cero con un vocabulario de 320 tokens.

El modelo se publica bajo licencia Apache 2.0, con pesos en safetensors (FP32) y GGUF (F16), e incluye plantilla de chat y configuración de muestreo compatibles con Ollama y llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder MoE estilo Mixtral: 4 capas, hidden size 48, 4 cabezas (tamaño 12), RoPE |
| Parametros totales | 498.096 (embeddings de entrada y salida compartidos) |
| Parametros activos | ~111.024 por token (16 expertos SwiGLU por capa, 2 activos) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | FP8 real durante entrenamiento (e4m3/e5m2 con una escala dinámica por tensor); pesos publicados en FP32 (safetensors) y F16 (GGUF) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.safetensors` (FP32, 2,0 MB) y `quasar-fling4.0.gguf` (F16, 1,0 MB) |

Datos adicionales del modelo: vocabulario de 320 tokens, 16 expertos de tamaño 48 por capa con pérdida de balanceo de carga. Fecha de publicación: 2026-12-27.

## Arquitectura y entrenamiento

La arquitectura es un decoder causal de 4 capas con atención por RoPE y cuatro cabezas de atención de tamaño 12. Cada capa incluye 16 expertos SwiGLU de dimensión 48, de los que el router selecciona dos por token y entrena con una pérdida de balanceo de carga. Los embeddings de entrada y salida están atados. El entrenamiento se realizó en FP8 (e4m3 para pesos y activaciones, e5m2 para gradientes, con una escala dinámica por tensor) y pesos maestros en FP32.

El proceso consta de dos fases. La preetrenamiento se ejecutó durante 76.293 pasos, con aproximadamente 10.000 millones de tokens y el optimizador Muon para las matrices de pesos ocultas; la mezcla incluyó texto web educativo (FineWeb-Edu), historias cortas (TinyStories), Wikipedia en inglés simple y texto sintético de aritmética básica. La pérdida de validación final fue 1,482 (web 1,760, historias 1,103, Wikipedia 1,895, aritmética 0,222), valores calculados por token sobre un vocabulario de 320 palabras que no son comparables con modelos de vocabulario mayor. El ajuste conversacional se realizó durante 61.035 pasos, con unos 2.000 millones de tokens sobre una mezcla de chats de aproximadamente 163 millones de tokens (mezcla de chat de Quasar 3.2, SmolTalk, UltraChat y OASST2 en inglés, con respuestas recortadas a unos 96 tokens como máximo, más un 10 % de chats aritméticos sintéticos y un 1 % de chats de identidad para el nuevo nombre). Se excluyeron los chats de matemáticas y código de las fuentes generales y la pérdida se calculó solo sobre las respuestas del modelo. La pérdida de validación final fue 0,767.

## Capacidades

- Generación de texto conversacional en inglés con respuestas breves (media de 14,4 palabras).
- Aritmética de números pequeños y problemas de palabras cotidianos de hasta dos pasos: suma, resta, multiplicación, división, reparto, conversión de unidades, velocidad y distancia, porcentajes, compras y edades.
- Comprensión de plantilla de chat: acepta mensajes con roles `user` y `assistant` mediante `apply_chat_template`.
- Identidad conversacional estable: reconoce su nombre en 6 de 6 comprobaciones del test de chat del autor.
- Redacción corta y edición básica de texto: 3 de 15 comprobaciones de edición superadas.
- Seguimiento parcial de instrucciones con restricciones verificables: 6 de 30 comprobaciones superadas.
- Soporte de inferencia en CPU mediante Ollama/llama.cpp con configuración recomendada (`temperature 0.3`, `top_k 40`, `top_p 0.9`, `repeat_penalty 1.15`, `num_ctx 512`).
- No dispone de tool calling, ni de modo de razonamiento explícito, ni de visión, audio u otras modalidades.

## Casos de uso

- Demostraciones educativas de arquitecturas MoE: el modelo sirve para ilustrar el funcionamiento de un router de expertos, el balanceo de carga y el entrenamiento en FP8 real en un entorno sin GPU y con un tiempo de ejecución mínimo.
- Experimentación en IA local y on-device: al ocupar apenas 1-2 MB, se puede integrar en dispositivos con recursos muy limitados (microcontroladores con más de 2 MB de RAM, Raspberry Pi, navegador) para estudiar el rendimiento de modelos diminutos en producción.
- Validación de pipelines de cuantización y formatos: es útil como caso de prueba para comparar FP32 frente a GGUF F16 y verificar compatibilidad de plantillas y configuraciones de muestreo en Ollama o llama.cpp.
- Investigación sobre tokenizadores de vocabulario reducido: con 320 tokens de vocabulario, permite estudiar cómo afecta la granularidad del tokenizador al rendimiento en tareas de chat y aritmética.
- Aprendizaje de problemas aritméticos elementales: supera 18 de 24 comprobaciones en problemas de palabras, por lo que puede emplearse como demostración de razonamiento numérico limitado en contextos formativos.
- Pruebas de regresión de infraestructura de inferencia: su tamaño permite ejecutar ciclos de pruebas completos en segundos, por lo que es adecuado como caso de humo (smoke test) en sistemas de despliegue de modelos.
- Estudio de efectos de data mixes: las dos fases documentadas (preentrenamiento sintético y ajuste conversacional) lo convierten en un objeto de estudio para analizar la influencia de la mezcla de datos sintéticos frente a fuentes reales.

## Benchmarks y rendimiento

Evaluación del test de chat propio de Convergent: 60 prompts escritos a mano, cada uno respondido tres veces con semillas 7, 1 y 2 (temperatura 0,3, top_p 0,9, penalización de repetición 1,15). 37 prompts tienen comprobación automática, 111 comprobaciones en total.

| Métrica | Fling 3.8 (103K, denso) | Quasar-Fling4.0 (498K total, 111K activos) |
|---|---:|---:|
| Comprobaciones superadas (de 111) | 22 | 33 |
| Respuestas con bucles (de 180) | 0 | 0 |
| Problemas de palabras | 6/24 | 18/24 |
| Instrucciones | 7/30 | 6/30 |
| Edición | 3/15 | 3/15 |
| Conocimiento | 0/36 | 0/36 |
| Identidad | 6/6 | 6/6 |
| Media de palabras por respuesta | 14,3 | 14,4 |

No se han publicado resultados de MMLU, HumanEval, GSM8K u otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 MB (no requiere GPU); aproximadamente 1 MB en GGUF F16 y 2 MB en safetensors FP32.
- GPU recomendadas: no aplica; se ejecuta en CPU. Caben todas las GPU consumer y de datacenter, pero no es necesario su uso.
- Cabe en GPU consumer y en dispositivos sin GPU: sí, en cualquier CPU con más de unos pocos MB de memoria disponible.
- Opciones de despliegue: Ollama (`Modelfile` con `quasar-fling4.0.gguf` F16), llama.cpp, transformers (`AutoModelForCausalLM`), text-generation-inference (el tag `text-generation-inference` y `endpoints_compatible` aparecen en el Hub).
- Latencia y throughput estimados: no disponible en la información proporcionada. La guía de Ollama recomienda `num_ctx 512`, en consonancia con la ventana de contexto del modelo.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Activos | Contexto | Licencia | Disponibilidad | Rendimiento publicado |
|---|---:|---:|---:|---|---|---|
| Quasar-Fling4.0 | 498.096 | ~111.024 | 512 | Apache 2.0 | HF, GGUF, Ollama | 33/111 en test de chat propio; 18/24 problemas |
| Fling 3.8 | 103.000 (denso) | — | no disponible | no disponible | No publicado | 22/111 en test de chat propio; 6/24 problemas |
| TinyStories/Modelos diminutos de la literatura | no disponible | no disponible | no disponible | no disponible | — | no disponible |

La única comparación cuantitativa disponible es con el modelo previo del mismo autor, Fling 3.8, que no se ha publicado. No se han encontrado otros modelos comparables de la misma categoría con datos de rendimiento en la información proporcionada.

## Limitaciones y advertencias

- Conocimiento factual prácticamente nulo: 0 de 36 comprobaciones de conocimiento; inventa datos, nombres y cifras.
- Riesgo alto de alucinación: al carecer de hechos y tener una ventana de contexto muy reducida (512 tokens), no se debe confiar en él para tareas informativas.
- Instrucciones: raramente cumple restricciones verificables como "responde en tres palabras" (6 de 30 comprobaciones).
- Aritmética limitada: solo números pequeños y problemas de palabras cotidianos; en ocasiones enuncia un número erróneo primero y el correcto en la explicación.
- Longitud: las respuestas son cortas (media de 14,4 palabras), lo que limita su uso como asistente sobre tareas abiertas.
- Idioma: exclusivamente inglés.
- Licencia: Apache 2.0, permisiva para uso comercial, con atribución y avisos de la licencia. Cada fuente de datos se usa bajo su propia licencia (FineWeb-Edu, TinyStories, Wikipedia en inglés simple, Quasar 3.2 chat mix, SmolTalk, UltraChat, OASST2).
- Uso prohibido explícito: el autor desaconseja su uso en decisiones médicas, legales, financieras o de seguridad.
- En producción: el modelo es un experimento y no un asistente general; su ventana de 512 tokens y su vocabulario de 320 tokens limitan la gravedad de los casos de uso reales. No hay soporte de tool calling ni de agentes.

## Enlaces

- Hugging Face: https://huggingface.co/Convergent-ch/Quasar-Fling4.0
- Página del laboratorio (about): https://convergent-web.vercel.app/about
- Guía de ejecución local: https://convergent-web.vercel.app/run-locally
- Lista de modelos: https://convergent-web.vercel.app/models
- Model card de Quasar 3.2 Max 800M (fuente de la mezcla de chat): https://huggingface.co/Convergent-ch/Quasar-3.2-Max-800M
