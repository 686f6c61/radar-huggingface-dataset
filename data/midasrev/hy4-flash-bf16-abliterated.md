# MidasRev/Hy4-flash-BF16-abliterated

## Resumen

Hy4-flash-BF16-abliterated es una variante modificada del modelo tencent/Hy4-flash, publicada por el usuario MidasRev. Se trata de un modelo de arquitectura MoE (mezcla de expertos) de gran tamano, con 220.251.201.958 parametros totales segun los pesos en safetensors, distribuido en formato BF16 puro con un repositorio de 453,9 GB. La modificacion aplicada es una tecnica de "abliteration" o "dealign" denominada DeAlign 3-Pathway Rank-2 SVD v3.1, que actua quirurgicamente sobre determinadas matrices de atencion, routing y expertos compartidos para eliminar comportamientos de rechazo.

El modelo base, tencent/Hy4-flash, no dispone de informacion publica detallada en la documentacion proporcionada, por lo que muchos de sus parametros tecnicos (contexto, idiomas, licencia) figuran como no disponibles. La relevancia de esta variante radica en su enfoque de modificacion selectiva: el autor afirma haber preservado intactos los embeddings, la capa engram, las capas 0 a 11 y 37 a 41, y los 114 shards de expertos, aplicando la intervencion unicamente en las capas 12 a 36 mediante tres vias (atencion, routing de expertos y experto compartido).

La ficha se elabora a partir exclusivamente de los metadatos de Hugging Face y de la model card del autor, sin datos adicionales de benchmarks, arquitectura detallada ni documentacion oficial del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) con capa engram; detalles completos no disponibles |
| Parametros totales | 220.251.201.958 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (version principal); NVFP4 disponible en variante separada |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo base tencent/Hy4-flash emplea una arquitectura de mezcla de expertos (MoE), segun se deduce de la nomenclatura de sus componentes: matrices `mlp.routed_expert_up_proj` con 512 expertos y `mlp.shared_experts.down_proj`, ademas de una `engram_layer` y capas de atencion con `self_attn.o_proj`. El numero total de parametros asciende a aproximadamente 220.250 millones. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La modificacion introducida por MidasRev, DeAlign 3-Pathway Rank-2 SVD v3.1, aplica una ortogonalizacion selectiva sobre 25 matrices en cada una de tres vias, todas ellas en las capas 12 a 36: la proyeccion de salida de atencion (`self_attn.o_proj`), la proyeccion de routing de expertos (`mlp.routed_expert_up_proj`, con 512 expertos) y la proyeccion descendente del experto compartido (`mlp.shared_experts.down_proj`). Los hiperparametros declarados son `alpha=0.95`, `clip_sigma=3.8`, `bell_edge_ratio=0.50`, con compensacion Sandwich-Norm y preservacion de norma. El autor afirma que los embeddings, la capa engram, las capas 0 a 11 y 37 a 41, y los 114 shards de expertos permanecen intactos.

## Capacidades

- Generacion de texto y razonamiento: capacidades heredadas del modelo base tencent/Hy4-flash, sin documentacion detallada disponible.
- Codigo: la model card menciona coherencia en codigo ("100% French/code coherence") como metrica de validacion tras la modificacion.
- Multilingue: se menciona coherencia en frances como criterio de evaluacion, pero no se detalla el conjunto completo de idiomas soportados.
- Comportamiento sin rechazos: la modificacion "abliterated" busca eliminar respuestas de rechazo; el autor reporta "0/3 refusals" en pruebas con Manual PE Mapper, Inline Hook y NTDLL EAT.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el efecto de la ortogonalizacion selectiva de matrices de atencion y routing sobre el comportamiento de rechazo, comparando con el modelo base sin modificar.
- Evaluacion de tecnicas de abliteration: sirve como referencia para validar la metodologia DeAlign 3-Pathway Rank-2 SVD v3.1 frente a otros enfoques de eliminacion de rechazos.
- Experimentacion con modelos MoE de gran escala: con 220.000 millones de parametros, permite estudiar el comportamiento de routing de 512 expertos en tareas de generacion.
- Generacion de codigo en entornos controlados: la model card reporta coherencia en codigo, por lo que puede emplearse en tareas de generacion y revision de codigo donde no se requieran garantias de seguridad estrictas.
- Analisis de robustez multilingue: la validacion en frances sugiere utilidad para probar la coherencia del modelo en idiomas distintos del ingles.
- Despliegue en infraestructura de alta capacidad: la variante NVFP4 (150 GiB) permite experimentar con cuantizacion de baja precision en hardware con memoria limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta metricas cualitativas de validacion tras la modificacion: "0% typos", "100% French/code coherence" y "0/3 refusals" en tres pruebas concretas (Manual PE Mapper, Inline Hook, NTDLL EAT), sin detallar la metodologia de medicion.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 440 GB solo para pesos (220.250 millones de parametros x 2 bytes), mas overhead de activaciones y cache KV; el repositorio ocupa 453,9 GB.
- GPU recomendadas: se requiere un conjunto multi-GPU de clase数据中心; por ejemplo, 6 x H100 de 80 GB o 8 x A100 de 80 GB para BF16. No cabe en una sola GPU comercial.
- Consumer GPU: no cabe en ninguna GPU de consumo (RTX 4090, 3090, etc.) en BF16. La variante NVFP4 de 150 GiB tampoco cabe en una unica GPU de consumo.
- Opciones de despliegue: vLLM, TGI o llama.cpp con soporte para el formato safetensors y la arquitectura MoE del modelo base; no se confirma compatibilidad explicita con Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MidasRev/Hy4-flash-BF16-abliterated | 220.251.201.958 | no disponible | no disponible | safetensors BF16 | Variante abliterated de tencent/Hy4-flash |
| tencent/Hy4-flash | no disponible | no disponible | no disponible | no disponible | Modelo base sin modificar |
| MidasRev/Hy4-flash-NVFP4-abliterated | no disponible | no disponible | no disponible | NVFP4 (150 GiB) | Misma modificacion en cuantizacion NVFP4 |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- La licencia no esta especificada, lo que impide determinar si se permite uso comercial. Es imprescindible verificar la licencia del modelo base tencent/Hy4-flash antes de cualquier despliegue productivo.
- La modificacion "abliterated" elimina deliberadamente comportamientos de rechazo, lo que incrementa el riesgo de generar contenido danino, sesgado o inapropiado sin salvaguardas.
- No hay informacion sobre sesgos conocidos, tasas de alucinacion ni evaluaciones de seguridad independientes.
- La model card incluye afirmaciones de validacion (0% typos, 100% coherencia, 0/3 rechazos) sin metodologia reproducible ni tamano de muestra especificado; deben tratarse con cautela.
- El modelo requiere infraestructura multi-GPU de alta gama, lo que limita su uso a organizaciones con recursos considerables.
- No se dispone de informacion sobre la longitud de contexto, los idiomas soportados ni las capacidades de tool calling, lo que dificulta planificar su integracion en pipelines de produccion.
- Al ser una modificacion no oficial del modelo base, no cuenta con el respaldo del desarrollador original (Tencent).

## Enlaces

- [MidasRev/Hy4-flash-BF16-abliterated en Hugging Face](https://huggingface.co/MidasRev/Hy4-flash-BF16-abliterated)
- [MidasRev/Hy4-flash-NVFP4-abliterated en Hugging Face](https://huggingface.co/MidasRev/Hy4-flash-NVFP4-abliterated)
- [tencent/Hy4-flash (modelo base)](https://huggingface.co/tencent/Hy4-flash)
