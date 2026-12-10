# avgrocketman/Nanbeige4.3-3B-FP8

## Resumen

Nanbeige4.3-3B-FP8 es la versión cuantizada en FP8 del modelo Nanbeige4.3-3B, publicado en Hugging Face por el usuario avgrocketman a partir de los pesos oficiales de Nanbeige. Se trata de un modelo de lenguaje de aproximadamente 3.000 millones de parámetros no de embedding (4.169.800.704 parámetros totales según los safetensors), diseñado para generación de texto, razonamiento y uso como agente con soporte de tool calling. La cuantización emplea FP8 E4M3 con bloques de pesos de 128×128 y cuantización dinámica de activaciones, además de caché KV en `fp8_e4m3`, lo que reduce el checkpoint a 4,84 GiB frente a los aproximadamente 8 GB en BF16.

El interés de esta variante reside en su integración directa con motores de servicio como SGLang y vLLM sobre GPUs NVIDIA con Tensor Cores FP8 nativos (Hopper, Ada Lovelace y Blackwell), lo que permite servir un modelo de contexto largo (hasta 524.288 tokens) con menor huella de memoria y mayor throughput que la versión BF16. El modelo base destaca por su ventana de contexto de 512K, su modo de razonamiento configurable mediante las etiquetas think y su soporte de plantilla de chat con herramientas.

La licencia Apache 2.0 y los idiomas declarados (inglés y chino) lo sitúan como una opción práctica para despliegues de agentes y asistentes conversacionales en producción, siempre que el hardware disponga de soporte FP8. Esta ficha describe tanto la variante cuantizada como las características heredadas del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (detalles no disponibles); pesos en FP8 E4M3 con bloques 128×128 y activaciones dinámicas |
| Parámetros totales | 4.169.800.704 (≈3B no de embedding) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 524.288 tokens (512K) |
| Tipos de cuantización | FP8 (E4M3, block-wise 128×128); existen variantes INT8, INT4 y GGUF del modelo base; caché KV en fp8_e4m3 |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (custom_code), con requisito de `trust-remote-code` |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de que es un transformer de aproximadamente 3B parámetros no de embedding con soporte de contexto de hasta 512K tokens. No se especifican el número de capas, la dimensión oculta, el tipo de atención ni si emplea mecanismos como atención lineal o decodificación especulativa. Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

Lo que sí se describe con precisión es el proceso de cuantización: los pesos se almacenan en FP8 E4M3 con granularidad de bloque 128×128 y las activaciones se cuantizan de forma dinámica. El checkpoint resultante ocupa 4,84 GiB y está pensado para GPUs con Tensor Cores FP8 nativos. La plantilla de chat incorpora tres controles: `enable_thinking` (activa o desactiva las trazas de razonamiento, activado por defecto), `preserve_thinking` (conserva el razonamiento de turnos anteriores, útil en uso multi-turno con herramientas) y `tools`/`tool_call_format` (habilita tool calling, con formato XML recomendado y JSON también soportado). Se recomiendan parámetros de muestreo distintos según el escenario: temperatura 1.0, top_p 0.95 y top_k 20 para tareas agénticas, y temperatura 0.6 para razonamiento y chat.

## Capacidades

- Generación de texto y conversación multi-turno con contexto de hasta 512K tokens.
- Razonamiento explícito configurable mediante etiquetas think, con modo no-thinking para respuestas rápidas.
- Tool calling y function calling, con formatos XML (recomendado) y JSON, y parsers dedicados en SGLang (`nanbeige`) y vLLM (`qwen3_coder`).
- Uso como agente en tareas multi-paso, con la opción `preserve_thinking` para mantener el razonamiento entre turnos.
- Capacidades multilingües limitadas a inglés y chino según la model card.
- Integración con APIs compatibles con OpenAI a través de SGLang y vLLM.
- No se documentan capacidades de visión, audio ni otras modalidades.

## Casos de uso

