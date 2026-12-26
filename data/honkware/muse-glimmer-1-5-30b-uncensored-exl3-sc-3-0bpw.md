# Honkware/Muse-Glimmer-1.5-30B-Uncensored-exl3-SC-3.0bpw

## Resumen
Muse-Glimmer-1.5-30B-Uncensored-exl3-SC-3.0bpw es una cuantizacion EXL3 a 3,0 bits por peso (receta SC) del modelo multimodal OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, publicada por Honkware. El objetivo es ofrecer una variante de 14,6 GB (unos 9,8 GiB de VRAM) que conserve la capacidad de conversacion image-text-to-text, tool use y coding agentico del modelo base, permitiendo ejecutarlo en GPU de consumo y workstation de gama alta con mucha menos memoria que la version BF16.

El modelo hereda la pipeline image-text-to-text y las etiquetas de agentic-coding y tool-use del modelo base. La cuantizacion emplea el formato EXL3 de ExLlamaV3 (v1.7.5), con codebook mul1, tasas semi-enteras, attention tying fusionada Q/K/V/G y un suelo de atencion completa NoPE de >= 4 bits. El propietario corresponde a la familia Muse-Glimmer de 30B, aunque los metadatos del Hub informan de 7.265.773.952 parametros en los pesos empaquetados.

Es relevante para desarrolladores que necesitan desplegar un modelo multimodal de gran tamano en local con un intercambio medido de calidad: la perdida frente al modelo sin cuantizar es de +3,90% de perplejidad (6,33 frente a 6,09) y un KL medio de 0,0626 en la evaluacion wiki2 10x2048. La licencia Apache-2.0 permite uso comercial con atribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Muse-Glimmer; metadatos exllamav3, attention Q/K/V/G fusionada y atencion completa NoPE) |
| Parametros totales | 30B (denominacion del modelo); 7.265.773.952 parametros en los pesos empaquetados segun metadatos del Hub |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 3,0 bpw (receta SC), codebook mul1, tasas semi-enteras, suelo NoPE >= 4 bits |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors con cuantizacion EXL3 (libreria exllamav3) |

## Arquitectura y entrenamiento
Se trata de una version cuantizada, no de un modelo entrenado desde cero: Honkware aplica el cuantizador EXL3 de ExLlamaV3 v1.7.5 sobre el checkpoint OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored. La receta SC a 3,0 bpw combina un codebook mul1 con tasas semi-enteras, atención Q/K/V/G fusionada mediante attention tying y un suelo de atencion completa NoPE a 4 bits o mas para proteger las capas mas sensibles. El resultado son 14,6 GB de pesos con un coste de memoria estimado de 9,8 GiB.

El modelo base es multimodal image-text-to-text y esta orientado a razonamiento con herramientas y a programacion agentica, segun las etiquetas del repositorio. No se dispone de datos sobre volumen de tokens de entrenamiento, composicion del dataset, tecnicas de ajuste (RLHF o DPO) ni detalles del preentrenamiento del modelo base. El autor incluye una evaluacion de la cuantizacion frente al modelo sin cuantizar (perplejidad 6,09 en wiki2, 10x2048) y una tabla completa de variantes entre 2,0 y 6,0 bpw.

## Capacidades
- Generacion de conversacion multi-turno en modo multimodal image-text-to-text (entrada de imagenes y texto).
- Capacidades de tool calling y function calling, segun las etiquetas del repositorio.
- Flujos agenticos de programacion: la etiqueta agentic-coding indica soporte a tareas de codigo con multiples pasos y uso de herramientas.
- Modo de razonamiento: el modelo card del cuantizado no lo detalla; si el modelo base emplea etiquetas think, no se documenta aqui.
- Capacidades multilingues: no disponible.
- Decodificacion especulativa compatible con drafters DFlash-2 de la familia Muse-Glimmer-1.5-30B-assistant (1,4 GB a 5,5 GB segun receta).

## Casos de uso
- Asistencia de programacion en local con herramientas: el modelo ha sido empaquetado por su orientacion agentic-coding y tool-use, de modo que puede integrarse en bucles de edicion de codigo, ejecucion de comandos y lectura de ficheros mediante function calling, desplegado en TabbyAPI o text-generation-webui.
- Atencion a usuario con imagenes: al ser image-text-to-text, permite responder consultas que incluyen capturas de pantalla, fotos de producto o documentos escaneados; la cuantizacion a 3,0 bpw reduce la memoria a 9,8 GiB, lo que permite servirlo en una unica GPU de 12-16 GB.
- Analisis de documentacion tecnica e interfaz: subir capturas de paneles, diagramas o errores y pedir explicaciones o pasos de resolucion, con el modelo procesando imagen y texto en la misma peticion.
- Agentes autonomos de bajo presupuesto de memoria: combinado con un drafter DFlash-2 de 1,4-1,7 GB, el conjunto cabe en GPUs de 12-16 GB para tareas de varios pasos con tool use, sacrificando algunas decimas de perdida de calidad frente al 4,0 bpw.
- Despliegue de un endpoint compatible con OpenAI: TabbyAPI expone una API HTTP estilo OpenAI, lo que permite sustituir clientes existentes por este modelo cuantizado sin cambiar el codigo de integracion.
- Experimentacion en investigacion sobre cuantizacion: el repo publica KL y perplejidad para cada bpw (2,0 a 6,0), siendo util para estudios comparativos de cuantizacion en modelos multimodales de ~30B.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible. La unica evaluacion publicada es la fidelidad de la cuantizacion frente al modelo sin cuantizar sobre wiki2, 10x2048:

| Variante | Tamano | VRAM | med KL | mean KL | p95 KL | PPL | ΔPPL |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2,0 (SC) | 11,4 GB | 6,8 GiB | 0,1015 | 0,2701 | 1,0544 | 7,52 | +23,38% |
| 2,5 (SC) | 13,1 GB | 8,3 GiB | 0,0395 | 0,1217 | 0,4812 | 6,63 | +8,72% |
| 3,0 (SC) | 14,6 GB | 9,8 GiB | 0,0195 | 0,0626 | 0,2333 | 6,33 | +3,90% |
| 3,5 (SC) | 16,2 GB | 11,4 GiB | 0,0101 | 0,0350 | 0,1347 | 6,20 | +1,79% |
| 4,0 (SC) | 17,8 GB | 12,7 GiB | 0,0057 | 0,0249 | 0,1017 | 6,12 | +0,49% |
| 5,0 (SC) | 20,9 GB | 15,7 GiB | 0,0018 | 0,0082 | 0,0316 | 6,12 | +0,34% |
| 6,0 (SC) | 24,1 GB | 18,6 GiB | 0,0005 | 0,0149 | 0,0342 | 6,03 | -1,00% |

Referencia sin cuantizar: PPL 6,09 en wiki2 10x2048.

## Requisitos de hardware
- VRAM: 9,8 GiB solo para los pesos segun la tabla del autor; el total dependera de la longitud de contexto y del cache KV, no documentada.
- GPU recomendadas: funciona en GPUs consumer de 12-16 GB (RTX 4070 Ti Super, RTX 4080, RTX 4090) y en workstation/NVIDIA Ampere y Hopper (A6000, H100) con amplio margen para contexto largo.
- Decodificacion especulativa: los drafters DFlash-2 de la familia Muse-Glimmer-1.5-30B-assistant suman 1,4 GB (para 12-16 GB), 1,7 GB (16 GB), 2,4 GB (recomendado) o 3,0 GB (24-32 GB+). El Ucraniano referencia BF16 (5,5 GB) para GPUs con margen.
- Despliegue: TabbyAPI (servidor HTTP compatible con OpenAI), text-generation-webui con loader ExLlamaV3 y API directa de ExLlamaV3 (>= 1.7.6). No es compatible con llama.cpp, Ollama ni TGI por el formato EXL3.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / precision | Licencia | Notas |
|---|---|---|---|---|---|
| Honkware Muse-Glimmer-1.5-30B-Uncensored-exl3-SC-3.0bpw (este) | 30B (7,27B en pesos) | no disponible | EXL3 3,0 bpw, 14,6 GB | apache-2.0 | +3,90% PPL sobre BF16 |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | 30B | no disponible | BF16 (EXL3 referencia) | no disponible en la informacion | Referencia sin cuantizar, PPL 6,09 |
| Honkware Muse-Glimmer-1.5-30B-Uncensored-exl3-SC-4.0bpw | 30B | no disponible | EXL3 4,0 bpw, 17,8 GB | apache-2.0 | +0,49% PPL, 12,7 GiB VRAM |
| Honkware Muse-Glimmer-1.5-30B-Uncensored-exl3-SC-2.5bpw | 30B | no disponible | EXL3 2,5 bpw, 13,1 GB | apache-2.0 | +8,72% PPL, 8,3 GiB VRAM |

No se dispone de comparativas con modelos ajenos a la familia Muse-Glimmer en la informacion consultada.

## Limitaciones y advertencias
- El nombre "Uncensored" indica que el modelo base ha sido modificado para reducir filtros de seguridad; puede producir contenido sensible o inadecuado y requiere politicas de moderacion propias en cualquier despliegue publico.
- Perdida de fidelidad medida: +3,90% de perplejidad frente al modelo sin cuantizar y p95 KL de 0,2333; en tareas sensibles (codigo, matemáticas o tool use) puede degradarse mas que en wikitexto.
- Riesgo de alucinacion no cuantificado: no hay benchmarks de razonamiento o tool use para este cuantizado.
- Idiomas soportados no documentados; no se puede garantizar rendimiento en castellano desde los metadatos.
- El formato EXL3 solo se ejecuta con la libreria exllamav3 (>= 1.7.6) o sus integraciones; no es portable a llama.cpp, Ollama, TGI ni vLLM.
- La longitud de contexto maxima no esta indicada, lo que impide dimensionar el cache KV en produccion sin pruebas propias.
- Licencia Apache-2.0: uso comercial permitido con atribucion y sin restricciones adicionales, aunque las obligaciones del modelo base conviene verificarlas por si existe alguna clausula adicional no recogida aqui.
- Los parametros de los pesos empaquetados (7,27B) no coinciden con la denominacion 30B; probablemente los metadatos del Hub reflejan tensores empaquetados o parciales, pero conviene validar la arquitectura real antes de proyectar memoria.

## Enlaces
- Hugging Face: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Uncensored-exl3-SC-3.0bpw
- Modelo base: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Coleccion de cuantizaciones SC: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-uncensored-exl3-sc-6b273fa211a248fd09b9e3ba
- Coleccion Base SC: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-exl3-sc-6b273f9fa3e4fc79afbf9040
- Variante 2,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Uncensored-exl3-SC-2.0bpw
- Variante 2,5 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Uncensored-exl3-SC-2.5bpw
- Variante 3,5 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Uncensored-exl3-SC-3.5bpw
- Variante 4,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Uncensored-exl3-SC-4.0bpw
- Variante 5,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Uncensored-exl3-SC-5.0bpw
- Variante 6,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Uncensored-exl3-SC-6.0bpw
- Drafter 3,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-3.0bpw
- Drafter 4,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-4.0bpw
- Drafter 6,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-6.0bpw
- Drafter 8,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-8.0bpw
- Drafter BF16 upstream: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- text-generation-webui: https://github.com/oobabooga/text-generation-webui
