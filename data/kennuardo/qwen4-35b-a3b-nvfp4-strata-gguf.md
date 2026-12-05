# kennuardo/Qwen4-35B-A3B-NVFP4-Strata-GGUF

## Resumen

Qwen4-35B-A3B-NVFP4-Strata-GGUF es una conversión comunitaria a formato GGUF del checkpoint NVFP4 de Qwen4-35B-A3B, publicada por el usuario kennuardo para que el motor de inferencia Strata pueda ejecutarlo en su ruta NVFP4 nativa. El modelo base es Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) con 35.037.668.480 parámetros totales y aproximadamente 3B activos por token, según indica el sufijo A3B del nombre. La conversión parte del checkpoint RadixArk/Qwen4-35B-A3B-NVFP4, generado con NVIDIA ModelOpt.

El interés de esta ficha es doble. Por un lado, documenta un caso práctico de cuantización NVFP4 (FP4 con escalas por grupo de 16) aplicada a los expertos enrutados de un MoE, manteniendo atención, GDN, expertos compartidos, embedding y salida en Q8_0, y routers, proyecciones de hiperconexión e indexer en BF16. Por otro, el propio autor lo declara explícitamente como un placeholder de aficionados, sin afiliación con Qwen, RadixArk, NVIDIA ni el equipo de Strata, y sin mediciones de divergencia frente al modelo BF16.

La relevancia actual es que demuestra que un MoE de 35B puede servirse en una única GPU de consumo de 16 GB (RTX 5070 Ti) a 214 tok/s de decodificación con decodificación especulativa MTP, a costa de un proceso de despliegue manual y de una tabla PLE externa de 11,5 GB que se carga desde RAM. No es un artefacto de producción: es una referencia técnica reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (arquitectura GGUF `qwen4exp`, 40 bloques); incluye capa de predicción multi-token (MTP) y tabla PLE de n-gramas |
| Parametros totales | 35.037.668.480 |
| Parametros activos | Aproximadamente 3B (según el sufijo A3B del nombre; no confirmado en la model card) |
| Longitud de contexto | 131.072 tokens configurados en el ejemplo de despliegue (128K); `--kv-resident` a 32.768 |
| Tipos de cuantizacion | Expertos enrutados NVFP4 (grupos de 16); atención, GDN, expertos compartidos, embedding y salida en Q8_0; routers, hiperconexión e indexer en BF16; tabla PLE en IQ4_NL (archivo aparte); capa MTP con expertos en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`Qwen4-35B-A3B-NVFP4-Strata.gguf`, 21,5 GB; `mtp/Qwen4-35B-A3B-MTP-Q8_0.gguf`, 0,96 GB) |

## Arquitectura y entrenamiento

La model card no describe el entrenamiento del modelo base Qwen4-35B-A3B: no se indica número de tokens, composición del dataset ni si hubo RLHF o DPO. Lo que sí detalla es la política de conversión. Los expertos enrutados se reempaquetan de forma sin pérdida desde los pesos NVFP4 de RadixArk: se conservan los mismos códigos FP4 y las mismas escalas, solo reorganizados en el formato `block_nvfp4` de ggml, con el `weight_scale_2` de cada experto como tensor `.scale` F32 independiente. El resto de componentes se recuantiza a Q8_0 desde el BF16 original de RadixArk, y los routers, proyecciones de hiperconexión e indexer se mantienen en BF16 porque el motor Strata los lee así.

La arquitectura incluye elementos que van más allá de un transformer denso convencional: capas GDN (atención lineal de tipo gated delta network), proyecciones de hiperconexión, un indexer de atención y una tabla PLE de n-gramas que Strata carga desde un archivo IQ4_NL separado de 11,5 GB. También se incluye la capa de predicción multi-token (MTP) como draft para decodificación especulativa, empaquetada con la herramienta `tools/mtp_pack.py` de Strata. No se convirtió la torre de visión.

## Capacidades

