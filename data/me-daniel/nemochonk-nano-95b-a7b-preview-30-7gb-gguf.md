# Me-Daniel/NemoChonk-Nano-95B-A7B-Preview-30.7GB-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview es un modelo de lenguaje de tipo mixture-of-experts (MoE) de 95.192 millones de parametros totales y 6,7 mil millones de parametros activos por token, desarrollado por Mistral en colaboracion con NVIDIA. Este repositorio concreto, publicado por el usuario Me-Daniel, contiene cuantizaciones GGUF del modelo original `mistralai/NemoChonk-Nano-95B-A7B-Preview` optimizadas para ejecutarse en llama.cpp sobre GPUs NVIDIA y Apple Silicon (Macs con memoria unificada).

La relevancia de esta publicacion radica en que ofrece cuatro archivos GGUF de distinto tamano (26,8 GB, 30,7 GB, 36,3 GB y 41,4 GB) con una metodologia de cuantizacion propia (denominada DMix) que mezcla tipos de cuantizacion por capa y preserva pesos MXFP4 originales en determinadas proyecciones. El autor reporta divergencias KL frente al modelo original de 0,046 a 0,127 segun el archivo, con un rendimiento en GSM8K e IFEval practicamente identico al original en los archivos de mayor tamano.

La arquitectura combina 8 capas de atencion con 32 capas recurrentes de estado fijo, lo que hace que el coste de contexto largo sea muy bajo: pasar de 32K a 128K tokens de contexto solo requiere aproximadamente 1,1 GiB adicionales de memoria. El modelo es solo de texto y requiere llama.cpp release b13445 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) con 8 capas de atencion y 32 capas recurrentes de estado fijo |
| Parametros totales | 95.192.439.439 (95,19B) |
| Parametros activos | 6,7B por token |
| Longitud de contexto | 32K y 128K evaluados (128K requiere ~1,1 GiB mas que 32K) |
| Tipos de cuantizacion | GGUF mixto: DMix-IQ2_XXS (~2,25 bpw), DMix-Q2_K (~2,55 bpw), DMix-Q3_K_S (~3,05 bpw), y un cuarto archivo de ~3,45 bpw; incluye pesos MXFP4 originales en algunas capas |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (license: other) |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano en disco | 26,8 GB / 30,3 GB / 34,4 GB / 41,1 GB segun archivo |
| Memoria GPU (solo pesos) | 26,3 / 29,8 / 35,4 / 40,5 GB (la tabla de embeddings de 0,5-0,9 GB permanece en RAM del sistema) |
| Requisito de runtime | llama.cpp b13445 o superior |
| Modalidad | Solo texto |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 95B parametros totales con 6,7B activos por token. La innovacion estructural mas destacable es la hibridacion entre capas: solo 8 capas emplean atencion clasica con cache creciente, mientras que 32 capas utilizan un mecanismo recurrente de estado fijo. Esta combinacion reduce drasticamente el coste de memoria del contexto largo, de modo que duplicar la ventana de 32K a 128K solo anade aproximadamente 1,1 GiB.

Los archivos GGUF de este repositorio no son cuantizaciones estandar: el autor aplica una tecnica propia de mezcla de tipos de cuantizacion por capa (DMix) y, en el archivo de 41,4 GB, mantiene sin modificar los pesos MXFP4 originales de Mistral en las proyecciones down de los expertos de 5 capas. El archivo de 26,8 GB parte de la cuantizacion UD-IQ2_XXS de Unsloth con las proyecciones up de los expertos recodificadas por el autor. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni si hubo fases de RLHF o DPO en el modelo original.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Razonamiento matematico: evaluado en GSM8K con 0,950 a 0,975 de acierto segun archivo, frente a 0,960 del original.
- Seguimiento de instrucciones: evaluado en IFEval con 0,865 a 0,900, frente a 0,905 del original.
- Contexto largo de hasta 128K tokens con coste de memoria reducido gracias a las capas recurrentes.
- Ejecucion en llama.cpp con soporte para GPUs NVIDIA y Apple Silicon (Metal).
- Capacidades multilingues: no disponible.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Vision y audio: no soportados (modelo solo de texto).

