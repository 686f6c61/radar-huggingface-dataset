# Lottolabs/Qwen4-35B-A3B-TT-Mixed-BFP4-BFP8-P150-tt-model

## Resumen

Este repositorio no contiene un modelo entrenado, sino un paquete de despliegue (`tt-model`) publicado por Lottolabs para ejecutar Qwen/Qwen4-35B-A3B sobre un acelerador Tenstorrent Blackhole P150. El autor lo etiqueta explicitamente como *work in progress* y *placeholder*: los artefactos empaquetados, la referencia de imagen de contenedor y los benchmarks verificados se publicaran cuando finalice la cuantizacion con pesos reales y la validacion de calidad y velocidad en P150. Por tanto, no hay pesos descargables ni resultados medidos en la informacion disponible.

El modelo subyacente es Qwen4-35B-A3B, desarrollado por el equipo Qwen de Alibaba Cloud bajo licencia Apache-2.0. Por la nomenclatura (35B totales, A3B activos) se trata de una arquitectura de mezcla de expertos con aproximadamente 3 mil millones de parametros activos por token, pensada para inference eficiente con calidad cercana a modelos densos de mayor tamano.

La relevancia de este paquete es de infraestructura: propone una ruta de ejecucion de un MoE de 35B sobre hardware no-GPU (Blackhole P150 con 32 GB) mediante cuantizacion mixta BFP4/BFP8, kernels nativos y decodificacion especulativa. Es material de interes para equipos que evaluan alternativas a NVIDIA en serving de LLM, no para quienes buscan un checkpoint listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (heredada de Qwen/Qwen4-35B-A3B); paquete de despliegue para Tenstorrent Blackhole P150 |
| Parametros totales | 35B (segun nomenclatura del modelo base; no verificado en la informacion disponible) |
| Parametros activos | ~3B (segun nomenclatura A3B del modelo base; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta BFP4/BFP8 (planificada; pesos reales aun no publicados) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `tt-model` (bundle para `tt-cli`); no hay safetensors ni GGUF publicados en este repositorio |
| Hardware objetivo | 1x Tenstorrent Blackhole P150, 32 GB |
| Runtime | vLLM con API compatible OpenAI, via plugin `tt-cli` |
| Estado | Work in progress / placeholder (creado 2026-12-04) |

## Arquitectura y entrenamiento

La model card no documenta el entrenamiento del modelo base: no se indica numero de tokens, composicion del dataset ni si hubo RLHF o DPO. Lo unico deducible es la topologia MoE implicita en el nombre (35B totales, 3B activos).

Lo que si se detalla es la arquitectura de ejecucion planificada en P150: kernels nativos fusionados de sigmoid GDN en L1, Hyper-Connections trazadas sobre 110 nucleos, una tabla N-gram PLE en BF16 mapeada desde RAM de host mediante mmap (descrita como sin perdida), un indexador disperso QSA y decodificacion especulativa MTP-1. La cuantizacion mixta BFP4/BFP8 sugiere precision reducida en la mayoria de matrices y mayor precision en capas sensibles, aunque el reparto exacto no se especifica. Ninguno de estos componentes cuenta con verificacion publicada de calidad o velocidad.

## Capacidades

- Generacion de texto: es la unica capacidad declarada (`pipeline_tag: text-generation`).
- Razonamiento y codigo: previsiblemente heredadas del modelo base Qwen4-35B-A3B, pero no confirmadas en la informacion disponible.
- Tool calling / function calling: no disponible.
- Agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (el campo de idiomas esta vacio).
- Capacidades especiales (vision, audio, modo thinking): no disponible.
- Serving via API compatible con OpenAI a traves de vLLM y `tt-cli`, una vez publicado el artefacto.

## Casos de uso

- Evaluacion de hardware alternativo: probar un MoE de 35B en una unica Blackhole P150 de 32 GB para medir si la cuantizacion BFP4/BFP8 preserva calidad frente a BF16 en tareas de generacion.
- Serving interno con API OpenAI: desplegar vLLM sobre `tt-cli` para exponer el modelo a aplicaciones existentes sin cambiar el cliente HTTP, una vez este disponible el bundle.
- Investigacion en decodificacion especulativa: analizar el impacto de MTP-1 en latencia y tasa de aceptacion sobre aceleradores Tenstorrent.
- Estudio de cuantizacion mixta: comparar el esquema BFP4/BFP8 con FP8 o INT4 en terminos de perplejidad y calidad de generacion en el mismo modelo base.
- Prototipado de pipelines de texto por lotes: generacion de resumenes o clasificacion sobre corpus internos, aprovechando el coste por token potencialmente menor del hardware no-GPU.
- Banco de pruebas de portabilidad: validar la madurez del stack `tt-cli` y del plugin vLLM antes de comprometer una migracion de infraestructura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los benchmarks verificados en P150 se publicaran junto con los artefactos definitivos.

## Requisitos de hardware

- VRAM/acelerador: una Tenstorrent Blackhole P150 con 32 GB de memoria, segun la model card.
- GPU NVIDIA: no aplica; el paquete esta orientado a hardware Tenstorrent. Para el modelo base en GPU se requeriria hardware muy superior a una RTX 4090 en BF16, aunque no hay datos publicados que permitan cifrarlo.
- Consumer GPU: no disponible para este paquete.
- Despliegue: vLLM con API compatible OpenAI, orquestado mediante `tt-cli` y el plugin correspondiente.
- Latencia y throughput: no disponibles; pendientes de la verificacion anunciada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B | ~3B | no disponible | Apache-2.0 | Publicado por Qwen |
| Este paquete (Lottolabs, P150) | 35B | ~3B | no disponible | Apache-2.0 | Placeholder, sin pesos |
| Alternativas MoE de ~30-40B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparado en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio es un placeholder: no contiene pesos, contenedor ni resultados verificados. No es utilizable en produccion hoy.
- No es una release oficial de Qwen ni de Tenstorrent; es un paquete comunitario de Lottolabs sin aval de los autores del modelo base.
- La cuantizacion mixta BFP4/BFP8 puede degradar calidad respecto a BF16; el grado de degradacion no esta medido.
- Sin datos de idiomas ni de contexto: no se puede garantizar cobertura multilingue ni ventanas largas.
- Riesgo de alucinacion y sesgos del modelo base: no documentados en esta ficha por ausencia de informacion.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base y de los componentes del runtime por separado.
- Dependencia de un stack joven (`tt-cli`, plugin vLLM para Tenstorrent): riesgo de incompatibilidades y de soporte limitado.

## Enlaces

- Repositorio del paquete: https://huggingface.co/Lottolabs/Qwen4-35B-A3B-TT-Mixed-BFP4-BFP8-P150-tt-model
- Pesos y runtime asociados: https://huggingface.co/Lottolabs/Qwen4-35B-A3B-TT-Mixed-BFP4-BFP8-P150
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