- Agentes de tool calling en producción: el modelo puede invocar funciones externas mediante los formatos XML o JSON soportados, con parsers nativos en SGLang y vLLM, lo que facilita integrarlo en orquestadores de agentes sin post-procesado manual.
- Asistentes conversacionales de contexto largo: la ventana de 512K tokens permite mantener conversaciones o documentos completos en memoria, útil para atención al cliente con historiales extensos o análisis de contratos.
- Automatización de tareas de oficina multi-turno: con `preserve_thinking` activado, el modelo conserva el razonamiento entre turnos, lo que encaja en flujos de trabajo que requieren continuidad (gestión de correo, hojas de cálculo, documentos).
- Agentes de código: aunque no se publican benchmarks de HumanEval, la plantilla de chat y el soporte de herramientas permiten usarlo en pipelines de generación y revisión de código con acceso a terminal o repositorio.
- Razonamiento matemático y analítico: el modo thinking con temperatura 0.6 y hasta 131.072 tokens nuevos está pensado para problemas que requieren cadenas de razonamiento largas.
- Despliegue de bajo coste en GPUs Ada Lovelace: al caber en una RTX 4090 con cuantización FP8 y caché KV fp8, es adecuado para prototipos y servicios internos con presupuesto limitado.
- Servicio de alto throughput con SGLang o vLLM: la cuantización FP8 y la caché KV comprimida reducen la memoria por petición, permitiendo más concurrencia en una sola GPU Hopper.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint FP8 ocupa 4,84 GiB; con caché KV en fp8_e4m3 y overhead de servicio, se recomienda al menos 8-12 GB de VRAM para contextos moderados y más para contextos cercanos a 512K.
- GPUs recomendadas: NVIDIA Hopper (H100, H800, H20), Ada Lovelace (L40S, RTX 4090) y Blackwell (SM89+), todas con Tensor Cores FP8 nativos.
- Cabe en GPU de consumo: sí, en RTX 4090 (Ada Lovelace) y previsiblemente en otras GPUs con soporte FP8; en GPUs sin FP8 nativo habría que recurrir a las variantes BF16, INT8, INT4 o GGUF del modelo base.
- Opciones de despliegue: SGLang (`--kv-cache-dtype fp8_e4m3`, `--reasoning-parser nanbeige`, `--tool-call-parser nanbeige`) y vLLM (`--kv-cache-dtype fp8`, `--reasoning-parser qwen3`, `--tool-call-parser qwen3_coder`), ambos con `--trust-remote-code`. Para CPU o GPUs sin FP8, usar GGUF con llama.cpp u Ollama a partir del modelo base.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-FP8 (esta ficha) | ≈3B no embedding (4,17B totales) | 512K | FP8 E4M3 block-wise, KV fp8 | Apache 2.0 | Hugging Face (avgrocketman) |
| Nanbeige4.3-3B (BF16) | ≈3B no embedding | 512K | BF16 | Apache 2.0 | Hugging Face (Nanbeige) |
| Nanbeige4.3-3B-INT8 / INT4 | ≈3B no embedding | 512K | INT8 / INT4 | Apache 2.0 | Hugging Face (Nanbeige) |
| Nanbeige4.3-3B-GGUF | ≈3B no embedding | 512K | GGUF (varias) | Apache 2.0 | Hugging Face (Nanbeige) |

No se dispone de datos de benchmarks que permitan comparar el rendimiento con modelos de otros desarrolladores; la comparativa se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado y probablemente sea inferior.
- Riesgo de alucinación inherente a los modelos de 3B parámetros, especialmente en tareas de conocimiento factual y contextos muy largos.
- No se han publicado evaluaciones de sesgo, toxicidad o robustez; se desconoce el comportamiento en dominios sensibles.
- La cuantización FP8 puede introducir degradación de calidad respecto a BF16; no se documenta la magnitud de esa pérdida.
- Requiere GPUs con soporte FP8 nativo para aprovechar la variante; en otro hardware debe usarse el modelo base en otros formatos.
- Necesita `trust-remote-code` por el uso de `custom_code`, lo que implica ejecutar código del repositorio y requiere revisión previa en entornos de producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado por un usuario individual (avgrocketman), no por el equipo oficial de Nanbeige; conviene verificar la integridad de los pesos frente al modelo base.
- Aunque la licencia es Apache 2.0, el uso comercial debe atenerse a las condiciones de la licencia del modelo base y a las dependencias de `custom_code`.

## Enlaces

- Repositorio Hugging Face de esta variante: https://huggingface.co/avgrocketman/Nanbeige4.3-3B-FP8
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Variante INT8: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-INT8
- Variante INT4: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-INT4
- Variante GGUF: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-GGUF
- Variante DFlash2: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-Dflash2
- Organización Nanbeige en Hugging Face: https://huggingface.co/Nanbeige
- Organización Nanbeige en ModelScope: https://modelscope.cn/organization/nanbeige
- Repositorio GitHub de Nanbeige: https://github.com/Nanbeige/
- Cuenta de X/Twitter: https://x.com/nanbeige
- Discord: https://discord.gg/H6pNjbt8Ad
