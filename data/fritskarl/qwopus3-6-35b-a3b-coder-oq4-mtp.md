# fritskarl/Qwopus3.6-35B-A3B-Coder-oQ4-mtp

## Resumen

Qwopus3.6-35B-A3B-Coder-oQ4-mtp es una cuantizacion en 4 bits del modelo Qwopus3.6-35B-A3B-Coder, un modelo de lenguaje de tipo Mixture-of-Experts (MoE) con 35.951.822.704 parametros totales y aproximadamente 3.000 millones de parametros activos por token (la nomenclatura A3B asi lo indica). El autor de esta build es el usuario de Hugging Face fritskarl, que la ha generado con la herramienta oQ (oMLX v0.4.5.dev1) aplicando cuantizacion de precision mixta en formato MLX safetensors, con 4 bits y tamano de grupo 64.

El modelo esta especializado en tareas de codigo (sufijo Coder) y esta pensado para ejecutarse en hardware Apple Silicon mediante la libreria MLX. Su interes practico radica en que reduce un modelo MoE de ~36 000 millones de parametros a un repositorio de 21,6 GB, lo que permite desplegarlo en equipos con memoria unificada de gama alta (Mac Studio, MacBook Pro con M-series de mucha RAM) sin necesidad de GPUs de datacenter.

La ficha se basa exclusivamente en los metadatos del repositorio y en la model card del autor; no hay informacion publicada sobre el modelo base original, el dataset de entrenamiento ni resultados de benchmarks. Cualquier dato no confirmado se marca como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo transformer (tag `qwen3_5_moe`), cuantizada en MLX |
| Parametros totales | 35.951.822.704 |
| Parametros activos | ~3B (deducido de la nomenclatura A3B; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits, group size 64, precision mixta (oQ) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | MLX safetensors (repo de 21,6 GB) |

## Arquitectura y entrenamiento

El tag `qwen3_5_moe` indica que el modelo base sigue el diseno de las variantes MoE de la familia Qwen 3.5, es decir, un transformer con capas de mezcla de expertos en las que solo se activa una fraccion de los parametros por token. Con 35.951 millones de parametros totales y una designacion A3B, el modelo activaria en torno a 3 000 millones de parametros por paso, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamano.

Esta build concreta no es un modelo entrenado desde cero, sino una cuantizacion: el autor aplica oQ (oMLX v0.4.5.dev1) con cuantizacion de precision mixta a 4 bits y group size 64, conservando los pesos en formato MLX safetensors. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el proceso de alineacion (RLHF/DPO) ni innovaciones tecnicas del modelo base, ya que la model card solo documenta el proceso de cuantizacion.

## Capacidades

- Generacion de texto y codigo: el sufijo Coder indica especializacion en tareas de programacion, aunque no se detallan lenguajes ni benchmarks concretos.
- Razonamiento multi-paso: propia de la familia Qwen 3.5 MoE, si bien no confirmada en la documentacion disponible.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, modo thinking): no disponible.
- Inferencia en Apple Silicon: capacidad operativa confirmada por el formato MLX, ejecutable con la libreria MLX y herramientas compatibles.

## Casos de uso

- Asistencia de programacion en local sobre Mac: el modelo puede integrarse en editores o CLI (por ejemplo, mediante servidores compatibles con MLX) para autocompletado y generacion de codigo sin enviar datos a la nube, aprovechando sus ~3B parametros activos para mantener latencia baja.
- Prototipado de agentes de codigo en equipos de desarrollo con Apple Silicon: al caber en 21,6 GB de memoria unificada, permite levantar un servidor de inferencia en un Mac Studio o MacBook Pro de gama alta para pruebas de pipelines de generacion y revision de codigo.
- Generacion de tests y documentacion tecnica: el modelo puede producir docstrings, comentarios y casos de prueba a partir de fragmentos de codigo, una tarea tipica de los modelos Coder.
- Refactorizacion y explicacion de codigo legacy: con una ventana de contexto no confirmada, es adecuado para tareas de analisis de funciones y modulos de tamano moderado en entornos de desarrollo internos.
- Evaluacion comparativa de cuantizaciones: este repositorio sirve como referencia para medir la perdida de calidad de una cuantizacion 4-bit oQ frente al modelo base en tareas de codigo, util para investigadores que estudian el impacto de la cuantizacion en MoE.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse integramente en local, encaja en escenarios donde el codigo no puede salir de la maquina, como auditorias de seguridad o desarrollo en sectores regulados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 21,6 GB en pesos MLX 4-bit; la inferencia requiere en torno a esa cifra mas overhead de contexto y cache KV, por lo que se recomienda al menos 32 GB de memoria unificada y, para contextos largos, 48-64 GB.
- GPU recomendadas: hardware Apple Silicon (M1/M2/M3/M4 Pro, Max y Ultra). No es compatible de forma nativa con CUDA; para GPUs NVIDIA habria que recurrir a otras builds (GGUF, AWQ, etc.) del modelo base.
- Cabe en consumer GPU: si, en equipos Apple con memoria unificada de 32 GB o superior; no en GPUs de consumo con 8-16 GB de VRAM en su formato MLX.
- Opciones de despliegue: libreria MLX, mlx-lm y servidores compatibles con MLX; tambien puede convertirse a otros formatos si se dispone de las herramientas adecuadas.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwopus3.6-35B-A3B-Coder-oQ4-mtp (esta build) | 35,95B totales / ~3B activos | no disponible | no disponible | MLX safetensors 4-bit | Hugging Face (22 descargas) |
| Modelo base Qwopus3.6-35B-A3B-Coder | 35,95B totales / ~3B activos | no disponible | no disponible | safetensors | no confirmado en la busqueda |
| Otras builds del mismo modelo base (GGUF, AWQ) | 35,95B totales / ~3B activos | no disponible | no disponible | GGUF / otros | no disponible |

No se dispone de datos suficientes para comparar rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- La cuantizacion a 4 bits con group size 64 puede degradar la calidad en tareas de codigo complejas o de razonamiento largo; no hay evaluacion publicada que cuantifique esa perdida.
- Solo es ejecutable de forma nativa en Apple Silicon con MLX; no es portable directamente a CUDA sin conversion.
- No se especifica la licencia, lo que impide confirmar si el uso comercial esta permitido; conviene verificar la licencia del modelo base antes de usarlo en produccion.
- No hay informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion especifico de esta build.
- El modelo base y su procedencia no estan documentados en la model card; la trazabilidad del entrenamiento es limitada.
- El numero de descargas (22) y likes (2) es muy bajo, por lo que no hay validacion comunitaria suficiente.
- No se han publicado benchmarks ni evaluaciones de seguridad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fritskarl/Qwopus3.6-35B-A3B-Coder-oQ4-mtp
- Perfil del autor: https://huggingface.co/fritskarl
- Herramienta de cuantizacion oQ (oMLX): https://github.com/jundot/omlx
- Perfil del autor en X: https://x.com/FritsKarl
