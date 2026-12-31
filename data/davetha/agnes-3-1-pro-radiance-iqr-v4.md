# davetha/Agnes-3.1-Pro-Radiance-IQR-V4

## Resumen

Agnes-3.1-Pro-Radiance-IQR-V4 es una cuantizacion comunitaria del modelo Agnes-3.1-Pro (publicado por Agnes-AI) empaquetada como un unico contenedor `.rad` para el motor de inferencia Radiance 2.14.0, orientado a GPU AMD RDNA4 con ROCm. No es un lanzamiento oficial de Agnes AI: es una conversion de davetha que mantiene los pesos intactos y solo renombra las claves de arquitectura en `config.json` (de `agnes_moe` / `agnes_delta_attention` / `agnes_global_attention` a `qwen4_moe` / `linear_attention` / `full_attention`) para que el motor pueda cargarlo.

El modelo base sigue el diseno Qwen3.8-Flash-Next: arquitectura MoE con 56 capas, dimension oculta de 2560, 512 expertos enrutados con top-10 y aproximadamente 147.000 millones de parametros totales con unos 8.300 millones activos. La cuantizacion aplica una tabla no lineal de 4 bits a los expertos enrutados (grupo 64, escalas FP8, FWHT-128 y GPTQ), trellis de 3/4 bits con GPTQ a la atencion y al experto compartido, y mantiene en bf16 el router, el indexer, las normas y el embedding.

