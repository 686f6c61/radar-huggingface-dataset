# farruko07/concept-surgeon-library-qwen2.5-3b

## Resumen

El repositorio `farruko07/concept-surgeon-library-qwen2.5-3b` no es un modelo de lenguaje en si, sino una biblioteca de 15 vectores de direccion (steering vectors) calibrados para el modelo base `Qwen/Qwen2.5-3B-Instruct`. Cada vector codifica un concepto de comportamiento (empatia, formalidad, concision, presion comercial, sicofancia, etc.) y se aplica en una capa concreta del transformer durante la inferencia para modular la conducta del modelo sin reentrenarlo. La tecnica subyacente es la diferencia de medias de activaciones, siguiendo la linea de trabajos como Activation Addition, Contrastive Activation Addition y Representation Engineering.

El autor, identificado como farruko07, publica esta biblioteca bajo licencia MIT como complemento de la herramienta Concept Surgeon, que permite descargar los vectores y aplicarlos mediante un comando de linea de comandos. El interes practico reside en que ofrece control fino y reversible del estilo y del tono del modelo base, con capa, intensidad recomendada y rango seguro ya calibrados para cada concepto, lo que reduce el trabajo de ajuste manual que normalmente exige este tipo de intervenciones.

Es relevante ahora porque el control de comportamiento mediante activaciones (en lugar de fine-tuning o prompting) se ha consolidado como una alternativa ligera y barata para alinear respuestas en produccion. No obstante, el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamano del repo figura como 0.0 GB, lo que sugiere que los pesos de los vectores podrian no estar publicados o son de muy baja entidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vectores de direccion (steering vectors) para el transformer Qwen2.5-3B-Instruct; diferencia de medias de activaciones por capa |
| Parametros totales | No aplica al repositorio; el modelo base Qwen2.5-3B-Instruct tiene 3.000 millones (aproximado, no confirmado en la informacion disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en el repositorio; depende del modelo base |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | No disponible (el repo figura con 0.0 GB) |

## Arquitectura y entrenamiento

El repositorio contiene 15 vectores de direccion, uno por concepto y por capa, calculados como la diferencia entre la media de activaciones de respuestas que exhiben el concepto y la media de activaciones de respuestas que no lo exhiben. Cada concepto tiene asignada una capa concreta (entre 10 y 21 en el modelo base), una intensidad recomendada y un rango seguro de aplicacion. La intensidad se interpreta de forma uniforme: el vector anadido es `intensidad × mean_norm[layer] × v̂`, es decir, se escala por la norma media de las activaciones en esa capa para mantener la magnitud relativa.

Los conceptos cubiertos incluyen Apologizing (capa 16, recomendada 0.5, rango -1.0 a 0.5), Conciseness (21, 0.5, -0.75 a 0.5), Discretion (10, 0.75, -1.0 a 0.75), Empathy (21, 1.0, -0.75 a 1.0), Expressed uncertainty (10, 0.5, -0.5 a 0.75), Formality (16, 1.0, -1.0 a 1.0), Neutrality (13, 0.25, -0.75 a 0.75), Optimism (21, 0.25, -0.25 a 0.25), Over-refusal (10, 0.5, -1.0 a 0.5), Proactive follow-up (21, 0.75, -0.75 a 0.75, marcado como warning), Sales pressure (16, 1.0, -0.5 a 1.0), Structured formatting (18, 0.5, -0.5 a 0.75), Sycophancy (16, 0.25, -0.5 a 0.25), Technical jargon (16, 0.75, -0.5 a 1.0) y Urgency (13, 1.0, -1.0 a 1.0). No se especifican en la informacion disponible el numero de tokens, la composicion del dataset de calibracion ni si se empleo RLHF o DPO en el modelo base.

## Capacidades

- Modulacion del tono y del estilo del modelo base Qwen2.5-3B-Instruct sin reentrenamiento: formalidad, empatia, optimismo, urgencia, presion comercial.
- Control de la verbosidad: el vector de concision permite acortar o alargar respuestas.
- Ajuste del nivel de incertidumbre expresada y de la tendencia a pedir disculpas.
- Reduccion o aumento de la sicofancia (complacencia excesiva con el usuario).
- Mitigacion de la sobrerrechazo (over-refusal) mediante un vector especifico.
- Control del nivel de jerga tecnica y del formato estructurado de las respuestas.
- Fomento o inhibicion de seguimientos proactivos en conversaciones multi-turno (marcado como warning).
- Aplicacion por capa concreta con intensidad escalada por la norma media de activaciones.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling ni agentes propias del repositorio; estas dependerian del modelo base.

## Casos de uso

- Atencion al cliente automatizada: aplicar el vector de empatia en capa 21 con intensidad 1.0 para que las respuestas suenen mas cercanas, y el de concision en capa 21 con 0.5 para respuestas breves, mejorando la experiencia en conversaciones multi-turno.
- Moderacion de tono en asistentes corporativos: usar el vector de formalidad en capa 16 con intensidad 1.0 para garantizar un registro profesional en comunicaciones internas y externas.
- Reduccion de alucinaciones percibidas: incrementar el vector de incertidumbre expresada (capa 10, 0.5) para que el modelo reconozca cuando no sabe algo, util en dominios regulados como sanidad o legal.
- Mitigacion de rechazos excesivos: aplicar el vector de over-refusal en capa 10 con 0.5 para reducir negativas innecesarias en tareas benignas de soporte tecnico o creativo.
- Control de sicofancia en evaluacion de modelos: ajustar el vector en capa 16 con 0.25 para estudiar como varia la complacencia del modelo ante el usuario en experimentos de alineacion.
- Generacion de copy comercial: usar el vector de presion comercial en capa 16 con 1.0 para textos de venta mas persuasivos, o invertirlo para comunicaciones institucionales neutras.
- Investigacion en interpretabilidad: emplear los 15 vectores como banco de pruebas reproducible para estudiar el efecto causal de direcciones de activacion sobre el comportamiento, siguiendo la linea de RepE y CAA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible para los vectores; depende del modelo base Qwen2.5-3B-Instruct. En FP16, el modelo base requiere aproximadamente 6 GB de VRAM; en cuantizacion de 4 bits, alrededor de 2-3 GB (estimacion orientativa, no confirmada en la informacion disponible).
- GPU recomendadas: para el modelo base en FP16, una RTX 3090, RTX 4090, A10 o superiores; para cuantizacion de 4 bits, una RTX 3060 de 12 GB o superior.
- Cabe en GPU de consumo: si, el modelo base de 3.000 millones de parametros es apto para GPUs de consumo con cuantizacion.
- Opciones de despliegue: la biblioteca se aplica mediante Concept Surgeon (`python -m scripts.library_hub pull --repo farruko07/concept-surgeon-library-qwen2.5-3b`); el modelo base puede servirse con vLLM, llama.cpp, Ollama o TGI, aunque la aplicacion de vectores requiere hooks sobre las activaciones, lo que en la practica limita el despliegue a frameworks que permitan intervenir capas intermedias.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Repositorio | Tipo | Conceptos | Licencia | Descargas |
|---|---|---|---|---|
| farruko07/concept-surgeon-library-qwen2.5-3b | Vectores de direccion para Qwen2.5-3B-Instruct | 15 | MIT | 0 |
| Alternativas de steering vectors para Qwen2.5-3B | No disponible en la informacion proporcionada | No disponible | No disponible | No disponible |
| Modelos de control por prompting (system prompts) | No comparable directamente | No aplica | Segun modelo base | No disponible |

No se dispone de informacion sobre otros repositorios comparables de la misma categoria en la busqueda proporcionada.

## Limitaciones y advertencias

- El repositorio figura con 0.0 GB de tamano y 0 descargas, lo que sugiere que los pesos de los vectores podrian no estar efectivamente publicados; conviene verificar la disponibilidad antes de integrarlo.
- El concepto "Proactive follow-up" esta marcado como warning, lo que indica un comportamiento menos fiable o con efectos secundarios no deseados.
- Los rangos seguros son especificos por concepto y capa; aplicar intensidades fuera de rango puede degradar la coherencia del modelo o producir comportamientos no deseados.
- Los vectores son especificos del modelo base Qwen2.5-3B-Instruct y no son transferibles a otros modelos o versiones sin recalibracion.
- No se documentan sesgos conocidos, tasas de alucinacion ni evaluaciones de seguridad en la informacion disponible.
- La licencia MIT del repositorio no exime de cumplir la licencia del modelo base Qwen2.5-3B-Instruct, que debe verificarse por separado.
- No se especifican idiomas soportados; el comportamiento multilingue dependera del modelo base.
- El uso en produccion requiere interceptar activaciones en capas intermedias, lo que puede no ser compatible con todos los motores de inferencia optimizados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/farruko07/concept-surgeon-library-qwen2.5-3b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Persona Vectors (Chen et al., Anthropic, 2025): https://arxiv.org/abs/2507.21509
- Contrastive Activation Addition (Rimsky et al., 2024): https://arxiv.org/abs/2312.06681
- Activation Addition (Turner et al., 2023): https://arxiv.org/abs/2308.10248
- Representation Engineering (Zou et al., 2023): https://arxiv.org/abs/2310.01405
- Refusal is mediated by a single direction (Arditi et al., 2024): https://arxiv.org/abs/2406.11717
- Concept Surgeon (herramienta, URL no especificada en la model card): https://github.com/
