# divinetribe/Huihui-Qwen3-8B-abliterated-v2-4bit-mlx

## Resumen

Huihui-Qwen3-8B-abliterated-v2-4bit-mlx es una conversión a formato MLX de 4 bits del modelo Qwen3-8B sometido a un proceso de "abliteration" por parte de huihui-ai. El abliteration consiste en ortogonalizar la dirección de rechazo de los pesos del transformer, de modo que el modelo deja de negarse a responder ante instrucciones que un modelo instruct estándar declinaría, manteniendo la coherencia en tareas ordinarias. Esta versión concreta la publica divinetribe y está pensada para ejecutarse íntegramente en local sobre Apple Silicon.

El modelo base es Qwen3-8B, un transformer denso de 8.190.735.360 parámetros (aproximadamente 8,2 mil millones) con 36 capas. La conversión aplica cuantización afín de 4 bits con tamaño de grupo 64 mediante `mlx_lm.convert`, lo que reduce el peso en disco a 4,6 GB y permite cargarlo cómodamente en un Mac con 16 GB de RAM unificada. No requiere GPU dedicada ni clave de API.

Su relevancia práctica radica en que combina tres factores poco habituales: un modelo de 8B con calidad de razonamiento razonable, ausencia de rechazos por alineación y un formato nativo para el stack MLX de Apple, lo que lo hace utilizable como agente local o asistente de código sin conexión. La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3), 36 capas |
| Parametros totales | 8.190.735.360 (~8,2B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4-bit affine, group size 64 (via mlx_lm.convert) |
| Idiomas soportados | Ingles (segun metadatos); el base Qwen3 es multilingue pero no se declara aqui |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (no GGUF, no llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-8B: un transformer denso decoder-only de 36 capas con atención completa estándar (no se documenta en la información disponible el uso de atención lineal ni mecanismos híbridos SSM en esta variante). El modelo original fue entrenado por el equipo Qwen de Alibaba; los detalles de composición del dataset, número de tokens y etapas de RLHF/DPO no se incluyen en la model card proporcionada.

La innovación técnica de esta ficha no está en el entrenamiento sino en dos transformaciones posteriores. Primero, huihui-ai aplica abliteration: calcula la dirección de activación asociada a rechazos y la elimina mediante ortogonalización de los pesos, preservando el resto de capacidades. Segundo, divinetribe realiza la conversión a MLX con cuantización afín de 4 bits y grupo de 64, generando safetensors nativos para el runtime `mlx-lm`. No se menciona decodificación especulativa ni técnicas adicionales de aceleración.

## Capacidades

- Generación de texto conversacional multi-turno en inglés.
- Razonamiento y respuesta a instrucciones sin rechazos por alineación (comportamiento "uncensored" derivado del abliteration).
- Generación de código y tareas de asistencia técnica, incluyendo su uso como agente local en el proyecto Claude Code Local del mismo autor.
- Ejecución 100% on-device sobre Apple Silicon (M1, M2, M3, M4, M5), sin conexión a red.
- Carga en LM Studio y cualquier runtime compatible con MLX.
- Soporte de tool calling / function calling: no confirmado explícitamente en la información disponible, aunque el modelo base Qwen3 lo soporta; verificar en la práctica.
- Capacidades multilingües: los metadatos declaran solo inglés; el base Qwen3 es multilingüe pero esta variante no lo garantiza.
- Modo thinking (etiquetas think): el base Qwen3 lo incorpora, pero no se documenta en esta conversión; no confirmado.

## Casos de uso

- Asistente de código local en Mac: se integra mediante `mlx-lm` o LM Studio para autocompletar, explicar y refactorizar código sin enviar datos a la nube, aprovechando que el modelo corre en 4,6 GB sobre 16 GB de RAM.
- Agente autónomo en Apple Silicon: el autor lo incluye como "fighter" en Claude Code Local, un servidor MLX nativo compatible con la API de Anthropic, por lo que puede usarse como backend de agentes que ejecutan tareas multi-paso sobre el sistema de ficheros.
- Procesamiento de documentos sensibles offline: al no requerir API ni conexión, es adecuado para resumir o extraer información de material confidencial en portátiles Mac.
- Generación de contenido sin restricciones de rechazo: útil para investigación sobre alineación, red-teaming y evaluación de sesgos, donde se necesita un modelo que responda a prompts que un instruct estándar declinaría.
- Prototipado rápido de aplicaciones de chat: la instalación con `pip install mlx-lm` y una llamada a `mlx_lm.generate` permite tener un chatbot funcional en minutos en un MacBook.
- Educación y experimentación con cuantización: sirve como caso de estudio de conversión MLX 4-bit y de los efectos del abliteration sobre las capacidades del modelo, comparándolo con el Qwen3-8B original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM unificada: 4,6 GB en disco; el autor indica que 16 GB de RAM unificada son "cómodos" para cargarlo y operar.
- GPU: no requiere GPU dedicada; funciona con la GPU integrada de Apple Silicon.
- Cabe en consumer hardware: sí, en cualquier Mac con chip M1/M2/M3/M4/M5 y al menos 16 GB de memoria unificada.
- Opciones de despliegue: `mlx-lm` (CLI y API Python), LM Studio y cualquier runtime que lea modelos MLX. No es compatible con llama.cpp, Ollama ni vLLM en este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Huihui-Qwen3-8B-abliterated-v2-4bit-mlx (este) | ~8,2B | no disponible | MLX safetensors 4-bit | Apache 2.0 | Abliterated, optimizado para Apple Silicon |
| Qwen/Qwen3-8B (base) | ~8,2B | no disponible | safetensors | Apache 2.0 | Modelo original con alineación estándar |
| huihui-ai/Huihui-Qwen3-8B-abliterated-v2 | ~8,2B | no disponible | safetensors | Apache 2.0 | Abliterated sin cuantizar; requiere más memoria |
| Versiones GGUF de Qwen3-8B | ~8,2B | no disponible | GGUF | Apache 2.0 | Compatibles con llama.cpp/Ollama, no con MLX |

## Limitaciones y advertencias

- Modelo "uncensored": el abliteration elimina la dirección de rechazo, por lo que puede generar contenido dañino, ilegal o sesgado; el usuario es responsable de su uso y del cumplimiento legal.
- Riesgo de alucinación inherente a un modelo de 8B, especialmente en tareas de razonamiento complejo o datos factuales.
- Idiomas: los metadatos declaran solo inglés; el rendimiento en castellano no está garantizado ni documentado.
- Contexto: no se especifica la longitud de ventana en la información disponible; no asumir la del base sin verificar.
- Formato exclusivo MLX: no es utilizable en llama.cpp, Ollama, vLLM ni GPUs NVIDIA/AMD; queda restringido a Apple Silicon.
- La cuantización 4-bit puede degradar ligeramente la calidad respecto al modelo abliterated sin cuantizar.
- Tool calling y modo thinking no están confirmados en esta conversión concreta; conviene validarlos antes de usarlos en producción.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado puede infringir otras normativas; revisar antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/divinetribe/Huihui-Qwen3-8B-abliterated-v2-4bit-mlx
- Modelo base abliterated: https://huggingface.co/huihui-ai/Huihui-Qwen3-8B-abliterated-v2
- Modelo original: https://huggingface.co/Qwen/Qwen3-8B
- Colección del autor: https://huggingface.co/collections/divinetribe/abliterated-mlx-for-apple-silicon
- Repositorio GitHub del autor: https://github.com/nicedreamzapp/claude-code-local
- Leaderboard de agentes locales: https://nicedreamzapp.github.io/agent12/
- Perfil del autor: https://huggingface.co/divinetribe
- GitHub del autor: https://github.com/nicedreamzapp