- Generación de texto conversacional, con modo de razonamiento (thinking) activable; el ejemplo de despliegue lo configura con `"thinking": "on"` y `"effort": "high"`.
- Decodificación especulativa mediante capa MTP, con `--spec 3` y `--spec-min-p 0.5` en la configuración de referencia.
- Contexto largo: hasta 131.072 tokens configurados, con KV cache en int8 y 32.768 tokens residentes.
- Multilingüe: no hay lista de idiomas en la información disponible; las mediciones del autor incluyen inglés y eslovaco (EN / SK), lo que sugiere cobertura al menos de lenguas europeas.
- Tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas explícitamente; el modo thinking y el nivel de esfuerzo configurable apuntan a razonamiento extendido, pero sin detalles.
- Visión: no incluida; la torre de imagen no se convirtió.
- Audio: no disponible.

## Casos de uso

- Despliegue de un MoE de 35B en una GPU de consumo: el caso medido por el autor es una RTX 5070 Ti de 16 GB con 15,3 GB de VRAM ocupada, gracias a expertos NVFP4 y caché de expertos en RAM. Adecuado para laboratorios domésticos y prototipado.
- Evaluación de cuantización NVFP4 sobre MoE: al ser un reempaquetado sin pérdida de los códigos FP4 de RadixArk, sirve para estudiar cómo se comporta la ruta NVFP4 de Strata frente a los builds `.strata` propios o los GGUF de Unsloth, aunque el autor no midió divergencia frente a BF16.
- Servicio conversacional con contexto largo: con 128K de contexto y KV en int8, puede mantener conversaciones multi-turno o procesar documentos extensos en una sola pasada, con prefill de 20,8K tokens en 3,1 s.
- Generación de texto asistida por decodificación especulativa: la capa MTP aporta un 30 % más de velocidad de decodificación (214 frente a 149 tok/s en inglés), útil en cargas interactivas donde la latencia de token importa.
- Investigación sobre arquitecturas híbridas: al conservar GDN, hiperconexión e indexer en BF16, permite experimentar con estas capas sin la pérdida de precisión que supondría cuantizarlas.
- Reproducción de pipelines de conversión GGUF: el repositorio incluye `conversion-manifest.json` con la política de conversión y el commit del conversor de llama.cpp, útil como referencia para convertir otros checkpoints ModelOpt a GGUF.
- Base para builds comunitarios de Strata: el autor lo plantea como placeholder hasta que aparezca un build NVFP4 con mediciones de calidad reales; otros pueden partir de esta conversión y añadir evaluaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible. El autor solo reporta mediciones de rendimiento de inferencia en su hardware: una RTX 5070 Ti de 16 GB, estación con Ryzen Threadripper y 256 GB de RAM, Linux, CUDA 13.3, Strata 0.2.27 (motor 0.1.74.2), contexto de 128K, KV int8 y decodificación greedy.

| Configuracion | Decodificacion EN / SK (tok/s) | Primer token con prompt de 20,8K (s) | VRAM |
|---|---|---|---|
| Este build + MTP | 214 / 203 | 3,1 (~6.700 tok/s de prefill) | 15,3 GB |
| Este build sin MTP | 149 / 158 | 3,1 | 15,3 GB |
| Este build en 2 GPU (5070 Ti + 5060 Ti), sin MTP | 131 / 136 | 2,9 | 13,2 + 13,6 GB |

La comparación con el build Compact `.strata` propio de Strata aparece truncada en la información disponible.

## Requisitos de hardware

