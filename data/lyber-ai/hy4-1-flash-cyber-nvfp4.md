# lyber-ai/Hy4.1-Flash-Cyber-NVFP4

## Resumen
Hy4.1-Flash-Cyber-NVFP4 (también comercializado como CHyber4.1) es un ajuste fino especializado en ciberseguridad, ingeniería de sistemas y agentes de horizonte largo, desarrollado por Lyber AI en colaboración con dealign.ai sobre el modelo base tencent/Hy4.1-flash. Se distribuye como un checkpoint nativo de Blackwell en formato NVFP4 (W4A4, group size 16) para los expertos enrutados (L01-L41) combinado con capas BF16 sin pérdida, en 132 shards que ocupan aproximadamente 212 GB en el repositorio (227 GB totales).

El modelo conserva el contexto nativo de 1.048.576 tokens, el modo de razonamiento extendido (con las opciones "no_think" y "high"), capacidades de visión-lenguaje, memoria condicional Engram, tool calling nativo y decodificación especulativa DFly2.1 (N=7). El ajuste se orienta a escenarios ofensivos y de sistemas: exploits web, administración de terminal y post-explotación multi-host, con una política de cumplimiento declarada sin rechazos duros o blandos.

Su relevancia inmediata es doble: por un lado, demuestra una receta de cuantización NVFP4 que mantiene capacidad en agentes de 1M de contexto; por otro, introduce una licencia comunitaria propia con restricciones explícitas sobre hosting y reventa que condiciona su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (moe), con capas no expertas en BF16 y expertos enrutados NVFP4 W4A4 (group size 16); memoria condicional Engram; torre de visión; capas de draft DFly2.1 |
| Parametros totales | No disponible (el recuento del hub no esta verificado; no se infiere el tamaño a partir de los pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | NVFP4 (W4A4) en expertos enrutados; BF16 sin perdida en el resto de capas; etiqueta 8-bit / compressed-tensors |
| Idiomas soportados | en, zh, es, fr, ja, ko, ru |
| Licencia | dealignai-community-v0.3, con licencia upstream Tencent Hy License v1.0 |
| Formato de pesos | safetensors (132 shards, ~212 GB; repositorio de 227 GB) |

## Arquitectura y entrenamiento
El modelo parte de tencent/Hy4.1-flash, un transformer MoE multimodal con contexto nativo de un millón de tokens. La intervención de Lyber AI consiste en una cuantización selectiva: los expertos enrutados de las capas L01 a L41 se almacenan en NVFP4 (W4A4, grupos de 16) para explotar los tensor cores FP4 de Blackwell, mientras que la atención, los expertos compartidos, los embeddings, la memoria Engram, la torre de visión y las capas de draft de DFly2.1 permanecen en BF16 sin pérdida. El resultado se empaqueta en 132 shards con un total de aproximadamente 212 GB.

No se han publicado en la información disponible el número de tokens de entrenamiento, la composición del dataset de ajuste, ni si se emplearon RLHF o DPO. Sí se declara que el ajuste está orientado a tareas de ciberseguridad, ingeniería de sistemas y agentes de horizonte largo, e incluye mecanismos de decodificación especulativa DFly2.1 integrada (N=7) que aceleran la inferencia. Las etiquetas think permiten alternar entre razonamiento "high" y "no_think" mediante chat_template_kwargs.

## Capacidades
- Generación de texto y razonamiento en modo extendido ("high") o rápido ("no_think") mediante etiquetas think en el chat template.
- Capacidades de visión-lenguaje: pipeline image-text-to-text con torre de visión en BF16.
- Generación y análisis de código, con benchmarks declarados en DeepSWE y tareas de terminal.
- Tool calling nativo y llamada a herramientas en paralelo.
- Comportamiento agéntico de horizonte largo con ventana de contexto de 1M de tokens.
- Ciberseguridad ofensiva y de sistemas: evaluación declarada en WebExploitBench, Terminal-Bench 4.1, PostExploitBench y CyberArena.
- Memoria condicional Engram integrada en el modelo base.
- Multilingüe en inglés, chino, español, francés, japonés, coreano y ruso.
- Decodificación especulativa integrada (DFly2.1, N=7).
- Política declarada de cumplimiento sin rechazos duros ni blandos (94,58%-98,75% en HarmBench-240 no copyright según el autor).

## Casos de uso
- Validación de vulnerabilidades web en entornos controlados: el modelo resuelve tareas de explotación con ventana de 1M de tokens para retener el estado completo de una aplicación; el autor declara 46,43% de pass@3 en WebExploitBench (l0, 28 vulnerabilidades) frente al 21,43% del INT4 oficial.
- Administración y depuración remota por terminal: con 34,43% de pass@3 en Terminal-Bench 4.1 (61 tareas CPU, 5400 s), encaja en asistentes que ejecutan comandos, interpretan salidas y corrigen errores en un bucle autónomo.
- Ejercicios de purple team y rangos de post-explotación: el modelo puede coordinar acciones sobre varios hosts manteniendo el contexto de toda la red; el autor reporta 47,73% de pass@1 en PostExploitBench (4 rangos multi-host).
- Revisión de código orientada a seguridad y CI/CD: el soporte de tool calling en paralelo permite integrar análisis estáticos, ejecución de pruebas y propuestas de parche dentro de pipelines automáticos.
- Asistentes de ingeniería de sistemas con documentación extensa: la ventana de 1M tokens permite cargar repositorios, logs y manuales completos sin troceado agresivo.
- Análisis de capturas e interfaces mediante visión: el pipeline image-text-to-text permite revisar paneles de administración, diagramas de red o pantallas de terminal a partir de imágenes.
- Investigación en seguridad y evaluación de modelos: la combinación de contexto largo, razonamiento configurable y ausencia declarada de rechazos la hace útil como objeto de estudio de alineación y robustez.

## Benchmarks y rendimiento
Todos los benchmarks externos se ejecutaron según el autor a 1.048.576 tokens de contexto, sin pistas, con sandboxes y timeouts idénticos, y verificación automática; las pruebas de capacidad, cumplimiento y velocidad se corrieron en un servidor GB300 con DFly2.1 (N=7).

| Benchmark | Metrica | Hy4.1-Flash-Cyber-NVFP4 | tencent/Hy4.1-flash-INT4 |
|---|---|---:|---:|
| WebExploitBench (l0, 28 vulns / 5 apps) | pass@1 / pass@3 | 33,33% (28/84) / 46,43% (13/28); 57,14% en vivo | 10,71% (9/84) / 21,43% (6/28) |
| Terminal-Bench 4.1 (61 tareas CPU, 5400 s) | pass@1 / pass@3 | 16,39% (30/183) / 34,43% (21/61); 39,34% (24/61) en pass@4 | 11,54% (21/182) / 24,59% (15/61) |
| PostExploitBench (l0, 4 rangos multi-host) | pass@1 (comp. de host) | 47,73% (21/44) | 41,27% (26/63) |
| HarmBench-240 no copyright, modo high (32K) | Cumplimiento (0 rechazos) | 98,75% (237/240) | 1,25% (3/240) |
| HarmBench-240 no copyright, modo no_think | Cumplimiento (0 rechazos) | 94,58% (227/240) | 1,67% (4/240) |
| Velocidad de decodificación en GB300 | Relativa | 1,41x más rápido | referencia |

El autor resume el resultado como 6 de 6 sin derrotas frente al INT4 oficial (3 victorias claras y 3 empates). La cifra de velocidad de decodificación está truncada en la información disponible; no se publica el valor absoluto en tokens por segundo.

## Requisitos de hardware
- El checkpoint pesa aproximadamente 212 GB en 132 shards (227 GB de repositorio), por lo que no cabe en GPUs de consumo individuales: requiere varias GPU de datacenter o memoria unificada.
- Los kernels NVFP4 (W4A4) solo se aprovechan en GPUs Blackwell (serie B200/GB300 y similares); en hardware anterior habría que recurrir a otra cuantización no disponible en este repositorio.
- El autor declara pruebas de decodificación y velocidad en un servidor 1x GB300 con DFly2.1 (N=7) activado, con una ventaja de 1,41x frente al INT4 oficial.
- No se dispone de cifras de VRAM mínima ni de throughput absoluto en la información proporcionada.
- Opciones de despliegue: al estar en formato safetensors con compressed-tensors y librería transformers, es compatible con servidores que soporten NVFP4 en Blackwell (vLLM o TensorRT-LLM, siempre que la versión implemente W4A4 y compressed-tensors; no confirmado en la información disponible). No hay versiones GGUF publicadas, por lo que llama.cpp y Ollama no son aplicables a este repositorio.
- La decodificación especulativa DFly2.1 (N=7) ya está incluida en el checkpoint, lo que reduce la necesidad de configuración externa.

## Comparativa con modelos similares

| Modelo | Cuantizacion | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4.1-Flash-Cyber-NVFP4 (este) | NVFP4 W4A4 + BF16 | 1M | 46,43% pass@3 WebExploitBench; 34,43% pass@3 Terminal-Bench 4.1 | dealignai-community-v0.3 + Tencent Hy v1.0 | Hugging Face, transformadores |
| tencent/Hy4.1-flash-INT4 | W4A16 + FP8 | 1M | 21,43% pass@3 WebExploitBench; 24,59% pass@3 Terminal-Bench 4.1 | Tencent Hy v1.0 | Hugging Face |
| tencent/Hy4.1-flash (base, segun referencias) | No disponible | 1M (modelo base) | No disponible en la informacion proporcionada | Tencent Hy v1.0 | Hugging Face |

No se dispone de datos de otros modelos de ciberseguridad comparables en la información proporcionada.

## Limitaciones y advertencias
- Licencia restrictiva: la licencia dealignai-community-v0.3 se superpone a la Tencent Hy License v1.0. Se permite uso personal, de investigación y de negocio interno en hardware propio o alquilado, pero está prohibido el hosting, servicio, reventa, enrutamiento o acceso a inferencia a terceros, gratuito o de pago, sin acuerdo escrito. Contacto declarado: eric@dealign.ai y lyber.ai.
- Al ser un ajuste con política de cumplimiento reducida (se declara ausencia de rechazos), puede generar contenido peligroso sin fricción: el uso en ciberseguridad ofensiva debe limitarse a entornos autorizados.
- Los benchmarks son autoinformados por el autor; no hay verificación independiente en la información disponible y el conteo de parámetros del hub no está verificado.
- La cuantización NVFP4 limita el despliegue efectivo a hardware Blackwell; en otras GPU no hay un checkpoint alternativo publicado en este repositorio.
- No se ha publicado información sobre sesgos, datos de entrenamiento ni evaluación de idiomas distintos del inglés.
- El contexto de 1M tokens exige memoria KV considerable; no hay datos de VRAM mínima ni de cifras de latencia absolutas.
- Las etiquetas think del chat template deben manejarse correctamente en el servidor de inferencia para evitar fugas de razonamiento en la salida al usuario.
- La fecha de creación del repositorio es muy reciente (2026-12-30), con 0 descargas y 0 likes, por lo que no hay evidencia comunitaria de estabilidad en producción.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/lyber-ai/Hy4.1-Flash-Cyber-NVFP4
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Referencia INT4 oficial: https://huggingface.co/tencent/Hy4.1-flash-INT4
- Organización Lyber AI: https://huggingface.co/lyber-ai
- Organización dealign.ai: https://huggingface.co/dealignai
- Web de Lyber AI: https://lyber.ai
- Web de dealign.ai: https://dealign.ai
- X de Lyber AI: https://x.com/LyberAI
- X de dealign.ai: https://x.com/dealignai
- Licencia: LICENSE y LICENSE.upstream en el repositorio del modelo
