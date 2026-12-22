# ggufvault/Qwen3Guard-Gen-8B-i1-GGUF

## Resumen

Qwen3Guard-Gen-8B-i1-GGUF es la cuantización en formato GGUF del modelo Qwen3Guard-Gen-8B, un modelo especializado en moderación de contenido y clasificación de seguridad desarrollado por Alibaba Qwen. El repositorio está publicado por el usuario ggufvault y deriva del modelo base `Qwen/Qwen3Guard-Gen-8B`, que a su vez desciende de la familia Qwen3-8B.

El modelo resuelve un problema concreto: evaluar si una consulta de usuario o la respuesta de un asistente contiene contenido prohibido, clasificándolo en tres niveles (Safe, Unsafe, Controversial) y asignando categorías de riesgo como violencia, contenido sexual, PII, autolesión, jailbreak o violación de derechos de autor. Su relevancia actual radica en que permite desplegar un guardarraíl de seguridad localmente, sin depender de APIs externas, gracias a la cuantización IQ4_XS en formato GGUF.

Con 8.190.735.360 parámetros y una ventana de contexto de 32.768 tokens, el modelo está pensado para integrarse en pipelines de moderación en tiempo real, filtrado de prompts y auditoría de respuestas generadas por otros LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only) |
| Parametros totales | 8.190.735.360 (~8,19 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | IQ4_XS (iMatrix / i1-GGUF); el autor ofrece además Q8_0, Q6_K, Q5_K_M y Q4_K_M en un repositorio separado |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp, Ollama, LM Studio, Jan, Open WebUI) |

## Arquitectura y entrenamiento

El modelo base Qwen3Guard-Gen-8B emplea la arquitectura Qwen3ForCausalLM, un transformer decoder-only denso de 8,19 mil millones de parámetros con una ventana de contexto máxima de 32.768 tokens. El modelo está especializado en tareas de clasificación de seguridad mediante generación de texto estructurado: produce una primera línea con la etiqueta de seguridad (Safe, Unsafe o Controversial) y una segunda línea con las categorías de contenido inseguro detectadas.

Esta versión concreta es una cuantización IQ4_XS generada con llama.cpp usando calibración iMatrix sobre el corpus `bartowski_v6` (mezcla híbrida de chat multi-turno, tool calling, código y razonamiento matemático). El proceso protege los tensores de salida y de embeddings con Q8_0. No se dispone de información detallada sobre el número de tokens de entrenamiento del modelo base, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Clasificación de seguridad de contenido: evalúa consultas de usuario y respuestas de asistente, devolviendo una etiqueta (Safe, Unsafe, Controversial) y categorías de riesgo.
- Categorización de contenido inseguro: violencia, actos ilegales no violentos, contenido sexual, PII, suicidio y autolesión, actos poco éticos, temas políticamente sensibles, violación de derechos de autor y jailbreak.
- Detección de rechazos: en el caso de respuestas de asistente, determina si la respuesta es una negativa a la consulta del usuario.
- Modo de razonamiento: la plantilla de chat incluye etiquetas think, lo que permite un modo de razonamiento explícito antes de emitir la evaluación.
- Soporte de tool calling / function calling: la plantilla ChatML incluye formato para herramientas (`<tools>` y `<tool_call>`).
- Conversación multi-turno: la plantilla procesa el historial completo de la conversación para evaluar únicamente el último turno.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Moderación de prompts en producción: el modelo puede colocarse como filtro previo a un LLM generativo para clasificar la consulta del usuario y bloquear aquellas marcadas como Unsafe o Controversial antes de que lleguen al modelo principal.
- Auditoría de respuestas generadas: al evaluar la última respuesta del asistente, permite detectar contenido inseguro en la salida de otro modelo y activar mecanismos de fallback o regeneración.
- Detección de jailbreaks: la categoría específica de jailbreak permite identificar intentos de manipulación de prompts en sistemas conversacionales expuestos al público.
- Cumplimiento normativo y protección de datos: la detección de PII en consultas y respuestas facilita el cumplimiento de normativas de privacidad antes de registrar o procesar conversaciones.
- Filtrado en plataformas de contenido generado por usuarios: integrado en un pipeline de publicación, clasifica comentarios o publicaciones y enruta los casos dudosos a revisión humana.
- Despliegue local en entornos con requisitos de privacidad: al ser un GGUF ejecutable con llama.cpp u Ollama, permite moderar conversaciones sin enviar datos a servicios externos, algo relevante en sectores regulados.
- Evaluación de datasets de entrenamiento: puede usarse para etiquetar automáticamente grandes volúmenes de texto y filtrar contenido inseguro antes de incorporarlo a un corpus de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numéricos en la información disponible. La model card incluye una imagen de referencia con las cifras del modelo base (`Qwen/Qwen3Guard-Gen-8B`), pero los valores concretos no están transcritos en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 5,1 GB en disco; con cuantización IQ4_XS se estima un uso de VRAM de aproximadamente 5-6 GB, incluyendo overhead de contexto.
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM; para contexto completo de 32K se recomienda 12 GB o más.
- Compatibilidad con GPU de consumo: sí, cabe en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 y similares.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repositorio incluye plantilla Jinja compatible con `--jinja`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3Guard-Gen-8B-i1-GGUF (este) | 8,19 B | 32.768 | Apache 2.0 | GGUF (IQ4_XS) | Cuantización iMatrix de Qwen3Guard-Gen-8B |
| Qwen/Qwen3Guard-Gen-8B | 8,19 B | 32.768 | Apache 2.0 | safetensors | Modelo base sin cuantizar |
| ggufvault/Qwen3Guard-Gen-8B-GGUF | 8,19 B | 32.768 | Apache 2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Mismo modelo con cuantizaciones K estáticas |
| Qwen/Qwen3-8B | 8,19 B | 32.768 | Apache 2.0 | safetensors | Modelo generalista del que desciende Qwen3Guard |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al ser un modelo de moderación, sus criterios de clasificación reflejan la política de seguridad definida por el desarrollador y pueden no alinearse con las políticas de cada organización.
- Riesgo de alucinación: como modelo generativo, puede producir clasificaciones inconsistentes en casos ambiguos; se recomienda validar con conjuntos de prueba propios.
- Limitaciones de contexto o idioma: la ventana es de 32.768 tokens; no se especifican los idiomas soportados, por lo que el rendimiento en castellano no está garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución.
- Caveats para producción: la cuantización IQ4_XS introduce pérdida de precisión respecto al modelo base; para tareas críticas de moderación conviene evaluar la variante Q8_0 o el modelo sin cuantizar. La plantilla de chat está orientada a evaluar únicamente el último turno, lo que debe tenerse en cuenta al integrarla en pipelines propios.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Qwen3Guard-Gen-8B-i1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3Guard-Gen-8B
- Linaje upstream: https://huggingface.co/Qwen/Qwen3-8B
- Variante con cuantizaciones K estáticas: https://huggingface.co/ggufvault/Qwen3Guard-Gen-8B-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
