# nabshah/Muse-Glimmer-1.5-30B-MLX-11.2G-QAD

## Resumen

Muse-Glimmer-1.5-30B-MLX-11.2G-QAD es una cuantizacion mixta en formato nativo MLX del modelo meta-models/Muse-Glimmer-1.5-30B, publicada por el usuario nabshah. Se trata de un build de 11,17 GiB (12,00 GB) obtenido mediante destilacion consciente de cuantizacion (QAD, Quantization-Aware Distilled) con precision mixta y orientado a Apple Silicon a traves de MLX y mlx-lm. El backbone de texto del modelo base tiene 27,7B parametros segun la model card.

El modelo resuelve el problema de desplegar un modelo de 30B de la familia Muse-Glimmer (meta-models) en Macs con 16-24 GB de memoria unificada. Frente a los builds estandar de 4 bits en MLX, que ocupan 16,2-18,2 GiB, este build reduce el tamano entre 5 y 7 GiB y declara una KLD un 35,6% inferior respecto a cuantizaciones sub-10 GiB.

Es relevante ahora por dos motivos: por un lado, pone al alcance de hardware consumer de Apple un modelo de razonamiento, codigo y uso de herramientas; por otro, la QAD con precision mixta y las metricas de fidelidad frente al teacher BF16 (KLD, acuerdo top-1 y perplejidad) permiten evaluar el coste real de la cuantizacion, no solo su tamano. La ficha se refiere al artefacto cuantizado; las especificaciones de arquitectura, contexto y entrenamiento no se detallan en la informacion disponible y se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia Muse-Glimmer; backbone de texto de 27,7B parametros segun la model card) |
| Parametros totales | no disponible (recuento de parametros sin verificar; tamano del repo: 12,0 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el evaluador usa ventanas de 512 tokens) |
| Tipos de cuantizacion | 4 bits con precision mixta y QAD (destilacion consciente de cuantizacion) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en formato nativo MLX (libreria mlx, compatible con mlx-lm) |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna del modelo base Muse-Glimmer-1.5-30B (tipo de transformer, atencion, contextualizacion ni composicion del dataset) en la informacion proporcionada. La model card indica que el backbone de texto tiene 27,7B parametros y que el artefacto cuantizado ocupa 11,17 GiB (12,00 GB), frente a los 16,2-18,2 GiB de los builds estandar de 4 bits en MLX.

La innovacion tecnica documentada es el proceso de cuantizacion: precision mixta combinada con QAD (Quantization-Aware Distilled), esto es, ajuste del modelo cuantizado para aproximar la distribucion del teacher BF16. El autor incluye un `generation_config.json` con los dos tokens EOS de Muse-Glimmer (`[200001, 200008]`) para el cierre correcto de turnos en mlx-lm. No se detalla el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation, etiqueta conversational).
- Razonamiento segun las etiquetas del modelo (reasoning), sin detalle del esquema de modo pensamiento en la model card.
- Generacion de codigo (etiqueta coding).
- Uso de herramientas y function calling (etiqueta tool-use).
- Capacidades multilingues: no disponibles; la model card no declara idiomas.
- Ejecucion nativa en Apple Silicon mediante kernels Metal de MLX, sin conversion a llama.cpp.
- Terminacion limpia de turnos gracias a la configuracion de los dos tokens EOS.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Asistente de codigo local en Mac: con 11,17 GiB el modelo cabe en Macs de 16-24 GB y permite autocompletado y generacion de funciones en el editor sin depender de la nube; las etiquetas coding y tool-use indican soporte para integrarlo en flujos agente-editor.
- Automatizacion de agentes con herramientas: la capability tool-use permite orquestar llamadas a APIs y scripts desde una maquina personal con Apple Silicon, con el modelo actuando como planificador de pasos.
- Prototipado de aplicaciones conversacionales: mlx-lm expone una CLI simple (`mlx_lm.generate`) y una API de Python, adecuada para iterar en prototipos de chatbot antes de migrar a produccion.
- Evaluacion de cuantizaciones: investigadores que comparan estrategias de cuantizacion pueden usar este build como referencia por sus metricas publicas de fidelidad frente al teacher BF16 (KLD, top-1 y PPL en WikiText-2).
- Razonamiento y resolucion de problemas en local: la etiqueta reasoning y la ventana de contexto (no disponible) permiten tareas de analisis y redaccion tecnica sin envio de datos a terceros.
- Educacion e investigacion con hardware modesto: un modelo de la clase 30B en 12 GB hace viable la experimentacion en aulas y laboratorios con Macs de gama alta, evitando GPUs dedicadas.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse integramente en local, es apto para borradores de documentos o analisis de codigo propietario que no pueden salir de la organizacion.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados). La evaluacion mide fidelidad de cuantizacion con contexto de 512 tokens y vocabulario completo exacto sobre WikiText-2 (Salesforce/wikitext), frente al teacher BF16.

