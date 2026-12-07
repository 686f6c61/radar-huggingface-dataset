# CanadaApollo6/Inkling-2-Small-M3TiS-v2

## Resumen

Inkling-2-Small es un modelo multimodal de tipo mixture-of-experts (MoE) desarrollado por Thinking Machines Lab. Con 594.000 millones de parametros totales y aproximadamente 15.400 millones de parametros activos por token, se distribuye en 48 capas con 384 expertos enrutados por capa y enrutamiento top-8. Incorpora un drafter especulativo DSpark de 5 capas y una torre de vision denominada Perception-Encoder, lo que le permite procesar entradas de imagen y texto.

La ficha que nos ocupa, CanadaApollo6/Inkling-2-Small-M3TiS-v2, no es un modelo nuevo entrenado desde cero, sino un paquete de despliegue preempaquetado para el motor M3TiS. Reagrupa los tensores cuantizados EXL3 de Mia-AiLab (2,35 bits por peso de media) en un contenedor de expertos enrutados (`experts.m3tis`) verificado byte a byte, de modo que el motor evita reconstruir el pack localmente en el primer arranque y ahorra unos 160 GiB de disco. Los pesos densos, embeddings, cabeza de salida y vision se mantienen en BF16/FP32.

Su relevancia practica es que hace viable ejecutar un MoE multimodal de 594.000 millones de parametros en una sola GPU de consumo (RTX 3090 con 24 GiB de VRAM) combinando streaming de expertos desde VRAM, RAM del sistema y NVMe. El repositorio ocupa 190,5 GB y esta publicado bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal con drafter especulativo DSpark y torre de vision Perception-Encoder |
| Parametros totales | 594.000 millones (7.364.505.600 tensores reportados en safetensors del repo) |
| Parametros activos | ~15.400 millones por token (top-8 de 384 expertos por capa, 48 capas) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 2,35 bpw (3/3/3 bpw en capa 0, 2/2/3 bpw en capas 1-47, codebook MCG); drafter DSpark en Q4; pesos densos en BF16/FP32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (4 shards densos + `mtp.safetensors`) y pack propietario `experts.m3tis` (M3TISPK2) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal con 48 capas y 384 expertos enrutados por capa con enrutamiento top-8, lo que da lugar a unos 15.400 millones de parametros activos sobre un total de 594.000 millones. Incluye componentes especificos como SConv, AttnRes y routers, ademas de una torre de vision `Inkling2VisionModel` que habilita la entrada image-text-to-text. Incorpora un drafter especulativo DSpark de 5 capas empaquetado en `mtp.safetensors`, que acelera la decodificacion mediante generacion especulativa.

Sobre el entrenamiento no se dispone de informacion en la documentacion proporcionada: no se detallan el volumen de tokens, la composicion del dataset ni si hubo fases de RLHF o DPO. La contribucion tecnica de esta ficha concreta es el empaquetado: todos los tensores cuantizados EXL3 de Mia-AiLab (revision `af689c6`) se reagrupan en `experts.m3tis` byte a byte, mientras el resto de tensores conserva dtype, forma y bytes originales. El motor M3TiS aplica streaming de expertos con `O_DIRECT` e `io_uring` entre VRAM, RAM fijada y NVMe, junto con una cache de KV en niveles WHT-Q4.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante la torre de vision Perception-Encoder con streaming bajo demanda.
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base, sin benchmarks publicados en esta ficha.
- Decodificacion especulativa integrada mediante el drafter DSpark de 5 capas.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: la model card no menciona etiquetas think.

## Casos de uso

