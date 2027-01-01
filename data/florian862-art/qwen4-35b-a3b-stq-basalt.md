# florian862-art/Qwen4-35B-A3B-STQ-Basalt

## Resumen

Qwen4-35B-A3B-STQ-Basalt es un conjunto de cuantizaciones del modelo multimodal Qwen4-35B-A3B (desarrollado por Qwen y distribuido en `Qwen/Qwen4-35B-A3B`) publicadas por el usuario `florian862-art`. Emplea STQ `PAIR1` (v8), un esquema de cuantizacion con codificacion trellis estructurada sobre tiles de pesos rotados con Hadamard, y se distribuye en el formato nativo del motor Basalt, no en GGUF ni safetensors convencionales. El modelo base es un transformer MoE de 35 000 millones de parametros totales con 3 000 millones activos por token, y la version cuantizada conserva la torre de vision y el pipeline image-text-to-text.

La relevancia de esta publicacion radica en el empaquetado por tramos de VRAM: hay variantes etiquetadas para 24 GB, 16 GB, 12 GB, 8 GB y 6-8 GB de memoria de GPU, con tasas de 4.000, 3.200, 3.000, 2.500 y 2.000 bits por peso (bpw). Segun la model card, la variante de 3.200 bpw cabe al 100 % en VRAM en tarjetas de 16 GB manteniendo un contexto de 524K con KV en int8, y la de 2.500 bpw cabe entera en 12 GB (11,84 GiB). El autor reporta 580-790+ tok/s en GPUs Blackwell de 16 GB. La licencia es Apache 2.0 y el repositorio ocupa 411,1 GB por acumular las distintas variantes v3 y v4.

