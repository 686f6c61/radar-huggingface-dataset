# geoffsym/OBLITERATUS_Qwen4-35B-A3B-OBLITERATED-basalt

## Resumen

OBLITERATUS_Qwen4-35B-A3B-OBLITERATED-basalt es un empaquetado en formato Basalt del modelo OBLITERATUS/Qwen4-35B-A3B-OBLITERATED, que a su vez es un fine-tune de Qwen/Qwen4-35B-A3B. Lo publica el usuario geoffsym y emplea la misma receta de conversion que jesdga/Qwen4-35B-A3B-Basalt: expertos enrutados en NVFP4, proyecciones densas y cabeza de salida en int8, hiper-conexiones en FP8, tabla n-gram en IQ4_NL, torre de vision en BF16 y un drafter especulativo RadixArk/Qwen4-35B-A3B-Dflash2.

El modelo es de tipo MoE con 35B parametros totales y 3B activos, y esta orientado a tareas image-text-to-text (vision y lenguaje). Su principal valor es el empaquetado agresivo en cuantizacion mixta, que reduce el peso a unos 31,76 GiB y permite servir contexto de hasta 1.048.576 tokens en una GPU consumer Blackwell de 16 GB, algo impensable con los pesos originales en BF16.

Es relevante ahora porque demuestra que un MoE de 35B con vision y ventana de un millon de tokens puede ejecutarse en hardware de gama media gracias a la combinacion de cuantizacion selectiva por modulo, decodificacion especulativa y offload de expertos. La contrapartida es que depende de un runtime muy concreto (Basalt 0.7.0+ sobre NVIDIA Blackwell, `sm_120`), lo que limita su portabilidad frente a formatos como GGUF o safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con torre de vision; fine-tune de Qwen/Qwen4-35B-A3B |
| Parametros totales | 35B (denominacion del modelo base) |
| Parametros activos | 3B (denominacion del modelo base) |
| Longitud de contexto | Hasta 1.048.576 tokens (segun configuracion de servicio de ejemplo) |
| Tipos de cuantizacion | NVFP4 en expertos enrutados, int8 en proyecciones densas y cabeza de salida, FP8 en hiper-conexiones, IQ4_NL en tabla n-gram, BF16 en torre de vision, KV cache fp16 o int8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (`.basalt`), unico fichero de 34.099.049.114 bytes (31,76 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con 35B parametros totales y 3B activos, segun la nomenclatura A3B de Qwen. Incluye una torre de vision que lo habilita para el pipeline image-text-to-text. Sobre esa base, OBLITERATUS aplico un fine-tune cuyos detalles (datos, numero de tokens, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada.

El empaquetado Basalt introduce varias decisiones tecnicas destacables: cuantizacion NVFP4 solo en los expertos enrutados (los modulos con mas peso), int8 en proyecciones densas y cabeza de salida, FP8 en las hiper-conexiones, una tabla n-gram en IQ4_NL y la torre de vision mantenida en BF16. Ademas incorpora un drafter de decodificacion especulativa (RadixArk/Qwen4-35B-A3B-Dflash2) que alcanza una tasa de aceptacion de borradores del 67-70% segun los benchmarks del autor. El proceso de build se realiza en cuatro pasadas de `convert.py` con `--ple-q iq4_nl`, `--expert-device cuda`, `--dense-i8 only`, `--head-i8`, `--hc-fp8`, `--drafter` y `--one-copy`.

## Capacidades

- Generacion de texto y razonamiento en el marco de un modelo Qwen4 de 35B con 3B activos.
- Procesamiento de imagen y texto de forma conjunta (pipeline image-text-to-text), gracias a la torre de vision en BF16.
- Ventana de contexto de hasta 1.048.576 tokens en la configuracion de servicio de ejemplo, adecuada para documentos y conversaciones muy largas.
- Decodificacion especulativa integrada mediante el drafter Dflash2, con tasas de aceptacion del 67-70%.
- Capacidad de ejecucion con KV cache en fp16 o int8, lo que permite ajustar el uso de VRAM.
- Soporte de tool calling, function calling y comportamiento agentico: no disponible en la informacion proporcionada.
- Capacidades multilingues especificas: no disponible.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Analisis de documentos extensos con imagenes: la ventana de 1.048.576 tokens permite cargar manuales tecnicos, informes o expedientes completos con figuras y tablas, y hacer preguntas sobre ellos en una sola pasada sin trocear el contexto.
- Procesamiento de imagen-texto en local: al caber en una GPU consumer Blackwell de 16 GB, sirve para prototipar asistentes que describen capturas, extraen datos de formularios escaneados o resumen paneles visuales sin depender de la nube.
- Investigacion sobre cuantizacion y MoE: el pack es un caso de estudio reproducible de cuantizacion mixta por modulo (NVFP4 + int8 + FP8 + IQ4_NL) y de decodificacion especulativa, util para quienes estudian el equilibrio entre VRAM, velocidad y calidad.
- Despliegue en estaciones de trabajo con una sola GPU: con 14,24-14,44 GiB de VRAM y 22,6 GiB de RAM medidos, encaja en equipos de gama media con 64 GB de DDR4, lo que habilita entornos de desarrollo y demos sin cluster.
- Evaluacion comparativa de fine-tunes: al existir el modelo base Qwen/Qwen4-35B-A3B y la variante jesdga/Qwen4-35B-A3B-Basalt con la misma receta, sirve para medir el efecto del fine-tune OBLITERATUS sobre el mismo empaquetado.
- Pruebas de decodificacion especulativa: el drafter Dflash2 y las metricas de aceptacion publicadas permiten validar pipelines de inferencia acelerada en Blackwell antes de llevarlos a produccion.

## Benchmarks y rendimiento

El autor publica mediciones en una RTX 5060 Ti de 16 GB (64 GB DDR4, headless) con Basalt `0.7.1.126.g8935b540a`:

| Contexto | KV | Profundidad de prompt | Prefill (t/s) | Decode (t/s) | Aceptacion de draft | VRAM (GiB) | RAM (GiB) | Flags |
| ---: | :--- | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| 262.144 | fp16 | 2.048 | 1728,4 | 171,0 | 70,0% | 14,24 | 22,61 | `--vision dynamic` |
| 1.048.576 | int8 | 2.048 | 1703,1 | 166,2 | 67,3% | 14,44 | 22,60 | `--vision dynamic` |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 14,24 GiB con contexto de 262.144 y KV fp16; 14,44 GiB con contexto de 1.048.576 y KV int8, segun mediciones del autor.
- RAM del sistema: aproximadamente 22,6 GiB adicionales (offload de expertos y estructuras auxiliares).
- GPU recomendadas: NVIDIA Blackwell con `sm_120`, como la RTX 5060 Ti de 16 GB usada en los benchmarks; el runtime exige Basalt 0.7.0 o superior.
- Cabe en GPU consumer: si, en Blackwell de 16 GB; no hay datos para GPUs anteriores a Blackwell ni para modelos como RTX 4090, A100 o H100.
- Opciones de despliegue: `basalt-inference serve` (runtime propietario Basalt); no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: prefill de 1703-1728 t/s y decode de 166-171 t/s en las condiciones medidas, con aceptacion de draft del 67-70%.
- Almacenamiento: fichero unico de 31,76 GiB (34.099.049.114 bytes).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Notas |
|---|---|---|---|---|---|
| geoffsym/OBLITERATUS_Qwen4-35B-A3B-OBLITERATED-basalt | 35B totales, 3B activos | hasta 1.048.576 | Apache 2.0 | Basalt, Blackwell `sm_120` | Fine-tune OBLITERATUS empaquetado con NVFP4 + int8 + FP8 + IQ4_NL y drafter Dflash2 |
| jesdga/Qwen4-35B-A3B-Basalt | 35B totales, 3B activos | no disponible | no disponible | Basalt, Blackwell `sm_120` | Misma receta de empaquetado sobre el modelo base sin fine-tune |
| OBLITERATUS/Qwen4-35B-A3B-OBLITERATED | 35B totales, 3B activos | no disponible | Apache 2.0 | no disponible | Fine-tune del modelo base en pesos originales |
| Qwen/Qwen4-35B-A3B | 35B totales, 3B activos | no disponible | Apache 2.0 | no disponible | Modelo base original de Qwen |

## Limitaciones y advertencias

- Dependencia de hardware y runtime: requiere Basalt 0.7.0+ y una GPU NVIDIA Blackwell (`sm_120`); no funciona en generaciones anteriores ni en otros runtimes sin conversion adicional.
- Portabilidad limitada: el formato `.basalt` no es compatible con ecosistemas como GGUF, safetensors o vLLM, lo que complica la integracion en infraestructuras existentes.
- Idiomas soportados no documentados: no hay informacion sobre cobertura linguistica, por lo que el rendimiento en castellano u otros idiomas no puede garantizarse.
- Calidad del fine-tune no evaluada: no se publican benchmarks de calidad ni comparaciones con el modelo base, de modo que el efecto del fine-tune OBLITERATUS sobre el rendimiento es desconocido.
- Riesgo de alucinacion: inherente a los modelos generativos; no se documentan mitigaciones especificas.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Ausencia de traccion: 0 descargas y 0 likes en el momento de la consulta, sin comunidad que valide el empaquetado.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4 y del fine-tune OBLITERATUS antes de desplegar en produccion.
- Contexto maximo real: aunque la configuracion de ejemplo admite 1.048.576 tokens, la calidad de atencion a esa distancia no esta medida; los benchmarks solo cubren velocidad y memoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/geoffsym/OBLITERATUS_Qwen4-35B-A3B-OBLITERATED-basalt
- Modelo base del fine-tune: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pack de referencia con la misma receta: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Drafter de decodificacion especulativa: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Repositorio de Basalt: https://github.com/jesdga95/basalt
- Documentacion de Basalt para Qwen4 35B A3B: https://github.com/jesdga95/basalt/blob/main/docs/models/qwen4-35b-a3b.md
