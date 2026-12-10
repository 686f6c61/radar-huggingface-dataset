# Kai-li-dev/Zunft-Gemma4-CPT-LoRA

## Resumen

Zunft-Gemma4-CPT-LoRA es un repositorio de adaptadores LoRA en formato GGUF publicados por Kai-li-dev (Kai-Li-Solo-Dev) para el harness de ingenieria de software Zunft. No contiene pesos de modelo base: distribuye unicamente dos adaptadores ligeros que se acoplan sobre los modelos oficiales Google Gemma 4 E4B IT y Gemma 4 12B IT. El objetivo es especializar dos roles concretos dentro de un pipeline de desarrollo asistido: un "Code Builder" (KP3) que implementa funciones de forma ciega y fail-stop, y un "Cold Auditor" (KP2b) que revisa de forma cruzada documentos de estructura, especificacion y diseno antes de que se escriba codigo.

El artefacto pesa aproximadamente 0,1 GB y el recuento de parametros reportado en safetensors es de 21.331.968, coherente con un adaptador de bajo rango y no con un modelo completo. La licencia declarada es Apache 2.0 para los pesos del adaptador v1, mientras que el harness Zunft se distribuye bajo PolyForm Small Business License 1.0.0. Esta separacion de licencias es relevante para equipos que quieran integrar el adaptador en productos comerciales sin las restricciones del harness.

El modelo resulta de interes ahora porque demuestra un patron de especializacion por rol mediante LoRA sobre modelos Gemma 4, con despliegue puramente local via `llama-server`. Frente a alternativas de un solo modelo generalista, la propuesta separa responsabilidades (generacion ciega frente a auditoria fria) y reduce el bucle de herramientas, lo que puede disminuir costes de inferencia y errores en cascada en flujos de ingenieria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA (bajo rango) sobre transformers Gemma 4; no se especifica la arquitectura interna del adaptador |
| Parametros totales | 21.331.968 (reportado en safetensors; corresponde al adaptador, no al modelo base) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | Hasta 12.288 tokens (Code Builder, `-c 12288`) y hasta 32.768 tokens (Cold Auditor, `-c 32768`) segun los comandos de ejemplo de la model card; limites del modelo base no especificados |
| Tipos de cuantizacion | Adaptadores en GGUF; modelos base de referencia en Q4_0 (E4B) y Q4_K_XL / QAT UD-Q4_K_XL (12B) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (pesos del adaptador v1); modelo base Gemma 4 bajo Apache 2.0; harness Zunft bajo PolyForm Small Business License 1.0.0 |
| Formato de pesos | GGUF (adaptadores LoRA); safetensors reportado en el repo |

## Arquitectura y entrenamiento

Los adaptadores se entrenan sobre los modelos base Google Gemma 4 E4B IT y Gemma 4 12B IT, que actuan como transformers de referencia. El adaptador de 4B se entrena en "Level 1", descrito como 3 narrativas de razonamiento fundacional y 7 narrativas de razonamiento clasico aplicado. El adaptador de 12B recibe "Level 1 + Level 2 CPT-style LoRA", es decir, un entrenamiento continuado (continued pre-training, CPT) de estilo LoRA sobre el modelo mayor. La model card no detalla el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion principal no esta en la arquitectura del adaptador sino en el diseno del harness que lo envuelve: Zunft es un entorno "fail-closed" que separa la implementacion ciega de funciones (sin bucle de herramientas) de la auditoria cruzada de documentos. Los adaptadores estan pensados para inyectar ese comportamiento disciplinado mediante `llama-server --lora`, manteniendo el modelo base congelado y el adaptador como capa fina y sustituible.

## Capacidades

