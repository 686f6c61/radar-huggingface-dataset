# ali-sys-1370/kimi-k3.1-pro-superexpert

## Resumen

Kimi K3.1 Pro SuperExpert 12GB es una versión comprimida y cuantizada del modelo MoE de Moonshot AI `moonshotai/Kimi-K3.1-Pro`, un mixture-of-experts de gran escala (el autor de la model card cita 2,8 billones de parámetros totales). El repositorio `ali-sys-1370/kimi-k3.1-pro-superexpert` publica tres ficheros GGUF generados con `llama.cpp` (build b12894) a partir del modelo base `shashanth-27xA9/Kimi-K3.1-Pro-SuperExpert-12GB`, que a su vez aplica una compresión propietaria denominada AW-SECD para reducir el peso a unos 12 GB conservando, según el autor, en torno al 94,8 % del rendimiento del original.

La arquitectura declarada en el `config.json` de origen es `KimiK31SuperExpertForCausalLM` (código personalizado), con 36 capas, hidden size de 7168, atención GQA de 96 cabezas, vocabulario de 163.840 tokens y una longitud máxima de posición de 1.048.576 tokens. La compresión AW-SECD es el elemento diferencial: permite ejecutar un modelo de escala frontier en hardware de consumo, a costa de un formato de pesos no estándar y de una tokenizadora externa que debe cargarse aparte.

El interés práctico del repositorio es que ofrece pesos GGUF listos para `llama.cpp` en Q8_0 (23,77 GB) y Q4_K_M (13,44 GB), más un F16 de referencia (~44,7 GB), todos con las 327 tensores verificados y metadatos inyectados mediante `--override-kv`. Es un artefacto de quantización, no un modelo entrenado desde cero, y su licencia declarada es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `KimiK31SuperExpertForCausalLM` (código personalizado), MoE |
| Parametros totales | 2,8 T citados en la model card (modelo original); el consolidado comprimido ocupa ~12 GB |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (max_position_embeddings del config de origen) |
| Tipos de cuantizacion | F16, Q8_0, Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (V3) y safetensors multiparte en el modelo de origen |

Parámetros estructurales adicionales del config de origen: hidden size 7168, intermediate size 18432, MoE intermediate size 3072, 36 capas, 96 cabezas de atención con GQA (96 KV heads), vocab size 163840, RMS norm eps 1e-05, activación SiLU, `tie_word_embeddings: false`.

## Arquitectura y entrenamiento

El modelo es un transformer con mezcla de expertos (MoE) de 36 capas y atención con grouped-query attention (96 cabezas de consulta y 96 de clave/valor). El repositorio no entrena nada: parte del consolidado `shashanth-27xA9/Kimi-K3.1-Pro-SuperExpert-12GB`, que aplica la compresión AW-SECD sobre el MoE original de Moonshot AI. AW-SECD es una técnica de compresión propietaria cuya documentación pública se limita al dato de "inteligencia retenida ~94,8 %" que figura en la model card; no se detalla su funcionamiento interno, su esquema de poda o fusión de expertos, ni el coste computacional de la reconstrucción.

La conversión a GGUF se realizó con `llama.cpp` (`llama-quantize`, build b12894) a partir de safetensors multiparte. Los tres ficheros publicados contienen los 327 tensores completos, con offsets estrictamente crecientes y metadatos (`general.architecture`, `llama.context_length`, etc.) inyectados con `--override-kv`. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; esos datos corresponderían al modelo original de Moonshot AI y no se reproducen en esta card. La tokenizadora es un `tiktoken.model` externo que debe añadirse al runtime, un detalle relevante porque `llama.cpp` no lo resuelve automáticamente desde los GGUF publicados.

## Capacidades

- Generación de texto autoregresiva en formato causal LM.
- Razonamiento multi-paso y conversación multi-turno, heredados del modelo base de Moonshot AI.
- Ventana de contexto nominal de 1.048.576 tokens según el config de origen; el contexto efectivo en `llama.cpp` dependerá de la memoria disponible y de los metadatos inyectados.
- Soporte de cuantización Q8_0 y Q4_K_M para despliegue en CPU/GPU híbrido mediante `llama.cpp`.
- Compatibilidad declarada con endpoints (tag `endpoints_compatible`).
- Capacidades de tool calling, agentes, visión o audio: no disponibles en la información proporcionada.
- Idiomas soportados: no disponible.

## Casos de uso

