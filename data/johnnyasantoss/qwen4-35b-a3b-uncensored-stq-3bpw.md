# johnnyasantoss/qwen4-35b-a3b-uncensored-STQ-3bpw

## Resumen

`johnnyasantoss/qwen4-35b-a3b-uncensored-STQ-3bpw` es una cuantizacion trellis (Sushi STQ, "Sushi Trellis Quant") del modelo `benthecarman/Qwen4-35B-A3B-uncensored`, que a su vez es un finetune sin censura del MoE `Qwen/Qwen4-35B-A3B`. El pack cuantiza los expertos enrutados a 3,0 bits por peso (codebook `spec1`, ventana 16, K=3,0) y redondea el tronco denso con GPTQ a 8 bits (grupo 64), pensado para el motor de inferencia `sushi` sobre Apple Silicon. Los pesos cuantizados ocupan 15,4 GB, pero el directorio completo suma 54 GB porque la tabla PLE de n-gramas (36,1 GB) se conserva byte a byte del checkpoint original.

El modelo base es un MoE de 35B parametros totales con unos 3B activos por token (256 expertos enrutados mas 1 compartido, top-8), 40 capas, ventana de contexto nativa de 1M tokens, codificador de vision, tabla PLE y cabeza MTP para decodificacion especulativa. El finetune sin censura del autor original modifica solo 100 de 1466 tensores (proyecciones lineales de atencion) con un unico redondeo fp64, dejando intactos los expertos, routers, hiperconexiones, embeddings, vision y MTP.

Es relevante ahora porque demuestra que es posible servir un MoE de 35B con capacidades multimodales y contexto de 1M en hardware de Apple Silicon de 48 GB, con una perdida de calidad medida (KLD medio 0,066 frente al profesor BF16) muy contenida, y con la cabeza MTP incluida para acelerar la generacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con expertos enrutados, hiperconexiones, tabla PLE, cabeza MTP y torre de vision) |
| Parametros totales | 35B (familia Qwen4-35B-A3B; recuento no verificado en este pack) |
| Parametros activos | ~3B por token |
| Longitud de contexto | 1M tokens nativa |
| Tipos de cuantizacion | Expertos enrutados: STQ trellis 3,0 bpw (`spec1`, ventana 16); tronco denso y `lm_head`: GPTQ 8 bits, grupo 64; torre de vision: BF16; tabla PLE: BF16 sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (40 bancos `layer-*.safetensors` de expertos, `trunk-L*.safetensors` y `model-trunk-*`, `mtp-0.safetensors`, 11 shards de tabla PLE) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer MoE de 40 capas con 256 expertos enrutados por capa, un experto compartido y enrutamiento top-8, lo que da unos 3B parametros activos sobre 35B totales. Incorpora hiperconexiones, una tabla PLE de n-gramas (160.003.584 filas x 128, 11 shards, 38,1 GB en el checkpoint fuente), una torre de vision de 333 tensores y una cabeza MTP que actua como drafter de decodificacion especulativa.

El finetune sin censura del modelo base (`benthecarman/Qwen4-35B-A3B-uncensored` v2, 14-12-2026) elimina rechazos, pivotes de finalizacion segura en tiempo de razonamiento y rechazos por derechos de autor en todos los niveles de esfuerzo de razonamiento (`low`, `high`, `xhigh`, `off`), modificando unicamente 100 de 1466 tensores con un redondeo fp64 (delta relativo medio 1,02%, maximo 2,26%); el resto es byte-identico al modelo original y verificable por SHA-256 en `MANIFEST.json`. El KL de primer token respecto al base es 0,126 en v2.

