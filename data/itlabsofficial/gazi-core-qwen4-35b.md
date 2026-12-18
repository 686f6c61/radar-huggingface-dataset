# itlabsofficial/gazi-core-qwen4-35b

## Resumen

Gazi Core Qwen 4 35B es un modelo de lenguaje multimodal de tipo Mixture of Experts (MoE) publicado por IT Labs AI bajo el identificador `itlabsofficial/gazi-core-qwen4-35b`. Se presenta como un modelo de 35B parámetros con capacidad nativa de visión, contexto largo de hasta 1,5 millones de tokens y soporte multilingüe (inglés, turco, alemán, ruso y chino, entre otros), empaquetado en un contenedor propietario `.gazi` de 18,26 GiB firmado con Ed25519.

Su propuesta diferencial es ejecutarse de forma totalmente local en GPUs de consumo: el autor reporta 44,4–53,6 tok/s de decodificación en una RTX 3050 de 6 GB y 27 tok/s en un perfil de 4 GB de VRAM. El modelo se distribuye exclusivamente a través de su IDE de escritorio (Gazi AI Desktop), no como pesos estándar de Hugging Face, lo que condiciona su integración en pipelines convencionales.

La relevancia del modelo radica en la combinación de un MoE de 35B con visión y contexto extremadamente largo en hardware asequible, aunque la ausencia de benchmarks académicos públicos y de formatos de pesos abiertos limita su evaluación independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) multimodal; detalles internos no disponibles |
| Parametros totales | 35B (según el nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | 64K – 1,5M tokens (presets configurables) |
| Tipos de cuantizacion | no disponible (contenedor propietario `.gazi` de 18,26 GiB) |
| Idiomas soportados | en, tr, de, ru, zh (y otros según el autor) |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor propietario `.gazi` firmado con Ed25519; no se ofrecen safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture of Experts (MoE) con capacidad multimodal nativa (visión) y soporte de decodificación especulativa mediante Multi-Token Prediction (MTP), según se desprende de las métricas reportadas por el autor. La model card menciona un "Gazi CUDA Engine" propio y captura de grafos CUDA para acelerar el arranque en frío (~8–10,6 s).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO. Tampoco se detalla el número de parámetros activos por token ni la arquitectura exacta de atención. Toda la información técnica procede exclusivamente de la model card del autor.

## Capacidades

- Generación de texto y razonamiento en contexto largo (hasta 1,5M tokens).
- Capacidad multimodal nativa de visión: inspección de capturas de pantalla, interfaces de usuario, gráficos y PDF escaneados, con 0 MB de VRAM adicional según el autor.
- Soporte multilingüe: inglés, turco, alemán, ruso, chino y otros.
- Decodificación especulativa mediante Multi-Token Prediction (MTP) integrada.
- Flujos agénticos y de investigación web, según el IDE Gazi AI Desktop.
- Generación de código y RAG (según el material promocional).
- Soporte de tool calling / function calling: no disponible en la documentación.

## Casos de uso

- Asistencia de programación offline: el modelo se integra en el IDE Gazi AI Desktop para autocompletado y generación de código sin conexión, aprovechando el contexto de hasta 1,5M tokens para ingerir repositorios completos.
- Análisis de documentos extensos: con ventana de 64K–1,5M tokens, permite resumir y consultar contratos, manuales o PDFs escaneados en una sola pasada sin fragmentación.
- Inspección de interfaces y capturas: la visión nativa permite describir layouts, detectar errores visuales en UI o extraer datos de gráficos y tablas en imágenes.
- Investigación web agéntica: el flujo del IDE permite lanzar agentes que navegan y sintetizan información, con el modelo como motor de razonamiento local.
- Despliegue en equipos con GPU modesta: el perfil de 4 GB de VRAM (27 tok/s) habilita inferencia local en portátiles y estaciones con RTX 3050 o similares.
- Atención al cliente multilingüe en local: con soporte para en, tr, de, ru y zh, puede gestionar conversaciones multi-turno en entornos con requisitos de privacidad estrictos.
- RAG sobre bases de conocimiento internas: el contexto largo reduce la necesidad de chunking agresivo y permite incluir múltiples pasajes relevantes por consulta.

## Benchmarks y rendimiento

El autor publica métricas de rendimiento (no de calidad de modelo) medidas en una RTX 3050 6 GB Laptop con 16 GB de RAM:

| Metrica | Valor | Notas |
|---|---|---|
| Decodificacion 6 GB VRAM | 44,4 – 53,6 tok/s | RTX 3050 6 GB Laptop + 16 GB RAM |
| Decodificacion en contexto largo | 42 – 51 tok/s | Sesiones multi-turno y de documento |
| Prefill de prompt | 167,7 tok/s | Ingesta de codigo y documentos |
| Modo low-VRAM 4 GB | 27 tok/s | Detectado automaticamente en GPUs de 4 GB |
| Arranque en frio | ~8 – 10,6 s | Incluye captura de grafos CUDA |
| Presets de contexto | 64K – 1,5M | Configurables en Gazi AI Desktop |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM: 4 GB en modo low-VRAM (27 tok/s) y 6 GB en modo estándar (44,4–53,6 tok/s), según mediciones del autor.
- GPU recomendadas: RTX 3050 6 GB Laptop (medida de referencia); no se especifican otras GPU.
- Compatibilidad con GPU de consumo: sí, el modelo está diseñado explícitamente para hardware de consumo.
- Opciones de despliegue: exclusivamente mediante Gazi AI Desktop (Windows x64 portable ZIP o Linux x86_64 AppImage) con el contenedor `.gazi`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que no se distribuyen pesos en formatos estándar.
- Latencia y throughput: 167,7 tok/s de prefill y 44,4–53,6 tok/s de decodificación en RTX 3050 6 GB; arranque en frío de ~8–10,6 s.
- RAM del sistema: 16 GB en la configuración de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formatos de pesos | Disponibilidad |
|---|---|---|---|---|---|
| Gazi Core Qwen 4 35B | 35B MoE | 64K – 1,5M | Apache 2.0 | `.gazi` propietario | Solo via Gazi AI Desktop |
| Qwen2.5-32B | 32B denso | 128K | Apache 2.0 | safetensors, GGUF | Hugging Face, amplio ecosistema |
| Mixtral 8x7B | 46,7B MoE (12,9B activos) | 32K | Apache 2.0 | safetensors, GGUF | Hugging Face, amplio ecosistema |
| Llama 3.1 70B | 70B denso | 128K | Llama 3.1 Community | safetensors, GGUF | Hugging Face, amplio ecosistema |

La comparativa se basa en características publicadas de modelos de la misma categoría; no se dispone de benchmarks de calidad de Gazi Core Qwen 4 35B para comparar rendimiento real. La principal desventaja frente a las alternativas es la falta de formatos de pesos estándar y de integración con herramientas de inferencia comunes.

## Limitaciones y advertencias

- No se han publicado benchmarks de calidad (MMLU, HumanEval, GSM8K), por lo que el rendimiento real frente a modelos comparables no puede verificarse.
- Los pesos no se distribuyen en safetensors ni GGUF: el modelo solo es ejecutable dentro del IDE propietario Gazi AI Desktop, lo que impide su uso con vLLM, llama.cpp, Ollama, TGI u otros motores.
- El contenedor `.gazi` está firmado con Ed25519, pero el formato es propietario y no auditable de forma independiente.
- No se detallan parámetros activos, datos de entrenamiento ni proceso de alineación, lo que dificulta evaluar sesgos y riesgos de alucinación.
- El contexto anunciado de hasta 1,5M tokens no está respaldado por benchmarks públicos de recuperación en contexto largo.
- Aunque la licencia declarada es Apache 2.0, la dependencia del IDE propietario para ejecutar el modelo puede limitar su uso comercial en entornos que requieran integración directa con APIs o frameworks estándar.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia pública de uso en producción.
- La fecha de creación del repositorio (2026-12-09) y la falta de documentación técnica detallada impiden confirmar la procedencia del modelo base "Qwen 4", que no está identificado con una referencia oficial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/itlabsofficial/gazi-core-qwen4-35b
- IDE Gazi AI Desktop: https://huggingface.co/itlabsofficial/gazi-ai
- Modelo hermano Frankenstein 35B Hybrid: https://huggingface.co/itlabsofficial/frankenstein-35b-hybrid
- Sitio web del autor: https://itlabsai.com
- Repositorio GitHub: https://github.com/ITLABSofficial/gazi-ai
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
