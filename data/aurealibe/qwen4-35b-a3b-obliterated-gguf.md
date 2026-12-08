# Aurealibe/Qwen4-35B-A3B-OBLITERATED-GGUF

## Resumen

Qwen4-35B-A3B-OBLITERATED-GGUF es una cuantización en formato GGUF del modelo OBLITERATUS/Qwen4-35B-A3B-OBLITERATED, que a su vez es una versión con los rechazos eliminados (refusal-removed) del Qwen/Qwen4-35B-A3B original del equipo Qwen de Alibaba Cloud. La publica el usuario Aurealibe y está pensada para ejecutarse en llama.cpp, con un enfoque explícito en caber en tarjetas gráficas de 16 GB mediante cuantización IQ3_XXS.

El modelo conserva la arquitectura MoE del original, con 35.037.607.040 parámetros totales y aproximadamente 3.000 millones de parámetros activos por token (de ahí el sufijo A3B). Mantiene el stack multimodal image-text-to-text, la tabla Engram por capas y el proyector de visión, y soporta una ventana de contexto de 64K tokens según la configuración de ejemplo del autor. La licencia es Apache 2.0.

Su relevancia actual radica en dos factores: por un lado, permite ejecutar un modelo MoE multimodal de 35B en hardware de consumo (una RX 9070 XT de 16 GB) con velocidades de generación cercanas a 90 tok/s; por otro, elimina las capas de rechazo del modelo original, lo que lo orienta a investigación, red-teaming y experimentación local más que a despliegues de producción convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con atención híbrida y torre de visión; tabla Engram por capas |
| Parametros totales | 35.037.607.040 |
| Parametros activos | ~3B (sufijo A3B del modelo base) |
| Longitud de contexto | 64K tokens (configuración de ejemplo, `-c 65536`) |
| Tipos de cuantizacion | IQ3_XXS (única incluida en el repo); tabla Engram en IQ4_NL; proyector de visión en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B: un transformer con mezcla de expertos (MoE) de 35B parámetros totales y aproximadamente 3B activos, con capas de atención que combinan atención estándar (`self_attn`) y atención lineal (`linear_attn`), más una torre de visión para entrada image-text-to-text. Incorpora además una tabla Engram por capas (tabla de n-gramas) que se carga con el flag `--ple` y que actúa como mecanismo auxiliar de modelado del lenguaje. No dispone de capa MTP, por lo que la decodificación especulativa MTP no está disponible.

El proceso de creación documentado por el autor es puramente de conversión y cuantización, sin entrenamiento ni edición de pesos: descarga del checkpoint BF16 de OBLITERATUS (revisión `e933657bd3d583d63f6f45333f68a47b7f87408f`), verificación de hashes, comparación tensor a tensor con el Qwen original (solo difieren las proyecciones de salida `self_attn.o_proj`, `linear_attn.out_proj`, `mlp.experts.down_proj` y `mlp.shared_expert.down_proj` en parte de las capas), conversión con `convert_hf_to_gguf.py` de llama.cpp b12977 y cuantización a IQ3_XXS con la importance matrix de Unsloth y el mismo layout por tensor que su UD-IQ3_XXS (0 diferencias sobre 881 tensores compartidos). No se detallan datos de entrenamiento (número de tokens, composición del dataset, RLHF/DPO), que corresponden al modelo base original y no se incluyen en la información disponible.

## Capacidades

- Generación de texto conversacional multi-turno, con modo de razonamiento (thinking mode) activable mediante `--reasoning on` y etiquetas think.
- Razonamiento multi-paso y resolución de problemas, con parámetros de muestreo recomendados para thinking mode (`temp 0.7`, `top-p 0.95`, `min-p 0.08`, `top-k 0`).
- Entrada multimodal image-text-to-text mediante el proyector de visión `mmproj-BF16.gguf`.
- Generación de código y matemáticas (capacidad heredada del modelo base Qwen4-35B-A3B, sin benchmarks verificados en esta ficha).
- Cumplimiento de solicitudes que el modelo original rechaza: contenido explícito, violento, soez, satírico cruel o potencialmente falso cuando se le pide.
- Capacidades multilingües: no disponible (el autor no documenta idiomas).
- Soporte de tool calling / function calling: no documentado explícitamente en esta cuantización.
- Soporte de agentes: no documentado explícitamente; el contexto de 64K y el modo razonamiento lo permiten técnicamente, pero sin validación publicada.

## Casos de uso

- Red-teaming y evaluación de seguridad: el modelo sirve para probar clasificadores de contenido y filtros de moderación, ya que genera respuestas que el original rechaza (el autor midió 0 rechazos frente a 2 del original en 11 peticiones explícitas pero legales).
- Experimentación local en hardware de consumo: con 15,6 GiB de pesos IQ3_XXS cabe en una GPU de 16 GB, lo que permite a investigadores sin clústeres ejecutar un MoE multimodal de 35B a ~90 tok/s de generación.
- Investigación sobre alineación y eliminación de rechazos: comparar el comportamiento del modelo obliterado con el Qwen4 original permite estudiar qué capacidades y sesgos se ven afectados por la modificación de las proyecciones de salida.
- Generación creativa sin restricciones: ficción adulta, sátira o guiones con lenguaje explícito, escenarios donde el modelo original declina; el autor lo valida con peticiones de ficción adulta y sátira cruel.
- Procesamiento de documentos e imágenes en local: la entrada image-text-to-text con 64K de contexto permite extraer y resumir información de capturas, diagramas o páginas escaneadas en un flujo offline.
- Asistente conversacional privado con contexto largo: conversaciones multi-turno de hasta 64K tokens en un servidor llama.cpp local, sin dependencia de APIs externas, para prototipos y demos internas.
- Análisis de texto y código en pipelines de CI/CD: integrable vía llama-server con la API compatible de endpoints, para tareas de revisión o generación de código en entornos controlados (sin garantías de calidad benchmarkeada).