## Casos de uso

- Inferencia local en estaciones de trabajo con GPU de 32 GB: el archivo de 30,7 GB cabe en una RTX 5090 con 29,2 GiB de VRAM a 32K de contexto y 30,3 GiB a 128K, dejando 2,6 y 1,5 GiB libres respectivamente. Adecuado para desarrolladores que quieran un MoE de 95B sin servidor dedicado.
- Despliegue en servidores con A100 40GB: el mismo archivo de 30,7 GB ocupa 29,2-30,3 GiB de los 40 GiB disponibles, con margen para procesos auxiliares y cache KV.
- Ejecucion en Mac con 48 o 64 GB de memoria unificada: el archivo de 30,7 GB usa aproximadamente 28,3-29,5 GiB en un Mac de 48 GB, y el de 41,4 GB unos 38,3-39,4 GiB en un Mac de 64 GB. El autor reporta unos 22 tokens por segundo generando en un M5 Pro de 48 GB con flash attention y cache F16.
- Razonamiento matematico en produccion con requisitos de fidelidad: los archivos de 30,7 GB y 41,4 GB igualan o superan ligeramente al original en GSM8K (0,965 y 0,975 frente a 0,960), lo que los hace aptos para tareas de resolucion de problemas numericos donde la cuantizacion agresiva degradaria el resultado.
- Procesamiento de documentos largos: la ventana de 128K con solo 1,1 GiB adicional de cache permite analizar contratos, informes o codebases extensos en una sola pasada en GPUs de 40-48 GB.
- Integracion en pipelines CI/CD o herramientas de desarrollo local: al ejecutarse sobre llama.cpp b13445+, puede embeberse en scripts de linea de comandos o servidores locales sin dependencias de APIs externas.
- Escenarios con restricciones de VRAM (24 GB): el archivo de 26,8 GB con `--fit` de llama.cpp mueve capas de expertos a RAM del sistema, permitiendo ejecutar el modelo en una GPU de 24 GB con 32 GB o mas de RAM, a costa de velocidad no medida.

## Benchmarks y rendimiento

Divergencia KL media frente al modelo original (menor es mejor), sobre respuestas del propio modelo a prompts held-out:

| Archivo | Memoria GPU | KL |
|---|---|---|
| 26,8 GB (DMix-IQ2_XXS) | 26,3 GB | 0,127 |
| 30,7 GB (DMix-Q2_K) | 29,8 GB | 0,092 |
| 36,3 GB | 35,4 GB | 0,105 |
| 41,4 GB (DMix-Q3_K_S) | 40,5 GB | 0,0460 |

Comparacion con cuantizaciones publicas de referencia: el archivo de 26,8 GB tiene un KL un 24% inferior al de Unsloth UD-IQ2_XXS del mismo tamano (0,168); el de 41,4 GB mejora el KL de Unsloth UD-IQ3_XXS (0,0537) usando 0,32 GB menos de memoria GPU.

Rendimiento en tareas (200 prompts cada una; original: GSM8K 0,960, IFEval 0,905):

| Archivo | GSM8K | IFEval |
|---|---|---|
| 26,8 GB | 0,950 | 0,865 |
| 30,7 GB | 0,965 | 0,870 |
| 36,3 GB | 0,955 | 0,875 |
| 41,4 GB | 0,975 | 0,900 |

El autor indica que en GSM8K no se detecta diferencia significativa frente al original en ningun archivo; en IFEval la perdida del archivo de 26,8 GB si es detectada por el test, mientras que en los otros tres no hay diferencia clara (el de 30,7 GB queda cerca del umbral con -0,035, intervalo de confianza al 95% de -0,075 a +0,005).

## Requisitos de hardware

