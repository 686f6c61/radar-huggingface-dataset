# ahmedelhaggar/viewportlm

## Resumen

ViewPort-LM es un repositorio de pesos cuantizados y un motor de inferencia asociado, publicado por Ahmed Abdelmoneem Mosleh Yousef Elhaggar (usuario `ahmedelhaggar`), que empaqueta una variante del modelo base `Qwen4-35B-A3B` (arquitectura MoE de 35.000 millones de parametros totales y 3.000 millones activos, segun la nomenclatura A3B) junto con un paquete de mejora denominado `ViewPort-Cognitive`. El objetivo declarado es ejecutar un modelo de clase FP16 en tarjetas graficas desde 2 GB hasta 32 GB de VRAM, incluyendo Apple Silicon Metal 4, mediante cuantizacion mixta (AWQ-Hadamard, esquemas `H6`/`H4`/`S16`) y recuperacion de KV fuera de nucleo para contextos de hasta 1 millon de tokens.

El repositorio no contiene un unico checkpoint, sino varios paquetes de pesos complementarios: una base compartida de unos 9,84 GB (tabla Engram de 4 bits por capa, tokenizador Tiktoken BPE, `config.json`), un paquete de clase FP16 (`h6-awq`, ~27,20 GB a 6,25 bpw), un paquete turbo para una sola GPU de 16 GB (`z3-16gb`, ~15,98 GB), un nucleo cognitivo de 3,82 GB que se puede intercambiar sin redescargar expertos, un LoRA fuente de 447 MB y variantes "abliterated" derivadas de `SC117/Qwen4-35B-A3B-abliterated-UD-GGUF`. La relevancia actual reside en la propuesta de desacoplar almacenamiento de pesos, cuantizacion y circuitos de control para reducir requisitos de VRAM en un modelo MoE de 35B.

La informacion disponible procede integramente de la model card del autor y de los metadatos de Hugging Face; no se ha podido verificar de forma independiente ninguno de los resultados declarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) derivada de `Qwen4-35B-A3B`; la model card menciona tambien componentes `ssm_out` en las capas `L8-L33` y una tabla Engram de 4 bits por capa |
| Parametros totales | 35.000 millones (segun la denominacion `Qwen4-35B-A3B`) |
| Parametros activos | 3.000 millones (segun la denominacion `A3B`); la model card indica 256 expertos factuales y 6.656 expertos enrutados en las capas `L8-L33` |
| Longitud de contexto | 1 millon de tokens (recuperacion de KV fuera de nucleo, segun la model card) |
| Tipos de cuantizacion | 4 bits Per-Layer Engram (`ple_ngram_int4`), AWQ-Hadamard `H6` a 6,25 bpw, mixta global Zipf `H6`/`H4`/`S16`, `core_h4_awq` para perfiles de 2-4 GB |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tambien `hadamard_signs.bin`, `tiktoken.model` y `config.json` en `base/`) |

## Arquitectura y entrenamiento

La model card describe un modelo MoE de 35.000 millones de parametros totales con 3.000 millones activos, sobre el que se aplican varias tecnicas de compresion y de control. El almacenamiento se separa en una base compartida (`base/`, ~9,84 GB) con la tabla Engram de 4 bits por capa, el tokenizador Tiktoken BPE, la configuracion y los signos de Hadamard; y en paquetes de pesos geometricos (`h6-awq/` a 6,25 bpw y `z3-16gb/` con cuantizacion mixta `H6`/`H4`/`S16`). El autor declara que el paquete `h6-awq` obtiene una KLD de 0,04375 frente a 0,04794 de un `GGUF Q6_K` simulado de 48,9 GB, y que `z3-16gb` obtiene 0,11255 frente a 0,13057 de un `GGUF Q4_K_M` simulado de 37,3 GB.