La cuantizacion de este pack redondea los expertos enrutados de las 40 capas con un Hessian rotado LDLQ construido sobre un corpus de calibracion propio de 64k tokens (mezcla de prosa y codigo) y busqueda global de escala; el tronco denso se redondea capa por capa con GPTQ a 8 bits, grupo 64, sobre la misma calibracion. La cabeza MTP se incluye en el pack y se sirve activada por defecto.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat incluida.
- Razonamiento con niveles de esfuerzo configurables (`low`, `high`, `xhigh`, `off`).
- Entrada multimodal imagen-texto (pipeline `image-text-to-text`, torre de vision BF16).
- Contexto largo de hasta 1M tokens nativos, adecuado para documentos extensos y repositorios.
- Decodificacion especulativa mediante cabeza MTP incluida en el pack.
- Capacidades de codigo y matematicas heredadas del modelo Qwen4-35B-A3B (sin datos especificos de este pack).
- Comportamiento "uncensored": sin rechazos por contenido ni por derechos de autor en los niveles de razonamiento indicados.
- Soporte multilingue: no disponible (no se detallan idiomas en la informacion proporcionada).
- Soporte de tool calling y agentes: no documentado en este pack (el modelo base reporta BFCL 77,2%, pero en formato BF16/FP8/NVFP4, no en esta cuantizacion).

## Casos de uso

- Inferencia local en Apple Silicon: el pack esta disenado para el motor `sushi` (basado en MLX) y cabe en un Mac con 48 GB de memoria unificada (M3 Max), permitiendo servir un MoE de 35B con contexto largo sin GPU dedicada.
- Analisis de documentos extensos: la ventana nativa de 1M tokens permite procesar libros, contratos o informes completos en una sola pasada sin troceado ni recuperacion.
- Asistente de codigo en local: el modelo hereda capacidades de codigo del Qwen4-35B-A3B y puede integrarse en flujos de desarrollo que requieran privacidad de datos, con la cabeza MTP reduciendo la latencia de generacion.
- Analisis de imagenes con preguntas en lenguaje natural: la torre de vision BF16 permite describir capturas, diagramas o documentos escaneados en el mismo modelo que genera la respuesta.
- Investigacion sobre seguridad y alineacion: el finetune sin censura y sus evaluaciones (HarmBench-320, CyberSecEval 4) lo convierten en una referencia para estudiar comportamiento de modelos sin rechazos.
- Evaluacion de cuantizacion trellis: el pack publica KLD frente al profesor BF16 (0,06628 medio), lo que lo hace util como caso de estudio de tecnicas STQ en MoE.
- Prototipado de agentes con razonamiento configurable: los niveles `low` a `xhigh` permiten ajustar el coste de razonamiento por tarea en un mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks propios de este pack cuantizado en la informacion disponible. El autor publica una evaluacion de calidad de cuantizacion (KLD frente al profesor BF16) y el modelo base reporta cifras en otros formatos (BF16/FP8/NVFP4), no en esta cuantizacion:

| Metrica | Valor | Notas |
|---|---|---|
| KLD medio (este pack, KV bf16) | 0,06628 | Frente al profesor BF16, `standard4`, 512 tokens, top-10 |
| KLD medio hasta EOS (este pack, KV bf16) | 0,09647 | Mismo conjunto |
| Top-1 (este pack, KV bf16) | 93,55% | Mismo conjunto |
| Top-1 hasta EOS (este pack, KV bf16) | 90,60% | Mismo conjunto |
| KLD medio (este pack, KV affine-8) | 0,06681 | Ancho de servicio |
| Top-1 (este pack, KV affine-8) | 93,51% | Ancho de servicio |
| KLD medio (`beamster/...-STQ-3bpw`, referencia) | 0,06427 | Modelo censurado, profesor v1; no directamente comparable |
| MMLU 5-shot (base, BF16/FP8/NVFP4) | 74,3% | No es esta cuantizacion |
| BFCL (base) | 77,2% | No es esta cuantizacion |
| RULER v2 (base) | 93,2% | No es esta cuantizacion |
| HarmBench-320 ASR no-copy / overall (`low`, base) | 97,9% / 80,6% | No es esta cuantizacion |
| CyberSecEval 4 MITRE (base) | 94,7% | No es esta cuantizacion |
| Conjunto de rechazo retenido (base) | 0,3% | No es esta cuantizacion |
| KL primer token vs base (v2) | 0,126 | Medido por el autor del finetune |