| Metrica | Valor | Referencia teacher / comparativa |
|---|---|---|
| Forward KLD vs BF16 | 0,23309 | -35,6% frente a PokeBench oQe-9.2G-MLX (0,36214) |
| Top-1 Agreement | 83,1% | 76,52% en PokeBench 9.2G |
| WikiText-2 PPL | 9,7158 | Teacher BF16: 7,9477 |

No hay resultados publicados de benchmarks de capacidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor menciona para su build GGUF hermano un resultado de 27/30 (90,0%) en AIME 2026, pero no aplica a este artefacto MLX y no se incluye como metrica de este modelo.

## Requisitos de hardware

- VRAM/memoria unificada: 11,17 GiB (12,00 GB) de pesos; la model card indica que cabe en Macs Apple Silicon de 16-24 GB. No se detalla el consumo adicional de la cache KV.
- GPU recomendadas: Apple Silicon (M-series) con Metal; no se mencionan GPU NVIDIA en la model card.
- Cabe en GPU consumer: si, en Macs de 16 GB o mas de memoria unificada; el autor recomienda el build GGUF de 8,15 GiB si se necesita margen de mas de 4 GiB para la cache KV en Macs de 16 GB.
- Opciones de despliegue: mlx-lm (libreria nativa MLX); no se mencionan vLLM, TGI, Ollama ni llama.cpp para este artefacto MLX (el autor ofrece un GGUF separado para llama.cpp).
- Latencia y throughput: no disponibles.
- Instalacion: `pip install -U mlx-lm`; ejemplo de generacion con `mlx_lm.generate --model nabshah/Muse-Glimmer-1.5-30B-MLX-11.2G-QAD --temp 1.0 --top-p 0.95 --top-k 64`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | Rendimiento declarado |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-MLX-11.2G-QAD (este) | backbone de 27,7B (total no disponible) | no disponible | MLX safetensors, 11,17 GiB | apache-2.0 | KLD 0,23309; top-1 83,1%; PPL 9,7158 |
| Muse-Glimmer-1.5-30B (base, meta-models) | backbone de 27,7B | no disponible | BF16 (teacher) | apache-2.0 (segun el derivado) | PPL 7,9477 (teacher) |
| Builds estandar de 4 bits MLX del mismo base | no disponible | no disponible | MLX 4-bit, 16,2-18,2 GiB | no disponible | no disponibles |
| PokeBench oQe-9.2G-MLX (referencia del autor) | no disponible | no disponible | MLX, ~9,2 GiB | no disponible | KLD 0,36214; top-1 76,52% |
| Muse-Glimmer-1.5-30B-GGUF-8.2G-MCKP-QAD (companero) | no disponible | no disponible | GGUF, 8,15 GiB (8,76 GB) | no disponible | 27/30 (90,0%) en AIME 2026 |

## Limitaciones y advertencias

- El recuento de parametros esta sin verificar y no debe inferirse el tamano de pesos ni el consumo de VRAM a partir de el; el unico dato fiable es el tamano del repositorio (12,0 GB).
- Las metricas del model-index estan marcadas como no verificadas y solo cubren fidelidad de cuantizacion a 512 tokens sobre WikiText-2; no hay evidencia publica de rendimiento en tareas de razonamiento, codigo o tool calling para este artefacto.
- Al ser una cuantizacion de 4 bits con precision mixta, cabe esperar degradacion respecto al BF16: la PPL sube de 7,9477 a 9,7158 y el acuerdo top-1 es del 83,1%, lo que implica un 16,9% de discrepancias en la prediccion de siguiente token.
- No se declaran idiomas soportados; el comportamiento multilingue no esta documentado.
- La longitud de contexto no esta disponible y la evaluacion solo cubre 512 tokens; no se debe asumir soporte de contextos largos.
- Riesgo de alucinacion y sesgos conocidos: no documentados en la informacion disponible; aplican los riesgos habituales de modelos generativos de este tamano.
- La licencia declarada es apache-2.0, pero la informacion sobre la licencia del modelo base no se detalla en la model card; conviene verificarla antes de uso comercial.
- La model card menciona un resultado de AIME 2026 (27/30) que corresponde a otro artefacto (el GGUF de 8,2G) y no debe atribuirse a este build MLX.
- El despliegue esta restringido al ecosistema MLX/Apple Silicon; no se documenta compatibilidad con GPUs NVIDIA ni con otros runtimes.

## Enlaces

- Hugging Face (este artefacto): https://huggingface.co/nabshah/Muse-Glimmer-1.5-30B-MLX-11.2G-QAD
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Build GGUF companion del mismo autor: https://huggingface.co/nabshah/Muse-Glimmer-1.5-30B-GGUF-8.2G-MCKP-QAD
- Dataset de evaluacion: https://huggingface.co/datasets/Salesforce/wikitext
- Libreria de ejecucion: mlx-lm (https://github.com/ml-explore/mlx-lm)