El componente `ViewPort-Cognitive` es un LoRA de rango 32 (`r=32`) que, segun el autor, afecta solo al 0,22 % de los circuitos de control cognitivo y mantiene congelados y bit-identicos los 256 expertos factuales, la tabla Engram y `lm_head`. El paquete `cognitive-core/` (~3,82 GB) permite sustituir solo esos ficheros de nucleo sobre `z3-16gb/` o `h6-awq/` sin volver a descargar expertos. La codificacion Hadamard-6 se presenta con un SQNR medio de 31,80 dB (minimo 27,88 dB) y 32,42 dB para el paquete abliterated de 40 capas. Se mencionan ademas un motor de inferencia propio en Rust con CUDA sin cuBLAS y Metal 4, y una estructura de indexado `spherical-bvh` para la recuperacion de contexto. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento de multiples pasos, con dos modos declarados: `Standard` (pasada unica, `temp=0.0`) y `Max Effort` (verificacion extendida en tiempo de test con `Maj@8`, `SelfTest-Bo6` y `SelfAudit`).
- Razonamiento matematico y cientifico, segun los resultados declarados en AIME 24, AIME 25, GPQA-Diamond y BBH-Hard.
- Generacion de codigo, con resultados declarados en HumanEval completo.
- Uso de herramientas y funcionamiento como agente multi-turno, mediante los circuitos de control cognitivo del LoRA.
- Contexto largo de hasta 1 millon de tokens con recuperacion de KV fuera de nucleo.
- Ejecucion en multiples perfiles de VRAM (2 GB a 32 GB) y en Apple Silicon con Metal 4.
- Variantes "abliterated" derivadas de `SC117/Qwen4-35B-A3B-abliterated-UD-GGUF`, orientadas a eliminar rechazos del modelo.
- Capacidades multilingues: no disponible.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Analisis de documentos extensos: con 1 millon de tokens de contexto y recuperacion de KV fuera de nucleo, el modelo puede procesar contratos, expedientes o bases de codigo completas sin trocear el material, manteniendo coherencia entre secciones alejadas del texto.
- Asistente de programacion en local: el paquete `z3-16gb` cabe en una GPU de 16 GB y permite integrar generacion de codigo y uso de herramientas en un flujo de desarrollo sin coste de API, con la ventaja de que los datos no salen de la maquina.
- Razonamiento matematico y cientifico asistido: los modos `Standard` y `Max Effort` permiten elegir entre latencia baja y verificacion extendida, util para resolver problemas de competicion o validar derivaciones en un cuaderno de investigacion.
- Despliegue en equipos de sobremesa con poca VRAM: los perfiles de 2 a 4 GB, apoyados en `core_h4_awq.safetensors`, permiten ejecutar el modelo en portatiles o GPU de gama de entrada, adecuado para prototipado y pruebas de concepto.
- Ejecucion en Apple Silicon: el motor con Metal 4 declara 15,46 GB de VRAM y 86,2 tok/s en decodificacion, lo que hace viable usar el modelo en MacBook o Mac Studio para tareas de analisis y generacion de texto sin servidor dedicado.
- Agentes multi-turno con uso de herramientas: los circuitos cognitivos del LoRA estan orientados a adherencia estricta a restricciones y a uso de herramientas, lo que encaja en automatizaciones que encadenan llamadas a API y verifican resultados intermedios.
- Evaluacion comparativa de cuantizacion: el repositorio incluye registros JSON de benchmarks (`cognitive-benchmarks/`) y varios paquetes con distintos esquemas de bits, lo que permite a un investigador medir el impacto de la cuantizacion sobre la calidad en su propio hardware.

## Benchmarks y rendimiento

Los datos siguientes son los declarados por el autor en la model card; no se han verificado de forma independiente.

| Benchmark | Resultado declarado | Notas |
|---|---|---|
| AIME 24 | 93,3 % | `ViewPort-Cognitive`, modo `Max Effort` |
| AIME 25 | 90,0 % | `ViewPort-Cognitive`, modo `Max Effort` |
| GPQA-Diamond | 81,8 % | `ViewPort-Cognitive`, modo `Max Effort` |
| BBH-Hard | 100 % | `ViewPort-Cognitive`, modo `Max Effort` |
| HumanEval (completo) | 146/164 (89,02 %) | Paquete `h6-awq` |
| ARC-Challenge (completo) | 1.110/1.168 (95,03 %) | Paquete `h6-awq` |
| ARC-Challenge (completo) | 1.104/1.168 (94,52 %) | Paquete `z3-16gb` |
| KLD vs `GGUF Q6_K` simulado | 0,04375 vs 0,04794 | `h6-awq`, 10,5 GB mas pequeno |
| KLD vs `GGUF Q4_K_M` simulado | 0,11255 vs 0,13057 | `z3-16gb`, mejora del 13,8 % |
| Decodificacion en Apple Silicon Metal 4 | 86,2 tok/s | 15,46 GB de VRAM, carga en 2,53 s |
| Decodificacion en una GPU de 16 GB | 123,1 tok/s | 14,07 GiB de VRAM real; prefill 210,1 tok/s |

