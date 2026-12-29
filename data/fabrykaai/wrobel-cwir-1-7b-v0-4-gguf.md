# FabrykaAI/Wrobel-Cwir-1.7B-v0.4-GGUF

## Resumen

Wrobel-Cwir-1.7B-v0.4-GGUF es la versión cuantizada en formato GGUF del checkpoint de investigación Wrobel-Cwir-1.7B-v0.4, desarrollado por Fabryka AI / SlayerLab (Arkadiusz Słota). Se trata de un modelo de lenguaje de 1,73B de parámetros orientado al polaco como idioma principal y diseñado específicamente para funcionar como agente autónomo de programación y uso de herramientas dentro de `Oh-My-Pi` (OMP), LM Studio y `llama-server --jinja`.

La conversión a GGUF se realizó con `llama.cpp` a partir de los pesos bf16 del repositorio base, e incluye una plantilla de chat Jinja modificada que emite siempre un prefijo think cerrado (`enable_thinking` por defecto a `false`) y parsea los argumentos de tool calls con `fromjson`, lo que permite bucles multi-turno compatibles con la API de OpenAI sin flags adicionales en el cliente. Requiere un runtime de `llama.cpp` con soporte LFM3 (release `b11960` o superior).

Es relevante ahora porque el autor lo publica explícitamente como un checkpoint de investigación work-in-progress que no superó su umbral interno de calidad: en un bucle real de OMP de 10 tareas aprobó 5/10 (aproximadamente 2-3/10 tras verificación de contenido) frente al umbral de ≥ 7/10 sin bucles, con veredicto interno "NOT A WIN". Es, por tanto, un artefacto interesante para investigación y experimentación, no para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con 24 capas ShortConv + Grouped-Query Attention (LFM3) |
| Parametros totales | 1.728.801.600 (1,73B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 65.536 tokens (configuración de referencia con `-c 65536`) |
| Tipos de cuantizacion | Q8_0 (único archivo publicado en este repo) |
| Idiomas soportados | pl (principal), en |
| Licencia | LFM Open License v1.0 (`lfm1.0`) |
| Formato de pesos | GGUF (generado con llama.cpp desde bf16) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura híbrida LFM3 de 24 capas que combina bloques `ShortConv` con atención Grouped-Query (GQA). Sobre los pesos bf16 originales de `SlayerLab/Wrobel-Cwir-1.7B-v0.4`, el repositorio GGUF añade únicamente la cuantización a Q8_0 y una plantilla de chat Jinja embebida distinta a la del repositorio bf16: la generación emite siempre un prefijo think cerrado (`enable_thinking` por defecto a `false`) y los argumentos JSON de las tool calls se procesan con `fromjson`, habilitando bucles de herramientas multi-turno compatibles con OpenAI.

Según la model card, el entrenamiento del modelo base se basa en SFT multi-turno v0.4 derivado de la versión v0.3. No se han publicado detalles en la información disponible sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron etapas de RLHF o DPO. La evaluación reportada se realizó en un bucle real de OMP de 10 tareas: 10/10 sesiones finalizadas de forma autónoma (frente a 6/10 de v0.3), pero solo 5/10 tareas aprobadas, y una mejora de +0,087 en OMP-VAL (considerada no concluyente).

## Capacidades

- Generación de texto conversacional en polaco (idioma principal) e inglés.
- Razonamiento multi-turno con modo thinking opcional mediante etiquetas think, desactivado por defecto en la plantilla Jinja.
- Tool calling / function calling en formato compatible con OpenAI, con parsing de argumentos JSON vía `fromjson`.
- Operación como agente de programación autónomo dentro de `Oh-My-Pi` (OMP), incluyendo herramientas de búsqueda y ficheros (`glob`/`grep`).
- Integración directa con LM Studio y `llama-server --jinja` para bucles de herramientas multi-turno.
- Capacidad de finalizar sesiones de agente de forma autónoma (10/10 sesiones completadas en la evaluación reportada).
- No se reportan capacidades de visión, audio ni otras modalidades.

## Casos de uso

- **Agente de programación local en OMP**: el modelo está diseñado para lanzarse dentro del directorio del repositorio objetivo y ejecutar tareas de edición y navegación de código con `glob`/`grep` acotados; encaja en flujos locales de desarrollo asistido en polaco donde el usuario prioriza privacidad y bajo consumo de recursos.
- **Prototipado de bucles de tool calling compatibles con OpenAI**: gracias a la plantilla Jinja con `fromjson`, permite validar integraciones de agente (multi-turno, múltiples llamadas a herramientas) contra un servidor `llama-server` local sin cambiar clientes ni añadir flags.
- **Investigación sobre agentes pequeños en polaco**: el checkpoint sirve como línea base experimental para estudiar el comportamiento de modelos de 1,73B en tareas de agente y comparar con versiones posteriores (v0.3 → v0.4), dado que el autor publica también los resultados negativos.
- **Evaluación de cuantización Q8_0 en arquitecturas híbridas ShortConv+GQA**: útil para medir el impacto de la cuantización de 8 bits sobre un modelo LFM3 en tareas de tool calling y razonamiento, comparando contra los pesos bf16.
- **Despliegue en LM Studio para asistentes de código locales**: el archivo único Q8_0 (1,72 GiB) se carga en LM Studio reciente con soporte LFM3, permitiendo un asistente conversacional con tool calling en equipos de gama media.
- **Generación de datos sintéticos y pruebas de regresión de plantillas**: la plantilla con prefijo think cerrado y argumentos JSON deterministas facilita generar trazas reproducibles para validar pipelines de agentes antes de migrar a modelos mayores.
- **Educación y demostraciones de agentes locales**: al ser un modelo pequeño y con requisitos modestos, sirve para mostrar en talleres cómo funciona un bucle de agente con herramientas sobre un servidor OpenAI-compatible local.

## Benchmarks y rendimiento

| Evaluación | Resultado | Contexto |
|---|---|---|
| Bucle real OMP (10 tareas) | 5/10 aprobadas (~2-3/10 tras verificación de contenido) | Umbral interno ≥ 7/10 sin bucles; veredicto "NOT A WIN" |
| Sesiones OMP finalizadas de forma autónoma | 10/10 | Frente a 6/10 de v0.3 |
| OMP-VAL | +0,087 | Mejora considerada no concluyente |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,8-2,2 GB para el archivo Q8_0 (1,72 GiB) más overhead de contexto; el contexto completo de 65.536 tokens incrementa el consumo de KV cache según el runtime.
- GPU recomendadas: cualquier GPU consumer con ≥ 4 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente; también funciona en CPU.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU moderna con al menos 4 GB de VRAM.
- Opciones de despliegue: `llama.cpp` (release `b11960` o superior con soporte LFM3), `llama-server --jinja`, LM Studio (versiones recientes; builds antiguas reportan "unsupported architecture"), y clientes OpenAI-compatibles como OMP.
- Latencia y throughput estimados: no disponible (no se han publicado mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wrobel-Cwir-1.7B-v0.4-GGUF | 1,73B | 65.536 | Agente de código/tool use, polaco-first | LFM Open License v1.0 | GGUF en Hugging Face |
| Wrobel-Cwir-1.7B-v0.4 (bf16) | 1,73B | 65.536 | Mismo modelo sin cuantizar | LFM Open License v1.0 | Pesos bf16 en Hugging Face |
| Wrobel-Cwir-1.7B-v0.3 | 1,7B (aprox.) | no disponible | Versión anterior del mismo linaje | no disponible | Hugging Face (referenciado en la model card) |

No se dispone en la información proporcionada de comparativas con otros modelos de la misma categoría (mismo tamaño o misma tarea); los únicos puntos de comparación documentados son las versiones previas del propio linaje Wrobel-Cwir.

## Limitaciones y advertencias

- Checkpoint work-in-progress publicado deliberadamente sin superar el umbral interno de release: veredicto interno "NOT A WIN"; no apto para producción sin evaluación propia.
- Tasa de éxito baja en tareas reales de agente: 5/10 tareas aprobadas en el bucle OMP, y aproximadamente 2-3/10 tras verificación de contenido.
- El autor advierte de que las salidas y tool calls requieren ejecución en sandbox y no constituyen asesoramiento profesional.
- Idiomas limitados a polaco e inglés; no se reporta cobertura multilingüe adicional.
- La licencia LFM Open License v1.0 restringe el uso comercial a usuarios o entidades con ingresos anuales no superiores a 10 millones de USD (Sección 5).
- Requiere runtime `llama.cpp` con soporte LFM3 (`b11960` o superior); versiones antiguas de LM Studio fallan con "unsupported architecture".
- Riesgo de alucinación y bucles en tool calling no cuantificado en la información disponible; el propio criterio de release menciona "sin bucles" como requisito no cumplido.
- No se han publicado detalles de composición del dataset ni de sesgos conocidos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/FabrykaAI/Wrobel-Cwir-1.7B-v0.4-GGUF
- Modelo base (bf16): https://huggingface.co/SlayerLab/Wrobel-Cwir-1.7B-v0.4
- Licencia LFM Open License v1.0: archivo `LICENSE` incluido en el repositorio
- Aviso de cambios respecto al modelo base: `MODIFIED.txt` en el repositorio
- Atribución de datos de terceros: `THIRD_PARTY_DATA_ATTRIBUTION.md` en el repositorio
