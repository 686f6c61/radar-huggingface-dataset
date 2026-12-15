# ggufvault/Qwen3.5-9B-abliterated-GGUF

## Resumen

Qwen3.5-9B-abliterated-GGUF es una cuantización en formato GGUF (Q8_0) del modelo lukey03/Qwen3.5-9B-abliterated, a su vez derivado del Qwen/Qwen3.5-9B de Alibaba. El repositorio lo publica el usuario ggufvault y su propósito es ofrecer una versión lista para ejecución local en llama.cpp, Ollama, LM Studio, Jan o KoboldCpp, con pesos cuantizados de alta fidelidad respecto al BF16 original.

El modelo base tiene 8.953.803.264 parámetros (~8,95B), arquitectura Qwen3_5ForCausalLM (etiqueta qwen3_5_text), una ventana de contexto máxima de 262.144 tokens y licencia Apache 2.0. La variante "abliterated" es una modificación que elimina los mecanismos de rechazo del modelo original, orientada a uso sin restricciones de contenido.

Su relevancia práctica radica en que combina un contexto muy largo (256K) con un tamaño que cabe en GPU de consumo y en configuraciones híbridas CPU+GPU, lo que lo hace útil para despliegues locales de generación de texto con conversaciones extensas y tool calling mediante formato ChatML.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForCausalLM (qwen3_5_text), transformer causal |
| Parametros totales | 8.953.803.264 (~8,95B) |
| Parametros activos | no disponible (no es MoE segun los datos proporcionados) |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | Q8_0 (incluido en el repo); la model card menciona Q6_K, Q5_K_M y Q4_K_M como opciones del pipeline |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizacion estatica K-Quant via llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal estándar de la familia Qwen3.5 (clase Qwen3_5ForCausalLM), con 8,95B de parámetros densos. El repositorio no documenta el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO en el modelo upstream; esos datos no están disponibles en la información proporcionada.

La innovación técnica relevante de este repositorio no está en el entrenamiento sino en el proceso de cuantización: conversión estática K-Quant mediante llama.cpp, con Q8_0 como cuantización publicada (9,53 GB, prácticamente indistinguible del BF16 según la model card). El modelo base incorpora además la modificación "abliterated", que suprime los comportamientos de rechazo del modelo original mediante edición de pesos, no mediante fine-tuning supervisado documentado en esta ficha.

## Capacidades

- Generación de texto conversacional en inglés con formato ChatML.
- Ventana de contexto de 262.144 tokens, apta para documentos largos y conversaciones multi-turno extensas.
- Soporte de tool calling / function calling mediante etiquetas `<tool_call>` y bloque `<tools>` en el prompt del sistema.
- Capacidad de razonamiento multi-paso y uso como agente, según el formato de tool calling documentado.
- Ejecución local en llama.cpp, Ollama, LM Studio, Jan, KoboldCpp y Open WebUI.
- Compatibilidad con endpoints OpenAI-compatible vía `llama-server`.
- Modo "uncensored" (abliterated): el modelo no aplica los filtros de rechazo del original.
- Capacidades de visión, audio o matemáticas avanzadas: no disponibles en la información proporcionada.

## Casos de uso

- Asistente conversacional local sin conexión: el modelo se ejecuta en Ollama o llama.cpp con Q8_0 y gestiona diálogos multi-turno en inglés con hasta 256K tokens de contexto, útil para usuarios que requieren privacidad y no quieren enviar datos a la nube.
- Análisis de documentos extensos: con 262.144 tokens de ventana se pueden cargar contratos, informes o bases de código completas en una sola pasada sin troceado, usando `llama-server` con `-c 262144` y suficiente memoria.
- Agentes con tool calling: el formato ChatML con bloque `<tools>` permite integrar el modelo en pipelines de agentes que invocan APIs o funciones, habilitando `--jinja` en llama-server para tool calling nativo.
- Generación de código en entornos locales: el modelo puede integrarse en asistentes de IDE (Open WebUI, Continue) mediante endpoint OpenAI-compatible, aprovechando el contexto largo para mantener el archivo o repositorio en el prompt.
- Prototipado de aplicaciones de IA generativa: al ser un GGUF Q8_0 de 9,53 GB, permite validar prompts, formatos y flujos de tool calling en una máquina de desarrollo antes de migrar a un despliegue en servidor.
- Investigación sobre modelos abliterated: útil para estudiar el efecto de la eliminación de rechazos en la calidad y el comportamiento del modelo, comparando Q8_0 con el BF16 original.
- Chat de larga duración con memoria persistente: el contexto de 256K permite mantener historiales muy extensos sin resumen ni truncado, adecuado para sesiones de soporte o tutoría prolongadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM mínima para Q8_0: ~11,6 GB según la model card (9,53 GB de pesos + ~1-2 GB de KV-cache).
- GPU recomendadas: no especificadas en la información proporcionada; por tamaño, encaja en GPUs con 12 GB o más de VRAM (por ejemplo, RTX 3060 12GB, RTX 4070, RTX 4090) con offload completo.
- Cabe en GPU de consumo: sí, en modelos con ≥12 GB de VRAM para Q8_0; con cuantizaciones menores (Q4_K_M, Q5_K_M) el requisito baja y permite GPUs de 8 GB.
- Despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama, LM Studio, Jan, KoboldCpp, Open WebUI y llama-swap.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Nota de la model card: elegir la cuantización más alta cuyo tamaño de archivo más 1-2 GB de KV-cache quepa en VRAM; con offload híbrido CPU+GPU se puede usar memoria del sistema.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-9B-abliterated-GGUF (este) | ~8,95B | 262.144 | Apache 2.0 | GGUF Q8_0 | Cuantizacion Q8_0 lista para llama.cpp/Ollama; variante abliterated |
| lukey03/Qwen3.5-9B-abliterated | no disponible | no disponible | Apache 2.0 | safetensors (presumible) | Modelo base sin cuantizar del que deriva este repo |
| Qwen/Qwen3.5-9B | no disponible | no disponible | Apache 2.0 | no disponible | Modelo upstream original, con filtros de rechazo activos |

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés según los metadatos (`language: en`); el rendimiento en castellano no está documentado.
- Al ser una variante "abliterated", el modelo no aplica los filtros de rechazo del original; puede generar contenido que el modelo base bloquearía, con implicaciones legales y de seguridad en producción.
- Riesgo de alucinación no cuantificado: no hay benchmarks publicados que permitan estimar la fiabilidad factual.
- La cuantización Q8_0 reduce ligeramente la precisión frente al BF16; la model card la describe como prácticamente indistinguible, pero no aporta métricas.
- El contexto de 256K requiere memoria adicional de KV-cache; sin configurar correctamente `-c` y el offload, puede provocar OOM.
- Licencia Apache 2.0 permite uso comercial, pero el uso de una variante abliterated puede incumplir políticas de proveedores o requisitos regulatorios según el sector.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria ni evidencia de estabilidad en producción.
- No hay información sobre sesgos conocidos ni sobre el proceso de abliteration aplicado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Qwen3.5-9B-abliterated-GGUF
- Modelo base (abliterated): https://huggingface.co/lukey03/Qwen3.5-9B-abliterated
- Modelo upstream: https://huggingface.co/Qwen/Qwen3.5-9B
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Archivo Q8_0: https://huggingface.co/ggufvault/Qwen3.5-9B-abliterated-GGUF/resolve/main/Qwen3.5-9B-abliterated-Q8_0.gguf
