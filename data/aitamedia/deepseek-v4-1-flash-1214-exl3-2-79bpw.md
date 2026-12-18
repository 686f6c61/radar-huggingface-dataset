# aitamedia/DeepSeek-V4.1-Flash-1214-EXL3-2.79bpw

## Resumen

DeepSeek-V4.1-Flash-1214-EXL3-2.79bpw es una cuantizacion EXL3 de 2,79 bits por peso del modelo base DeepSeek-V4.1-Flash-1214, publicada por el usuario aitamedia. Se trata de un pack "vanilla", es decir, sin edicion de abliteracion, pensado como referencia de comportamiento frente a su gemelo sin censura. El modelo es de arquitectura MoE (mixture of experts) y esta empaquetado en formato safetensors para servirse con vLLM mediante el plugin `vllm_exl3_moe` (quant_method `deepseek_v41_exl3`).

El pack ocupa 406,7 GB en disco y esta verificado para servir en configuracion de tensor parallel 2 sobre dos DGX Spark (GB10, aarch64, sm121). La model card reporta metricas medidas en esa configuracion: 262.144 tokens de contexto configurado, 100 % de recall en needle a 1,3k/32k/65k, vision operativa y velocidades de decodificacion de entre 38,6 y 77,0 tok/s segun el tipo de tarea. Su relevancia radica en que permite ejecutar un modelo MoE de gran tamano en hardware de escritorio de gama alta (DGX Spark) gracias a la cuantizacion agresiva a 2,79 bpw.

No se dispone de informacion sobre el numero de parametros totales o activos del modelo base en la informacion proporcionada, ni de datos sobre el dataset de entrenamiento o los idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), familia deepseek_v41 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (configurado en la lane de referencia) |
| Tipos de cuantizacion | EXL3, 2,79 bits por peso (media de expertos enrutados: 2,7944 bpw) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (48 shards, index sha256 prefijo `187edaf9b43b`) |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash-1214, de arquitectura MoE. La cuantizacion EXL3 se realizo con la herramienta drinkme a partir del release 1214, con un plan de asignacion de bits publicado en `exl3_moe_plan.json`. Los expertos enrutados promedian 2,7944 bits por peso. El pack no contiene modulos en BF16 plano (0 plain-BF16 modules): todos los modulos densos mantienen la ruta EXL3.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. La model card menciona que el modelo base fue publicado por DeepSeek bajo licencia MIT y que dos de los shards (`model-00047/48-of-00048.safetensors`) son los originales de DeepSeek (revision `8108c1f477ea07125394e8be834696f6f9b13cfe`). La fidelidad de la cuantizacion respecto al modelo 1214 de referencia se evaluo con drinkme: KL media de 0,01462 y acuerdo top-1 del 96,43 % sobre 254.846 posiciones de asistente en 199 conversaciones.

## Capacidades

- Generacion de texto y razonamiento: la model card reporta acuerdo top-1 del 100 % en clases de razonamiento y codigo frente al gemelo sin censura.
- Generacion de codigo: 77,0 tok/s medidos en decodificacion de codigo (thinking OFF).
- Vision: verificada como operativa de extremo a extremo.
- Contexto largo: recall de needle del 100 % con fidelidad de digitos QR-7734 a 1,3k, 32k y 65k tokens.
- Salidas estructuradas: 47,5 tok/s medidos en generacion estructurada.
- Prompts con forma de agente y tool calling: 46,1 tok/s medidos en prompts de herramienta con forma de agente.
- Modo thinking: la model card menciona generaciones con "thinking OFF", lo que implica soporte de modo de razonamiento (etiquetas think).
- Multilingue: no disponible.

## Casos de uso