- Generacion de codigo en modo "blind single-function": implementacion de una unica funcion sin acceso a herramientas ni bucle de correccion.
- Auditoria documental cruzada: revision de `structure_map.md`, `spec.md` y `design.md` antes de escribir codigo.
- Razonamiento clasico aplicado (narrativas de "critical thinking" segun los tags del repositorio).
- Comportamiento fail-stop: el adaptador esta disenado para detenerse ante ambiguedad en lugar de improvisar.
- Integracion con endpoints compatibles OpenAI (`/v1/chat/completions`) a traves de `llama-server`.
- Soporte de tool calling: no disponible de forma explicita; el diseno del Code Builder evita el bucle de herramientas.
- Capacidades multilingues: no disponible.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Implementacion de funciones aisladas en un pipeline de ingenieria: el adaptador de 4B (Code Builder) recibe una especificacion y devuelve una unica funcion sin bucle de herramientas, lo que encaja en entornos con presupuesto de inferencia ajustado y requisitos de determinismo.
- Auditoria previa a la escritura de codigo: el adaptador de 12B (Cold Auditor) revisa de forma cruzada los documentos de estructura, especificacion y diseno, detectando incoherencias antes de que el builder genere codigo.
- Despliegue local en estaciones de trabajo modestas: el Code Builder se ejecuta en GPUs de 6 GB o mas (por ejemplo RTX 2060) con contexto de 12.288 tokens, util para equipos que no pueden enviar codigo a la nube.
- Revision de diseno en equipos pequenos: el Cold Auditor con 32.768 tokens de contexto permite cargar varios documentos de diseno y contrastarlos en una sola pasada.
- Integracion en flujos CI/CD con `llama-server`: al exponer una API compatible con OpenAI, el adaptador puede conectarse a scripts de validacion que rechacen cambios sin auditoria previa.
- Prototipado de harness de agentes fail-closed: util como referencia para investigadores que quieran estudiar la separacion de roles builder/auditor con LoRA sobre Gemma 4.
- Formacion y experimentacion con CPT-LoRA: el repositorio sirve como ejemplo practico de adaptadores LoRA en GGUF para modelos Gemma 4, con comandos de despliegue reproducibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Code Builder (Gemma 4 E4B + adaptador): GPU con 6 GB o mas de VRAM, segun el ejemplo de la model card (RTX 2060).
- Cold Auditor (Gemma 4 12B + adaptador): GPU con 12 GB o mas de VRAM, segun el ejemplo (RTX 3060).
- Cabe en GPUs de consumo: si, en RTX 2060 (6 GB) para el 4B y RTX 3060 (12 GB) para el 12B; no se especifican requisitos para otras GPUs.
- Despliegue: `llama-server` con `--lora`, `-ngl 99`, `-fa on`, `-np 1` y `--jinja`; compatible con endpoints OpenAI.
- Latencia y throughput: no disponibles.
- Cuantizacion de referencia: Q4_0 para E4B y Q4_K_XL / QAT UD-Q4_K_XL para 12B.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Zunft-Gemma4-CPT-LoRA (este) | 21,3 M (adaptador) | 12.288 / 32.768 tokens | Apache 2.0 (adaptador) | GGUF LoRA | Requiere modelo base Gemma 4 aparte |
| Gemma 4 E4B IT (base) | no disponible en la informacion | no disponible | Apache 2.0 | GGUF | Modelo generalista sin especializacion por rol |
| Gemma 4 12B IT (base) | no disponible en la informacion | no disponible | Apache 2.0 | GGUF / safetensors | Modelo generalista sin especializacion por rol |

No se dispone de datos de benchmarks ni de otros adaptadores comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no incluye pesos del modelo base: es imprescindible descargar por separado Gemma 4 E4B IT y Gemma 4 12B IT desde Google.
- El adaptador esta especializado en dos roles muy concretos (builder ciego y auditor documental); su rendimiento fuera de ese contexto no esta documentado.
- No se especifican idiomas soportados; el comportamiento multilingue es incierto.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de calidad frente a los modelos base.
- El harness Zunft usa PolyForm Small Business License 1.0.0, con restricciones para empresas grandes; el adaptador v1 es Apache 2.0, pero futuras versiones podrian cambiar de licencia.
- Riesgo de alucinacion inherente a los modelos Gemma 4 base; el diseno fail-stop mitiga pero no elimina este riesgo.
- La fecha de creacion del repositorio (2026-12-09) y el reducido numero de descargas (103) y likes (1) sugieren un proyecto muy reciente y con poca validacion comunitaria.
- No se documenta el proceso de entrenamiento (tokens, dataset, RLHF/DPO), lo que dificulta evaluar la robustez del adaptador.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Kai-li-dev/Zunft-Gemma4-CPT-LoRA
- Harness Zunft en GitHub: https://github.com/Kai-Li-Solo-Dev/Zunft
- Documentacion de concepto LoRA: https://github.com/Kai-Li-Solo-Dev/Zunft/blob/main/docs/lora-data-concept.md
- Ejemplo de configuracion `zunft.toml`: https://github.com/Kai-Li-Solo-Dev/Zunft/blob/main/zunft.toml.example
- Licencia del harness: https://github.com/Kai-Li-Solo-Dev/Zunft/blob/main/LICENSE
- Licencia comercial del harness: https://github.com/Kai-Li-Solo-Dev/Zunft/blob/main/COMMERCIAL-LICENSE.md
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Aviso de licencia Gemma 4: https://ai.google.dev/gemma/apache_2