- Evaluación de modelos frontier en hardware de consumo: cargar el Q4_K_M (13,44 GB) en una estación con 16-24 GB de VRAM o en CPU con RAM suficiente para estudiar el comportamiento del MoE comprimido antes de comprometerse con el modelo completo.
- Prototipado de asistentes conversacionales de contexto largo: la ventana nominal de 1.048.576 tokens permite experimentar con resúmenes de repositorios o documentación extensa, siempre que el backend soporte ese contexto.
- Investigación sobre compresión de MoE: comparar las salidas del Q8_0, Q4_K_M y F16 sobre el mismo prompt para medir la degradación introducida por la cuantización y por AW-SECD.
- Despliegue local en entornos con requisitos de privacidad: al ejecutarse con `llama.cpp` sin llamadas externas, sirve para procesar texto sensible en máquina propia.
- Pipelines de generación de texto por lotes en CPU: el Q4_K_M de 13,44 GB cabe en servidores sin GPU dedicada y permite procesar colas de documentos con throughput moderado.
- Base para fine-tuning o experimentación con adaptadores: al estar en GGUF y safetensors de origen, puede servir como punto de partida para estudiar la viabilidad de adaptar un MoE comprimido, aunque el formato GGUF no es directamente entrenable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta el dato de "inteligencia retenida ~94,8 %" atribuido a la compresión AW-SECD, sin especificar sobre qué evaluación se midió ni con qué metodología.

## Requisitos de hardware

- VRAM estimada para inferencia: ~13,5 GB para Q4_K_M (13,44 GB de pesos más overhead de contexto y KV cache); ~24 GB para Q8_0 (23,77 GB); ~45 GB para F16 (~44,7 GB).
- GPU recomendadas: RTX 4090 (24 GB) para Q8_0 ajustado o Q4_K_M con contexto amplio; A100 40/80 GB y H100 para F16 o contextos largos; RTX 3090/4080 (16-24 GB) para Q4_K_M.
- Cabe en GPU de consumo: sí, Q4_K_M en tarjetas de 16 GB o más; Q8_0 requiere 24 GB o descarga parcial a RAM.
- Opciones de despliegue: `llama.cpp` (`llama-cli`, `llama-server`), Ollama y otros frontends compatibles con GGUF; vLLM y TGI no soportan este formato directamente sin conversión.
- Requisito adicional: cargar el `tiktoken.model` del repositorio original en el runtime.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Kimi K3.1 Pro SuperExpert 12GB (este) | 2,8 T citados (comprimido a ~12 GB) | 1.048.576 | Apache-2.0 | GGUF, safetensors | Compresión AW-SECD, código de arquitectura personalizado |
| moonshotai/Kimi-K3.1-Pro (origen) | 2,8 T citados | no disponible en esta ficha | no disponible en esta ficha | safetensors | Modelo sin comprimir; requiere hardware de datacenter |
| shashanth-27xA9/Kimi-K3.1-Pro-SuperExpert-12GB (base) | mismo consolidado | no disponible | no disponible | safetensors multiparte | Fuente directa de la cuantización |
| Alternativas GGUF de escala media | no disponible | no disponible | no disponible | GGUF | No se dispone de datos verificables para una comparación numérica |

No hay datos de benchmarks que permitan comparar rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- La compresión AW-SECD es propietaria y no está documentada públicamente; el "94,8 % de inteligencia retenida" no es verificable con la información disponible.
- El repositorio tiene 0 descargas y 0 likes, creado y actualizado el mismo día: no hay evidencia de uso ni validación comunitaria.
- El modelo requiere código personalizado (`KimiK31SuperExpertForCausalLM`) y una tokenizadora externa (`tiktoken.model`); no funciona con un `transformers` estándar sin el código del autor.
- La longitud de contexto de 1.048.576 tokens es nominal; en la práctica está limitada por la memoria disponible y por la configuración de `llama.cpp`.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad para esta versión comprimida.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles; no se puede garantizar un rendimiento adecuado en castellano sin evaluación previa.
- La licencia Apache-2.0 se declara en el repositorio, pero la cadena de modelos base (`shashanth-27xA9/...` y `moonshotai/Kimi-K3.1-Pro`) debería verificarse antes de un uso comercial, ya que las condiciones del modelo original pueden imponer restricciones adicionales.
- Los metadatos GGUF se inyectaron manualmente con `--override-kv`; conviene validar la coherencia de la configuración antes de desplegar en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ali-sys-1370/kimi-k3.1-pro-superexpert
- Modelo base del consolidado: https://huggingface.co/shashanth-27xA9/Kimi-K3.1-Pro-SuperExpert-12GB
- Modelo original de Moonshot AI: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- llama.cpp: https://github.com/ggml-org/llama.cpp
