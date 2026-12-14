# Changlang1/DeepSeek-V4.1-Flash-rad-mix

## Resumen

DeepSeek-V4.1-Flash-rad-mix es una ficha de trabajo (placeholder) publicada por el usuario Changlang1 en Hugging Face para alojar futuras builds cuantizadas de tipo "expert-mix" del modelo base DeepSeek-V4.1-Flash-1214. El repositorio no contiene archivos ni pesos en el momento de la consulta: la model card describe unicamente la especificacion prevista para dos variantes cuantizadas en bits mixtos, orientadas a un tamano de plano de expertos de aproximadamente 120 GiB y 155 GiB respectivamente.

La propuesta tecnica contempla dos builds: `bits1to2-120` con expertos en mezcla 1-bit/2-bit (media ~1,9 bits por experto, ~120 GiB) y `bits2to3-155` con expertos en mezcla 2-bit/3-bit (media ~2,46 bits, ~155 GiB). El criterio de asignacion de bits por experto se basa en un "water-fill" sobre trafico real registrado por el motor de inferencia (`/stats`), no en un reparto uniforme ni en busqueda por tensor. Las tablas Engram no se cuantizan y se distribuyen como archivo compartido independiente.

Es relevante ahora porque documenta un enfoque poco comun de cuantizacion selectiva por experto para un modelo MoE de gran tamano (543,6B parametros enrutados), aunque la ficha no debe considerarse un modelo operativo hasta que existan pesos publicados y mediciones reales de KLD/PPL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (expert-mix cuantizado del base DeepSeek-V4.1-Flash-1214); detalles finos no disponibles |
| Parametros totales | no disponible (se mencionan 543,6B parametros enrutados en expertos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mezcla 1/2-bit (~1,9 bits medios, build `bits1to2-120`) y mezcla 2/3-bit (~2,46 bits medios, build `bits2to3-155`) |
| Idiomas soportados | no disponible |
| Licencia | no disponible en el repo; el modelo base se cita como MIT |
| Formato de pesos | no disponible (se menciona un contenedor tipo GGUF-equivalente para las tablas Engram) |

## Arquitectura y entrenamiento

La informacion disponible describe unicamente el esquema de cuantizacion previsto, no la arquitectura interna del modelo base. El modelo base citado es `deepseek-ai/DeepSeek-V4.1-Flash-1214` bajo licencia MIT, con 543,6B parametros enrutados en expertos. La propuesta cuantiza exclusivamente el plano de expertos, con formula `plane = 63,1 GiB × mean expert bits`, y deja fuera del ratio la cabeza, el trunk, el experto compartido y "the f32 odds", que constituyen un bloque fijo de unos 14 GiB por build.

La asignacion de bits a cada experto se realiza mediante un reparto "water-fill" guiado por el trafico real observado por el motor de serving (`/stats`), en lugar de una cuantizacion uniforme por capa o una busqueda por tensor. Las tablas Engram no se cuantizan y se sirven como archivo compartido separado (`engram.gguf`-equivalente) referenciado por ambas builds. No se proporcionan datos de entrenamiento, dataset, RLHF/DPO ni innovaciones de decodificacion.

## Capacidades

- No hay informacion sobre capacidades del modelo en la documentacion disponible.
- No se confirma soporte de tool calling, function calling ni agentes.
- No se confirma soporte multilingue.
- No se confirman modos especiales (thinking, vision, audio).
- Se asume, por herencia del modelo base DeepSeek-V4.1-Flash-1214, generacion de texto y razonamiento, pero la model card no lo detalla.

## Casos de uso

- Evaluacion de estrategias de cuantizacion selectiva por experto: investigadores de compresion de MoE pueden usar las builds previstas para comparar reparto uniforme frente a reparto guiado por trafico real, midiendo KLD y PPL antes y despues de la cuantizacion.
- Despliegue de modelos MoE de gran tamano en memoria limitada: las builds de ~120 GiB y ~155 GiB apuntan a servidores con 1-2 GPU de 80 GB o nodos con memoria agregada, donde una cuantizacion de 1-3 bits por experto es la unica forma de mantener el modelo en memoria.
- Serving con motor que expone metricas `/stats`: el propio diseno depende de capturas de trafico del motor para asignar bits, por lo que el caso natural es integrarlo en pipelines de serving que ya recogen esas estadisticas.
- Ajuste fino de mezclas de bits por carga de trabajo: equipos que quieran priorizar precision en los expertos mas activos pueden reutilizar la metodologia water-fill descrita para generar variantes propias.
- Investigacion sobre cuantizacion de tablas Engram: al mantener esas tablas sin cuantizar y en archivo compartido, la build sirve para estudiar el impacto de cuantizar solo el plano de expertos.
- Comparativa de formatos de contenedor: el autor menciona formato de contenedor y manejo del drafter como pendientes, por lo que la build puede servir como banco de pruebas para evaluar contenedores GGUF-equivalentes en modelos MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las tablas de KLD/PPL estan pendientes ("TBD at first boot") y que no hay pesos publicados.

## Requisitos de hardware

- VRAM estimada para inferencia: ~120 GiB (build `bits1to2-120`) y ~155 GiB (build `bits2to3-155`), segun el propio contrato de tamano de la model card, mas ~14 GiB fijos de cabeza, trunk, experto compartido y "f32 odds".
- GPU recomendadas: no disponible en la informacion; por el tamano, encaja en nodos multi-GPU de 80 GB (A100/H100) o en configuraciones con memoria agregada.
- Cabe en consumer GPU: no; 120-155 GiB exceden cualquier GPU de consumo individual.
- Opciones de despliegue: no disponibles; la model card menciona un motor de serving con endpoint `/stats` y un formato tipo GGUF para las tablas Engram, pero no confirma vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-rad-mix (esta ficha) | 543,6B enrutados (base) | no disponible | no disponible (base MIT) | Placeholder, sin pesos |
| DeepSeek-V4.1-Flash-1214 (base) | 543,6B enrutados | no disponible | MIT | Publicado por deepseek-ai |
| Otras builds cuantizadas de DeepSeek-V4.1-Flash | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento para establecer comparativas cuantitativas. La unica comparacion posible es estructural: esta ficha describe builds cuantizadas del base DeepSeek-V4.1-Flash-1214, con un enfoque de reparto de bits por experto guiado por trafico que no se ha verificado contra alternativas.

## Limitaciones y advertencias

- El repositorio es un placeholder: no existen pesos, archivos ni pipeline publicados, por lo que no es utilizable en produccion.
- La licencia del repo no esta declarada; solo se cita MIT para el modelo base, lo que no garantiza que las builds derivadas hereden esa licencia.
- No hay mediciones de calidad (KLD, PPL) ni benchmarks; el impacto de la cuantizacion 1-3 bits sobre el rendimiento es desconocido.
- El metodo de asignacion de bits depende de trafico real registrado por el motor de serving, lo que introduce sesgo hacia las cargas de trabajo observadas durante la captura.
- El formato de contenedor y el manejo del drafter estan sin definir ("TBD").
- No se detallan sesgos, riesgo de alucinacion ni limitaciones idiomaticas del modelo base en la informacion disponible.
- La fecha de creacion del repo (2026-12-14) y la denominacion del modelo base deben tratarse con cautela hasta verificacion.

## Enlaces

- Hugging Face: https://huggingface.co/Changlang1/DeepSeek-V4.1-Flash-rad-mix
- Modelo base citado: `deepseek-ai/DeepSeek-V4.1-Flash-1214` (sin URL directa en la informacion proporcionada)
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la busqueda web.
