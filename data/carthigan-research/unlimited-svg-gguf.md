# carthigan-research/Unlimited-SVG-GGUF

## Resumen

Unlimited-SVG-GGUF es una distribucion cuantizada en formato GGUF del modelo ERNIE Unlimited SVG de Baidu (`baidu/Unlimited-SVG`), un modelo vision-lenguaje especializado en convertir imagenes raster en graficos vectoriales SVG. El empaquetado lo firma Carthigan Research, que reutiliza la cuantizacion `Q4_K_M` con importance matrix y el parche de proyector para `llama.cpp` producidos originalmente por Xylolabs. El objetivo es permitir la inferencia local del modelo en hardware de consumo mediante `llama.cpp`, sin depender de GPUs de datacenter ni de frameworks de servido pesados.

El modelo subyacente es un decoder MoE de tipo ERNIE con aproximadamente 3,34 mil millones de parametros totales y unos 0,5 mil millones activos por token, lo que explica que el fichero cuantizado a 4 bits ocupe solo 1,95 GB. Se complementa con un proyector visual BF16 de 868 MB que trabaja a resoluciones de 2048x2048, pensado para preservar detalle fino en la vectorizacion. La licencia MIT del modelo original se mantiene en esta distribucion.

Su relevancia actual radica en que la conversion imagen-a-SVG de calidad suele requerir pipelines especializados (trazado, segmentacion, ajuste de curvas) o modelos propietarios; este paquete ofrece una via abierta y ejecutable en local para generar SVG directamente desde una imagen, con contexto de 32.768 tokens, suficiente para salidas vectoriales largas y complejas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder MoE (familia ERNIE) con proyector visual |
| Parametros totales | 2.934.734.080 (~3,34B) |
| Parametros activos | ~0,5B (segun model card) |
| Longitud de contexto | 32.768 tokens (valor usado en el quickstart con `-c 32768`) |
| Tipos de cuantizacion | Q4_K_M con importance matrix (imatrix); proyector en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (`Unlimited-SVG-Q4_K_M.gguf`, `mmproj-Unlimited-SVG-BF16.gguf`) |

## Arquitectura y entrenamiento

El modelo base es un decoder MoE de la familia ERNIE con unos 3,34B parametros totales y aproximadamente 0,5B activos, acoplado a un proyector visual que opera a 2048x2048 pixeles. La tarea es image-text-to-text: la imagen preprocesada se proyecta al espacio del decoder y este genera directamente el codigo SVG como texto. El prompt de generacion en el quickstart es `SVG:` con temperatura 0, lo que indica un modo determinista orientado a producir marcado reproducible.

Esta distribucion concreta no aporta informacion sobre el dataset de entrenamiento, el numero de tokens vistos, ni si hubo RLHF o DPO; esos datos corresponden a la model card original de `baidu/Unlimited-SVG`, no incluida en la informacion disponible. La innovacion practica del paquete es doble: la cuantizacion `Q4_K_M` con importance matrix, que reduce el decoder a 1,95 GB manteniendo calidad, y un parche de 14 KB que habilita el proyector `unlimitedsvg` en `llama.cpp` (fijado al commit `ce94c097bc2e6d8023728ce9f85de8247264d8b7`). El pipeline exige un preprocesado especifico de la imagen (aplanado de alfa sobre blanco y padding gris a 2048x2048) mediante `prep.py`, y recomienda `--flash-attn off`.

## Capacidades

- Conversion imagen-a-SVG: genera codigo SVG a partir de una imagen raster de entrada.
- Vision-lenguaje: el proyector visual integra la imagen en el contexto del decoder de texto.
- Generacion de texto largo: con 32.768 tokens de contexto y `-n 30000` en el ejemplo, admite salidas vectoriales extensas.
- Generacion determinista: el quickstart usa temperatura 0, adecuado para tareas de conversion reproducible.
- Inferencia local en `llama.cpp` mediante `llama-mtmd-cli`.
- Plantilla de chat compatible con `deepseek-ocr` en el ejemplo de uso.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking, audio u otras modalidades: no disponibles.

## Casos de uso