La relevancia de la ficha radica en que documenta un caso de uso muy concreto: desplegar un MoE de ~147B en dos Radeon R9700 con los expertos enrutados escalonados en RAM del host, mediante offload de expertos y decodificacion especulativa (MTP injertado). Es un artefacto experimental y en construccion, con descargas y likes a cero y sin resultados de velocidad publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (diseno Qwen3.8-Flash-Next) con atencion hibrida tipo Gated DeltaNet; 56 capas, oculta 2560 |
| Parametros totales | ~147B |
| Parametros activos | ~8.3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Expertos enrutados: w4nl (4 bits no lineal, grupo 64, escalas FP8), FWHT-128, GPTQ. Atencion y experto compartido: trellis 3/4 bits, GPTQ. Router, indexer, normas y embedding: bf16 |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-license (campo `other` con `license_name: qwen-community-license`) |
| Formato de pesos | Contenedor `.rad` para Radiance (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE disperso de 56 capas con 512 expertos enrutados y top-10 por token, dimension oculta 2560. La atencion combina dos tipos: capas con atencion delta/lineal (`agnes_delta_attention`, mapeada a `linear_attention`) y capas de atencion completa (`agnes_global_attention`, mapeada a `full_attention`), lo que corresponde a un esquema hibrido con memoria de estado recurrente en parte de las capas y atencion cuadratica en otras. Los tokens de tags incluyen `gated-deltanet`, coherente con el uso de un mecanismo tipo Gated DeltaNet en las capas lineales.

Sobre el entrenamiento original del modelo base no se aporta informacion: no constan el numero de tokens, la composicion del dataset ni si se aplicaron RLHF o DPO. Respecto al proceso de cuantizacion, la receta se adapta de `qwen4exp-iqr-v4.recipe` del autor StillDeadcode (IQR-V4 = GPTQ calibrado). Las estadisticas de calibracion ("grams") se registraron sobre el modelo en bf16 con una mezcla de 1,06 millones de tokens de chat, codigo y tool-calling. El modelo base no incluye pesos MTP; el cuantizador esta anadiendo decodificacion especulativa injertando una cabeza MTP de Flash-Next y, si la tasa de aceptacion resulta baja, entrenando un drafter DFlash2.

## Capacidades

- Generacion de texto con razonamiento multi-paso, segun las capacidades esperables del modelo base Qwen3.8-Flash-Next (no se detallan en la model card).
- Generacion de codigo: la mezcla de calibracion incluye codigo, y el diseno del modelo base apunta a cargas de trabajo de programacion.
- Tool calling y function calling: la mezcla de calibracion incluye ejemplos de llamadas a herramientas, aunque la model card no documenta el formato exacto de soporte.
- Razonamiento agente de varios pasos: no disponible de forma explicita en la informacion proporcionada.
- Capacidades multilingues: no disponibles; los idiomas no constan en la metadata.
- Capacidad especial de decodificacion especulativa con MTP (en desarrollo, no finalized en la version actual).
- Offload de expertos enrutados a RAM del host para ejecucion en GPU de consumo.

## Casos de uso

- Inferencia local de un MoE grande en dos Radeon R9700: el contenedor `.rad` esta disenado para servir con `tp: 2` en Radiance 2.14.0, con los expertos enrutados escalonados a memoria del host, lo que permite ejecutar un modelo de ~147B en hardware de consumo sin GPUs de centro de datos.
- Experimentacion con inferencia hibrida attention/state-space: las capas `linear_attention` y `full_attention` permiten estudiar el equilibrio entre memoria de contexto y calidad en Radiance sobre ROCm.
- Evaluacion de recetas de cuantizacion GPTQ+IQR sobre MoE: la publicacion de la receta (w4nl grupo 64 con FWHT-128 en expertos, trellis 3/4 en atencion, bf16 en router) sirve como caso de estudio reproducible para quienes cuantizan Qwen4 MoE.
- Desarrollo de decodificacion especulativa para MoE: al estar anadiendo una cabeza MTP y planificando un drafter DFlash2, el repositorio puede servir como referencia tecnica para injertar drafters en modelos que no los traen.
- Bancos de pruebas de `qwen4exp` en ROCm: util para validar el soporte de RDNA4 en el motor Radiance y comparar tiempos de carga y ejecucion frente a otras cuantizaciones del mismo base.
- Integracion en pipelines de chat/codigo en entornos sin CUDA: al decodificar llamadas a herramientas en la mezcla de calibracion y poner foco en codigo, es candidato para asistentes de programacion en estaciones de trabajo con GPU AMD.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La seccion de velocidad de la model card indica "in progress" y el tamano en disco (~124 GB estimados) tambien esta en progreso.

## Requisitos de hardware

- VRAM estimada: no disponible de forma numerica; el objetivo de servicio declarado es `tp: 2` sobre dos Radeon R9700, con los expertos enrutados en RAM del host (offload de expertos), por lo que la VRAM en GPU solo debe alojar atencion, experto compartido, router y capas activas.
- GPU recomendadas: Radeon R9700 (RDNA4) x2 con ROCm. No consta soporte para CUDA (A100, H100) ni para GPUs de consumo NVIDIA en el motor Radiance tal como esta descrito.
- Cabe en GPU de consumo: si, en AMD RDNA4 (R9700) en configuracion dual; no consta en RTX 4090 ni similares.
- Opciones de despliegue: Radiance 2.14.0 (unico motor soportado por el contenedor `.rad`). No hay GGUF ni safetensors en este repositorio, por lo que llama.cpp, Ollama, vLLM o TGI no aplican sin reconvertir.
- Latencia y throughput: no disponibles; la model card marca la seccion de velocidad como "in progress".
- Tamano en disco: ~124 GB estimados, en progreso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Agnes-3.1-Pro-Radiance-IQR-V4 | ~147B totales / ~8.3B activos | no disponible | qwen-community-license | `.rad` (Radiance) | Cuantizacion comunitaria, experimental, en construccion |
| Agnes-3.1-Pro (base) | ~147B totales / ~8.3B activos | no disponible | qwen-community-license | safetensors (presumible) | Modelo original de Agnes AI |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible | Diseno referenciado por el autor; sin datos detallados |
| Qwen4 (familia) | no disponible | no disponible | qwen-community-license per tag | no disponible | Mencionada por las claves `qwen4_moe` de la arquitectura |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Revision de pesos no oficial: la conversion renombra nombres de arquitectura y el autor declara que no se modifican pesos, pero la responsabilidad de verificar el resultado recae en quien la use.
- Estado en construccion: la model card indica "build in progress" en tamano y velocidad; descargas 0 y likes 0 en el momento de la ficha.
- Licencia `qwen-community-license` (campo `license: other`): implica restricciones propias de la licencia comunitaria de Qwen, no estandarizada para uso comercial general; conviene revisar el texto `LICENSE` del repositorio antes de uso en produccion.
- Dependencia de un motor muy concreto: solo funciona con Radiance 2.14.0 y ROCm en RDNA4; no hay pesos en formatos universales (safetensors, GGUF), lo que bloquea su uso en CUDA o en herramientas de inferencia estandar.
- Idiomas no declarados: no consta que idiomas soporta; la mezcla de calibracion se describe como chat/codigo/tool-calling, sin dimension linguistica.
- Contexto desconocido: no se indica la longitud de contexto nativa, por lo que no se puede planificar su uso en escenarios de ventana larga sin verificar el config del base.
- Sin MTP nativo: la decodificacion especulativa esta "anadiendose" con una cabeza injertada, lo que introduce riesgo de degradacion de la calidad o de aceptacion baja hasta que se valide.
- Offload de expertos a RAM: aunque reduce la VRAM necesaria, cualquier cifra de throughput dependera del ancho de banda PCIe y de la RAM del host; el rendimiento real no esta medido en la model card.
- No consta ningun dato sobre sesgos, alucinacion o evaluaciones de seguridad del base ni de la version cuantizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davetha/Agnes-3.1-Pro-Radiance-IQR-V4
- Modelo base: https://huggingface.co/Agnes-AI/Agnes-3.1-Pro
- Motor Radiance (Codeberg): https://codeberg.org/StillDeadcode/radiance
- Comunidad Launch80 (Discord): https://discord.gg/launch80