Conviene senalar que la informacion disponible procede casi integramente de la model card del autor: no hay ficha tecnica independiente, paper ni resultados de benchmarks publicos verificables en los datos proporcionados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), derivado de Qwen4-35B-A3B; cuantizacion STQ PAIR1 v8 con trellis sobre tiles rotados con Hadamard |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B); el numero de parametros del paquete cuantizado no se detalla |
| Parametros activos | 3B (segun la nomenclatura A3B del modelo base) |
| Longitud de contexto | 524K con KV cache en int8 (mencionado en la model card para la variante 3.200bpw-16GB-v4); contexto maximo del modelo base no detallado |
| Tipos de cuantizacion | STQ PAIR1 (trellis + asignacion de bits mixta por experto): packs de 4.000, 3.200, 3.000, 2.500 y 2.000 bpw; PLE en IQ4_NL; proyector de vision en BF16 |
| Idiomas soportados | Ingles, aleman, chino y multilingue (segun metadatos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato nativo de Basalt (`.basalt`), no GGUF ni safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer de arquitectura MoE de Qwen con 35B parametros totales y 3B activos. La model card no detalla la composicion del dataset, el numero de tokens de preentrenamiento, ni si hubo etapas de RLHF o DPO; esos datos aparecen como no disponibles en la informacion proporcionada.

La aportacion tecnica de esta publicacion es la cuantizacion. STQ PAIR1 aplica codificacion trellis estructurada sobre tiles de pesos previamente rotados con una transformada de Hadamard y reparte la tasa de bits de forma distinta por experto, en lugar de redondear cada peso de forma independiente como hacen los cuantizadores escalares o por bloques (IQ, Q_K, NVFP4). El autor afirma que esto logra mayor fidelidad a menor huella de memoria, y advierte de que dos paquetes con el mismo bpw no implican la misma calidad: hay que comparar divergencia KL multi-dominio frente a BF16, fidelidad y acuerdo Top-1.

Los paquetes se generan por cuantizacion directa de los pesos BF16 originales de `Qwen/Qwen4-35B-A3B`, sin pasar por GGUF de terceros. Se preservan la tabla PLE en IQ4_NL (10,73 GiB, con 0 GiB de RAM/VRAM usando `--ple-io direct`), el proyector de vision en BF16 (`--vision dynamic`) y los borradores especulativos DFlash 2 y MTP. El autor indica tambien contribuciones al motor Basalt: integracion nativa del motor STQ PAIR1 en CUDA y AVX2, planificacion de cache de VRAM por experto, modo multi-GPU `--gpu-mode peer` y kernels AVX2 de decodificacion ancha.

## Capacidades

- Generacion de texto y razonamiento, al heredar el comportamiento del modelo base Qwen4-35B-A3B.
- Entrada multimodal de imagen y texto (`pipeline_tag: image-text-to-text`), con la torre de vision conservada en BF16.
- Capacidades multilingues en ingles, aleman y chino, con soporte multilingue general.
- Decodificacion especulativa mediante los borradores DFlash 2 y MTP incluidos en el paquete, lo que acelera la generacion.
- Routing de mezcla de expertos con caches de VRAM dimensionables por experto y reparto planificado entre GPU.
- No se detalla en la informacion disponible el soporte de tool calling, function calling ni de agentes multi-paso.

## Casos de uso

- Despliegue local de un modelo multimodal en una GPU consumer de 16 GB: la variante 3.200bpw-16GB-v4 esta disenada para mantener el 100 % de los expertos residentes en VRAM con contexto de 524K en KV int8, lo que permite usar el modelo completo sin descarga a CPU.
- Inferencia multimodal sobrio presupuesto de espacio en estacion de trabajo: la variante 2.500bpw-8GB-v4 ocupa 11,84 GiB y cabe entera en GPUs de 12 GB, adecuada para analisis de imagenes y documentos con acompanamiento de texto.
- Servicio de generacion de alto rendimiento con peticiones cortas y muchas simultaneas: el cuello de botella del MoE es el ancho de banda, y al reducir los pesos el autor reporta 580-790+ tok/s en GPUs Blackwell de 16 GB, cifra util para colas de inferencia interactiva.
- Experimentacion en PC con aceleracion AVX2 sin GPU dedicada: el motor Basalt incluye kernels AVX2 de decodificacion ancha y los paquetes caben en 32 GB de RAM del sistema con `--ple-io direct`.
- Evaluacion comparativa de tecnicas de cuantizacion: al existir multiples bpw bajo el mismo esquema (2.000, 2.500, 3.000, 3.200 y 4.000) con metricas de fidelidad y KL reportadas para el tramo 4.000bpw, sirve de banco de pruebas para medir el efecto de la tasa de bits en un MoE multimodal.
- Despliegue en entornos con restricciones de licencia permisivas: al ser Apache 2.0 y derivar de pesos BF16 oficiales, encaja en productos comerciales que exijan esa licencia.
- Procesamiento de imagenes y texto en contexto muy largo: la ventana de 524K permite tareas de resumen o extraccion sobre documentos extensos con material grafico intercalado.

## Benchmarks y rendimiento

La model card reporta datos de fidelidad frente a BF16 obtenidos con QuantMark (`full_standard`), no benchmarks academicos como MMLU o HumanEval.

| Punto de comparacion | Macro KL | Fidelidad | Nota |
|---|---|---|---|
| 4.000bpw-24GB-v4 | 0,0501 | 95,11 % | Tramo de referencia superior |
| 3.200bpw-16GB-v4 frente a 3.000bpw v3 | -10,5 % | no disponible | Reduccion de Macro KL citada por el autor |
| 3.200bpw-16GB-v4 frente a 3.000bpw v3 | no disponible | no disponible | -16,4 % en ExclRM |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las cifras de rendimiento operativo son declaraciones del autor: 580-790+ tok/s en GPUs Blackwell de 16 GB con contexto de 524K.

## Requisitos de hardware

- VRAM estimada por variante, segun los datos del autor: 4.000bpw-24GB-v4 para GPU de 24 GB (sin cifra exacta de GiB); 3.200bpw y 3.000bpw para 16 GB con 100 % en VRAM; 2.500bpw-8GB-v4 con 11,84 GiB (cabe en 12 GB); 2.000bpw-6GB-8GB-v4 con 9,97 GiB.
- Memoria de sistema: los paquetes corren en 32 GB de RAM con el modo `--ple-io direct` por defecto, que evita cargar la tabla PLE (10,73 GiB en IQ4_NL) en RAM o VRAM.
- GPUs recomendadas: el autor cita GPUs Blackwell de 16 GB como escenario de maximo rendimiento; no se enumeran modelos concretos (A100, H100, RTX 4090) en la informacion disponible.
- Compatibilidad con GPU consumer: si, el conjunto esta disenado explicitamente para tramos de 6 a 24 GB.
- Opciones de despliegue: motor Basalt, compilado desde el repositorio `jesdga95/basalt`. Las variantes v4 de 2.000, 2.500, 3.000 y 3.200 bpw requieren `main` posterior al 30 de diciembre de 2026 (posterior a v0.12.0, o v0.13.0+); la de 4.000bpw v4 funciona con v0.11.0+ o v0.12.0+. Las variantes v3 estandar son compatibles con las versiones oficiales v0.7.3 a v0.12.0 y con bifurcaciones como Basalt-Ada. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 580-790+ tok/s en Blackwell de 16 GB con contexto de 524K, segun el autor; no hay mediciones independientes disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-STQ-Basalt (esta ficha) | 35B totales, 3B activos | 524K con KV int8 | Basalt nativo (STQ PAIR1) | Apache 2.0 | Hugging Face, 1,52 M descargas |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B totales, 3B activos | no disponible en la informacion | BF16, safetensors | Apache 2.0 (segun metadatos del derivado) | Hugging Face |
| Cuantizaciones escalares tipicas del mismo base (IQ, Q_K, NVFP4) | 35B totales, 3B activos | depende del motor | GGUF o formatos de motor | Apache 2.0 | no disponible como paquete concreto en la informacion |
| Otras alternativas MoE multimodales de ~30-40B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo con otros modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Los unicos datos de calidad son declaraciones del autor en la model card; no hay evaluacion independiente ni benchmarks academicos publicados.
- La ficha de idiomas lista ingles, aleman, chino y multilingue: no se garantiza calidad en castellano, que no aparece entre los idiomas declarados.
- El formato `.basalt` no es interoperable con vLLM, llama.cpp, Ollama ni TGI; el despliegue queda atado al motor Basalt y a la compilacion desde codigo fuente para las variantes v4.
- Riesgo de incompatible con binarios antiguos: el autor advierte que un `basalt` v0.12.0 previo falla con `blk.17.attn_gate.weight: the pack is incomplete` al cargar packs v4.
- El repositorio ocupa 411,1 GB por alojar simultaneamente las variantes v3 y v4; descargar una sola variante concreta, no el repositorio completo.
- Al ser un derivado cuantizado, la cuantizacion introduce degradacion frente a BF16; el propio autor recomienda comparar KL multi-dominio, fidelidad y acuerdo Top-1 en lugar de la etiqueta de bpw. En el tramo 4.000bpw la fidelidad reportada es del 95,11 %, lo que implica un 4,89 % de desviacion.
- No se detallan sesgos conocidos, riesgos de alucinacion ni limitaciones especificas en la informacion suministrada.
- La licencia Apache 2.0 permite uso comercial, pero no consta documentacion del autor sobre condiciones adicionales de redistribucion de los paquetes cuantizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/florian862-art/Qwen4-35B-A3B-STQ-Basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del motor Basalt: https://github.com/jesdga95/basalt
- Releases de Basalt: https://github.com/jesdga95/basalt/releases
- Pull request #1793: https://github.com/jesdga95/basalt/pull/1793
- Pull request #1887: https://github.com/jesdga95/basalt/pull/1887
- Pull request #4462: https://github.com/jesdga95/basalt/pull/4462
- Pull request #2215: https://github.com/jesdga95/basalt/pull/2215
- Pull request #2422: https://github.com/jesdga95/basalt/pull/2422
- Perfil del autor en Hugging Face: https://huggingface.co/florian862-art
- Licencia: https://huggingface.co/florian862-art/Qwen4-35B-A3B-STQ-Basalt/blob/main/LICENSE
- Apoyo al autor (Ko-fi): https://ko-fi.com/florian862art
