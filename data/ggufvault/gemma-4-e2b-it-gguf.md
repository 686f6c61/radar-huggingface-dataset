# ggufvault/gemma-4-E2B-it-GGUF

## Resumen

gemma-4-E2B-it-GGUF es la distribucion cuantizada en formato GGUF del modelo google/gemma-4-E2B-it, publicada por el usuario ggufvault. Se trata de una conversion estatica mediante K-quants (Q8_0, Q6_K, Q5_K_M y Q4_K_M) generada con llama.cpp, pensada para despliegue local en runtimes como Ollama, llama.cpp, LM Studio, Jan o KoboldCpp. El modelo base pertenece a la familia Gemma 4 de Google y se distribuye bajo licencia Apache 2.0.

El modelo emplea la arquitectura Gemma4ForConditionalGeneration, lo que lo situa en la categoria de modelos multimodales (etiquetas image-text-to-text y any-to-any en el repositorio). Los metadatos del Hub indican 4.647.450.147 parametros de pesos completos, mientras que la model card declara 5,12B de parametros. Esta discrepancia probablemente refleja el computo de pesos tras el empaquetado multimodal, por lo que conviene tratar ambas cifras con cautela.

La relevancia de esta publicacion radica en que ofrece variantes cuantizadas listas para consumir en hardware de consumo, con tamanos de fichero entre 4,09 GB (Q4_K_M) y 4,96 GB (Q8_0), y requisitos de RAM/VRAM estimados entre 5,0 y 6,1 GB. El repositorio ocupa 17,9 GB en total al incluir las cuatro variantes. No se han publicado resultados de benchmarks especificos en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4ForConditionalGeneration (transformer multimodal) |
| Parametros totales | 4.647.450.147 (metadatos Hub) / 5,12B (model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (los ejemplos de ejecucion usan -c 8192) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-quants estaticos); variantes iQuant en repo separado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La arquitectura declarada es Gemma4ForConditionalGeneration, correspondiente a la familia Gemma 4 de Google. Las etiquetas del repositorio (image-text-to-text, any-to-any) sugieren capacidades multimodales de entrada y salida, aunque la model card no detalla la composicion exacta de modulos (vision encoder, proyector, decoder de lenguaje). El pipeline declarado en el Hub es text-generation, lo que puede reflejar la tarea principal registrada y no necesariamente las capacidades completas.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La unica informacion tecnica concreta del repositorio es el proceso de cuantizacion: conversion estatica a K-quants mediante llama.cpp, con cuatro niveles de precision. La model card menciona que las variantes iQuant (IQ4_NL, IQ4_XS, IQ3_M, etc.) se publican en un repositorio separado.

## Capacidades

- Generacion de texto conversacional, con formato de prompt Gemma basado en turnos (start_of_turn / end_of_turn).
- Soporte de tool calling / function calling nativo, con un formato especifico que usa el rol developer y las etiquetas tool / tool|.
- Capacidades multimodales segun las etiquetas del repositorio (image-text-to-text, any-to-any), si bien la model card no las detalla.
- Integracion con servidores compatibles con OpenAI mediante llama-server con la opcion --jinja.
- Compatibilidad con Ollama, llama.cpp, LM Studio, Jan, KoboldCpp y Open WebUI.
- Capacidades multilingues: no disponible.
- Modo thinking: no disponible.

## Casos de uso

