# Kai-li-dev/Zhiyi-Gemma4-CPT-LoRA

## Resumen

Zhiyi-Gemma4-CPT-LoRA es un repositorio de adaptadores LoRA en formato GGUF desarrollados por Kai-li-dev para el ecosistema Zunft, un harness de ingenieria de software asistida por IA con filosofia fail-closed. El repositorio no distribuye pesos base, sino dos adaptadores ligeros que se acoplan sobre modelos Gemma 4 oficiales de Google: uno para Gemma 4 E4B IT (rol Code Builder) y otro para Gemma 4 12B IT (rol Cold Auditor).

El adaptador de 4B esta orientado a la implementacion ciega de funciones individuales sin bucles de herramientas, mientras que el de 12B realiza revisiones cruzadas de documentos de especificacion y diseno antes de escribir codigo. La propuesta es relevante porque demuestra un patron de especializacion por LoRA sobre modelos abiertos para roles concretos dentro de un pipeline de agentes de codigo, con licencia Apache 2.0 y despliegue local mediante `llama-server`.

El tamano del repositorio es de 0,1 GB, lo que confirma que solo contiene los adaptadores y no los pesos completos de los modelos base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer (Gemma 4); arquitectura base no detallada en la informacion disponible |
| Parametros totales | No disponible (solo se distribuyen adaptadores LoRA; el recuento de parametros del repo no esta verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | Hasta 12288 tokens en el ejemplo de Code Builder (4B) y hasta 32768 tokens en el ejemplo de Cold Auditor (12B), segun la configuracion de `llama-server` documentada |
| Tipos de cuantizacion | Adaptadores en GGUF; modelos base referenciados en Q4_0 (E4B) y Q4_K_XL / QAT UD-Q4_K_XL (12B) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (adaptadores v1 y modelos base Gemma 4); el harness Zunft usa PolyForm Small Business License 1.0.0 |
| Formato de pesos | GGUF (adaptadores LoRA); pesos base en GGUF separados |

## Arquitectura y entrenamiento

Los adaptadores son LoRA (Low-Rank Adaptation) aplicados sobre modelos Gemma 4 de Google. El adaptador `gemma4-e4b-cpt-lora-level1.gguf` se entrena en "Level 1", descrito por el autor como 3 narrativas fundacionales y 7 narrativas aplicadas de razonamiento clasico, y se acopla a Gemma 4 E4B IT en cuantizacion Q4_0. El adaptador `gemma4-12b-cpt-lora-level12.gguf` combina Level 1 y Level 2 con un enfoque de entrenamiento continuado (CPT-style LoRA) y se acopla a Gemma 4 12B IT en Q4_K_XL.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El autor remite a la documentacion del repositorio Zunft (`docs/lora-data-concept.md`) para la filosofia de entrenamiento y los estudios de casos de fallo (denominados Inkling y k08).

## Capacidades

- Implementacion de funciones individuales en modo ciego (blind single-function implementation) con el adaptador de 4B, sin bucle de herramientas y con parada fail-stop.
- Revision cruzada en frio de documentos (`structure_map.md`, `spec.md`, `design.md`) antes de generar codigo, con el adaptador de 12B.
- Razonamiento clasico aplicado a tareas de ingenieria de software, segun la descripcion del autor.
- Integracion con el harness Zunft en modo hibrido o local_zone mediante endpoints compatibles con la API de chat completions.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Generacion de funciones aisladas en pipelines de CI: el adaptador de 4B implementa una unica funcion por invocacion sin bucle de herramientas, lo que encaja en tareas de generacion de codigo acotadas y verificables automaticamente.
- Revision de especificaciones antes de codificar: el adaptador de 12B audita de forma cruzada `structure_map.md`, `spec.md` y `design.md` con contexto de hasta 32768 tokens, adecuado para detectar inconsistencias entre documentos antes de iniciar la implementacion.
- Despliegue local en estaciones de trabajo modestas: el Code Builder de 4B esta pensado para GPUs con 6 GB o mas de VRAM (el autor cita una RTX 2060), lo que permite ejecutar el rol de generacion en hardware consumer.
- Auditoria en equipos con RTX 3060 o superiores: el Cold Auditor de 12B se documenta para GPUs de 12 GB o mas de VRAM, cubriendo revisiones de documentos largos en local.
- Orquestacion hibrida cloud/local: el harness Zunft permite configurar el auditor en modo cloud o local_zone y el builder en local, combinando ambos adaptadores en un mismo flujo.
- Prototipado de agentes fail-closed: el patron de parada ante fallo y ausencia de bucles de herramientas del adaptador de 4B sirve como base para disenar agentes que no encadenen acciones no verificadas.
- Evaluacion de tecnicas CPT-LoRA: el repositorio documenta niveles de entrenamiento (Level 1 y Level 1+2) utiles como referencia para equipos que quieran reproducir el enfoque.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el autor indica 6 GB o mas para el Code Builder de 4B (ejemplo con RTX 2060) y 12 GB o mas para el Cold Auditor de 12B (ejemplo con RTX 3060). No se proporcionan cifras de VRAM mas alla de esos ejemplos.
- GPU recomendadas: RTX 2060 (6 GB) para el adaptador de 4B; RTX 3060 (12 GB) para el de 12B. No se mencionan A100, H100 ni otras GPUs de datacenter.
- Cabe en GPU consumer: si, segun los ejemplos del autor.
- Opciones de despliegue: `llama-server` con `--lora`, `-ngl 99`, `-fa on`, `-np 1` y `--jinja`; integracion con el harness Zunft via `zunft.toml`. No se documentan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones comparables en la informacion proporcionada para establecer una comparativa con alternativas. Los modelos base referenciados (Gemma 4 E4B IT y Gemma 4 12B IT) son los unicos puntos de comparacion citados, sin metricas asociadas en la ficha.

## Limitaciones y advertencias

- El repositorio contiene solo adaptadores LoRA; es obligatorio descargar por separado los pesos base oficiales de Gemma 4 y acoplarlos con `llama-server --lora`.
- Los adaptadores estan especializados en roles concretos (Code Builder y Cold Auditor) dentro de Zunft; su comportamiento fuera de esos roles no esta documentado.
- No hay informacion sobre sesgos, riesgo de alucinacion ni evaluaciones de calidad en la informacion disponible.
- Los idiomas soportados no estan declarados.
- La licencia Apache 2.0 cubre los adaptadores v1 y los modelos base Gemma 4, pero el harness Zunft usa PolyForm Small Business License 1.0.0, con restricciones para empresas grandes; si se redistribuyen los pesos base junto a los adaptadores hay que conservar el copyright de Google y el archivo NOTICE.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.
- El contexto maximo documentado depende de la configuracion de `llama-server` (12288 y 32768 tokens en los ejemplos), no de un limite declarado del adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/Kai-li-dev/Zhiyi-Gemma4-CPT-LoRA
- Repositorio Zunft: https://github.com/Kai-Li-Solo-Dev/Zunft
- Documentacion de concepto LoRA: https://github.com/Kai-Li-Solo-Dev/Zunft/blob/main/docs/lora-data-concept.md
- Ejemplo de configuracion: https://github.com/Kai-Li-Solo-Dev/Zunft/blob/main/zunft.toml.example
- Licencia del harness: https://github.com/Kai-Li-Solo-Dev/Zunft/blob/main/LICENSE
- Licencia comercial: https://github.com/Kai-Li-Solo-Dev/Zunft/blob/main/COMMERCIAL-LICENSE.md
- Licencia Apache 2.0 de Gemma: https://ai.google.dev/gemma/apache_2
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
