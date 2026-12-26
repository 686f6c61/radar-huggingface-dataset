# AtomicChat/Qwen4-35B-A3B-Uncensored-GSQ-RCO-GGUF

## Resumen

AtomicChat/Qwen4-35B-A3B-Uncensored-GSQ-RCO-GGUF es un paquete de cuantizaciones GGUF en formato llama.cpp de un modelo Mixture-of-Experts (MoE) derivado de Qwen4, en su variante de 35 000 millones de parametros totales y aproximadamente 3 000 millones activos por token (segun la denominacion A3B). El modelo base es AtomicChat/Qwen4-35B-A3B-Uncensored-BF16, una version "uncensored" (sin los filtros de rechazo habituales) del modelo Qwen4, y este repositorio publica 24 builds GGUF en dos familias de cuantizacion propietarias del autor, GSQ y RCO, junto con un adaptador Repair LoRA de rango 8 compartido.

El repositorio esta orientado a la ejecucion local en llama.cpp y a despliegues con recursos limitados: los ficheros van desde 21,48 GB (IQ1_S) hasta 34,01 GB (IQ4_XS), lo que permite ejecutar el modelo en GPUs de consumo de 24 GB con cuantizaciones de 2 a 3 bits y en GPUs profesionales sin problema. La relevancia actual radica en la combinacion de una arquitectura MoE eficiente en computo (solo ~3B parametros activos) con cuantizaciones agresivas que reducen el peso en disco mas de un 70 % respecto al BF16, manteniendo una coincidencia top-1 superior al 92 % en la mayoria de variantes.

