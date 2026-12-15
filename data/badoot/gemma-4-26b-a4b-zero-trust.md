# badoot/gemma-4-26b-a4b-zero-trust

## Resumen

`badoot/gemma-4-26b-a4b-zero-trust` es un ajuste fino (fine-tuning) del modelo `google/gemma-4-26B-A4B-it` de Google, desarrollado por el usuario badoot en el contexto de la competición White Circle Halo. El modelo está orientado a casos de uso de seguridad defensiva ("blue team") y a la ejecución gobernada de herramientas (tool use) bajo un enfoque de "zero trust", es decir, asumiendo que toda llamada a herramienta debe validarse antes de ejecutarse.

Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) con aproximadamente 25.800 millones de parámetros totales, según los metadatos del Hub. El ajuste se ha realizado mediante técnicas de RL (GRPO y SMPO) sobre múltiples datasets propios del autor, y se distribuye en formato safetensors bajo licencia Gemma con acceso restringido (gated) en Hugging Face.

Su relevancia radica en que aborda un problema específico y poco cubierto: que un modelo capaz de invocar herramientas externas lo haga de forma segura y verificable en entornos de producción, con una tasa de éxito declarada del 92,92 % en episodios de tool use gobernado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), familia Gemma 4 |
| Parametros totales | 25.805.936.206 (~25,8 B) |
| Parametros activos | no disponible (la nomenclatura "A4B" sugiere ~4 B activos, pero no se confirma en la ficha) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Gemma (licencia de Google) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 51,6 GB |
| Modelo base | google/gemma-4-26B-A4B-it |
| Acceso | restringido (gated) |
| Libreria | transformers |
| Pipeline | text-generation / image-text-to-text |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-26B-A4B-it`, un modelo de la familia Gemma 4 con arquitectura Mixture-of-Experts de aproximadamente 25,8 mil millones de parámetros totales. La nomenclatura "A4B" del modelo base apunta a unos 4 mil millones de parámetros activos por token, aunque este dato no se detalla explícitamente en la información disponible.

El ajuste fino se ha realizado en varias fases con datos propios del autor, según los datasets referenciados en las etiquetas: `zero-trust-gemma4-sft`, `zero-trust-gemma4-smpo`, `zero-trust-gemma4-sft-v4`, `zero-trust-gemma4-smpo-v4`, `zero-trust-gemma4-offline-grpo` y `zero-trust-gemma4-rl`, además de conjuntos de evaluación como `zero-trust-gemma4-ood-eval` y `zero-trust-gemma4-sft-holdout-forged`. Las etiquetas indican el uso de GRPO (Group Relative Policy Optimization) y SMPO como métodos de entrenamiento por refuerzo. No se dispone de información sobre el número de tokens de entrenamiento ni sobre la composición detallada de los datasets.

## Capacidades

- Generacion de texto conversacional en ingles.
- Ejecucion gobernada de herramientas (tool use / function calling) con validacion previa, orientada a entornos "zero trust".
- Razonamiento multi-paso para tareas de agentes.
- Capacidades de vision (el pipeline declarado es `image-text-to-text`), heredadas del modelo base.
- Enfoque en seguridad defensiva ("blue team") y tareas de competicion White Circle Halo.
- Soporte de etiquetas think para razonamiento explicito (heredado del modelo base, segun la nomenclatura de la familia Gemma 4).
- No se documentan capacidades de audio ni de generacion de imagenes.

## Casos de uso

- Automatizacion de agentes con tool calling seguro: el modelo puede integrarse en un orquestador de agentes que invoque APIs externas, aplicando politicas de validacion previa en cada llamada gracias a su ajuste especifico en tool use gobernado.
- Atencion al cliente con acceso a sistemas internos: en escenarios donde el bot debe consultar bases de datos o CRM, el enfoque zero trust reduce el riesgo de ejecuciones no autorizadas.
- Pipelines de CI/CD con ejecucion de comandos: el modelo puede decidir que herramienta invocar y validar parametros antes de ejecutarla, lo que encaja en flujos de automatizacion con permisos acotados.
- Analisis de seguridad defensiva (blue team): clasificacion y respuesta ante incidentes donde el modelo debe razonar sobre acciones permitidas y denegadas.
- Evaluacion de politicas de acceso: generacion de decisiones justificadas sobre si una accion cumple las reglas de un entorno zero trust.
- Asistentes de investigacion con acceso a herramientas de busqueda o calculo: el ajuste en tool use gobernado permite integrar el modelo en entornos donde las herramientas tienen coste o riesgo.
- Prototipado de agentes multi-paso en entornos controlados: util para experimentar con flujos de razonamiento y llamadas a herramientas antes de pasar a produccion.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados):

| Benchmark | Dataset | Metrica | Valor |
|---|---|---|---|
| Zero-Trust Governed Tool Use (160 episodios disjuntos, 3 semillas) | badoot/zero-trust-gemma4-rl (split test) | Held-Out Pass Rate (accuracy) | 92,92 |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con ~25,8 B parametros totales, en precision bf16 se requeririan del orden de 50-55 GB de VRAM, lo que exige GPUs de gama alta (A100 80 GB, H100 80 GB) o configuraciones multi-GPU. En cuantizacion de 8 bits o 4 bits el requisito bajaria sustancialmente, pero no se documentan cuantizaciones oficiales.
- GPU recomendadas: A100 80 GB, H100 80 GB o similar para bf16; en consumer GPU solo seria viable con cuantizacion agresiva, no confirmada.
- Cabe en consumer GPU: no de forma directa en bf16; no se confirma soporte de cuantizacion para RTX 4090 u otras.
- Opciones de despliegue: transformers (libreria declarada); no se documenta compatibilidad explicita con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| badoot/gemma-4-26b-a4b-zero-trust | ~25,8 B (MoE) | no disponible | Gemma | gated | Ajuste en tool use gobernado y seguridad defensiva |
| google/gemma-4-26B-A4B-it | ~25,8 B (MoE) | no disponible | Gemma | gated | Modelo base sin ajuste especifico en zero trust |
| Otros modelos de tool use | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Solo soporta ingles de forma declarada; el rendimiento en castellano u otros idiomas no esta documentado.
- El unico benchmark disponible es declarado por el autor y no esta verificado (`verified: false`), por lo que debe tomarse con cautela.
- El acceso esta restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar el modelo.
- La licencia Gemma impone restricciones de uso comercial que deben revisarse antes de desplegar el modelo en produccion.
- No se documentan sesgos conocidos ni tasas de alucinacion especificas.
- No se dispone de informacion sobre la longitud de contexto efectiva, lo que limita la planificacion de casos de uso con ventanas largas.
- El tamano del repositorio (51,6 GB) implica requisitos de almacenamiento y ancho de banda considerables.
- Al ser un ajuste fino sobre un modelo base de Google, hereda las limitaciones y sesgos del modelo original, no documentadas en esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/badoot/gemma-4-26b-a4b-zero-trust
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Dataset SFT: https://huggingface.co/datasets/badoot/zero-trust-gemma4-sft
- Dataset SMPO: https://huggingface.co/datasets/badoot/zero-trust-gemma4-smpo
- Dataset SFT v4: https://huggingface.co/datasets/badoot/zero-trust-gemma4-sft-v4
- Dataset SMPO v4: https://huggingface.co/datasets/badoot/zero-trust-gemma4-smpo-v4
- Dataset offline GRPO: https://huggingface.co/datasets/badoot/zero-trust-gemma4-offline-grpo
- Dataset RL: https://huggingface.co/datasets/badoot/zero-trust-gemma4-rl
- Dataset holdout forged: https://huggingface.co/datasets/badoot/zero-trust-gemma4-sft-holdout-forged
- Dataset evaluacion OOD: https://huggingface.co/datasets/badoot/zero-trust-gemma4-ood-eval