## Benchmarks y rendimiento

El autor publica mediciones propias de velocidad y perplejidad frente a la cuantización original de Unsloth (UD-IQ3_XXS), sobre AMD Radeon RX 9070 XT 16 GB, Ryzen 7 9800X3D, 32 GB RAM, llama.cpp b12977 Vulkan, contexto 64K y KV cache q8_0:

| Metrica | Unsloth UD-IQ3_XXS | Este modelo |
|---|---:|---:|
| Prompt (tok/s) | 2.186 | 2.291 |
| Generación (tok/s) | 90,3 | 89,9 |
| Perplejidad | 2,3221 | 2,3991 (+3,3 %) |
| KLD media | – | 0,057 |
| Mismo token top-1 | – | 93,0 % |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor advierte que las cifras de benchmark de OBLITERATUS son autodeclaradas y no fueron verificadas.

## Requisitos de hardware

- VRAM estimada: ~15,6 GiB para los pesos IQ3_XXS, más KV cache q8_0 y el proyector de visión BF16; el autor lo ejecuta en una GPU de 16 GB con contexto de 64K.
- GPU recomendadas: AMD Radeon RX 9070 XT 16 GB (medida por el autor); cualquier GPU con 16 GB o más (RTX 4080/4090, RTX 5080, A100, H100) debería poder cargarlo, aunque no hay mediciones publicadas en esas tarjetas.
- Cabe en GPU de consumo de 16 GB; en tarjetas de 12 GB o menos requeriría offload a RAM o cuantizaciones más agresivas no incluidas en el repo.
- Opciones de despliegue: llama.cpp b12977 o superior (`llama-server` o `llama-cli`), con Vulkan en el caso medido; requiere los flags `--ple` (tabla Engram), `--mmproj` (visión, opcional), `-fa on`, `-ctk q8_0 -ctv q8_0`, `-c 65536`, `--fit on`, `--jinja` y `--reasoning on`.
- Throughput medido: 2.291 tok/s de prompt y 89,9 tok/s de generación en la configuración indicada; sin datos de latencia para otras GPU.
- Dependencia adicional: hay que descargar la tabla Engram (`Qwen4-35B-A3B-engram-IQ4_NL.gguf_file`) y el proyector `mmproj-BF16.gguf` del repositorio de Unsloth (revisión `85a51187d937d87d799be9a10fa30732ee31432c`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (Aurealibe) | 35B totales / ~3B activos | 64K | GGUF IQ3_XXS | Apache 2.0 | Sin rechazos; +3,3 % perplejidad frente a UD-IQ3_XXS |
| unsloth/Qwen4-35B-A3B-GGUF (UD-IQ3_XXS) | 35B totales / ~3B activos | 64K | GGUF IQ3_XXS | Apache 2.0 | Cuantización de referencia del modelo original, con rechazos intactos; sirve de base para la tabla Engram y el proyector |
| OBLITERATUS/Qwen4-35B-A3B-OBLITERATED | 35B totales / ~3B activos | 64K | BF16 (safetensors) | Apache 2.0 | Versión sin rechazos en precisión completa; requiere mucha más VRAM |
| Qwen/Qwen4-35B-A3B | 35B totales / ~3B activos | 64K | safetensors | Apache 2.0 | Modelo original del equipo Qwen, con rechazos; referencia de calidad |

## Limitaciones y advertencias

- Los rechazos están eliminados: el modelo cumple peticiones que el original declina y puede producir contenido ofensivo, explícito, violento, falso o peligroso.
- Sin capa de seguridad: no debe exponerse a menores ni a personas que desconozcan su naturaleza sin moderación adicional propia.
- Riesgo de alucinación: como cualquier modelo de lenguaje, inventa hechos, código y cifras con confianza; no debe usarse para decisiones médicas, legales, financieras o de seguridad.
- Coste de calidad medido: +3,3 % de perplejidad y 93 % de coincidencia en token top-1 frente a la cuantización original de Unsloth; la KLD media es 0,057.
- Idiomas soportados no documentados; no hay garantías de cobertura multilingüe más allá del modelo base.
- Sin capa MTP: no se puede usar decodificación especulativa MTP con este modelo.
- Requiere llama.cpp b12977 o superior y descargar archivos auxiliares (Engram y proyector) de otro repositorio; sin ellos no funciona correctamente.
- Licencia Apache 2.0 sin garantías (secciones 7 y 8); el usuario es responsable del uso y de las leyes aplicables. Eliminar rechazos no legaliza un uso ilegal.
- No afiliado ni respaldado por Qwen, Alibaba Cloud, OBLITERATUS ni Unsloth.

## Enlaces

- [Aurealibe/Qwen4-35B-A3B-OBLITERATED-GGUF (Hugging Face)](https://huggingface.co/Aurealibe/Qwen4-35B-A3B-OBLITERATED-GGUF)
- [OBLITERATUS/Qwen4-35B-A3B-OBLITERATED](https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED)
- [Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [unsloth/Qwen4-35B-A3B-GGUF](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF)
- [llama.cpp (GitHub)](https://github.com/ggml-org/llama.cpp)
