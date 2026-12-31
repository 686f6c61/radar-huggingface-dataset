# KatterMobile/Agent-Venus-35BA3B-abliterated-NVFP4-Basalt

## Resumen

Agent-Venus-35BA3B-abliterated-NVFP4-Basalt es un paquete de pesos cuantizados y "abliterated" (eliminación de rechazos mediante edición de pesos) publicado por KatterMobile (Kaden) sobre el modelo base `inclusionAI/Agent-Venus-35BA3B` de Ant Group. El modelo base es un agente multimodal con uso de herramientas construido sobre `Qwen/Qwen4-35B-A3B`, una arquitectura MoE híbrida que combina atención lineal Gated DeltaNet y atención completa QSA.

La edición se realizó manualmente con scripts propios: dos pasadas acumulativas de ortogonalización en float32 sobre las matrices residual-writer del checkpoint BF16 original, con debiasing respecto al eje de idioma inglés/CJK, y una posterior conversión a un único archivo `.basalt` autocontenido. El resultado elimina el componente de rechazo residual sin emplear LoRA, SFT ni la herramienta Ablagent.

El paquete está orientado a GPUs NVIDIA Blackwell (GB10, DGX Spark y RTX 50 con SM100/SM120/SM121) y al motor Basalt, con offload de la tabla engram desde SSD, caché KV INT8, contexto nativo de 1.048.576 tokens, entrada de visión y dos drafters para decodificación especulativa. Es relevante ahora porque muestra una técnica reproducible de edición de pesos geométrica aplicada a un MoE multimodal de última generación, además de un formato de empaquetado nuevo (Basalt) basado en NVFP4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen4MoeForConditionalGeneration` (familia Basalt `qwen4exp`): 40 capas, 30 de atención lineal Gated DeltaNet y 10 de atención completa QSA cada 4º bloque; 256 expertos enrutados (top-8) + 1 experto compartido; hyper-connections de 4 flujos; engram (PLE, embedding de n-gramas hasheado) en la capa 1 |
| Parametros totales | 35B (denominación del modelo; no disponible el desglose exacto) |
| Parametros activos | 3B (denominación A3B del modelo) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | NVFP4 para expertos enrutados (escalas UE4M3 por cada 16, sin archivo externo de estadísticas); int8 por filas (`dense_i8`, una escala FP32 por fila) en proyecciones densas; int8 por filas (`head_i8`) en la cabeza de salida; FP8 E4M3 por filas (`hc_fp8`) en hyper-connections; IQ4_NL en `gguf` para la tabla engram/PLE; torre de visión en BF16 |
| Idiomas soportados | en, zh (inglés y chino; la edición está debiased respecto al eje inglés/CJK) |
| Licencia | Apache-2.0 |
| Formato de pesos | Archivo único `.basalt` autocontenido (31,90 GiB, 20 secciones); tabla engram en `gguf`; librería `basalt` |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal con 40 capas que alterna bloques de atención lineal Gated DeltaNet (30 capas) con bloques de atención completa QSA (10 capas, una cada 4 bloques donde `(L+1) % 4 == 0`). Cada bloque contiene 256 expertos enrutados con top-8 activación más un experto compartido, y la red utiliza hyper-connections de 4 flujos. En la capa 1 se incluye una tabla engram (PLE) de embedding de n-gramas hasheado, que en este paquete está cuantizada a IQ4_NL y se lee directamente desde SSD mediante `--ple-io direct`.

La edición de abliteration es puramente una modificación de pesos BF16, no un fine-tuning. La pasada 1 captura activaciones de salida de las ramas de atención y MLP en el último token de pares de prompts dañinos/inofensivos, calcula vectores unitarios por capa (diferencia de medias) y los proyecta ortogonalmente al eje de idioma derivado de las medias de filas de `lm_head`. Después aplica proyecciones sobre las matrices `down_proj` y `out_proj` en las capas 4–39 con taper en forma de campana (`0.1`), usando alfas diferenciados: 1,5 para atención completa, 1,8 para atención lineal, 0,7 para experto compartido, 1,9 para expertos enrutados y 0,45 para embeddings (dirección de embedding tomada de la capa 13). Los valores superiores a 1 en atención y expertos enrutados invierten el componente residual de rechazo para que el redondeo de cuantización no lo restaure. La pasada 2 ejecutó la pasada 1 sobre un pool de 529 prompts, etiquetó las respuestas con un juez semántico en `complies` / `soft_refusal` / `hard_refusal` y calculó nuevas direcciones a partir de las activaciones de los tokens de respuesta de las respuestas no conformes frente a respuestas conformes emparejadas temáticamente, también debiased respecto al eje de idioma.

## Capacidades

- Generación de texto multimodal (entrada de imagen y texto; pipeline `image-text-to-text`).
- Razonamiento y modo de pensamiento (el modelo base está etiquetado como `reasoning`).
- Uso de herramientas (`tool-use`) y llamadas a función orientadas a agentes.
- Ejecución de tareas de varios pasos propias de un agente.
- Contexto largo de 1.048.576 tokens para conversaciones y documentos extensos.
- Capacidades multilingües limitadas a inglés y chino.
- Decodificación especulativa mediante dos drafters: la capa MTP del propio checkpoint (`--drafter mtp`) y `dari-ai/Qwen4-35B-A3B-DFlash2-Agent` (`dflash2`, valor por defecto), con verificación de los tokens redactados contra el modelo objetivo.
- Eliminación deliberada de los comportamientos de rechazo mediante edición de pesos (`abliterated`, `uncensored`).
- Visión inclusiva activable en tiempo de servicio con `--vision dynamic`, con torre BF16.

## Casos de uso

- Automatización de agentes de larga duración: el contexto nativo de 1.048.576 tokens y el soporte de agentes multi-paso permiten mantener el estado de una tarea compleja y su historial de herramientas sin recortar la ventana.
- Atención al cliente o copiloto conversacional multilingüe en inglés y chino: la edición está calibrada para preservar el eje inglés/CJK, de modo que las respuestas no derivan hacia cambios de idioma al eliminar el rechazo.
- Análisis de documentos e imágenes que requieren extracción y razonamiento conjunto: la torre de visión BF16, activada con `--vision dynamic`, permite procesar capturas, formularios o gráficas junto al texto del documento.
- Investigación sobre alineación y seguridad de modelos: la técnica descrita (proyección sobre residual-writer con debiasing por eje de idioma y segunda pasada con juez semántico) es un caso de estudio reproducible de edición de pesos sin fine-tuning, útil para estudiar hasta qué punto el rechazo está codificado en direcciones residuales.
- Servicio en hardware Blackwell con memoria limitada: al cargar el paquete en Basalt con NVFP4, int8 y FP8, y con offload de la tabla engram en SSD, el modelo de 35B puede servirse en GPUs de la familia SM100/SM120/SM121 sin depender de cuantización externa.
- Evaluación de decodificación especulativa: los dos drafters integrados (MTP y DFlash 2) sirven para medir la ganancia de velocidad frente a generación autoregresiva pura con verificación determinista.
- Investigación de riesgo y robustez mediante la variante `uncensored`: sirve como contrapunto a un checkpoint alineado para medir sesgos residuales y comportamientos no filtrados en experimentos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el archivo `.basalt` ocupa 31,90 GiB (~34,2 GB) en disco; el uso de memoria en ejecución no está especificado. La tabla engram se lee desde SSD con `--ple-io direct`, lo que reduce la memoria residente a cambio de latencia de E/S.
- GPU recomendadas: exclusivamente NVIDIA Blackwell, es decir, GB10 / DGX Spark y RTX 50 series con compute capability SM100, SM120 o SM121.
- Compatibilidad con GPU consumer: solo las RTX 50 series están soportadas; no hay soporte indicado para generaciones anteriores (Ampere, Ada, Hopper) en este paquete Basalt.
- Despliegue: motor Basalt (`github.com/jesdga95/basalt`), con caché KV INT8, opciones `--ple-io direct`, `--vision dynamic` y `--drafter mtp | dflash2`. No se indican soportes para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible. El único dato cuantitativo relacionado es el mecanismo de decodificación especulativa con dos drafters verificados, sin cifras publicadas de aceleración.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| KatterMobile/Agent-Venus-35BA3B-abliterated-NVFP4-Basalt | 35B totales / 3B activos (MoE) | 1.048.576 | Apache-2.0 | HF, librería `basalt`, solo Blackwell | Modificación de pesos BF16 + cuantización NVFP4/int8/FP8; censura eliminada |
| inclusionAI/Agent-Venus-35BA3B | 35B totales / 3B activos (MoE) | no disponible | Apache-2.0 | HF | Modelo base sin editar; multimodal y con tool use, sin cuantización NVFP4 |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos (MoE) | no disponible | no disponible | HF | Base arquitectónica sobre la que se construye Agent-Venus; sin visión ni edición |
| dari-ai/Qwen4-35B-A3B-DFlash2-Agent | 35B totales / 3B activos | no disponible | no disponible | HF | Drafter DFlash 2 incluido en este paquete como opción `dflash2` |

## Limitaciones y advertencias

- La eliminación de rechazos es una edición adversarial de pesos: el modelo puede producir contenidos perjudiciales, no apropiados o inseguros que el checkpoint original filtraría. No debe desplegarse en aplicaciones expuestas al público sin filtros externos de entrada y salida.
- Los datos de entrenamiento de la segunda pasada proceden de un pool de 529 prompts etiquetados por un juez semántico, lo que limita la cobertura de temas y puede dejar direcciones de rechazo no detectadas.
- La dirección de eliminación se extrajo con prompts en inglés y debiasing respecto a un único eje inglés/CJK; el comportamiento fuera de esos idiomas no está garantizado y solo se declaran `en` y `zh`.
- Riesgo de alucinación en un MoE de 3B activos sin benchmarks publicados; no hay evidencia cuantitativa de calidad en esta entrega.
- Licencia Apache-2.0 en el paquete, pero la disponibilidad y condiciones de uso comercial de los modelos base compuestos (`Agent-Venus-35BA3B`, `Qwen4-35B-A3B` y el drafter DFlash 2) deben verificarse por separado; no consta la licencia de algunos de ellos.
- Dependencia total del motor Basalt y de aritmética NVFP4/FP8: la ejecución fuera de GPUs Blackwell (SM100/SM120/SM121) no está soportada, lo que bloquea su uso en A100, H100, Ada o RTX 40.
- El archivo `.basalt` es un formato propietario del motor y no es directamente interoperable con herramientas estándar (vLLM, llama.cpp, TGI).
- El uso de `--ple-io direct` requiere SSD; se convierte en cuello de botella de E/S si el almacenamiento no tiene el ancho de banda esperado.
- Fecha de creación y actualización: 31 de diciembre de 2026, con 0 descargas y 0 likes, por lo que no hay evidencia de validación comunitaria del paquete.
- La model card insta a reportar problemas mediante discusión o PR; no se publican resultados de evaluación de la cuantización NVFP4 frente al checkpoint BF16 editado.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/KatterMobile/Agent-Venus-35BA3B-abliterated-NVFP4-Basalt
- Modelo base: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B
- Drafter DFlash 2: https://huggingface.co/dari-ai/Qwen4-35B-A3B-DFlash2-Agent
- Motor Basalt: https://github.com/jesdga95/basalt
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Apoyo al autor (Ko-fi): https://ko-fi.com/kattermobile
- Contacto: mailto:support@kattermobile.com