- Vectorizacion de logotipos y marcas: introducir un PNG o JPG de un logotipo y obtener un SVG editable, aprovechando el proyector a 2048x2048 para conservar curvas y bordes finos.
- Conversion de iconografia para interfaces: procesar lotes de iconos raster y generar SVG escalables para sistemas de diseno, con la ventaja de ejecutarse en local sin enviar assets a servicios externos.
- Digitalizacion de planos y esquemas tecnicos: convertir diagramas escaneados en SVG manipulables para documentacion tecnica, apoyandose en el contexto de 32.768 tokens para figuras complejas.
- Preparacion de material para impresion y corte: generar trazados vectoriales a partir de ilustraciones raster para flujos de vinilo, laser o serigrafia, donde el SVG es el formato de entrada requerido.
- Automatizacion de pipelines de diseno: integrar `llama-mtmd-cli` en scripts de CI o procesamiento por lotes que conviertan carpetas de imagenes a SVG de forma desatendida, gracias al modo determinista con temperatura 0.
- Prototipado en estaciones de trabajo sin GPU dedicada: al ocupar 1,95 GB el decoder cuantizado, es viable en equipos con RAM suficiente y CPU, o en GPUs de consumo modestas, para equipos que no pueden asumir un servicio en la nube.
- Investigacion sobre vectorizacion neuronal: servir como referencia reproducible y abierta (MIT) para comparar enfoques de image-to-SVG frente a tecnicas clasicas de trazado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el decoder Q4_K_M ocupa 1,95 GB y el proyector BF16 868 MB, por lo que el peso conjunto ronda los 2,8 GB; a ello hay que sumar la cache KV para 32.768 tokens de contexto, que puede ser considerable y conviene monitorizar.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, cualquier GPU con 8 GB o mas de VRAM deberia poder alojar los pesos, aunque no hay datos oficiales de compatibilidad.
- Cabe en GPU de consumo: si, en principio, dado el tamano de los pesos; se recomienda validar con la configuracion concreta.
- Opciones de despliegue: `llama.cpp` con `llama-mtmd-cli` (unica via documentada en este paquete). Para pesos BF16 completos, el autor remite a `carthigan-research/Unlimited-SVG` con `transformers` o `vLLM`.
- Requisitos de software: clonar `llama.cpp` en el commit `ce94c097bc2e6d8023728ce9f85de8247264d8b7`, aplicar `llama.cpp-unlimited-svg.patch` y compilar el target `llama-mtmd-cli`.
- Preprocesado obligatorio: ejecutar `prep.py` sobre la imagen (aplanado de alfa sobre blanco y padding gris a 2048x2048) antes de la inferencia.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / despliegue | Licencia | Notas |
|---|---|---|---|---|---|
| Unlimited-SVG-GGUF (este) | ~3,34B totales / ~0,5B activos (MoE) | 32.768 tokens | GGUF, `llama.cpp` con parche | MIT | Cuantizado Q4_K_M, proyector 2048x2048 |
| baidu/Unlimited-SVG (base) | ~3,34B totales / ~0,5B activos (MoE) | no disponible | Pesos originales (transformers) | MIT | Modelo de referencia sin cuantizar |
| carthigan-research/Unlimited-SVG | ~3,34B totales | no disponible | BF16, `transformers` / `vLLM` | MIT | Version completa en BF16 del mismo autor |
| Xylolabs/Unlimited-SVG-GGUF | ~3,34B totales | no disponible | GGUF, `llama.cpp` con parche | MIT | Origen de la cuantizacion y el parche reutilizados |

No se dispone de datos de benchmarks que permitan comparar rendimiento entre estas variantes.

## Limitaciones y advertencias

- El paquete depende de un commit concreto de `llama.cpp` y de un parche manual; actualizaciones del repositorio pueden romper la compilacion o el proyector.
- El preprocesado con `prep.py` es obligatorio; omitir el aplanado de alfa o el padding a 2048x2048 puede degradar la calidad del SVG generado.
- El quickstart desactiva Flash Attention (`--flash-attn off`); no hay informacion sobre el comportamiento con Flash Attention activado.
- La cuantizacion a 4 bits puede introducir perdida de fidelidad en geometrias muy detalladas respecto a los pesos BF16; para produccion critica conviene evaluar la version BF16.
- No hay datos publicados de benchmarks, sesgos, tasas de alucinacion ni comportamiento multilingue en la informacion disponible.
- Riesgo de salida SVG mal formada o con elementos no deseados: al ser un modelo generativo, la salida debe validarse y sanearse antes de su uso en produccion.
- La licencia MIT permite uso comercial, pero se debe conservar la atribucion a Baidu (modelo original) y a Xylolabs (cuantizacion y parche), tal como indica la model card.
- El contexto de 32.768 tokens, aunque amplio, limita la complejidad de las imagenes y del SVG resultante; imagenes muy densas pueden truncar la salida.
- El modelo es de nicho (image-to-SVG); no debe esperarse un rendimiento generalista en texto, codigo o razonamiento fuera de esa tarea.

## Enlaces

- Repositorio GGUF: https://huggingface.co/carthigan-research/Unlimited-SVG-GGUF
- Modelo base original: https://huggingface.co/baidu/Unlimited-SVG
- Version BF16 del mismo autor: https://huggingface.co/carthigan-research/Unlimited-SVG
- Cuantizacion y parche originales: https://huggingface.co/Xylolabs/Unlimited-SVG-GGUF
- `llama.cpp`: https://github.com/ggml-org/llama.cpp
- Carthigan Research: https://carthigan.com/research
