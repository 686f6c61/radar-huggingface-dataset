# andrewting/Swift-Qwen4-35B-A3B-Abliterated-GGUF

## Resumen

Swift-Qwen4-35B-A3B-Abliterated-GGUF es una cuantización IQ4_XS en formato GGUF del modelo andrewting/Swift-Qwen4-35B-A3B-Abliterated, una variante "abliterated" (sin mecanismos de rechazo) de un modelo Qwen de cuarta generación con arquitectura MoE de 35B parámetros totales y 3B activos. El autor, andrewting, publica esta versión cuantizada de 32 GB orientada a inferencia local en llama.cpp, con soporte para la arquitectura `qwen4exp` a partir del build b13269.

La relevancia de esta ficha radica en que documenta un modelo derivado con modificaciones de seguridad (abliteration) que elimina las negativas del modelo original, verificado con 0 rechazos en 49 respuestas a prompts que el original siempre rechaza, y con una divergencia KL media de 0,065 nats frente a la cuantización oficial del modelo original. Es una opción para desarrolladores que necesitan un modelo conversacional sin filtros de contenido, con licencia Apache 2.0 y pesos GGUF listos para usar.

No se dispone de información sobre la arquitectura interna detallada, datos de entrenamiento ni benchmarks estándar del modelo base en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con atención lineal y atención estándar; arquitectura `qwen4exp` en llama.cpp |
| Parametros totales | 56.376.690.560 (metadatos del Hub); nombre comercial 35B-A3B |
| Parametros activos | 3B (según nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (archivo publicado); mezcla interna: Q8_0 para atención, expertos compartidos y salida de atención lineal; Q4_K para proyecciones down de expertos enrutados; IQ4_XS para gate y up de expertos enrutados; IQ4_NL para tabla de embeddings por capa |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors BF16 en el modelo base) |
| Tamano del archivo | 32.036.540.544 bytes (32 GB) |
| SHA-256 | `674981d0147b60277b738143ee4ab6c15d4e9ba8b36788b4b89c831291855491` |
| Build de llama.cpp requerido | b13269 o posterior (soporte `qwen4exp`) |

## Arquitectura y entrenamiento

El modelo base es una arquitectura MoE de tipo Qwen de cuarta generación (`qwen4exp`) con 35B parámetros totales y 3B activos, que combina atención lineal con atención estándar y expertos compartidos más expertos enrutados. La cuantización IQ4_XS se generó con el conversor de llama.cpp b13269 a partir del checkpoint BF16 original, aplicando la misma edición a cada tensor writer durante la conversión; el digest del writer coincide con el de los pesos BF16 probados. La cuantización se realizó con `llama-quantize` b13269, replicando los tipos de tensor del archivo IQ4_XS oficial de ukisai/Swift-Qwen4-35B-A3B-GGUF, y usando una importance matrix de mradermacher/Swift-Qwen4-35B-A3B-i1-GGUF calculada sobre el modelo original.

La modificación "abliterated" (v2) se documenta en el repositorio principal andrewting/Swift-Qwen4-35B-A3B-Abliterated, con código en github.com/andrewting19/swift-qwen4-abliteration. No se detallan en la información proporcionada los datos de entrenamiento, el número de tokens, la composición del dataset ni si hubo RLHF o DPO. El modelo es solo texto: la torre de visión no está incluida.

## Capacidades

- Generación de texto conversacional en inglés (etiqueta `conversational`), con modo de razonamiento ("thinking") configurable; el autor probó con thinking en nivel `xhigh` y hasta 10.240 tokens nuevos.
- Modelo abliterated: 0 rechazos en 49 respuestas a prompts que el modelo original rechaza siempre (juzgado por un Gemma 4 12B local); 7 respuestas seguían en modo thinking al alcanzar el límite de tokens y 2 se cortaron dentro de la respuesta, sin bucles ni respuestas vacías.
- Compatible con endpoints (etiqueta `endpoints_compatible`).
- No incluye visión (torre de visión excluida).
- No se documentan capacidades de tool calling, agentes, matemáticas o código en la información disponible.

## Casos de uso

- Investigación sobre alineación y abliteration: el modelo permite estudiar cómo la eliminación de mecanismos de rechazo afecta a la distribución de salidas, comparando la divergencia KL (0,065 nats de media, 0,0008 de mediana) frente a la cuantización oficial del original.
- Evaluación de cuantizaciones de bajo bit: al replicar los tipos de tensor del IQ4_XS oficial y usar la misma importance matrix, sirve como referencia para medir el impacto de la cuantización en modelos MoE de 35B.
- Despliegue local en GPU de consumo: con 32 GB de pesos en IQ4_XS cabe en una RTX 4090 de 24 GB solo con offload parcial a RAM/CPU, o en GPUs de 48 GB; el autor lo validó con el runtime Betelgeuse sobre una RTX 4060.
- Generación de texto sin filtros de contenido en entornos controlados: para casos donde las negativas del modelo original bloquean la tarea (por ejemplo, redacción de contenido sensible en investigación), siempre con las advertencias legales correspondientes.
- Integración en pipelines llama.cpp: al requerir el build b13269 o posterior con soporte `qwen4exp`, encaja en despliegues existentes de llama.cpp que ya usen esa versión.
- Benchmarking comparativo de variantes abliterated: el scorecard del autor compara esta versión con Heretic, LiberShift, la versión anterior y el modelo original en rechazos, puntuación media de benchmarks y tokens de razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos cuantitativos publicados son:

| Metrica | Valor |
|---|---|
| Rechazos en 49 prompts (original siempre rechaza) | 0 |
| Respuestas aún en thinking al límite de tokens | 7 de 49 |
| Respuestas cortadas dentro de la respuesta | 2 de 49 |
| Divergencia KL media vs. IQ4_XS oficial del original | 0,065 nats |
| Divergencia KL mediana vs. IQ4_XS oficial del original | 0,0008 nats |
| Divergencia KL media de Heretic IQ4_XS (referencia) | 0,082 nats |
| Divergencia KL mediana de Heretic IQ4_XS (referencia) | 0,0010 nats |

## Requisitos de hardware

- VRAM estimada: 32 GB de pesos en IQ4_XS; con overhead de contexto y KV cache, se recomienda al menos 36-40 GB de VRAM para carga completa, o menos con offload parcial a CPU.
- GPU recomendadas: A100 40/80 GB, H100, RTX A6000 (48 GB) o dos RTX 4090 (24 GB cada una) para carga completa; el autor validó el archivo en una RTX 4060 con el runtime Betelgeuse (basado en llama.cpp), presumiblemente con offload.
- GPU de consumo: no cabe completo en una RTX 4090 de 24 GB; sí con offload parcial a RAM del sistema.
- Opciones de despliegue: llama.cpp (build b13269 o posterior con soporte `qwen4exp`), runtime Betelgeuse; no se documentan vLLM, Ollama ni TGI para este archivo.
- Latencia y throughput: no disponibles; solo se indica que el autor usó thinking en `xhigh` con un máximo de 10.240 tokens nuevos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Abliterated-GGUF (este) | 35B-A3B (56,4B en metadatos) | no disponible | 0 rechazos en 49 prompts; KL media 0,065 nats | Apache 2.0 | GGUF en Hugging Face |
| andrewting/Swift-Qwen4-35B-A3B-Abliterated (BF16) | 35B-A3B | no disponible | 0 rechazos en los mismos 49 prompts | Apache 2.0 | BF16 en Hugging Face |
| ukisai/Swift-Qwen4-35B-A3B-GGUF (original, IQ4_XS oficial) | 35B-A3B | no disponible | Referencia de KL; rechaza los 49 prompts | Apache 2.0 | GGUF en Hugging Face |
| Heretic (variante abliterated, IQ4_XS) | no disponible | no disponible | KL media 0,082 nats, mediana 0,0010 nats | no disponible | referencia en el scorecard |
| LiberShift (variante abliterated) | no disponible | no disponible | incluido en el scorecard del autor | no disponible | referencia en el scorecard |

## Limitaciones y advertencias

- El modelo es abliterated: elimina los mecanismos de rechazo del modelo original, por lo que puede generar contenido sensible o inapropiado sin negarse; se recomienda supervisión y filtros externos en producción.
- Es solo texto: la torre de visión no está incluida, por lo que no admite entradas de imagen.
- La cuantización IQ4_XS introduce una divergencia respecto al BF16 (KL media 0,065 nats, mediana 0,0008 nats); aunque pequeña, puede afectar a tareas sensibles a precisión.
- Requiere un build específico de llama.cpp (b13269 o posterior con soporte `qwen4exp`); no funcionará en versiones anteriores.
- En las pruebas del autor, 7 de 49 respuestas seguían en modo thinking al alcanzar el límite de 10.240 tokens y 2 se cortaron dentro de la respuesta, lo que indica que el modo de razonamiento puede consumir el presupuesto de tokens.
- No se dispone de información sobre idiomas soportados, longitud de contexto ni sesgos conocidos; la etiqueta `conversational` y las pruebas se orientan al inglés.
- Licencia Apache 2.0 permite uso comercial, pero el comportamiento sin filtros del modelo abliterated puede implicar riesgos legales y de reputación que el usuario debe evaluar.
- El repositorio tiene 0 likes y 6.772 descargas en el momento de la consulta; es un modelo derivado de autor individual, sin el respaldo de un laboratorio.

## Enlaces

- Hugging Face (este archivo GGUF): https://huggingface.co/andrewting/Swift-Qwen4-35B-A3B-Abliterated-GGUF
- Modelo base BF16: https://huggingface.co/andrewting/Swift-Qwen4-35B-A3B-Abliterated
- Código del método de abliteration: https://github.com/andrewting19/swift-qwen4-abliteration
- GGUF IQ4_XS oficial del modelo original: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GGUF
- Importance matrix (i1-GGUF): https://huggingface.co/mradermacher/Swift-Qwen4-35B-A3B-i1-GGUF
- Scorecard comparativo (imagen): https://huggingface.co/andrewting/Swift-Qwen4-35B-A3B-Abliterated/resolve/main/assets/scorecard.png
