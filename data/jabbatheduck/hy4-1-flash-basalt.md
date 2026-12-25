# jabbatheduck/Hy4.1-Flash-Basalt

## Resumen

Hy4.1-Flash-Basalt es una cuantización en formato de archivo único del modelo multimodal Hy4.1-flash de Tencent, preparada para Basalt, un motor de inferencia local orientado a GPU NVIDIA Blackwell. La ficha está publicada por el usuario jabbatheduck y deriva del checkpoint BF16 original de Tencent, no es una release oficial del fabricante.

El pack agrupa en un solo archivo los pesos del modelo MoE, la tabla Engram, el codificador visual, el tokenizador y el drafter DFly2.1 de Tencent, lo que simplifica el despliegue local con la API compatible con OpenAI y Anthropic de Basalt. Se ofrecen dos variantes: NVFP4 (158,8 GB) y Q6_K-Q5_K (185,5 GB), con distintas contrapartidas de calidad y memoria.

Es relevante porque permite ejecutar un modelo de tipo Mixture of Experts multimodal y de gran tamaño en equipos locales de altas prestaciones, con decodificación especulativa incluida y cuantizaciones que, según el autor, conservan hasta un 89,32 % de coincidencia top-1 respecto a la referencia BF16.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (41 capas x 512 expertos enrutados), con codificador visual y tabla Engram |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible (configurable con `--max-context`) |
| Tipos de cuantización | NVFP4; Q6_K y Q5_K (capas 17-33 en Q6_K, otras 24 en Q5_K); tabla Engram en E4M3; proyecciones densas Q8_0; cabeza de salida BF16; normas FP32; codificador visual BF16; drafter DFly2.1 BF16 en archivo, redondeado a Q4_0 y Q8_0 al cargar |
| Idiomas soportados | No disponible |
| Licencia | Tencent HY License 1.0 (`tencent-hy-license-1.0`) |
| Formato de pesos | `.basalt` (archivo único para el motor Basalt) |

## Arquitectura y entrenamiento

El modelo subyacente Hy4.1-flash de Tencent es un transformer de tipo Mixture of Experts con 41 capas y 512 expertos enrutados por capa, complementado con una tabla Engram de 63,4 GB en formato E4M3 y un codificador visual con proyector en BF16 (1,0 GB). Los archivos incluyen además el drafter DFly2.1 para decodificación especulativa, que se redondea a Q4_0 y Q8_0 al cargarse y ocupa 0,56 GiB en GPU.

No se dispone de información sobre los datos de entrenamiento del modelo base (número de tokens, composición, si hubo RLHF o DPO). La cuantización se realizó en un solo paso desde el checkpoint BF16 sin datos de calibración. El autor indica que el modelo objetivo verifica cada token redactado por el drafter, por lo que este solo afecta a la velocidad y no a la calidad; en pruebas greedy, la salida con y sin drafting fue idéntica durante 256 tokens tras prompts de 4.108 y 14.163 tokens.

## Capacidades

- Generación de texto y razonamiento dentro de un pipeline `image-text-to-text`.
- Entrada de imágenes y texto, con codificador visual y proyector incluidos en el pack.
- Niveles de razonamiento configurables: `high` (por defecto) y `none` (corresponden a etiquetas think del modelo base).
- Decodificación especulativa mediante el drafter DFly2.1.
- API compatible con OpenAI y Anthropic a través del servidor de Basalt.
- Soporte de salida estructurada (el autor mide rendimiento específicamente en modo `struct`).
- Gestión de contexto largo mediante `--max-context N` y caché KV en FP16 o INT8.
- Capacidades de tool calling y agentes: no confirmadas en la información disponible.

## Casos de uso

- Inferencia local multimodal en estaciones de trabajo con Blackwell: el pack carga en un único archivo todos los componentes, incluido el codificador visual, lo que reduce la complejidad de orquestación en entornos sin conexión.
- Procesamiento de documentos con imágenes y texto: transcripción de capturas, extracción estructurada de datos en formularios o facturas mediante la modalidad de salida estructurada medida por el autor (hasta 181,7 tokens/s con NVFP4).
- Sustitución de API en開発 local con compatibilidad OpenAI/Anthropic: la API del servidor permite migrar código existente sin adaptar los clientes.
- Evaluación y prototipado de modelos MoE cuantizados: los datos de top-1 y KLD frente a BF16 permiten comparar variantes (NVFP4 frente a Q6_K-Q5_K) antes de fijar una configuración de producción.
- Generación de código y prosa a alta velocidad con drafter: la decodificación especulativa está integrada y el autor reporta 87,9-91,2 tokens/s en NVFP4 para conversación y prosa en RTX 5090.
- Investigación en decodificación especulativa: el pack incluye el drafter DFly2.1 y permite desactivarlo (`--spec 0`) para estudios comparativos de calidad y velocidad.
- Servicios multiusuario en local con contexto largo: `--max-context` y la caché KV en INT8 permiten reducir el consumo del caché disperso a la mitad con una pérdida moderada (88,79 % top-1 con Q6_K-Q5_K).

## Benchmarks y rendimiento

Calidad frente a logits BF16 en 100 bloques de 512 tokens de WikiText-2 (25.500 predicciones puntuadas), caché KV FP16:

| Expertos enrutados | Pesos cargados | Top-1 | Mean KLD | Median KLD | p99 KLD | PPL (BF16: 31,7396) |
|---|---:|---:|---:|---:|---:|---:|
| Todo Q6_K (fuera de este repo) | 122,1 GiB | 89,39 % | 0,14432 | 0,01294 | 2,7655 | 32,4719 |
| Q6_K-Q5_K | 111,3 GiB | 89,32 % | 0,15431 | 0,01399 | 2,9473 | 32,4142 |
| Todo Q5_K (fuera de este repo) | 103,7 GiB | 88,55 % | 0,16255 | 0,01567 | 2,9064 | 32,3068 |
| NVFP4 | 86,4 GiB | 85,97 % | 0,22734 | 0,02861 | 3,8803 | 32,6976 |

Con `--kv int8` y Q6_K-Q5_K: 88,79 % top-1 y 0,16814 mean KLD.

Rendimiento en RTX 5090 (475 W) con RTX 5060 Ti de 8 GB (180 W, PCIe 4.0 x4) como segundo nivel de expertos, Core Ultra 9 285K y 247 GiB de RAM, tokens por segundo por petición, drafting activado, prompt lookup desactivado y caché KV FP16:

| Archivo | Conversación | Salida estructurada | Prosa |
|---|---:|---:|---:|
| NVFP4 | 87,9 / 86,6 | 180,8 / 181,7 | 91,2 / 91,2 |
| Q6_K-Q5_K | 60,8 / 59,7 | 96,6 / 96,0 | 65,6 / 67,4 |

El autor indica que la velocidad en contexto largo no se ha medido y que la salida del codificador de imagen no se ha comparado con la del modelo BF16.

## Requisitos de hardware

- GPU NVIDIA Blackwell obligatoria.
- NVFP4: 158,8 GB de archivo y 85,4 GiB de pesos cargados; cabe en una tarjeta de 96 GB con todos los expertos en GPU.
- Q6_K-Q5_K: 185,5 GB de archivo y 110,3 GiB de pesos cargados; pensado para varias tarjetas con abundante RAM de sistema.
- Tarjetas más pequeñas: los expertos que no caben en GPU se ejecutan desde RAM del sistema, por lo que se recomienda reservar la mayor parte de los pesos en memoria del host.
- La tabla Engram se lee desde el archivo: se recomienda almacenarla en SSD.
- Despliegue exclusivamente con Basalt (PR #4492 para soporte del drafter DFly2.1), con servidor compatible OpenAI y Anthropic.
- Configuración de referencia del autor: RTX 5090 + RTX 5060 Ti de 8 GB como segundo nivel de expertos, con `--gpu 0,1 --gpu-mode peer`.
- Latencia: no disponible; solo se han publicado cifras de throughput (ver sección de benchmarks).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4.1-Flash-Basalt NVFP4 | No disponible (MoE 41 capas x 512 expertos) | No disponible | 85,97 % top-1 vs BF16, KLD 0,227 | Tencent HY 1.0 | Hugging Face, 158,8 GB |
| Hy4.1-Flash-Basalt Q6_K-Q5_K | No disponible (MoE 41 capas x 512 expertos) | No disponible | 89,32 % top-1 vs BF16, KLD 0,154 | Tencent HY 1.0 | Hugging Face, 185,5 GB |
| tencent/Hy4.1-flash (BF16) | No disponible | No disponible | Referencia (PPL 31,7396) | Tencent HY 1.0 | Hugging Face |
| Todo Q6_K / Todo Q5_K (fuera de este repo) | No disponible | No disponible | 89,39 % / 88,55 % top-1 | Tencent HY 1.0 | No disponible en este repositorio |

No se dispone de datos sobre modelos comparables de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Requiere Basalt PR #4492: las versiones actuales del motor no soportan el drafter DFly2.1.
- Repo con 0 descargas y 0 likes en el momento de la consulta; verificación comunitaria nula.
- No es una release oficial de Tencent: los pesos fueron cuantizados y reempaquetados por un tercero.
- Licencia Tencent HY 1.0 con términos adicionales para negocios de API alojada de gran tamaño; revisar antes de uso comercial.
- Idiomas soportados no documentados.
- La salida del codificador de imagen no se ha comparado con el modelo BF16; el rendimiento multimodal no está validado.
- La velocidad en contexto largo no se ha medido.
- El uso de NVFP4 reduce la fidelidad (85,97 % top-1, 0,227 KLD) frente a Q6_K-Q5_K, con mayor riesgo de degradación perceptible en tareas sensibles.
- Con tarjetas de menos de 96 GB, la ejecución parcial desde RAM del sistema incrementa la latencia de forma no cuantificada.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/jabbatheduck/Hy4.1-Flash-Basalt
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Motor Basalt: https://github.com/jesdga95/basalt
- PR #4492 (soporte DFly2.1): https://github.com/jesdga95/basalt/pull/4492
- Guía del modelo: https://github.com/jesdga95/basalt/blob/giveen/hy41-flash/docs/models/hy41-flash.md
- Página de precisión: https://github.com/jesdga95/basalt/blob/giveen/hy41-flash/docs/precision/hy41-flash.md
- Guía de compilación: https://github.com/jesdga95/basalt/blob/main/docs/building.md
- Dataset de referencia KLD: https://huggingface.co/datasets/jabbatheduck/basalt-kld
