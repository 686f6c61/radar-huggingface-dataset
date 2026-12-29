# kindlingai/glm-5.3-flash-exlr8-k2-k3-k4

## Resumen

`kindlingai/glm-5.3-flash-exlr8-k2-k3-k4` es una cuantizacion experimental del modelo multimodal `zai-org/GLM-5.3-Flash-BF16`, un MoE de 320.000 millones de parametros totales con 18.000 millones activos y una ventana de contexto de 1 millon de tokens. La publica el usuario `kindlingai` bajo el ecosistema de cuantizacion propio `exlr8` (codificacion trellis) y la libreria de inferencia `tesserax`, no el autor original del modelo.

El objetivo del repositorio es ofrecer un unico punto de descarga con pesos de expertos enrutados almacenados a varias anchuras (K2, K2.5, K3, K4, K4.5 y K5) y perfiles de 18 configuraciones entre 2,00 y 5,00 bits por peso, de modo que el motor elija la anchura de cada experto en tiempo de carga segun el presupuesto de memoria disponible. El repositorio ocupa 2.053 GB e incluye ademas el vision tower en BF16 nativo y tiers densos seleccionables (MXFP8 por defecto y BF16 completo).

Es relevante porque permite ejecutar un modelo de 320B-A18B con contexto de 1M en hardware de una o dos GPU profesionales o incluso en un DGX Spark o Mac Studio, mediante manifiestos calibrados con evaluacion de divergencia KL frente a los logits del modelo BF16 original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con 42 capas MoE, L03-L44), con vision tower BF16 nativo |
| Parametros totales | 320.000 millones (320B) |
| Parametros activos | 18.000 millones (A18B) |
| Longitud de contexto | 1.000.000 de tokens |
| Tipos de cuantizacion | exlr8 trellis: expertos enrutados en anchuras K2, K2.5, K3, K4, K4.5 (codebook `pmul1x-f16`) y K5 (`mul1-f16`); expertos compartidos en K6; 18 perfiles de 2,00 a 5,00 bpw; capa densa en MXFP8 o BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Safetensors (codificacion trellis exlr8), manifiestos JSON y shards; vision tower en `dense/vision-bf16.safetensors` |

## Arquitectura y entrenamiento

El modelo base es un MoE de 320B parametros totales y 18B activos con 42 capas MoE (L03-L44), expertos compartidos y una torre de vision nativa en BF16, con contexto de 1M tokens. La cuantizacion `exlr8` almacena cada experto enrutado a seis anchuras y ofrece 18 perfiles de anchura que abarcan de 2,00 a 5,00 bits por peso; el perfil determina a que anchura se carga cada experto en tiempo de ejecucion. El formato, el layout de ficheros y los identificadores de conjunto de pesos estan documentados en `FORMAT.md` del repositorio `kindlingai/exlr8`, junto con un cargador de referencia.

La calibracion se evaluo con la herramienta `kl-eval` de Tessera (KV en fp8, computo en bf16) midiendo la divergencia KL de vocabulario completo frente a los logits del profesor `zai-org/GLM-5.3-Flash-BF16` sobre 32x2048 filas (16 en dominio y 16 fuera de dominio de WikiText-103, sin solapamiento de 16-gramas con el conjunto de calibracion). Para decodificacion especulativa, la version v0.4 recomienda el drafter companero `kindlingai/glm-5.3-flash-kfly` (sin capa MTP 45). No hay datos disponibles sobre el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto y conversacion multimodal: la pipeline declarada es `image-text-to-text`, con torre de vision BF16 nativa.
- Razonamiento con contexto de 1 millon de tokens, adecuado para documentos y codebases extensos.
- Capacidad de codigo y matematicas (heredada del modelo base GLM-5.3-Flash; sin datos de benchmarks en la informacion disponible).
- Arquitectura MoE con 18B parametros activos, lo que reduce el coste por token frente a un modelo denso de 320B.
- Decodificacion especulativa mediante el drafter KFly (companero, no incluido en este repositorio).
- Seleccion de anchura por experto en tiempo de carga, lo que permite ajustar calidad y memoria sin redescargar pesos.
- Capacidades multi-idioma: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de repositorios y documentos largos: con 1M de tokens de contexto, el modelo puede ingerir una codebase o un expediente completo en una sola pasada y responder preguntas sobre el conjunto sin fragmentacion.
- Asistentes multimodales sobre documentos escaneados: la torre de vision BF16 permite extraer informacion de imagenes y diagramas combinada con razonamiento de texto largo.
- Despliegue en estaciones de trabajo de un solo nodo: los manifiestos `bit201` (87,27 GB) y `bit212` (91,80 GB) caben en una RTX PRO 6000 de 96 GB o en un DGX Spark de 128 GB, habilitando inferencia local de un modelo de clase 320B.
- Prototipado de pipelines de vision-lenguaje en investigacion: la seleccion de perfil de anchura por experto permite barrer la curva calidad-memoria (KL de 0,245 en `bit201` frente a valores menores en perfiles mas altos) sin reentrenar.
- Evaluacion comparativa de cuantizacion: el repositorio publica metricas de divergencia KL, `dPPL` y `top-1` para cada manifiesto, lo que sirve para validar el efecto de la cuantizacion frente al profesor BF16.
- Servicio de inferencia autoalojado con requisitos de memoria estrictos: los 18 perfiles permiten fijar un presupuesto exacto de VRAM o RAM unificada y servir el modelo con `tesserax --recipe . serve`.

## Benchmarks y rendimiento

Metricas publicadas de fidelidad frente al profesor `GLM-5.3-Flash-BF16` (divergencia KL de vocabulario completo, `32x2048` filas; tamano decimal en GB):

| Manifiesto | Anchos enrutados | Tier denso | Huella | all-KL | mw-KL | med-KL | top-1 | dPPL | Hardware objetivo |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| `bit201` | K2 (`pmul1x-f16`) | `dense/` | 87,27 GB | 0,24499 | 0,23761 | 0,04073 | 84,51 % | +14,87 % | 1x RTX PRO 6000 (96 GB) rapido / 1x Spark rapido |
| `bit212` | DP K2/K2.5 | `dense/` | 91,80 GB | 0,21391 | 0,20590 | 0,03598 | 85,65 % | +10,71 % | 1x RTX PRO 6000 (96 GB) estandar |
| `bit248` | DP K2/K2.5/K3 | `dense/` | 105,39 GB | 0,14794 | 0,14027 | 0,02228 | no disponible (dato truncado en la model card) | no disponible | 1x DGX Spark / Mac Studio 128 GB |

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K y similares) en la informacion disponible; las unicas metricas son las de fidelidad frente al modelo base.

## Requisitos de hardware

- VRAM/RAM estimada: entre 87,27 GB (`bit201`) y 105,39 GB (`bit248`) segun el manifiesto citado; el repositorio completo ocupa 2.053,4 GB en disco.
- Perfiles de receta medidos por el autor: 1x RTX PRO 6000 (96 GB) con `bit201` y `bit212`; 2x RTX PRO 6000 (192 GB) con `bit349`, `k4-bf16d` y `bit414`; 1x DGX Spark (128 GB) con `bit201`, `bit248` y `bit275`; 2x DGX Spark (256 GB) con `bit349`, `bit429`, `bit450`, `bit475` y `k5`.
- Apple Silicon: 1x Mac Studio con 128 / 256 / 512 GB usando `bit248` / `bit349` / `bit429` / `k5` respectivamente.
- No cabe en GPU de consumo (RTX 4090, 24 GB) segun los tamanos de repo y huella citados.
- Motor de despliegue: `tesserax >= v0.8.21` (`v0.8.23` recomendado); el uso de vLLM corresponde a la version antigua `glm-5.3-flash-exlr8-gx10` fijada a `@v0.1`, ya no es el camino recomendado.
- Throughput y latencia: no disponibles en la informacion proporcionada; la model card remite a los README de cada receta en `kindlingai/recipes` para cifras medidas de throughput.
- Decodificacion especulativa: requiere el drafter `kindlingai/glm-5.3-flash-kfly`.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| `zai-org/GLM-5.3-Flash-BF16` (profesor) | 320B | 18B | 1M | no disponible | Hugging Face | Precision BF16 completa; mayor huella |
| `kindlingai/glm-5.3-flash-exlr8-k2-k3-k4` (este) | 320B | 18B | 1M | MIT | Hugging Face | Cuantizado exlr8, 18 perfiles de 2,00 a 5,00 bpw |
| `kindlingai/glm-5.3-flash-exlr8-*` (v0.3, v0.2.1, v0.1) | 320B | 18B | 1M | MIT | Hugging Face | Versiones anteriores del pack; la v0.1 cubria vLLM |
| `kindlingai/glm-5.3-flash-kfly` | no disponible | no disponible | no disponible | no disponible | Hugging Face | Drafter para decodificacion especulativa del v0.4 |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere `tesserax >= v0.8.21` (`v0.8.23` recomendado); versiones anteriores exigen fijar la etiqueta `@v0.3` o esperar a un motor compatible.
- El repositorio completo ocupa 2.053,4 GB en disco aunque cada perfil utilice solo una fraccion; la descarga debe seleccionarse por shards mediante las recetas.
- La cuantizacion introduce perdida medible: `bit201` presenta dPPL +14,87 % y top-1 del 84,51 % frente al profesor, por lo que los perfiles mas bajos no son adecuados si la tarea depende de precision fina.
- La model card referencia un drafter externo (`glm-5.3-flash-kfly`) para decodificacion especulativa; sin el, no se obtiene la aceleracion prevista.
- No hay datos de idiomas soportados, sesgos conocidos ni riesgo de alucinacion publicados para este modelo base en la informacion disponible.
- La licencia MIT se aplica a este repositorio de cuantizacion; conviene verificar los terminos del modelo base `zai-org/GLM-5.3-Flash-BF16` antes de uso comercial.
- Las recetas de referencia estan validadas para RTX PRO 6000, DGX Spark y Mac Studio; otros aceleradores no han sido verificados por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kindlingai/glm-5.3-flash-exlr8-k2-k3-k4
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash-BF16
- Drafter KFly: https://huggingface.co/kindlingai/glm-5.3-flash-kfly
- Repositorio de formato exlr8: https://github.com/kindlingai/exlr8
- Documentacion del formato: https://github.com/kindlingai/exlr8/blob/main/FORMAT.md
- Recetas de despliegue: https://github.com/kindlingai/recipes
- Motor Tessera (`tesserax`): https://github.com/kindlingai/tessera
- Repositorios en staging deprecated: `kindlingai/glm-5.3-flash-exlr8-mxfp8d-k6sh` y `kindlingai/glm-5.3-flash-exlr8-bf16d-k4p5` (segun la model card)
