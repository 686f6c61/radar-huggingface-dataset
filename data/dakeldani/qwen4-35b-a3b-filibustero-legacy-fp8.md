# dakeldani/qwen4-35b-a3b-filibustero-legacy-FP8

## Resumen

`dakeldani/qwen4-35b-a3b-filibustero-legacy-FP8` es un derivado del modelo Qwen4-35B-A3B publicado por el usuario dakeldani, con dos modificaciones principales: un proceso de "abliteration" (reducción de rechazos) en las bandas 17–28 y un ajuste fino posterior con LoRA SFT para documentación y comprensión de COBOL de mainframe. El objetivo declarado no es la migración de COBOL a lenguajes modernos, sino generar documentación en lenguaje natural y especificaciones de programas COBOL sin documentar.

El modelo base es un Mixture-of-Experts (MoE) de Qwen con 35 mil millones de parámetros totales y 3 mil millones activos, 40 capas de atención híbrida, 256 expertos con top-8, vocabulario de 248.320 tokens y ventana de contexto de 1 millón de tokens, incluyendo MTP + n-gram. Esta ficha distribuye el artefacto de servicio en FP8 (E4M3 dinámico 128×128, por experto sin fusionar) en safetensors, con caché KV también en FP8.

Su relevancia actual reside en un nicho muy concreto: el mantenimiento de sistemas legados de mainframe donde existen millones de líneas de COBOL sin documentación. El autor publica métricas específicas (LegacyCodeBench, conjunto de documentación retenido, retención de capacidades y divergencia KL frente al modelo original) que permiten evaluar objetivamente el efecto del post-entrenamiento sobre un modelo base, algo poco habitual en derivados comunitarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), 40 capas de atención híbrida, 256 expertos top-8, MTP + n-gram |
| Parametros totales | 35B |
| Parametros activos | 3B |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | FP8 (E4M3 dinámico 128×128, por experto sin fusionar); GGUF en repositorio separado |
| Idiomas soportados | No especificados en la model card (tags de idioma no disponibles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (shards `model-*.safetensors`, `experts-unfused-*.safetensors`, `mtp.safetensors`) + `config.json`, tokenizer y processor; checksums en `fp8-sha256.txt` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE del Qwen4-35B-A3B: 40 capas con atención híbrida, 256 expertos con enrutamiento top-8, vocabulario de 248.320 tokens y mecanismos MTP (multi-token prediction) y n-gram. El artefacto FP8 utiliza cuantización E4M3 dinámica con bloques 128×128 por experto sin fusionar, y caché KV también en FP8, lo que permite servir el modelo con una ventana de 1M tokens.

El post-entrenamiento consistió en dos fases: primero una abliteración en las bandas de capas 17–28 para reducir el comportamiento de rechazo, y después un LoRA SFT sobre escritores y expertos compartidos (160 objetivos, r=16, α=32, atención 0.05, lr 3e-5, 1 época, acumulación 16, secuencia 512 con troceado por párrafos, pérdida solo en completions, weight decay de anclaje diferenciable 10.0, semilla 42). Los datos SFT suman 360 filas: 324 de documentación y 36 de replay (10%), sin duplicados exactos ni cercanos. Las semillas proceden de 849 archivos COBOL de 23 repositorios públicos (MIT 568, Apache-2.0 281), fuera del conjunto de evaluación LegacyCodeBench. No se redistribuyen semillas, filas sintetizadas ni la mezcla de entrenamiento.

## Capacidades

- Generación de texto y razonamiento general (heredados del base Qwen4-35B-A3B).
- Comprensión de COBOL de mainframe y generación de documentación en lenguaje natural y especificaciones de programa.
- Aritmética y resolución de problemas matemáticos básicos (replay de 36 filas de conjuntos matemáticos).
- Soporte de tool calling y function calling: no disponible explícitamente en la información; los tags no lo indican.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; la model card menciona un modo thinking evaluado (thinking on) aunque no como capacidad garantizada.
- Capacidades multilingües: no disponibles; los idiomas no están declarados.
- Entrada image-text (tag `image-text-to-text` en los metadatos de HF), aunque la model card se centra en generación de texto.
- Modo de razonamiento con etiquetas think y MTP/n-gram para decodificación acelerada.

## Casos de uso

- Documentación retroactiva de sistemas COBOL: ingesta de programas sin documentación y generación de especificaciones funcionales y documentos en lenguaje natural para auditores, equipo de mantenimiento o planes de relevo.
- Análisis de impacto en sistemas de mainframe: resumir programas individuales y describir dependencias para evaluar cambios antes de tocar el código.
- Onboarding de nuevos ingenieros: generar documentación a partir de código heredado para reducir el coste de incorporación en entornos bancarios, seguros o administraciones con sistemas COBOL.
- Confección de informes de cumplimiento: producir descripciones estructuradas de programas que alimenten registros de cumplimiento o auditorías regulatorias.
- Evaluación comparativa de técnicas de post-entrenamiento: el modelo y sus métricas (retención coseno, KL, LegacyCodeBench) sirven como caso de estudio para reproducir derivados abliterados con LoRA SFT.
- Investigación sobre ablación de rechazos: útil en experimentos sobre seguridad y comportamiento de rechazo en modelos MoE, siempre en cumplimiento de usos responsables.

## Benchmarks y rendimiento

Resultados de evaluación del autor (temp 0.0, top_p 1.0, max_tokens 16384, razonamiento desactivado):

| Gate | Resultado | Umbral / Baseline |
|---|---|---|
| LegacyCodeBench mean / passed | 87.08 / 194 | >86.89 / >187 |
| Conjunto de documentación retenido (8 programas) | 82.09 | >81.92 |
| Retención mínimo coseno | 0.991023 | ≥0.985 |
| KL frente al modelo original | 0.189636 | ≤0.20 (base 0.113770) |

No se ejecutó la suite estándar de evaluación de LLM. El autor reporta además benchmarks propios "sparkdash" medidos sobre el artefacto FP8 con KV en FP8 y 1M de contexto:

| Categoría | Aciertos | % |
|---|---|---|
| QA | 145/150 | 96.7 |
| Reasoning | 200/200 | 100 |
| Arithmetic chain | 200/200 | 100 |
| State tracking | 178/200 | 92.7 |
| GSM8K | 187/188 | 99.5 |
| MMLU | 246/285 | 86.6 |
| Overall | — | 95.9 |

Rendimiento de decodificación y prefill (medido en el artefacto FP8):

| Concurrencia | decode tok/s | TTFT (ms) | aggregate tok/s |
|---|---|---|---|
| 1 | 58.07 | 39.5 | 58.07 |
| 4 | 29.70 (mediana 29.78) | 222.1 | 115.63 |

| Contexto (tokens) | Prefill tok/s |
|---|---|
| 4.096 | 5.757,5 |
| 8.192 | 5.389,3 |
| 16.384 | 5.318,5 |
| 32.768 | 5.195,7 |
| 65.536 | 5.000,7 |

## Requisitos de hardware

- Repositorio de 61,0 GB; el artefacto FP8 en safetensors exige memoria equivalente a los 35B parámetros en FP8 más la caché KV en FP8 para 1M de contexto.
- URIs de servicio: el autor no especifica GPU concretas; la cuantización FP8 se soporta en H100, H200, B200 y GPUs con soporte FP8 (por ejemplo, Ada Lovelace en adelante con kernels compatibles). No disponible confirmación de ejecución en RTX 4090.
- Consumer GPU: no cabe completo en GPUs consumer de 24 GB en FP8; sería necesario acudir a las cuantizaciones GGUF del repositorio separado (`qwen4-35b-a3b-filibustero-legacy-GGUF`).
- Despliegue: transformers (etiqueta de librería); vLLM, TGI y llama.cpp no están confirmados en la información disponible, aunque el tag `endpoints_compatible` sugiere compatibilidad con endpoints gestionados.
- Latencia y throughput medidos por el autor: decode 58,07 tok/s (concurrencia 1) y 29,70 tok/s por petición con 4 concurrentes (115,63 tok/s agregados); TTFT de 39,5 ms a concurrencia 1 y 222,1 ms a concurrencia 4; prefill de 5.757,5 tok/s a 4k y 5.000,7 tok/s a 64k.

## Comparativa con modelos similares

No disponible: la información proporcionada no incluye comparativa con modelos de la misma categoría. Como referencia interna, el modelo base Qwen4-35B-A3B (35B totales / 3B activos, 1M de contexto, Apache-2.0) es su principal punto de comparación, con un KL de 0,189636 frente al derivado.

## Limitaciones y advertencias

- Modelo abliterado: el comportamiento de rechazo y seguridad se modificó en las bandas 17–28; no corresponde al perfil de seguridad estándar de Qwen4. Requiere revisión de seguridad antes de uso productivo.
- Conjunto de entrenamiento muy reducido: 324 filas de documentación con LoRA y una sola época; la generalización más allá de los repositorios de entrenamiento no se ha evaluado.
- Secuencia limitada a 512 tokens con troceado por párrafos: 237 filas demasiado largas fueron descartadas (0 tokens supervisados).
- Sin partición train/val materializada durante el entrenamiento.
- Sin verificación de ejecución en filas de entrenamiento (solo 14/20 predicados golden en el conjunto retenido).
- No se ejecutó la suite estándar de evaluación de LLM; los resultados del autor se limitan a benchmarks propios y a LegacyCodeBench.
- Riesgo de alucinación en documentación generada: al ser un modelo pequeño y especializado, las especificaciones producidas deben revisarse manualmente.
- Restricción de licencia Apache-2.0 con obligación de atribución a Qwen y declaración de cambios por abliteración y LoRA SFT; no se redistribuyen los datos de entrenamiento.
- Idioma: no se declaran idiomas soportados; el foco es COBOL y documentación en inglés.
- No está destinado a conversión de COBOL a lenguajes modernos ni a usos fuera de documentación y explicación.

## Enlaces

- Repositorio FP8: https://huggingface.co/dakeldani/qwen4-35b-a3b-filibustero-legacy-FP8
- Repositorio GGUF: https://huggingface.co/dakeldani/qwen4-35b-a3b-filibustero-legacy-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Commit del base: c06f0c19d9411aba77f8d5948f69ae825c7161cb
- Benchmarks LegacyCodeBench: no disponible enlace directo (MIT code / CC-BY-4.0 data)
