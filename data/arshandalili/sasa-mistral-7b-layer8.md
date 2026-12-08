# arshandalili/sasa-mistral-7b-layer8

## Resumen

SASA (Subspace-Aware Sparse Autoencoders) para Mistral-7B es un autoencoder disperso preentrenado que se extrae de la capa 8 del modelo Mistral-7B-v0.1. Lo desarrollan Seyed Arshan Dalili y Mehrdad Mahdavi (NeurIPS 2026) y su proposito no es generar texto, sino descomponer las activaciones internas del transformer en caracteristicas interpretables para mecanistica de la interpretabilidad. A diferencia de un SAE clasico, cada caracteristica se representa mediante un pequeno grupo de ocho direcciones que se activan conjuntamente, lo que permite capturar estructura que requiere mas de una dimension, como los dias de la semana.

El artefacto es un checkpoint de 1,1 GB que se carga con la libreria SAELens (version 6.25) y no sustituye al modelo base: para obtener activaciones hay que cargar Mistral-7B-v0.1 por separado y extraer el residual stream antes del bloque 8 (`blocks.8.hook_resid_pre`). Su relevancia actual reside en que ofrece una herramienta lista para usar en experimentos de visualizacion de caracteristicas e intervenciones causales sobre un modelo de 7B ampliamente desplegado.

El modelo se entrena sobre Pile-uncopyrighted con secuencias de 512 tokens y 500 millones de tokens de entrenamiento. Genera 4.096 grupos de ocho direcciones, es decir, 32.768 direcciones en total a partir de una entrada de 4.096 dimensiones. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder disperso con representacion por subespacios (SASA); 4.096 grupos de 8 direcciones sobre el residual stream de Mistral-7B-v0.1 |
| Parametros totales | no disponible (checkpoint de 1,1 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (opera sobre activaciones; entrenado con secuencias de 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (heredados del corpus Pile-uncopyrighted del modelo base) |
| Licencia | MIT |
| Formato de pesos | no disponible (checkpoint cargable con SAELens; repo de 1,1 GB) |

## Arquitectura y entrenamiento

SASA es un autoencoder disperso que, en lugar de mapear cada activacion a un unico vector de caracteristica, la descompone en grupos de direcciones que se activan de forma conjunta. En este checkpoint cada grupo tiene rango 8 y hay 4.096 grupos, lo que da 32.768 direcciones totales sobre las 4.096 dimensiones de entrada del residual stream de Mistral-7B. La seleccion de grupos durante el entrenamiento sigue una regla BatchTopK que elige los grupos mas fuertes a nivel de lote, con una media de 10 grupos activos por token (el numero exacto puede variar por token).

El entrenamiento usa activaciones de Pile-uncopyrighted con secuencias de 512 tokens y un total de 500 millones de tokens, extraidas en `blocks.8.hook_resid_pre` de Mistral-7B-v0.1. Para reproducir las evaluaciones del paper no se usa BatchTopK, sino un umbral de activacion calibrado por token de aproximadamente 6,2473, registrado en `data/gate/mistral_l8.json`; si se reentrena el modelo hay que recalibrar el umbral con `python -m eval.gate mistral_l8/sasa_r8_k10`. La innovacion principal es la representacion por subespacios, que permite que una caracteristica capture estructura multidimensional que un SAE de una sola direccion no puede aislar.

## Capacidades

- Extraccion de caracteristicas interpretables de las activaciones internas de Mistral-7B-v0.1 en la capa 8.
- Representacion de caracteristicas mediante subespacios de 8 direcciones, apta para conceptos multidimensionales.
- Codificacion y decodificacion de activaciones (`sae.encode`, `sae.decode`) con reconstruccion del residual stream.
- Medicion de la fuerza de activacion por grupo mediante la norma (`groups.norm(dim=-1)`).
- Soporte de intervenciones causales sobre caracteristicas, segun los experimentos del paper.
- Integracion con SAELens 6.25 mediante registro automatico al importar el paquete `sasa`.
- No realiza generacion de texto, tool calling, razonamiento ni tareas multimodales: es exclusivamente un modulo de interpretabilidad.

## Casos de uso

- Analisis de mecanistica de la interpretabilidad: cargar las activaciones de la capa 8 de Mistral-7B y descomponerlas en grupos para identificar caracteristicas monosesemanticas y estudiarlas.
- Visualizacion de caracteristicas: usar los grupos con mayor norma para localizar direcciones asociadas a conceptos concretos y generar visualizaciones de activacion sobre corpus de texto.
- Intervenciones causales: manipular la activacion de un grupo concreto y medir el efecto en la salida del modelo base para validar hipotesis sobre circuitos internos.
- Investigacion de conceptos multidimensionales: estudiar fenomenos que no se representan en una sola direccion (por ejemplo, estructuras ciclicas como los dias de la semana) gracias al rango 8 de cada grupo.
- Reproduccion de resultados academicos: ejecutar los scripts del repositorio con el umbral calibrado (6,2473) para replicar las evaluaciones del paper de NeurIPS 2026.
- Auditoria de sesgos y seguridad: inspeccionar que caracteristicas se activan ante entradas sensibles y usar esa informacion para diagnosticar comportamientos del modelo base.
- Docencia y formacion: servir como ejemplo practico de SAE con subespacios sobre un modelo de 7B en cursos de interpretabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El checkpoint ocupa 1,1 GB, por lo que cabe holgadamente en cualquier GPU consumer con al menos 2 GB de VRAM libre para el propio SAE.
- Para obtener las activaciones hay que cargar ademas Mistral-7B-v0.1: en fp16 requiere unos 14-15 GB de VRAM, por lo que encaja en una RTX 4090 (24 GB) o una A100/H100; en cuantizacion de 4 bits baja a unos 4-5 GB y puede ejecutarse en GPUs de 8 GB.
- El SAE en si puede residir en CPU o en la misma GPU que el modelo base; la carga de trabajo dominante es la inferencia de Mistral-7B para extraer activaciones.
- Despliegue: la libreria es SAELens 6.25 con el paquete `sasa`; no esta pensado para vLLM, llama.cpp, Ollama ni TGI, que sirven modelos generativos, no SAEs.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Modelo base | Capa | Direcciones por caracteristica | Grupos | Licencia |
|---|---|---|---|---|---|
| SASA Mistral-7B layer8 (este) | Mistral-7B-v0.1 | 8 | 8 | 4.096 | MIT |
| SASA GPT-2 layer7 | GPT-2 | 7 | no disponible | no disponible | no disponible |
| SAE clasico (referencia generica) | variable | variable | 1 | no disponible | variable |

No se dispone de datos de rendimiento comparativo entre estos SAEs en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no puede usarse para texto, codigo ni tareas de agente; solo procesa activaciones de Mistral-7B-v0.1 en la capa 8.
- Esta acoplado a una version y capa concretas del modelo base; no funciona con otras variantes de Mistral ni con otras capas sin reentrenar.
- El umbral de evaluacion (6,2473) esta calibrado para este checkpoint; usarlo con otro modelo o reentrenamiento invalida los resultados.
- La regla BatchTopK selecciona grupos a nivel de lote, por lo que el numero de grupos activos por token puede variar y no es directamente comparable con selecciones por token.
- El entrenamiento se limita a 500 millones de tokens de Pile-uncopyrighted con secuencias de 512 tokens, lo que puede dejar caracteristicas poco cubiertas en dominios especializados.
- Riesgo de interpretaciones erroneas: las caracteristicas de un SAE no garantizan monosesemanticidad ni correspondencia causal sin validacion experimental.
- Idiomas soportados no documentados; la cobertura linguistica depende del corpus Pile-uncopyrighted.
- La licencia MIT permite uso comercial del checkpoint, pero el modelo base Mistral-7B-v0.1 tiene su propia licencia que debe respetarse por separado.
- El repositorio tiene muy poca adopcion (22 descargas, 0 likes) y la fecha de creacion es futura respecto a la informacion habitual, lo que conviene verificar antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/arshandalili/sasa-mistral-7b-layer8
- Paper: https://huggingface.co/papers/2606.06333
- Codigo y experimentos: https://github.com/arshandalili/sasa
- Checkpoint: https://huggingface.co/arshandalili/sasa-mistral-7b-layer8/tree/main/sasa_r8_k10
- Release GPT-2: https://huggingface.co/arshandalili/sasa-gpt2-layer7
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-v0.1