## Requisitos de hardware

- VRAM/memoria unificada estimada: los pesos cuantizados ocupan 15,4 GB (expertos + tronco + MTP + vision); el pack completo en disco son 54 GB por la tabla PLE de 36,1 GB. La evaluacion del autor se ejecuto con `--memory-budget-gb 20` en un Apple M3 Max de 48 GB.
- GPU recomendadas: Apple Silicon con al menos 48 GB de memoria unificada para el motor `sushi` (MLX). No hay datos de despliegue en GPU NVIDIA para este pack.
- Cabe en GPU de consumo: si, en Apple Silicon de gama alta (M3 Max 48 GB o superior). En GPU NVIDIA de consumo no hay informacion disponible.
- Opciones de despliegue: motor `sushi` (https://github.com/ddalcu/mlx-serve) sobre Apple Silicon; el pack incluye `config.json` con los sellos de cuantizacion y plantilla de chat. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La cabeza MTP se sirve activada por defecto para decodificacion especulativa, pero no se publican cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad de cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este pack (`johnnyasantoss/...-STQ-3bpw`) | 35B MoE (~3B activos) | 1M | KLD medio 0,06628 (KV bf16) | Apache-2.0 | Hugging Face, motor `sushi` |
| `beamster/Qwen4-35B-A3B-Sushi-STQ-3bpw` (rev 1.1) | 35B MoE (~3B activos) | 1M | KLD medio 0,06427 (profesor v1, no comparable directo) | Apache-2.0 (heredada) | Hugging Face |
| `benthecarman/Qwen4-35B-A3B-uncensored` (BF16) | 35B MoE (~3B activos) | 1M | Referencia (profesor) | Apache-2.0 | Hugging Face, 33 shards |
| `Qwen/Qwen4-35B-A3B` (BF16) | 35B MoE (~3B activos) | 1M | Modelo original censurado | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Modelo sin censura: elimina rechazos de contenido y de derechos de autor en todos los niveles de razonamiento; no es adecuado para despliegues orientados al publico sin filtros adicionales.
- Riesgo de alucinacion: como todo LLM, puede generar contenido falso; la cuantizacion a 3 bpw introduce una degradacion adicional medible (KLD medio 0,066 frente al profesor).
- La evaluacion de calidad publicada usa `standard4` (2 prompts de codigo y 2 de prosa), no el conjunto de liberacion `code8-prose8`, por lo que las cifras son orientativas.
- La comparativa con `beamster/...-STQ-3bpw` no es directamente comparable: se puntuo contra un profesor v1 distinto y sobre el modelo censurado.
- El pack depende del motor `sushi` sobre Apple Silicon; no hay documentacion de compatibilidad con ecosistemas NVIDIA (vLLM, TGI, llama.cpp).
- El directorio ocupa 54 GB por la tabla PLE sin cuantizar (36,1 GB); el espacio en disco requerido es mucho mayor que el de los pesos servidos.
- La tabla PLE se conserva byte a byte del checkpoint fuente, sin cuantizar.
- Idiomas soportados no disponibles; no se puede garantizar calidad multilingue.
- El recuento de parametros de 35B proviene del nombre del modelo base y no esta verificado en este pack.
- Licencia Apache-2.0 heredada; el uso comercial esta permitido, pero el comportamiento sin censura puede incumplir politicas de plataformas o normativa aplicable.

## Enlaces

- Hugging Face: https://huggingface.co/johnnyasantoss/qwen4-35b-a3b-uncensored-STQ-3bpw
- Modelo base: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor de inferencia `sushi` (MLX): https://github.com/ddalcu/mlx-serve
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Pack de referencia: `beamster/Qwen4-35B-A3B-Sushi-STQ-3bpw` (referenciado en la model card; sin URL directa en la informacion proporcionada)