- Despliegue local de un MoE multimodal de gran escala en una sola RTX 3090: el paquete M3TiS permite arrancar el modelo con 24 GiB de VRAM, 64 GiB de RAM y NVMe, sin necesidad de reconstruir el pack de expertos en el primer lanzamiento.
- Servicio de API local para prototipado: `metis run inkling-2-small` levanta un servidor en `http://127.0.0.1:8080`, adecuado para integrar el modelo en herramientas de desarrollo y pruebas de concepto.
- Experimentacion con cuantizacion extrema: util para investigadores que quieran evaluar el impacto de EXL3 a 2,35 bpw sobre un MoE de 594.000 millones de parametros frente a los pesos originales.
- Asistentes multimodales de escritorio: la combinacion de entrada de imagen y texto con streaming de vision permite construir asistentes que analizan capturas o documentos sin cargar la torre de vision de forma permanente en VRAM.
- Investigacion en decodificacion especulativa: el drafter DSpark de 5 capas en Q4 permite medir ganancias de throughput en un entorno de un solo usuario.
- Evaluacion de infraestructura de streaming: el uso de `O_DIRECT` e `io_uring` con cache de expertos en dos slabs sirve como banco de pruebas para tecnicas de offloading de modelos MoE.
- Chat conversacional local con contexto de imagen: util para demostraciones y validacion de la plantilla de chat incluida (`chat_template.jinja`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: 24 GiB en el escenario de referencia (RTX 3090), con cache de 1.778 slots de expertos en VRAM y 2.810 a 3.225 slots en RAM fijada; el drafter DSpark Q4 ocupa 997,8 MiB de VRAM; la vision consume 0 MiB en reposo.
- RAM del sistema: 64 GiB (DDR5 en la configuracion recomendada).
- Almacenamiento: 178 GiB en NVMe para el bundle; el repositorio completo ocupa 190,5 GB.
- GPU recomendadas: RTX 3090 como objetivo declarado; no se documentan otras GPU (A100, H100, RTX 4090) en la informacion disponible.
- Cabe en GPU de consumo: si, en RTX 3090 mediante streaming de expertos desde NVMe y RAM.
- Opciones de despliegue: motor M3TiS (`metis pull`, `metis run`) sobre Linux; no se documentan vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Cuantizacion | Licencia | Despliegue |
|---|---|---|---|---|---|
| Inkling-2-Small-M3TiS-v2 | 594B / ~15,4B | no disponible | EXL3 2,35 bpw | Apache 2.0 | M3TiS, RTX 3090 |
| thinkingmachines/Inkling-2-Small (base) | 594B / ~15,4B | no disponible | BF16/FP32 original | Apache 2.0 | Requiere hardware de datacenter |
| Mia-AiLab/Inkling-2-Small-EXL3-2.35bpw | 594B / ~15,4B | no disponible | EXL3 2,35 bpw | Apache 2.0 | Requiere empaquetado previo |
| Otros MoE de escala similar | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La ficha no documenta sesgos conocidos del modelo base ni evaluaciones de seguridad.
- Riesgo de alucinacion inherente a los modelos generativos; no se aportan datos de evaluacion de fidelidad.
- La cuantizacion EXL3 a 2,35 bpw puede degradar la calidad respecto al modelo base en BF16; no se publican comparativas de calidad.
- El paquete esta disenado exclusivamente para el motor M3TiS en Linux; no es directamente utilizable en otros runtimes sin conversion.
- El rendimiento depende criticamente del almacenamiento NVMe y de la RAM disponible; con menos de 64 GiB de RAM o discos lentos el streaming de expertos puede degradarse.
- No se especifican los idiomas soportados, por lo que el comportamiento multilingue es incierto.
- Aunque la licencia es Apache 2.0, el modelo base remite a la politica de uso aceptable de Thinking Machines Lab, que conviene revisar antes de un uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria documentada.
- El dato de parametros totales de safetensors (7.364.505.600) no coincide con los 594.000 millones declarados en la model card, probablemente porque el pack de expertos no se indexa como safetensors; conviene tenerlo en cuenta al planificar el almacenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/CanadaApollo6/Inkling-2-Small-M3TiS-v2
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Small
- Cuantizacion EXL3: https://huggingface.co/Mia-AiLab/Inkling-2-Small-EXL3-2.35bpw/tree/af689c6ae659e5a93220bd9a8e7d18a0e3656acf
- Motor M3TiS: https://github.com/CanadaApollo6/M3TiS
- Politica de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy/