- Servicio de inferencia local en cluster de dos DGX Spark: el pack esta verificado para tensor parallel 2 con vLLM y el plugin `vllm_exl3_moe`, con knobs probados (`max_model_len 262144`, `max_num_seqs 3`, `gpu_memory_utilization 0.85`, `kv_bytes 1400000000`). Es adecuado porque permite ejecutar un MoE grande en hardware de escritorio de gama alta sin GPU de datacenter.
- Analisis de documentos largos: con 262.144 tokens de contexto y recall de needle del 100 % a 65k, el modelo puede procesar contratos, informes o codebases extensos en una sola pasada.
- Generacion de codigo asistida: 77,0 tok/s en decodificacion de codigo y soporte de tool calling lo hacen apto para integracion en pipelines de desarrollo con vLLM.
- Agentes multi-paso: los prompts con forma de agente miden 46,1 tok/s y el modelo soporta tool calling, lo que permite construir flujos de agente con llamadas a herramientas.
- Procesamiento de imagenes y documentos escaneados: la vision esta verificada de extremo a extremo, por lo que puede usarse en extraccion de informacion de capturas o paginas escaneadas.
- Baseline de evaluacion de seguridad: al ser el pack vanilla sin abliteracion, sirve como referencia de comportamiento de rechazos frente a su gemelo sin censura, con acuerdo top-1 del 99,4 % normalizado por registro.
- Despliegue con decodificacion especulativa: la receta incluye DSpark speculative k=6 con un drafter TP2, util para reducir latencia en produccion.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| Decodificacion (codigo) | 77,0 tok/s | 600 tokens x 3 semillas, thinking OFF, TP2 DGX Spark |
| Decodificacion (prosa) | 38,6 tok/s | mismas condiciones |
| Decodificacion (estructurado) | 47,5 tok/s | mismas condiciones |
| Decodificacion (prompt de agente) | 46,1 tok/s | mismas condiciones |
| Prefill | 2.436-3.168 tok/s | prompt-only, needle retenido |
| Needle recall | 100 % | fidelidad QR-7734 a 1,3k/32k/65k |
| Fidelidad de cuantizacion (drinkme) | KL 0,01462; top-1 96,43 % | 254.846 posiciones, 199 conversaciones |
| Acuerdo con gemelo uncensored | 99,4 % top-1 normalizado; KL 0,062 nats | 24 anclas, greedy decoding |
| Acuerdo por clase | chat 98,8 % / codigo 100 % / razonamiento 100 % | mismas condiciones |

Nota: las cifras de decodificacion y prefill se midieron con relojes de GPU bloqueados a 2171/2190 MHz bajo un heatcap de clase 2200.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repo ocupa 406,7 GB en disco y la receta probada usa `gpu_memory_utilization 0.85` y `kv_bytes 1400000000` sobre 2x DGX Spark.
- GPU recomendadas: 2x DGX Spark (GB10, aarch64, sm121) en tensor parallel 2, configuracion verificada en la model card.
- GPU de consumo: no hay datos de despliegue en RTX 4090 u otras GPU de consumo; el tamano del pack (406,7 GB) lo hace inviable en una unica GPU de consumo.
- Opciones de despliegue: vLLM con el plugin `vllm_exl3_moe` (quant_method `deepseek_v41_exl3`), engine v6 (lineage sudoingX + patch-0039) con `config-v6-forward.py`, o engine v52rc con shim BF16 del compresor.
- Latencia y throughput: decodificacion de 38,6 a 77,0 tok/s y prefill de 2.436-3.168 tok/s en la lane TP2 medida.
- Contexto peak observado en pruebas: 40,8k tokens de contexto de trabajo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-EXL3-2.79bpw (este) | no disponible | 262.144 | EXL3 2,79 bpw | MIT | Hugging Face, vLLM |
| DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | BF16 (release original) | MIT | Hugging Face |
| Avifenesh/DeepSeek-V4.1-Flash-1214-EXL3-2.8bpw | no disponible | no disponible | EXL3 2,8 bpw | no disponible | Hugging Face |
| aitamedia/DeepSeek-V4.1-Flash-1214-EXL3-2.79bpw-UNCENSORED | no disponible | 262.144 | EXL3 2,79 bpw | MIT | Hugging Face |

No se dispone de datos de parametros ni de benchmarks comparativos con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- El pack es un baseline de rechazos: conserva el comportamiento de rechazo del modelo base por diseno (0 modulos BF16 planos, sin edicion de abliteracion).
- La cuantizacion a 2,79 bpw implica perdida de fidelidad frente al modelo base: KL media de 0,01462 y acuerdo top-1 del 96,43 % segun la evaluacion de drinkme.
- El despliegue requiere un plugin especifico (`vllm_exl3_moe`) y un engine concreto (v6 con patch-0039 o v52rc con shim); no es un despliegue estandar de vLLM.
- El pack ocupa 406,7 GB y exige mantener todos los shards y `model.safetensors.index.json` en un mismo directorio con la misma ruta en ambos nodos TP2.
- El contexto configurado es de 262.144 tokens, pero el peak de contexto de trabajo observado en pruebas fue de 40,8k tokens.
- No se dispone de informacion sobre sesgos, idiomas soportados ni restricciones adicionales de licencia mas alla de MIT.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de alucinacion en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aitamedia/DeepSeek-V4.1-Flash-1214-EXL3-2.79bpw
- Gemelo uncensored: https://huggingface.co/aitamedia/DeepSeek-V4.1-Flash-1214-EXL3-2.79bpw-UNCENSORED
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Cuantizacion EXL3 upstream: https://huggingface.co/Avifenesh/DeepSeek-V4.1-Flash-1214-EXL3-2.8bpw
- Herramienta drinkme: https://github.com/avifenesh/drinkme
- Engine de serving: https://github.com/sudoingX/dgx-spark-deepseek-v41
- Recetas y runbooks: https://github.com/styles01/sparkrun-recipes
- Informe de verificacion: https://huggingface.co/aitamedia/DeepSeek-V4.1-Flash-1214-EXL3-2.79bpw-UNCENSORED/blob/main/final-check-report.md