- VRAM medida: 15,3 GB en una RTX 5070 Ti de 16 GB con MTP activo y contexto de 128K. El autor reserva 512 MiB (`--vram-reserve-mib 512`).
- GPU recomendadas: RTX 5070 Ti (16 GB) es el caso validado. El build se compila con `CMAKE_CUDA_ARCHITECTURES=120` (serie RTX 50); para otras tarjetas hay que usar su arquitectura. En dos GPU (5070 Ti + 5060 Ti) el consumo baja a 13,2 + 13,6 GB, pero el rendimiento cae a 131 tok/s.
- Cabe en GPU de consumo: sí, en tarjetas de 16 GB de la serie RTX 50 según la medición del autor. No hay datos para tarjetas de 12 GB u 8 GB.
- RAM: el sistema de referencia tiene 256 GB; la tabla PLE (11,5 GB) se carga desde RAM con `--ple-io ram`, y la caché de expertos también puede residir en RAM (`--expert-cache auto`).
- Opciones de despliegue: exclusivamente el motor Strata (0.2.27 / 0.2.28) compilado desde fuente con `STRATA_ENABLE_CUDA=ON`, `STRATA_NATIVE_EXPERTS=ON` y `STRATA_GEOMETRY=q4_lite`. No hay soporte documentado para llama.cpp, vLLM, TGI u Ollama.
- Ajustes críticos: mantener `STRATA_PREFILL_NVFP4=w4a8`, ya que el valor por defecto `w4a4` en RTX 50 consume unos 6,5 GB de VRAM en prefill y el motor descarta la capa draft. Las flags MTP deben ir en `args` y no debe incluirse `"drafting": "off"`.
- Latencia y throughput: 214 tok/s de decodificación en inglés con MTP, prefill de aproximadamente 6.700 tok/s. Sin MTP, la decodificación cae alrededor de un 30 %.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este build (kennuardo) | 35B totales, ~3B activos | 128K configurados | GGUF con expertos NVFP4 | 214 tok/s decode en RTX 5070 Ti con MTP | Apache 2.0 | Hugging Face, 0 descargas |
| Strata Compact `.strata` (oficial) | 35B totales, ~3B activos | no disponible | `.strata` propietario | Datos truncados en la información disponible | no disponible | Distribución oficial de Strata |
| GGUF de Unsloth para Qwen4-35B-A3B | 35B totales, ~3B activos | no disponible | GGUF (cuantizaciones estándar) | no disponible | no disponible | Hugging Face |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 35B totales, ~3B activos | no disponible | Checkpoint ModelOpt NVFP4 | no disponible | no disponible | Hugging Face |

La comparación cuantitativa con los builds oficiales de Strata y con los GGUF de Unsloth no puede completarse porque la model card se interrumpe en esa fila de la tabla.

## Limitaciones y advertencias

- El autor declara explícitamente que es un build de aficionados, no oficial, sin afiliación con Qwen, RadixArk, NVIDIA ni Strata, y lo describe como placeholder.
- No se midió la divergencia respecto al modelo BF16, por lo que no hay garantía cuantificada de calidad.
- El proceso de despliegue es manual y frágil: compilación desde fuente, herramientas de empaquetado (`iq_pack.py`, `mtp_rt.py`), perfil de expertos generado a mano y dependencia de un archivo PLE externo de 11,5 GB alojado en otro repositorio.
- La tabla PLE no está incluida en este repositorio; sin ella el modelo no funciona según las instrucciones.
- Sin visión: la torre de imagen no se convirtió.
- Sin lista de idiomas documentada; las únicas lenguas verificadas en las mediciones son inglés y eslovaco.
- Sin datos de benchmarks de calidad, tool calling ni comportamiento en agentes.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha, sin validación de la comunidad.
- La licencia Apache 2.0 del artefacto no exime de verificar las condiciones del modelo base Qwen4-35B-A3B para uso comercial.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- El rendimiento medido depende de ajustes concretos (`w4a8`, MTP en `args`, tokenizer del repositorio); configuraciones distintas pueden degradar velocidad o VRAM.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kennuardo/Qwen4-35B-A3B-NVFP4-Strata-GGUF
- Modelo base NVFP4: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Strata: https://github.com/Niko1221/Strata
- Tabla PLE y builds oficiales de Strata para Qwen4: https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata
