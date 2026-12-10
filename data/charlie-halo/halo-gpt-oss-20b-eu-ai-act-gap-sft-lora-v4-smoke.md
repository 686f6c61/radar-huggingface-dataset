# charlie-halo/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v4-smoke

## Resumen

Este repositorio contiene un adaptador LoRA denominado `halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v4-smoke`, entrenado por el usuario charlie-halo sobre el modelo base `openai/gpt-oss-20b`. Segun la propia model card del autor, no se trata de un modelo utilizable: es una prueba de humo (smoke test) de cinco pasos ejecutada para verificar que el pipeline de entrenamiento supervisado (SFT) version 4 de la herramienta Halo funciona de extremo a extremo. El adaptador resultante esta apenas entrenado y el autor pide explicitamente que no se utilice.

El objetivo del experimento es validar la infraestructura: carga de datos, ejecucion de evaluacion, guardado de checkpoints, recarga del mejor checkpoint y publicacion en Hugging Face. Se ejecuto sobre dos GPUs H200 mediante HF Jobs con la version 1.3.0 de Halo, en el marco de la competicion White Circle Halo Competition (pista `ft-gpt-oss`).

Por tanto, esta ficha documenta un artefacto de investigacion e ingenieria de pipelines, no un modelo listo para produccion. El modelo base sobre el que se aplica el adaptador es `openai/gpt-oss-20b`, un transformer de 20 mil millones de parametros de OpenAI publicado con licencia Apache 2.0, del que se heredan arquitectura, contexto y capacidades. Cualquier uso real deberia dirigirse al adaptador completo v4, al modelo enviado a la competicion (v5 Charlie) o directamente al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer `openai/gpt-oss-20b` |
| Parametros totales | no disponible (adaptador LoRA; el modelo base tiene 20 mil millones) |
| Parametros activos | no disponible (el modelo base gpt-oss-20b es MoE, pero el adaptador no especifica su configuracion) |
| Longitud de contexto | no disponible (heredada del modelo base; no confirmada en la informacion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA almacenado en formato PEFT, pensado para aplicarse sobre `openai/gpt-oss-20b`. La model card no detalla el rango, alpha, modulos objetivo ni el numero de parametros entrenables del adaptador. El repositorio ocupa 1,8 GB, coherente con un adaptador de cierto tamano mas los ficheros de configuracion y checkpoints intermedios.

El entrenamiento consistio en una ejecucion de cinco pasos de SFT con la herramienta Halo 1.3.0 sobre dos GPUs H200 (job `6b1443cd` de HF Jobs). El proposito declarado es exclusivamente verificar el pipeline: que los datos cargan, que la evaluacion y el guardado se ejecutan, que el mejor checkpoint se recarga correctamente y que el push a Hugging Face funciona. No se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion como RLHF o DPO. El autor indica que el adaptador esta "apenas entrenado".

## Capacidades

- Al ser un smoke test apenas entrenado, no se le atribuyen capacidades funcionales propias.
- Hereda teoricamente las capacidades del modelo base `openai/gpt-oss-20b` (generacion de texto, razonamiento, codigo), pero el adaptador no las preserva de forma fiable.
- Soporte de tool calling: no evaluado en este adaptador.
- Soporte de agentes y razonamiento multi-paso: no evaluado.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles para este adaptador.

## Casos de uso

- Validacion de pipelines de entrenamiento: sirve como referencia para comprobar que un flujo SFT con Halo, HF Jobs y publicacion en el Hub funciona de extremo a extremo antes de lanzar ejecuciones costosas.
- Pruebas de integracion de PEFT: permite verificar que una libreria o framework carga correctamente un adaptador LoRA sobre `gpt-oss-20b`.
- Reproduccion de infraestructura: util para equipos que quieran replicar la configuracion de dos H200 con Halo 1.3.0 y comparar tiempos y comportamiento.
- Desarrollo de herramientas de evaluacion: como checkpoint conocido y de bajo coste para probar scripts de evaluacion o de carga de adaptadores.
- Docencia y divulgacion: ejemplo didactico de que es un smoke test en un pipeline de fine-tuning y por que no debe confundirse con un modelo final.
- Base para experimentos de la competicion White Circle Halo: punto de partida documentado para quienes participen en la pista `ft-gpt-oss` y quieran entender la estructura de artefactos esperada.

En ningun caso se recomienda su uso en atencion al cliente, generacion de codigo en produccion, analisis documental ni ninguna tarea real, dado que el autor lo desaconseja explicitamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; depende del modelo base `gpt-oss-20b` y de su cuantizacion.
- GPU recomendadas para el entrenamiento documentado: 2x H200 (configuracion usada en el smoke test).
- Cabe en GPU de consumo: no confirmado en la informacion; depende del modelo base.
- Opciones de despliegue: PEFT sobre el modelo base; el resto de opciones (vLLM, llama.cpp, Ollama, TGI) no se documentan para este artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v4-smoke | Adaptador LoRA sobre 20B | no disponible | Apache 2.0 | Smoke test, no usable |
| halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v4 | Adaptador LoRA sobre 20B | no disponible | Apache 2.0 | Ejecucion completa |
| halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v5c | Adaptador LoRA sobre 20B | no disponible | Apache 2.0 | Modelo enviado a la competicion |
| openai/gpt-oss-20b | 20B (MoE) | no disponible | Apache 2.0 | Modelo base de OpenAI |

## Limitaciones y advertencias

- El autor indica explicitamente que el adaptador esta apenas entrenado y que no debe usarse.
- No es un modelo funcional: es una verificacion de pipeline de cinco pasos.
- No se documentan sesgos, riesgos de alucinacion ni comportamiento en produccion porque no se ha evaluado.
- No se especifican idiomas soportados ni limitaciones de contexto.
- La licencia Apache 2.0 permite uso comercial del artefacto, pero su calidad lo desaconseja por completo.
- Cualquier evaluacion seria debe realizarse sobre el adaptador v4 completo o sobre el modelo v5c, no sobre este smoke test.
- El modelo base `gpt-oss-20b` puede tener sus propias limitaciones y condiciones que conviene revisar por separado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/charlie-halo/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v4-smoke
- Ejecucion completa v4: https://huggingface.co/charlie-halo/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v4
- Modelo enviado a la competicion (v5 Charlie): https://huggingface.co/charlie-halo/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v5c
- Writeup (Space): https://huggingface.co/spaces/charlie-halo/charlie-eu-ai-act-gap-auditor
- Herramienta Halo: https://github.com/whitecircle/halo
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