- VRAM para inferencia (solo pesos, sin cache): 26,3 GB (26,8 GB), 29,8 GB (30,7 GB), 35,4 GB (36,3 GB) y 40,5 GB (41,4 GB). La tabla de embeddings (0,5-0,9 GB) permanece en RAM del sistema.
- GPU recomendadas segun el autor:
  - RTX 5090 (32 GB): archivo de 30,7 GB (29,2 GiB a 32K, 30,3 GiB a 128K) o 26,8 GB si se comparte la GPU con otras aplicaciones.
  - A100 40GB: archivo de 30,7 GB.
  - RTX 6000 Ada, RTX PRO 6000, L40S, A6000 (48 GB o mas): archivo de 41,4 GB (39,1 GiB a 32K, 40,3 GiB a 128K).
  - GPU de 24 GB con 32 GB o mas de RAM del sistema: archivo de 26,8 GB con `--fit` de llama.cpp, moviendo parte de los expertos a RAM (mas lento, velocidad no medida).
- Apple Silicon: Mac de 48 GB con archivo de 30,7 GB (~28,3-29,5 GiB de los 32 o 36 GiB que asigna por defecto); Mac de 64 GB o mas con archivo de 41,4 GB (~38,3-39,4 GiB). En un M5 Pro de 48 GB el archivo de 30,7 GB (version anterior) generaba a unos 22 tokens por segundo con flash attention activado, cache F16 y un slot.
- Opciones de despliegue: llama.cpp (release b13445 o superior), con soporte Metal en Mac y CUDA en NVIDIA. No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: solo se reporta el dato de ~22 tokens/s en M5 Pro de 48 GB; no hay mediciones de throughput para GPUs NVIDIA.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview (original, Mistral + NVIDIA) | 95B totales / 6,7B activos | 128K | mistral-5-ecosystem-open-weight-license | Referencia de calidad; GSM8K 0,960, IFEval 0,905 |
| Este repo (GGUF DMix, 30,7 GB) | 95B / 6,7B activos | 128K | mistral-5-ecosystem-open-weight-license | KL 0,092; GSM8K 0,965; IFEval 0,870 |
| Unsloth UD-IQ2_XXS (26,8 GB) | 95B / 6,7B activos | 128K | misma licencia | KL 0,168, peor que el archivo de 26,8 GB de este repo (0,127) |
| Unsloth UD-IQ3_XXS | 95B / 6,7B activos | 128K | misma licencia | KL 0,0537; requiere 0,32 GB mas de VRAM que el archivo de 41,4 GB de este repo (KL 0,0460) |
| Qwen4-35B-A3B (GGUF de 20 GB, mismo autor) | 35B / 3B activos | no disponible | no disponible | Alternativa para GPUs de 24 GB o Mac de 32 GB donde NemoChonk no cabe entero |

## Limitaciones y advertencias

- Modelo solo de texto: no soporta vision, audio ni otras modalidades.
- El archivo de 26,8 GB presenta una perdida detectable en IFEval (0,865 frente a 0,905 del original) y un KL de 0,127, el mas alto de los cuatro; para tareas sensibles al seguimiento de instrucciones conviene usar los archivos de 30,7 GB o superiores.
- El archivo de 30,7 GB queda cerca del umbral de diferencia significativa en IFEval (-0,035, IC 95% -0,075 a +0,005), por lo que puede haber una degradacion pequena no concluyente.
- En GPUs de 24 GB, el despliegue con `--fit` implica mover capas de expertos a RAM del sistema; la penalizacion de velocidad no ha sido medida por el autor.
- En Macs de 48 GB, el limite por defecto de memoria GPU (32 o 36 GiB) puede requerir ajustar `sudo sysctl iogpu.wired_limit_mb=<MB>`; el ajuste no persiste tras reiniciar.
- La licencia `mistral-5-ecosystem-open-weight-license` es de tipo "other": es necesario revisar el archivo LICENSE.md del repositorio base para conocer las restricciones exactas de uso comercial.
- No hay informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion especifico del modelo.
- El repositorio ocupa 314,8 GB en total (incluye los cuatro archivos GGUF y figuras); descargar solo el archivo necesario.
- Los nombres de los archivos de 30,7 GB y 41,4 GB no coinciden exactamente con su tamano en disco actual (30,3 GB y 41,1 GB) por compatibilidad de enlaces.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Me-Daniel/NemoChonk-Nano-95B-A7B-Preview-30.7GB-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Alternativa del mismo autor para 24 GB: https://huggingface.co/Me-Daniel/Qwen4-35B-A3B-GGUF
- Licencia: LICENSE.md dentro del repositorio de Hugging Face.
