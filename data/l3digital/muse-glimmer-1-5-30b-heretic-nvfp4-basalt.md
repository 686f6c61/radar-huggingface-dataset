# L3Digital/Muse-Glimmer-1.5-30B-Heretic-NVFP4-Basalt

## Resumen

Muse-Glimmer-1.5-30B-Heretic-NVFP4-Basalt es un empaquetado en formato `.basalt` (cuantizacion NVFP4) del modelo Muse-Glimmer-1.5-30B-Heretic de synthetic0x, a su vez una edicion "refusal-reduced" (uncensored/abliterated) del Muse Glimmer 1.5 30B de Meta. Lo publica L3Digital como pack independiente para el motor de inferencia Basalt, e incluye en un unico archivo de 19,3 GB los pesos de texto en NVFP4, la torre de vision de Meta y el drafter DFlash 2 de Meta para decodificacion especulativa.

El modelo es un transformer denso de 30.000 millones de parametros con 52 capas y soporte multimodal imagen-texto. Su configuracion declara una longitud de contexto de 1.048.576 tokens, con una prueba funcional documentada de 1.000.314 tokens de entrada. El pack esta pensado para GPUs NVIDIA Blackwell y requiere Basalt v0.10.0 o superior compilado con la familia `museglimmer`.

La relevancia de esta ficha radica en que documenta una conversion cuantizada de tercera parte con validacion extensa: fidelidad frente al padre BF16 (divergencia KL media de 0,0436), precision en tareas (99,0% en los primeros 200 problemas de test de GSM8K, 100% en HumanEval, 87,4% en GPQA Diamond), velocidad de decodificacion (280,9 ± 9,1 tokens/s con drafter a profundidad 0) y evaluacion de tool calling. Es un caso poco comun de pack cuantizado con trazabilidad de calidad publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, 52 capas, con torre de vision (image-text-to-text) |
| Parametros totales | 30B (modelo base denominado 30B; el pack no detalla el desglose exacto) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1.048.576 tokens en configuracion; maximo probado 1.000.314 tokens |
| Tipos de cuantizacion | NVFP4 (pesos de texto); torre de vision y drafter DFlash 2 en NVFP4 segun la model card |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (formato propio del motor Basalt), archivo unico de 19.307.681.320 bytes |

## Arquitectura y entrenamiento

La arquitectura es un transformer denso de 52 capas con torre de vision integrada, orientado a tareas de imagen-texto (`image-text-to-text`). El modelo original es Muse Glimmer 1.5 30B de Meta; sobre el, synthetic0x aplico una edicion de reduccion de rechazos ("heretic"/abliterated) que, segun su model card, modifica exactamente 104 matrices de texto del modelo BF16 de Meta: `self_attn.o_proj` y `mlp.down_proj` en cada una de las 52 capas, dejando el resto de tensores y metadatos sin cambios. L3Digital verifico esa edicion comparando tensor a tensor y byte a byte frente al release BF16 de Meta.

El pack de L3Digital no reaplica la edicion: parte del modelo ya editado y realiza dos operaciones. Primero redondea el stack de texto a NVFP4; despues lo empaqueta en el formato propietario de Basalt. Ademas incluye el drafter DFlash 2 de Meta en NVFP4, lo que permite decodificacion especulativa sin un segundo archivo. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO, porque la informacion proporcionada no los detalla.

## Capacidades

- Generacion de texto y razonamiento en modalidad texto.
- Capacidad de vision verificada solo funcionalmente, con imagenes sinteticas; el video no ha sido probado.
- Tool calling: una llamada por respuesta en Basalt v0.10.0.
- Decodificacion especulativa activada por defecto mediante el drafter DFlash 2 incluido en el pack.
- Contexto muy largo: hasta 1.048.576 tokens en configuracion, con prueba funcional de 1.000.314 tokens de entrada.
- Modo "uncensored"/abliterated: reduccion deliberada de rechazos respecto al modelo original de Meta.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos: con 1.048.576 tokens de contexto, el modelo puede ingerir libros completos, expedientes o bases de codigo y responder preguntas sobre ellos en una sola pasada, sin troceado ni recuperacion externa.
- Revision de codigo en pipelines de integracion continua: el 100% en HumanEval y el soporte de tool calling permiten integrarlo como revisor automatizado de pull requests, invocando herramientas para consultar el repositorio o ejecutar linters.
- Razonamiento matematico asistido: el 99,0% en los primeros 200 problemas de test de GSM8K lo hace adecuado para tutoria o resolucion de problemas aritmeticos de varios pasos en productos educativos.
- Preguntas y respuestas de dominio cientifico: el 87,4% en GPQA Diamond lo posiciona para asistentes de investigacion en fisica, quimica y biologia a nivel de posgrado, siempre con verificacion humana.
- Procesamiento de imagenes con texto asociado: la torre de vision permite extraer informacion de capturas, formularios o diagramas y combinarla con el contexto textual; la validacion es solo funcional, por lo que requiere pruebas propias antes de produccion.
- Generacion de contenido sin filtros de rechazo: la edicion abliterated resulta util en entornos de investigacion sobre seguridad, red teaming o generacion creativa donde los rechazos del modelo base interfieren con la evaluacion.
- Despliegue de baja latencia en GPU Blackwell: con 280,9 tokens/s de decodificacion y 18,0 GiB de VRAM para el pack, es viable como servicio interactivo en una RTX PRO 6000 Blackwell.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| GSM8K (primeros 200 problemas de test) | 99,0% (198/200) | Medido en Basalt v0.10.0 |
| HumanEval | 100% (164/164) | Medido en Basalt v0.10.0 |
| GPQA Diamond | 87,4% | Resultado en `.eval_results/gpqa_diamond.yaml` |
| Tool calling (tool-eval-bench) | 90,0 de media | Una llamada por respuesta en Basalt v0.10.0 |
| Divergencia KL media frente al padre BF16 | 0,0436 | Menor es mas cercano; el pack MXFP8 obtiene 0,0072 |
| Velocidad de decodificacion (drafter a profundidad 0) | 280,9 ± 9,1 tokens/s | El pack MXFP8 obtiene 172,4 ± 19,2 tokens/s |
| Memoria GPU tras carga (contexto 1.048.576, cache FP16) | 18,0 GiB GPU + 2,9 GiB RAM del motor | Medido en una RTX PRO 6000 Blackwell de 96 GB; no medido a contexto completo |

