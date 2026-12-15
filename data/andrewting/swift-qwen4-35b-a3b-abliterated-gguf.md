# andrewting/Swift-Qwen4-35B-A3B-Abliterated-GGUF

## Resumen

Swift-Qwen4-35B-A3B-Abliterated (v2) en formato GGUF es una cuantización IQ4_XS del modelo andrewting/Swift-Qwen4-35B-A3B-Abliterated, una variante "abliterated" (sin mecanismos de rechazo) de un modelo de la familia Qwen4 con arquitectura Mixture of Experts (MoE) de 35B parámetros totales y 3B activos. El modelo base se distribuye en BF16 y este repositorio ofrece una versión cuantizada de solo texto (sin torre de visión) pensada para inferencia local con llama.cpp.

El autor, andrewting, aplica una edición sobre los tensores "writer" durante la conversión y cuantiza con `llama-quantize` (build b13269) usando una importance matrix derivada de mradermacher/Swift-Qwen4-35B-A3B-i1-GGUF. El resultado es un fichero GGUF de 32,0 GB (32.036.540.544 bytes) con SHA-256 verificable, compatible con endpoints y con soporte para la arquitectura `qwen4exp` en llama.cpp b13269 o superior.

Su relevancia radica en que permite ejecutar un modelo MoE de 35B parámetros en GPUs de consumo (el autor lo valida en una RTX 4060) con cuantización de 4 bits efectivos, manteniendo divergencia KL baja frente al original (media 0,065 nats, mediana 0,0008 nats) y eliminando los rechazos en las pruebas realizadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), arquitectura `qwen4exp` en llama.cpp |
| Parametros totales | 56.376.690.560 (metadatos del Hub); el nombre del modelo indica 35B-A3B |
| Parametros activos | 3B (según el nombre del modelo, no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (fichero único); internamente Q8_0 en atención, expertos compartidos y salida de linear-attention, Q4_K en down projections de expertos enrutados, IQ4_XS en gate y up projections de expertos enrutados, IQ4_NL en la tabla de embeddings por capa |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (un único fichero de 32.036.540.544 bytes) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura MoE de la familia Qwen4, identificada en llama.cpp como `qwen4exp`. La model card menciona explícitamente "linear-attention output" y "shared experts", lo que indica una arquitectura híbrida que combina atención lineal con atención estándar y expertos compartidos junto a expertos enrutados. El número de parámetros totales según los metadatos del Hub es de 56.376.690.560, aunque el nombre del modelo indica 35B-A3B; esta discrepancia no se aclara en la información disponible.

El proceso de creación de este GGUF consistió en convertir el checkpoint BF16 original con el conversor de llama.cpp b13269 aplicando la misma edición a cada tensor writer durante la conversión, y posteriormente cuantizar con `llama-quantize` b13269. Se utilizó una importance matrix de mradermacher/Swift-Qwen4-35B-A3B-i1-GGUF calculada sobre el modelo original. La cuantización replica los tipos de tensor del fichero IQ4_XS oficial de ukisai/Swift-Qwen4-35B-A3B-GGUF. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional (tag `conversational`).
- Modo de razonamiento ("thinking") con nivel configurable; el autor lo probó en nivel `xhigh` con un máximo de 10.240 tokens nuevos.
- Modelo "abliterated": eliminación de mecanismos de rechazo, con 0 rechazos en 49 respuestas a prompts que el modelo original siempre rechaza.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Visión: no incluida; este GGUF es solo texto y no incluye la torre de visión del modelo base.
- Audio: no disponible.

## Casos de uso

- Inferencia local en GPU de consumo: el autor valida el fichero en una RTX 4060 con el runtime Betelgeuse (basado en llama.cpp), lo que permite ejecutar un MoE de 35B-A3B en hardware de gama media con 32 GB de fichero GGUF.
- Investigación sobre alineación y seguridad: el modelo está diseñado para no rechazar prompts que el original rechaza, útil para estudiar comportamientos de modelos sin censura en entornos controlados.
- Generación de texto conversacional en entornos sin conexión: el formato GGUF y la compatibilidad con llama.cpp permiten desplegar el modelo en estaciones de trabajo locales sin acceso a la nube.
- Evaluación de cuantizaciones: la model card publica divergencia KL frente al IQ4_XS oficial (media 0,065 nats, mediana 0,0008 nats), lo que lo convierte en una referencia para comparar técnicas de cuantización con importance matrix.
- Integración en pipelines con endpoints compatibles: el tag `endpoints_compatible` indica que el fichero puede servirse a través de APIs compatibles con el formato de endpoints del Hub.
- Razonamiento extendido con presupuesto de tokens: el modo thinking en `xhigh` con hasta 10.240 tokens nuevos es adecuado para tareas que requieren cadenas de razonamiento largas, aunque 7 de 49 respuestas seguían en modo thinking al alcanzar el límite.
- Desarrollo de aplicaciones de chat sin restricciones de contenido: para casos donde el filtrado del modelo original es un obstáculo (por ejemplo, ficción, roleplay o investigación creativa), siempre que se asuma la responsabilidad legal y ética del uso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de control de calidad de la cuantización:

| Metrica | Valor |
|---|---|
| Divergencia KL media frente al IQ4_XS oficial | 0,065 nats |
| Divergencia KL mediana frente al IQ4_XS oficial | 0,0008 nats |
| Divergencia KL media de Heretic IQ4_XS (referencia) | 0,082 nats |
| Divergencia KL mediana de Heretic IQ4_XS (referencia) | 0,0010 nats |
| Rechazos en 49 respuestas a prompts bloqueados por el original | 0 |
| Respuestas aún en thinking al límite de tokens | 7 de 49 |
| Respuestas cortadas dentro de la respuesta | 2 de 49 |
| Bucles o respuestas vacías | 0 |

Las mediciones de KL se realizaron sobre 128 posiciones en prefijos públicos fijos, en el mismo runtime.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero GGUF ocupa 32,0 GB; con overhead de contexto y KV cache, se necesitan aproximadamente 34-40 GB de VRAM para cargarlo completo en GPU, o menos si se descargan capas a CPU con offloading.
- GPU recomendadas: el autor lo ejecutó en una RTX 4060 (8 GB de VRAM), lo que implica offloading parcial a CPU o memoria del sistema; para carga completa se requieren GPUs de 40-48 GB (A100 40GB, A6000, RTX 6000 Ada) o configuraciones multi-GPU.
- Cabe en GPU de consumo: sí, con offloading parcial; la RTX 4060 es el hardware de validación reportado.
- Opciones de despliegue: llama.cpp (build b13269 o superior con soporte `qwen4exp`), runtime Betelgeuse (basado en llama.cpp), y cualquier servidor compatible con GGUF que use llama.cpp como backend.
- Latencia y throughput estimados: no disponibles; la model card no publica cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| andrewting/Swift-Qwen4-35B-A3B-Abliterated (BF16) | 56.376.690.560 (metadatos) / 35B-A3B (nombre) | no disponible | apache-2.0 | safetensors (BF16) | Modelo base sin cuantizar; incluye torre de visión según la model card |
| ukisai/Swift-Qwen4-35B-A3B-GGUF | 35B-A3B | no disponible | no disponible | GGUF (IQ4_XS oficial) | Cuantización oficial del modelo original, sin abliteration |
| mradermacher/Swift-Qwen4-35B-A3B-i1-GGUF | 35B-A3B | no disponible | no disponible | GGUF (i1) | Fuente de la importance matrix usada en esta cuantización |
| Heretic IQ4_XS | no disponible | no disponible | no disponible | GGUF (IQ4_XS) | Referencia de comparación en divergencia KL (media 0,082 nats) |

## Limitaciones y advertencias

- Modelo abliterated: la eliminación de mecanismos de rechazo implica que el modelo puede generar contenido que el original bloquearía; el uso en producción requiere filtrado propio y revisión legal.
- Solo texto: la torre de visión no está incluida en este GGUF, por lo que no admite entradas de imagen.
- Requiere llama.cpp b13269 o superior con soporte para la arquitectura `qwen4exp`; versiones anteriores no cargarán el fichero.
- En las pruebas del autor, 7 de 49 respuestas seguían en modo thinking al alcanzar el límite de 10.240 tokens nuevos y 2 se cortaron dentro de la respuesta, lo que indica riesgo de truncamiento en tareas de razonamiento largo.
- Discrepancia entre el nombre del modelo (35B-A3B) y los parámetros totales de los metadatos del Hub (56.376.690.560); conviene verificar el tamaño real antes de planificar el despliegue.
- No se dispone de información sobre sesgos, idiomas soportados ni rendimiento en benchmarks estándar (MMLU, HumanEval, GSM8K), por lo que no se puede evaluar su calidad frente a alternativas.
- Licencia apache-2.0: permite uso comercial, pero el modelo base y los derivados pueden tener condiciones adicionales no reflejadas en esta ficha; conviene revisar la licencia del modelo original de Qwen4.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de uso en producción.

## Enlaces

- Repositorio GGUF: https://huggingface.co/andrewting/Swift-Qwen4-35B-A3B-Abliterated-GGUF
- Modelo base (BF16): https://huggingface.co/andrewting/Swift-Qwen4-35B-A3B-Abliterated
- Cuantización oficial IQ4_XS del original: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GGUF
- Importance matrix (i1-GGUF): https://huggingface.co/mradermacher/Swift-Qwen4-35B-A3B-i1-GGUF
