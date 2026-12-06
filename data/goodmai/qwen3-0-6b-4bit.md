# goodmai/Qwen3-0.6B-4bit

## Resumen

Qwen3-0.6B-4bit es una conversión al formato MLX del modelo Qwen3-0.6B de Alibaba Qwen, cuantizado a 4 bits para su ejecución eficiente en Apple Silicon. El repositorio lo publica el usuario goodmai como espejo del trabajo original de mlx-community, y está pensado para ejecutarse mediante Basalt, una aplicación y CLI nativa para macOS escrita en Swift, sin dependencia de Python. El modelo base es un transformer de 0,6 mil millones de parámetros con licencia Apache 2.0, orientado a generación de texto y conversación.

La relevancia de esta ficha radica en que empaqueta un modelo pequeño y permisivo en un formato listo para inferencia local en Macs con chip Apple Silicon, con un tamaño de repositorio de solo 0,3 GB. Esto lo convierte en una opción práctica para prototipado rápido, pruebas de pipelines conversacionales y despliegues en dispositivos sin GPU dedicada. La cuantización a 4 bits reduce el peso en memoria a costa de una pérdida de precisión que conviene evaluar por caso de uso.

No se dispone de información publicada por el autor sobre datos de entrenamiento, composición del dataset ni resultados de benchmarks para esta conversión concreta. Los datos técnicos disponibles provienen del repositorio y del modelo base Qwen3-0.6B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), pesos en formato MLX |
| Parametros totales | 596.049.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4 bits (unica variante publicada en este repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), repositorio de 0,3 GB |

## Arquitectura y entrenamiento

El modelo base Qwen3-0.6B es un transformer decoder-only de la familia Qwen3, con 596 millones de parámetros. Esta ficha corresponde a una conversión a MLX realizada con mlx-lm versión 0.24.0 y cuantizada a 4 bits, lo que reduce el peso de los pesos y acelera la inferencia en hardware Apple. No se especifica en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base.

Tampoco se documentan innovaciones técnicas específicas de esta conversión más allá del propio proceso de cuantización MLX. El repositorio no incluye detalles sobre el esquema de cuantización (por ejemplo, group size o bits por componente) ni sobre la plantilla de chat más allá de la referencia al tokenizer del modelo base.

## Capacidades

- Generación de texto y conversación multi-turno, según el pipeline declarado (text-generation) y la orientación conversacional del modelo base.
- Razonamiento y código: capacidades heredadas del modelo base Qwen3-0.6B, si bien no se documentan resultados específicos para esta conversión.
- Soporte de plantilla de chat mediante el tokenizer del modelo base, con `apply_chat_template` en mlx-lm.
- Ejecución local en Apple Silicon a través de MLX y de la aplicación Basalt (macOS 27+, Swift 6.4).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling, agentes, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Prototipado de chatbots locales en macOS: el modelo puede cargarse con mlx-lm o con Basalt para validar flujos conversacionales en un Mac sin GPU dedicada, gracias a su tamaño de 0,3 GB y su cuantización a 4 bits.
- Pruebas de integración de plantillas de chat: sirve para verificar el comportamiento de `apply_chat_template` y el formato de mensajes antes de migrar a modelos mayores de la familia Qwen3.
- Asistentes de texto offline en entornos con restricciones de red: al ejecutarse localmente, permite generar borradores y resúmenes sin enviar datos a servicios externos.
- Evaluación comparativa de cuantizaciones: útil para medir la degradación de calidad entre el modelo base en precisión completa y esta versión a 4 bits en tareas concretas.
- Generación de texto en aplicaciones Swift nativas: la integración con Basalt permite incorporar el modelo en apps macOS sin depender de Python ni de un servidor externo.
- Docencia y experimentación: un modelo pequeño y con licencia Apache 2.0 facilita demostraciones de inferencia local y de ajuste de prompts en cursos y talleres.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 0,3 GB, por lo que la inferencia a 4 bits requiere del orden de varios cientos de MB de memoria unificada, además de overhead del runtime.
- GPU recomendadas: no aplica GPU dedicada; el formato MLX está orientado a Apple Silicon (series M1, M2, M3, M4 y posteriores).
- Cabe en hardware de consumo: sí, en cualquier Mac con chip Apple Silicon; no está pensado para GPUs NVIDIA o AMD.
- Opciones de despliegue: mlx-lm (Python) y Basalt v0.11.0 (macOS, Swift). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en este repositorio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| goodmai/Qwen3-0.6B-4bit | 596 M | no disponible | MLX safetensors 4-bit | Apache 2.0 | Hugging Face, 90 descargas |
| mlx-community/Qwen3-0.6B-4bit | 596 M | no disponible | MLX safetensors 4-bit | Apache 2.0 | Hugging Face (origen de la conversion) |
| Qwen/Qwen3-0.6B | 596 M | no disponible | safetensors | Apache 2.0 | Hugging Face (modelo base) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Al tratarse de una cuantización a 4 bits, es previsible cierta degradación de calidad respecto al modelo base en precisión completa; no se han publicado mediciones al respecto.
- Riesgo de alucinación inherente a un modelo de 0,6 mil millones de parámetros; no debe usarse como fuente de verdad sin verificación.
- No se documentan sesgos conocidos ni evaluación de seguridad para esta conversión.
- Idiomas soportados no especificados; conviene validar el comportamiento en castellano antes de usarlo en producción.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la licencia del modelo base Qwen3-0.6B enlazada en la model card.
- El repositorio depende de un tercero (goodmai) que replica el trabajo de mlx-community; para producción conviene considerar el repositorio upstream.
- El despliegue está limitado a Apple Silicon mediante MLX y Basalt; no hay soporte documentado para CUDA, vLLM o llama.cpp.
- La fecha de creación del repositorio (2026) y el bajo número de descargas (90) sugieren poca validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/goodmai/Qwen3-0.6B-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Conversión upstream: https://huggingface.co/mlx-community/Qwen3-0.6B-4bit
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3-0.6B/blob/main/LICENSE
- Aplicación Basalt: https://bas-alt.vercel.app
- Repositorio Basalt (release v0.11.0): https://github.com/goodmai/basalt/releases/tag/v0.11.0
- Demo de ejecución: https://goodmai-run-with-basalt.static.hf.space/?model=goodmai%2FQwen3-0.6B-4bit&role=chat
- Librería mlx-lm: https://github.com/ml-explore/mlx-lm