- Asistente conversacional local: el modelo puede gestionar dialogos multi-turno en un equipo de sobremesa usando la variante Q4_K_M (4,09 GB), con el formato de prompt Gemma y un contexto configurable (los ejemplos usan 8192 tokens).
- Agente con tool calling en local: gracias al formato nativo de declaracion de herramientas y a la integracion con llama-server (--jinja), se puede construir un agente que invoque funciones externas sin depender de la nube.
- Prototipado rapido en Ollama: la ejecucion con un solo comando (ollama run hf.co/ggufvault/gemma-4-E2B-it-GGUF:Q4_K_M) permite validar prompts y flujos antes de invertir en infraestructura.
- Despliegue en estaciones de trabajo sin GPU dedicada: con requisitos de RAM de aproximadamente 5,0-6,1 GB, el modelo cabe en equipos de consumo y permite inferencia en CPU.
- Backend compatible con OpenAI para aplicaciones existentes: al exponer un endpoint /v1 mediante llama-server, se puede conectar a Open WebUI o LM Studio sin reescribir la capa de integracion.
- Evaluacion comparativa de cuantizaciones: disponer de Q8_0, Q6_K, Q5_K_M y Q4_K_M en el mismo repositorio facilita medir la degradacion de calidad frente al coste de memoria en tareas concretas.
- Procesamiento de entradas imagen-texto: si se confirman las capacidades multimodales del modelo base, podria usarse para tareas de descripcion de imagenes o respuesta a preguntas visuales, aunque la model card no aporta detalles al respecto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye la etiqueta eval-results, pero no se proporciona ninguna tabla ni cifra concreta de MMLU, HumanEval, GSM8K u otras evaluaciones.

## Requisitos de hardware

- VRAM/RAM estimada por cuantizacion (segun la model card): Q8_0 ~6,1 GB; Q6_K ~5,5 GB; Q5_K_M ~5,2 GB; Q4_K_M ~5,0 GB.
- Tamano de fichero: Q8_0 4,96 GB; Q6_K 4,51 GB; Q5_K_M 4,29 GB; Q4_K_M 4,09 GB.
- GPU recomendadas: no disponible de forma explicita; por el perfil de memoria, cabe en GPU de consumo con 8 GB o mas (por ejemplo, RTX 3060/4060/4070) y en soluciones profesionales tipo A100 o H100 con holgura.
- Cabe en GPU de consumo: si, en tarjetas con al menos 6-8 GB de VRAM, con offload completo (-ngl 99).
- Opciones de despliegue: Ollama, llama.cpp (llama-cli y llama-server), LM Studio, Jan, KoboldCpp, Open WebUI y llama-swap.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| gemma-4-E2B-it-GGUF (este) | 4,65B / 5,12B declarados | no disponible | Apache 2.0 | GGUF (K-quants) | Cuatro niveles de cuantizacion; multimodal segun etiquetas |
| google/gemma-4-E2B-it (base) | 5,12B declarados | no disponible | Apache 2.0 | safetensors (presumible) | Modelo original sin cuantizar; referencia de calidad |
| ggufvault/gemma-4-E2B-it-i1-GGUF | mismos | no disponible | Apache 2.0 | GGUF (iQuant) | Variantes IQ4_NL, IQ4_XS, IQ3_M, etc. del mismo autor |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de precision respecto al modelo base; la model card afirma que Q8_0 es practicamente indistinguible de BF16, pero no aporta mediciones que lo respalden.
- No se han publicado benchmarks del modelo cuantizado ni del base en la informacion disponible, por lo que el rendimiento real en tareas concretas no esta verificado.
- Existe una discrepancia entre el numero de parametros de los metadatos del Hub (4,65B) y la model card (5,12B); conviene verificar el comportamiento real antes de dimensionar infraestructura.
- Las capacidades multimodales solo estan sugeridas por etiquetas; la model card no documenta modulos de vision ni ejemplos de uso imagen-texto.
- No se especifican los idiomas soportados, lo que impide garantizar calidad en castellano u otras lenguas.
- Riesgo de alucinacion inherente a los modelos generativos; no se documentan mitigaciones especificas.
- Sesgos conocidos: no disponible.
- La licencia Apache 2.0 permite uso comercial, pero al ser una cuantizacion de un modelo de Google conviene revisar los terminos del modelo base por si imponen condiciones adicionales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo dia (14 de diciembre de 2026), por lo que no hay evidencia de uso en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/gemma-4-E2B-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Linea upstream: https://huggingface.co/google/gemma-4-E2B
- Variantes iQuant: https://huggingface.co/ggufvault/gemma-4-E2B-it-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
