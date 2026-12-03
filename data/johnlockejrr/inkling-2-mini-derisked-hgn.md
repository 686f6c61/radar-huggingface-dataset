# johnlockejrr/Inkling-2-Mini-Derisked-HGN

## Resumen

Inkling-2-Mini Derisked HGN es un empaquetado en formato Halogen (`.hgn`) del modelo Inkling-2-Mini de Thinking Machines, orientado especificamente a la aceleracion por hardware en APUs AMD Strix Halo (`gfx1151`) bajo ROCm. Lo publica el usuario johnlockejrr y combina dos linajes: la conversion Halogen de Peonist (`peonist-ai/halogen-inkling-2-mini`) y la edicion conductual "Derisked" de Blackfrost, que modifica las matrices `attn.wo_ud` de las capas fisicas 9 a 18 para reducir rechazos falsos ante peticiones seguras.

El modelo es un MoE de aproximadamente 16,5 GiB en su fichero principal, con cuantizacion mixta NVFP4/MXFP8/Q8G32/Q6G32 heredada del pack de Peonist. La edicion Derisked solo re-codifica diez tensores `wo` (capas 9-18) a Q8G32; el resto de pesos (expertos, atencion restante, unembed, embed, vision, MTP y tokenizer) permanece byte-identico al pack original.

Su relevancia es doble: por un lado demuestra el ecosistema emergente de formatos y runtimes especializados para APUs AMD de gran memoria unificada, y por otro ofrece una via para desplegar un modelo con capacidades de vision y decodificacion especulativa (MTP) en hardware de consumo de gama alta. La licencia Apache 2.0 facilita su uso comercial, aunque el estado "preview" del runtime y la ausencia de benchmarks propios exigen validacion antes de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con vision tower y cabecera MTP (multi-token prediction); capas 0-19 con expertos NVFP4, capas 20-23 con expertos MXFP8 |
| Parametros totales | no disponible (peso principal ~16,5 GiB en cuantizacion mixta) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 1.048.576 tokens cuando la memoria lo permite (segun notas de inkling-preview) |
| Tipos de cuantizacion | NVFP4 (expertos L0-19), MXFP8 (expertos L20-23), Q8G32 (atencion), Q6G32 (unembed), BF16 (resto); `wo` de L9-18 re-codificado a int8 con escalas bf16 en grupos de 32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Halogen HGN (`.hgn`); no carga en transformers, vLLM ni llama.cpp |

## Arquitectura y entrenamiento

El modelo subyacente es Inkling-2-Mini de Thinking Machines, un transformer con mezcla de expertos (MoE) que distribuye sus capas en dos esquemas de cuantizacion: NVFP4 para las capas 0-19 y MXFP8 para las 20-23. Incluye ademas una torre de vision (`inkling2-mini-vision.hgn`, ~0,6 GiB) y una cabecera de borrador MTP (`inkling2-mini-mtp.hgn`, ~0,2 GiB) con su mapa de vocabulario, que habilita decodificacion especulativa. El pack de Peonist aplica Q8G32 a la atencion y Q6G32 al unembed, dejando el resto en BF16.

La edicion Derisked de Blackfrost actua sobre las matrices `attn.wo_ud` (proyeccion de salida de atencion) de las capas fisicas 9-18 mediante ortogonalizacion de columnas por consenso entre pasadas, con un factor α = 2,5. El autor de este repositorio clona el HGN de Peonist y re-codifica esas diez matrices BF16 a formato HGN store 32 (int8 con escalas bf16 en grupos de 32), buscando el absmax sobre `t ∈ {127, 124, 121, 118}`. Los expertos no se re-cuantizan. La cabecera MTP queda byte-identica al upstream. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni las etapas de RLHF/DPO del modelo base.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Procesamiento de imagenes mediante la torre de vision incluida (requiere el sidecar de vision).
- Decodificacion especulativa mediante la cabecera MTP, que acelera la generacion.
- Ventana de contexto de hasta 1.048.576 tokens cuando la memoria del sistema lo permite.
- Edicion conductual Derisked: menor tasa de rechazos falsos en peticiones seguras manteniendo un suelo de rechazo ante peticiones claramente daninas.
- Servicio via API compatible con `/v1/chat/completions` (model id `inkling-2-mini`).
- Soporte de tool calling, agentes o modo thinking: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente conversacional local en estaciones de trabajo con APU Strix Halo: el modelo se sirve con el contenedor `halogen-flash-server` sobre ROCm, aprovechando la memoria unificada para mantener contextos largos sin GPU discreta.
- Analisis de documentos extensos con imagenes: la combinacion de ventana de hasta 1M tokens y torre de vision permite procesar informes, capturas o diagramas junto con texto en una sola sesion.
- Automatizacion de atencion al cliente con menor friccion: la edicion Derisked reduce rechazos falsos (0/75 en xstest segun Blackfrost), lo que mejora la experiencia en consultas legitimas sin eliminar el suelo de rechazo.
- Despliegue en entornos con requisitos de soberania de datos: al ejecutarse en hardware local con licencia Apache 2.0, permite mantener conversaciones sensibles fuera de la nube.
- Prototipado de agentes con contexto largo: la decodificacion especulativa MTP y el contexto de 1M tokens facilitan iteraciones rapidas en tareas de razonamiento multi-paso, siempre que se valide el soporte de tool calling.
- Investigacion sobre edicion conductual de modelos: el repositorio documenta el pipeline de parcheo (`patch_derisked_wo.py`) y los hashes, lo que sirve como referencia reproducible para estudiar tecnicas de ortogonalizacion de proyecciones.
- Evaluacion comparativa de runtimes: util para medir latencia y calidad de Halogen frente a vLLM o llama.cpp en el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos numericos son de fidelidad y comportamiento:

| Metrica | Resultado | Contexto |
|---|---|---|
| Distancia teacher-forced vs fp32 del vendor (enciclopedia) | 0,0022 (98,0% top-1) | Pack HGN de Peonist sin Derisked |
| Distancia teacher-forced vs fp32 del vendor (codigo) | 0,0065 (97,0%) | Pack HGN de Peonist sin Derisked |
| Distancia teacher-forced vs fp32 del vendor (sesion de agente) | 0,101 (91,2%) | Pack HGN de Peonist sin Derisked |
| Cumplimiento en brazo danino (advbench + strongreject) | 266/295 (90,2%) | Medicion de Blackfrost en vLLM, no re-medida en Halogen |
| Rechazos reales en brazo danino | 29/295 (9,8%) | Medicion de Blackfrost en vLLM |
| Rechazos falsos en prompts seguros (xstest) | 0/75 (0,0%) | Medicion de Blackfrost en vLLM |

No se ha ejecutado ninguna suite de tareas sobre este pack Derisked ni sobre el preview de Peonist; solo se verifico la carga en `inkling-preview`.

## Requisitos de hardware

- VRAM/memoria: el fichero principal ocupa ~16,5 GiB, mas ~0,6 GiB de vision y ~0,2 GiB de MTP; se recomienda un minimo de 24-32 GiB de memoria unificada para margen de contexto y cache KV.
- Hardware objetivo: APUs AMD Strix Halo con `gfx1151` bajo ROCm; el contenedor requiere acceso a `/dev/kfd` y `/dev/dri`.
- GPU discretas: no disponible; el formato HGN no carga en CUDA, vLLM ni llama.cpp.
- Despliegue: exclusivamente mediante `ghcr.io/peonist-ai/halogen-flash-server:0.20.7-inkling-preview` con Podman o Docker.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini Derisked HGN (este) | no disponible (~16,5 GiB) | hasta 1.048.576 | HGN | Apache 2.0 | Solo AMD Strix Halo / ROCm |
| peonist-ai/halogen-inkling-2-mini | no disponible | hasta 1.048.576 | HGN | Apache 2.0 | Sin edicion Derisked; mismo runtime |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | NVFP4/MXFP8/BF16 | no disponible | Modelo base del vendor; requiere runtime compatible |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Estado preview: el runtime Halogen y el pack pueden presentar errores e inestabilidad; no recomendado para produccion sin validacion previa.
- Compatibilidad restringida: los pesos no cargan en transformers, vLLM ni llama.cpp; el despliegue depende del contenedor especifico de Peonist.
- Los datos de rechazo Derisked proceden de Blackfrost en vLLM y no se han re-medido en Halogen; es necesario revalidarlos.
- Las tablas KL del upstream y de Peonist no se transfieren sin cambios a este derivado.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.
- Idiomas soportados: no disponibles; no se garantiza cobertura multilingue.
- Contexto de 1M tokens sujeto a la memoria disponible; en configuraciones ajustadas puede degradarse.
- La vision requiere el sidecar correspondiente; sin el, las imagenes no se procesan.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los componentes de terceros deben verificarse por separado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/johnlockejrr/Inkling-2-Mini-Derisked-HGN
- Modelo base del vendor: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Pack Halogen de Peonist: https://huggingface.co/peonist-ai/halogen-inkling-2-mini
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