La model card incluye una comparacion grafica frente a `Claude Opus 5` y `Claude Opus 5.5`, pero no se aportan cifras itemizadas y equivalentes de esos modelos en la informacion disponible, por lo que no se reproduce dicha comparacion.

## Requisitos de hardware

- VRAM estimada: desde 2 GB (perfil minimo con `core_h4_awq`) hasta 32 GB (perfil `32gb-dual`); el paquete `z3-16gb` ocupa 14,07 GiB en ejecucion y el paquete `h6-awq` esta pensado para perfiles de hasta 32 GB.
- GPU recomendadas: el autor cita perfiles de 2, 4, 8, 16 y 32 GB de VRAM; no se especifican modelos concretos como A100, H100 o RTX 4090 en la informacion disponible.
- Compatibilidad con GPU de consumo: si, segun el autor, en tarjetas desde 2 GB de VRAM y en Apple Silicon con Metal 4 (15,46 GB de VRAM en ejecucion).
- Opciones de despliegue: motor propio en Rust con backend CUDA sin cuBLAS y backend Metal 4 (`github.com/ahmedelhagar/viewportlm`). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput declarados: 123,1 tok/s de decodificacion y 210,1 tok/s de prefill en una GPU de 16 GB con `z3-16gb`; 86,2 tok/s en Apple Silicon Metal 4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ViewPort-LM (`Qwen4-35B-A3B` + `ViewPort-Cognitive`) | 35B totales / 3B activos | 1M tokens | 93,3 % AIME 24, 89,02 % HumanEval (`h6-awq`) | Apache 2.0 | Hugging Face, repo de 106,5 GB |
| `Qwen4-35B-A3B` base | 35B totales / 3B activos | no disponible | no disponible en la informacion | no disponible | referenciado como base |
| `SC117/Qwen4-35B-A3B-abliterated-UD-GGUF` | 35B totales / 3B activos | no disponible | no disponible en la informacion | no disponible | Hugging Face (GGUF) |
| `Claude Opus 5` / `Claude Opus 5.5` | no disponible | no disponible | comparacion grafica sin cifras itemizadas | propietaria | API de Anthropic |

La comparativa con `Claude Opus 5` y `Claude Opus 5.5` aparece en la model card como grafico, sin cifras equivalentes ni detalle de las condiciones de evaluacion en la informacion disponible.

## Limitaciones y advertencias

- Los resultados de benchmarks, las cifras de SQNR y las comparaciones de KLD provienen unicamente del autor y no se han verificado de forma independiente.
- El repositorio tiene 0 descargas y 2 likes en el momento de la consulta, lo que indica una adopcion practicamente nula y ausencia de validacion por parte de la comunidad.
- El tamano del repositorio (106,5 GB) es elevado y obliga a descargar selectivamente los paquetes necesarios.
- La model card no detalla la composicion del dataset de entrenamiento ni si se aplicaron tecnicas de alineacion como RLHF o DPO, lo que dificulta evaluar sesgos y riesgo de alucinacion.
- No se especifican los idiomas soportados; el comportamiento fuera del ingles es desconocido.
- El modo `Max Effort` emplea muestreo multiple y verificacion extendida, por lo que sus cifras no son comparables con las de una pasada unica (`Standard`).
- Las variantes "abliterated" eliminan mecanismos de rechazo del modelo base, lo que incrementa el riesgo de generar contenido inapropiado en produccion.
- La licencia Apache 2.0 permite uso comercial, pero la procedencia y las condiciones del modelo base `Qwen4-35B-A3B` no se detallan en la informacion disponible.
- El motor de inferencia es propio y reciente; no se documentan pruebas de estabilidad, soporte a largo plazo ni compatibilidad con ecosistemas estandar como vLLM o llama.cpp.

## Enlaces

- Hugging Face: https://huggingface.co/ahmedelhaggar/viewportlm
- Repositorio del motor de inferencia: https://github.com/ahmedelhagar/viewportlm
- Preprint tecnico (DOI): https://doi.org/10.5281/zenodo.24957956
- Registro en Zenodo: https://zenodo.org/records/24957956
- Modelo abliterated de referencia: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