Validacion funcional: 13 comprobaciones superadas, 2 fallidas y 1 sin confirmar. La fidelidad frente al padre BF16 supero sus limites declarados.

## Requisitos de hardware

- GPU NVIDIA Blackwell obligatoria (el formato NVFP4 no se ejecuta en generaciones anteriores).
- Memoria medida: 18,0 GiB de VRAM y 2,9 GiB de RAM del motor tras la carga, con contexto de 1.048.576 y cache FP16, en una RTX PRO 6000 Blackwell de 96 GB. Es lo que uso la ejecucion de referencia, no un minimo garantizado; no se midio a contexto completo.
- Tamano de descarga: 19,3 GB en un unico archivo `.basalt`.
- Motor de inferencia: Basalt v0.10.0 o posterior compilado con la familia `museglimmer`. No se mencionan soporte en vLLM, llama.cpp, Ollama ni TGI.
- Throughput estimado: 280,9 ± 9,1 tokens/s de decodificacion con el drafter a profundidad 0.
- No cabe en GPUs de consumo habituales por el requisito de arquitectura Blackwell y por el consumo de memoria del contexto largo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Heretic NVFP4 (este pack) | 30B denso | 1.048.576 | GSM8K 99,0%, HumanEval 100%, GPQA Diamond 87,4% | Apache 2.0 | Pack `.basalt`, 19,3 GB, requiere Basalt v0.10.0+ |
| Muse-Glimmer-1.5-30B-Heretic MXFP8 (mismo autor) | 30B denso | 1.048.576 | GSM8K 198/200, HumanEval 164/164, GPQA Diamond 84,3%, tool calling 90,7 | Apache 2.0 | Pack `.basalt`, 32,4 GB, requiere Basalt compilado con PR #3752 |
| Muse-Glimmer-1.5-30B-Heretic (BF16, synthetic0x) | 30B denso | 1.048.576 | Padre de referencia de ambos packs | Apache 2.0 | Disponible en Hugging Face |
| Muse Glimmer 1.5 30B (Meta, original) | 30B denso | No disponible | Modelo base sin edicion de rechazos | No disponible en la informacion | Release BF16 de Meta |

La diferencia clave entre los dos packs de L3Digital es el compromiso velocidad-fidelidad: NVFP4 es mas rapido (280,9 frente a 172,4 tokens/s) y ocupa menos VRAM (18,0 frente a 30,3 GiB), mientras que MXFP8 se acerca mas a los pesos BF16 (KL 0,0072 frente a 0,0436). En tareas, ambos resuelven 198 de 200 problemas de GSM8K y los 164 de HumanEval, y sus diferencias en tool calling y GPQA Diamond caen dentro de la variacion entre ejecuciones segun la model card.

## Limitaciones y advertencias

- La edicion "heretic"/abliterated reduce deliberadamente los rechazos; el modelo puede producir contenido que el Muse Glimmer original rechazaria. Requiere politicas de moderacion propias en produccion.
- La vision solo se ha verificado funcionalmente con imagenes sinteticas; el video no se ha probado. No se recomienda uso visual en produccion sin evaluacion propia.
- Tool calling limitado a una llamada por respuesta en Basalt v0.10.0.
- Requiere GPU NVIDIA Blackwell y una version concreta del motor Basalt; no hay soporte documentado en otros motores.
- La memoria de 18,0 GiB se midio con contexto de 1.048.576 pero no a contexto completo; el consumo real a maxima longitud no esta caracterizado.
- Dos comprobaciones funcionales fallaron y una quedo sin confirmar en la validacion del pack.
- La divergencia KL de 0,0436 frente al BF16 indica una deriva de distribucion mayor que la del pack MXFP8; para tareas sensibles a la fidelidad al modelo original conviene evaluar el pack MXFP8.
- No hay datos de idiomas soportados ni de sesgos conocidos en la informacion disponible.
- La licencia Apache 2.0 cubre el pack, pero el autor declara que la conversion es independiente y no esta avalada por Meta, synthetic0x ni el autor de Basalt; existen archivos `LICENSE` y `USAGE_POLICY.md` en el repositorio que conviene revisar antes de uso comercial.
- Riesgo de alucinacion no cuantificado en la informacion proporcionada.

## Enlaces

- Pack en Hugging Face: https://huggingface.co/L3Digital/Muse-Glimmer-1.5-30B-Heretic-NVFP4-Basalt
- Modelo base (synthetic0x): https://huggingface.co/synthetic0x/Muse-Glimmer-1.5-30B-Heretic
- Pack MXFP8 del mismo autor: https://huggingface.co/L3Digital/Muse-Glimmer-1.5-30B-Heretic-MXFP8-Basalt
- Coleccion de packs Basalt de L3Digital: https://huggingface.co/collections/L3Digital/l3digital-basalt-model-packs-6b26c418c84a04a63bc61e29
- Motor Basalt: https://github.com/jesdga95/basalt
- Perfil del conversor: https://huggingface.co/L3Digital
