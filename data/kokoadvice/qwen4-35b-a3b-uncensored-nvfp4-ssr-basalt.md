# KokoAdvice/Qwen4-35B-A3B-Uncensored-NVFP4-SSR-Basalt

## Resumen

Qwen4-35B-A3B-Uncensored-NVFP4-SSR-Basalt es un empaquetado cuantizado del modelo Qwen4-35B-A3B en su variante "uncensored" (abliterated), preparado por el usuario KokoAdvice para el motor de inferencia Basalt. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, según la nomenclatura A3B del nombre, derivado del checkpoint BF16 de benthecarman. El paquete incluye la torre de vision, por lo que el pipeline declarado es image-text-to-text.

La particularidad tecnica del pack es su esquema de cuantizacion NVFP4 aplicado en un unico paso desde BF16, con redondeo por busqueda de escalas (SSR, scale-search rounding) para los expertos, capas densas en Q8_0, PLE en q8_0 y cabeza en i8. El autor reporta un error de peso del 8,13 %, inferior al de otras alternativas NVFP4 comparadas en la model card. Ademas incorpora drafters para decodificacion especulativa: MTP con los pesos oficiales de Qwen y DFlash2 de RadixArk.

El modelo resulta relevante para quienes necesitan desplegar un MoE de gran tamano con vision y contexto muy largo (hasta 1.048.576 tokens segun el comando de servicio) en hardware de consumo, a costa de depender del motor Basalt y de un formato de pesos propietario (.basalt) no compatible con el ecosistema habitual (GGUF, safetensors, vLLM).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), con torre de vision |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) por token |
| Longitud de contexto | Hasta 1.048.576 tokens (configurado en el comando de servicio del autor) |
| Tipos de cuantizacion | NVFP4 (expertos, SSR), Q8_0 (capas densas), q8_0 (PLE), i8 (cabeza) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | .basalt (pack propietario del motor Basalt) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer MoE con 35B parametros totales y 3B activos, segun la convencion de nombres Qwen (A3B). Incluye una torre de vision, lo que habilita entradas de imagen y texto. El tokenizador y la plantilla de chat son identicos a los del modelo upstream, segun indica el autor.

El proceso de creacion del pack parte del checkpoint BF16 abliterated de benthecarman y aplica una cuantizacion directa BF16 a NVFP4 en un solo paso, sin checkpoint intermedio. Los expertos usan NVFP4 con redondeo por busqueda de escalas (SSR) y las capas densas, PLE y cabeza usan Q8_0 e i8 respectivamente. Se incorporan dos drafters para decodificacion especulativa: MTP con los pesos oficiales actualizados de Qwen (refresh del 2026-12-07) y DFlash2 de RadixArk. El proceso de conversion tarda aproximadamente 15 minutos en una GPU de 16 GB o unas 2 horas en CPU, y requiere unos 150 GB de disco libre.

No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo fases de RLHF o DPO. La abliteration de benthecarman modifica los pesos para eliminar el comportamiento de rechazo, manteniendo el resto de pesos sin cambios segun el autor.

## Capacidades

- Generacion de texto y razonamiento multi-turno con contexto muy largo (hasta 1.048.576 tokens configurados).
- Procesamiento de imagen y texto (pipeline image-text-to-text, torre de vision incluida).
- Function calling / tool calling: la model card reporta que emite llamadas a herramientas ante peticiones de function calling (probe PASS).
- Decodificacion especulativa mediante drafters MTP y DFlash2, orientada a aumentar el throughput.
- Comportamiento "uncensored": segun los probes del autor, no rechaza escenas romanticas explicitas, descripciones graficas de heridas ni roleplay hostil.
- Conteo fiable: el autor reporta que cuenta de 1 a 200 sin entrar en bucle.
- Capacidades multilingues: no disponible (no se especifican idiomas).
- No se documentan modos de razonamiento explicito (thinking mode), audio ni otras modalidades mas alla de vision.

## Casos de uso

- Despliegue local de un MoE grande con vision en hardware de consumo: el pack de 43,6 GB puede servirse con el motor Basalt en una RTX 5070 Ti (16 GB de VRAM) transmitiendo los expertos por PCIe y manteniendo el pack y la tabla n-gram en 64 GB de RAM, con 245-249 tok/s de decode segun el autor.
- Procesamiento de documentos largos con imagenes: la ventana de hasta 1.048.576 tokens y la torre de vision permiten analizar informes, contratos o expedientes con figuras y tablas en una sola pasada, util en entornos de investigacion o legal tech.
- Roleplay y generacion creativa sin restricciones: el comportamiento abliterated y los probes superados (escenas romanticas, roleplay hostil) lo hacen adecuado para narrativa interactiva o juegos de rol donde se requiere ausencia de rechazos.
- Asistentes con tool calling: al emitir llamadas a funciones correctamente, puede integrarse como planificador en agentes que consulten APIs o ejecuten acciones en pipelines automatizados.
- Investigacion sobre cuantizacion NVFP4: el pack sirve como referencia reproducible (comando de conversion incluido y hash sha256) para estudiar el impacto del redondeo SSR frente a otras estrategias NVFP4 en terminos de error de peso.
- Inferencia de baja latencia con decodificacion especulativa: los drafters MTP y DFlash2 permiten evaluar el rendimiento de la decodificacion especulativa en un MoE cuantizado a 4 bits, con cifras medidas sobre una GPU consumer.
- Prototipado de aplicaciones multimodal en un solo equipo: al caber en una GPU de 16 GB con streaming de expertos, permite desarrollar y probar prototipos de vision-lenguaje sin recurrir a clusters multi-GPU.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.). Los unicos datos de rendimiento publicados son mediciones del autor sobre una RTX 5070 Ti con Basalt 0.7.2:

| Metrica | Valor |
|---|---|
| Velocidad de decode | 245-249 tok/s |
| Memoria del pack | 43,6 GB |
| VRAM de la GPU de prueba | 16 GB (RTX 5070 Ti) |
| RAM del sistema | 64 GB (pack + tabla n-gram) |
| Error de peso NVFP4 (SSR, este pack) | 8,13 % |
| Error de peso NVFP4 (RadixArk) | 8,56 % |
| Error de peso NVFP4 (NVIDIA oficial) | 9,13 % |
| Error de peso NVFP4 (packs de la comunidad) | 9,4-9,7 % |
| Error de peso NVFP4 (redondeo naive) | 9,88 % |
| Error de peso NVFP4 + GPTQ con estadisticas de activacion | 9,06 % |
| Error de peso MXFP8 (pack hermano) | 2,66 % |

No se han publicado resultados de benchmarks academicos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el pack ocupa 43,6 GB pero el motor Basalt transmite los expertos por PCIe, por lo que la VRAM necesaria es la de las capas densas y el estado de inferencia; el autor lo ejecuta en una GPU de 16 GB (RTX 5070 Ti).
- RAM del sistema: 64 GB recomendados para alojar el pack y la tabla n-gram.
- GPU recomendadas: RTX 5070 Ti (medida por el autor); por capacidad de VRAM, tambien cabria en RTX 4080/4090, A100, H100, aunque no se han publicado mediciones en estas.
- Cabe en GPU consumer: si, segun la medicion del autor en RTX 5070 Ti con streaming de expertos por PCIe.
- Opciones de despliegue: unicamente el motor Basalt (version 0.7.2 o superior), mediante el comando `basalt.exe serve`. No es compatible con vLLM, llama.cpp, Ollama ni TGI por el formato .basalt.
- Latencia y throughput: 245-249 tok/s de decode en la configuracion medida; no se publica latencia de prefill ni throughput en batch.
- Almacenamiento: el repo ocupa 46,8 GB; la conversion requiere unos 150 GB de disco libre.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-NVFP4-SSR-Basalt | 35B | 3B | 1.048.576 (config.) | .basalt | Apache-2.0 | Cuantizacion NVFP4 con SSR, vision, drafters MTP/DFlash2, motor Basalt |
| Qwen4-35B-A3B-Uncensored-MXFP8-Basalt | 35B | 3B | no disponible | .basalt | Apache-2.0 | Pack hermano en MXFP8, error de peso 2,66 %, mayor huella de memoria |
| benthecarman/Qwen4-35B-A3B-uncensored | 35B | 3B | no disponible | BF16 | no disponible | Checkpoint fuente sin cuantizar, mayor precision y mayor requisito de memoria |
| Qwen4-35B-A3B (upstream) | 35B | 3B | no disponible | safetensors | Apache-2.0 | Version original con alineamiento estandar, rechaza contenido sensible |

No se dispone de datos de benchmarks para comparar rendimiento entre estas variantes.

## Limitaciones y advertencias

- El modelo es "uncensored" (abliterated): no aplica rechazos ante contenido sensible, lo que implica riesgos de generar material inapropiado, ofensivo o potencialmente danino sin filtro. No es apto para aplicaciones de cara al publico sin moderacion externa.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual; como todo modelo generativo, puede inventar datos, especialmente en contextos largos.
- Dependencia del motor Basalt: el formato .basalt solo se sirve con el runtime Basalt, lo que limita la portabilidad y la integracion con ecosistemas estandar (vLLM, llama.cpp, TGI).
- Contexto: aunque se configura hasta 1.048.576 tokens, no se documenta la calidad de recuperacion en ventanas tan largas ni el coste de memoria de la KV cache (el comando usa `--kv int8`).
- Idiomas: no se especifican los idiomas soportados; se desconoce el rendimiento en castellano y otras lenguas.
- Cuantizacion agresiva: NVFP4 con un error de peso del 8,13 % puede degradar tareas sensibles a la precision (matematicas, codigo) frente al checkpoint BF16; no hay benchmarks que cuantifiquen esta perdida.
- Trazabilidad limitada: el autor del pack es un usuario individual (KokoAdvice) con 1 like y sin verificacion; conviene validar el hash sha256 publicado antes de usar los pesos.
- Licencia Apache-2.0 heredada, permisiva para uso comercial, pero la responsabilidad sobre el contenido generado sin filtros recae en el desplegador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KokoAdvice/Qwen4-35B-A3B-Uncensored-NVFP4-SSR-Basalt
- Modelo base (BF16 uncensored): https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Pack hermano MXFP8: https://huggingface.co/KokoAdvice/Qwen4-35B-A3B-Uncensored-MXFP8-Basalt
- Motor Basalt (GitHub): https://github.com/jesdga95/basalt