El modelo se publica bajo licencia Apache 2.0, con 354 212 descargas y 69 likes en el momento de la consulta. No hay informacion publicada en el repositorio sobre longitud de contexto, idiomas soportados ni resultados de benchmarks estandar (MMLU, HumanEval, etc.).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), segun la denominacion del modelo (Qwen4-35B-A3B) |
| Parametros totales | ~35 000 millones (segun el nombre del modelo; recuento no verificado por el autor del repositorio) |
| Parametros activos | ~3 000 millones (segun la denominacion A3B; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF en dos familias: GSQ y RCO; niveles IQ1_S, IQ2_XXS, IQ2_XS, IQ2_S, Q2_K_XL, IQ3_XXS, IQ3_S, IQ4_XS (24 builds en total) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base esta en BF16 (safetensors) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de tipo Mixture-of-Experts: segun la nomenclatura "35B-A3B", el modelo contiene del orden de 35 000 millones de parametros totales de los que solo alrededor de 3 000 millones se activan por token, lo que reduce drasticamente el coste computacional de la inferencia frente a un modelo denso del mismo tamano. No se dispone en la informacion proporcionada de detalles sobre el numero de expertos, la estrategia de enrutamiento, la dimension del estado oculto, el numero de capas ni la atencion utilizada (estandar o lineal).

Respecto al entrenamiento, el repositorio no documenta el dataset, el numero de tokens vistos, la composicion de datos ni si hubo etapas de RLHF, DPO o alineamiento. La unica informacion relevante es que se trata de una variante "uncensored" del modelo Qwen4 de base, es decir, con los comportamientos de rechazo eliminados mediante un ajuste posterior, y que AtomicChat publica un adaptador "Repair LoRA" de rango 8 que corrige la degradacion introducida por ese proceso de "des-censura". Como innovacion tecnica destacable, este repositorio introduce dos familias de cuantizacion propias del autor, GSQ y RCO, con metricas declaradas de coincidencia top-1 y divergencia KL frente a la version BF16 con el LoRA de reparacion ya fusionado.

Las metricas publicadas de fidelidad de cuantizacion (sobre 42 987 tokens de validacion) son las siguientes: IQ1_S alcanza 86,07 % de coincidencia top-1 (KL 0,11498); IQ2_XXS 92,03 % (KL 0,04470); IQ2_XS 93,00 % (KL 0,03774); IQ3_S 93,10 % (KL 0,03634); IQ4_XS 94,42 % (KL 0,02337). Ademas, la build IQ3_S-GSQ con el adaptador Repair respondio correctamente 260 de 300 preguntas de un panel de tareas propio del autor.

## Capacidades

- Generacion de texto autoregresiva en ingles y, presumiblemente, otros idiomas (los idiomas no estan declarados en el repositorio).
- Razonamiento y respuesta a preguntas: el panel interno del autor mide 260/300 respuestas correctas con la build IQ3_S-GSQ.
- Arquitectura MoE con ~3B parametros activos, lo que reduce la latencia por token frente a modelos densos de 35B.
- Comportamiento "uncensored": el modelo no aplica los filtros de rechazo tipicos de modelos alineados, aunque con un adaptador Repair LoRA que mitiga la degradacion asociada.
- Compatibilidad con llama.cpp y derivados (Ollama, LM Studio, entre otros) al estar en formato GGUF.
- Soporte de tool calling, agentes, vision o modo de razonamiento extendido (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Ejecucion local en estaciones de trabajo con GPU de consumo: las cuantizaciones IQ2 e IQ3 (21-28 GB) permiten cargar el modelo en una RTX 4090 de 24 GB o en dos GPUs de 16 GB, lo que hace viable un asistente de texto de 35B en escritorio sin conexion a la nube.
- Inferencia en servidores con una sola GPU profesional: con IQ4_XS (34 GB) el modelo cabe en una A100 40 GB o H100 80 GB y ofrece una coincidencia top-1 del 94,4 % respecto al BF16, suficiente para tareas de generacion de texto de proposito general.
- Entornos con restricciones de cumplimiento o censura editorial: al ser una variante "uncensored", es adecuado para investigacion sobre comportamiento de modelos, estudios de seguridad y generacion de contenido sin los rechazos por defecto, siempre que se asuma la responsabilidad del contenido producido.
- Prototipado rapido con llama.cpp: la disponibilidad de 24 builds permite elegir el compromiso tamano/calidad segun el hardware sin reentrenar ni reconvertir, lo que agiliza pruebas de concepto.
- Investigacion sobre cuantizacion: el repositorio publica metricas de coincidencia top-1 y KL por build (GSQ y RCO), lo que lo convierte en un banco de pruebas para estudiar el impacto de la cuantizacion extrema en modelos MoE.
- Integracion en aplicaciones de escritorio: al existir un binario GGUF y un adaptador Repair LoRA separado, se puede integrar en clientes de chat locales (Atomic Chat, LM Studio, Ollama) para asistentes de escritorio.
- Generacion de codigo o texto tecnico de proposito general: el modelo base es un Qwen4, familia conocida por su rendimiento en codigo, aunque el repositorio no publica benchmarks especificos; debe validarse antes de uso en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo publica metricas internas de fidelidad de cuantizacion frente a la version BF16 con Repair LoRA, medidas sobre 42 987 tokens de validacion:

| Build | Tamano | Coincidencia top-1 | KL medio |
|---|---:|---:|---:|
| IQ1_S-GSQ | 21,48 GB | 86,07 % | 0,11498 |
| IQ2_XXS-GSQ | 24,12 GB | 92,03 % | 0,04470 |
| IQ2_XS-GSQ | 26,09 GB | 93,00 % | 0,03774 |
| IQ2_S-GSQ | 24,91 GB | 92,19 % | 0,04444 |
| Q2_K_XL-GSQ | 25,98 GB | 92,69 % | 0,04057 |
| IQ3_XXS-GSQ | 27,06 GB | 93,05 % | 0,03755 |
| IQ3_S-GSQ | 28,13 GB | 93,10 % | 0,03634 |
| IQ4_XS-GSQ | 34,01 GB | 94,42 % | 0,02337 |

Las variantes RCO presentan valores practicamente identicos (diferencia inferior al 0,1 % en top-1). Adicionalmente, el autor informa de que la build IQ3_S-GSQ con el adaptador Repair respondio correctamente 260 de 300 preguntas de un panel de tareas propio, sin especificar la composicion de dicho panel.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 21,5 GB (IQ1_S) y 34 GB (IQ4_XS) solo para los pesos, mas el overhead de la ventana de contexto y las capas KV, que en modelos MoE de este tamano suele anadir varios GB adicionales.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para las builds IQ3_S e IQ4_XS; una RTX 4090 (24 GB) solo admite IQ1_S e IQ2_XXS con margen escaso; para IQ2_XS o superiores en consumo se recomienda repartir capas entre dos GPUs (por ejemplo, 2 x RTX 4090 o 2 x RTX 3090).
- Cabe en GPU de consumo: si, en RTX 4090 con builds IQ1_S e IQ2_XXS; en GPUs de 16 GB (RTX 4080, 4060 Ti) no cabe completo y requeriria offload parcial a CPU o una cuantizacion aun mas agresiva no disponible en este repositorio.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama, LM Studio y otros frontends compatibles con GGUF; el adaptador Repair LoRA se carga por separado en llama.cpp junto con el GGUF elegido.
- Latencia y throughput estimados: no disponible. Al tratarse de un MoE con ~3B parametros activos, la velocidad deberia ser superior a la de un modelo denso de 35B en el mismo hardware, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizaciones | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AtomicChat/Qwen4-35B-A3B-Uncensored-GSQ-RCO-GGUF | ~35B totales / ~3B activos | no disponible | GGUF (IQ1 a IQ4) | Apache 2.0 | Hugging Face, llama.cpp |
| AtomicChat/Qwen4-35B-A3B-Uncensored-Strata-GSQ-RCO | ~35B totales / ~3B activos | no disponible | GGUF | Apache 2.0 | Hugging Face |
| AtomicChat/Qwen4-35B-A3B-Uncensored-Basalt (v6) | ~35B totales / ~3B activos | no disponible | GGUF | Apache 2.0 | Hugging Face |
| AtomicChat/Qwen4-35B-A3B-Uncensored-BF16 (modelo base) | ~35B totales / ~3B activos | no disponible | BF16 (safetensors) | Apache 2.0 | Hugging Face |

Los modelos comparables disponibles en el ecosistema son las otras variantes publicadas por el mismo autor (Strata, Basalt v6 y el BF16 base); no se dispone de informacion sobre modelos de terceros equivalentes con las mismas caracteristicas.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo es una variante "uncensored" ajustada para eliminar rechazos; es esperable que reproduzca sesgos y contenido inapropiado sin las salvaguardas habituales del modelo base.
- Riesgo de alucinacion: no hay datos publicados de evaluacion de alucinacion; en cuantizaciones IQ1_S e IQ2_XXS la fidelidad top-1 cae al 86 % y al 92 % respectivamente, lo que agrava el riesgo frente al BF16.
- Limitaciones de contexto e idioma: no se publica la longitud de contexto ni los idiomas soportados en el repositorio, por lo que no se puede garantizar su comportamiento en contextos largos o en castellano sin probarlo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base debe verificarse por si Qwen4 original introduce restricciones adicionales que no aparezcan en este repositorio.
- Caveat de produccion: las cuantizaciones IQ1/IQ2 son experimentales (el autor las denomina GSQ y RCO, sin documentar el metodo de cuantizacion); para uso en produccion se recomienda IQ3_S o IQ4_XS, que mantienen >93 % de coincidencia top-1.
- El adaptador Repair LoRA debe cargarse por separado en llama.cpp si se usan los GGUFs sin fusion; las builds Strata y Basalt ya lo incluyen.
- El tamano del repositorio (765,1 GB) es elevado: descargar solo el GGUF que se vaya a usar, no el repo completo.
- El recuento de parametros indicado en el nombre del modelo no esta verificado por el autor del repositorio, segun la propia ficha de Hugging Face.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GSQ-RCO-GGUF
- Modelo base BF16: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-BF16
- Release Strata (GGUF con Repair incluido): https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-Strata-GSQ-RCO
- Release Basalt v6: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-Basalt
- Adaptador Repair LoRA (GGUF): https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GSQ-RCO-GGUF/resolve/main/Qwen4-35B-A3B-Uncensored-Repair-LoRA.gguf
- Guia de ejecucion local: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-uncensored-locally
- Sitio de Atomic Chat: https://atomic.chat/
- Discord de Atomic Chat: https://discord.gg/8wGSsvmg4V
- Repositorio GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Perfil en X de Atomic Chat: https://x.com/atomic_chat_hq
- API en aimlapi: https://aimlapi.com/lp/qwen4-35b-a3b-uncensored
