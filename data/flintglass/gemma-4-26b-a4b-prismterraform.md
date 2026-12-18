# flintglass/Gemma-4-26B-A4B-PrismTerraform

## Resumen

`flintglass/Gemma-4-26B-A4B-PrismTerraform` es un adaptador PEFT LoRA de tipo SFT publicado por el usuario flintglass sobre el modelo base `google/gemma-4-26b-a4b-it`. Su propósito es la síntesis de Terraform HCL2 de producción para infraestructura multi-cloud (AWS, GCP y Azure), con énfasis en validación sintáctica mediante AST de `python-hcl2`, corrección de referencias cruzadas, endurecimiento de seguridad en la nube e higiene de HCL2 moderno.

El adaptador se entrenó sobre el corpus `flintglass/PrismTerraform-Hard-Corpus` (3.200 ejemplos de entrenamiento, 300 de validación y 500 de test ciego en dominios no vistos) y se distribuye con licencia Apache-2.0. El repositorio ocupa 0,3 GB y contiene únicamente los pesos del adaptador en formato safetensors, no el modelo completo. Existe además una versión cuantizada en GGUF publicada en un repositorio separado para su uso con llama.cpp y Ollama.

Su relevancia radica en que, según los datos del autor, el adaptador mejora en 10 puntos porcentuales el All-Pass@1 del modelo base en el conjunto de test ciego (89,40 % frente a 79,40 %), superando también a varios modelos frontera evaluados en cero-shot sobre la misma tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT LoRA sobre transformer MoE (modelo base `google/gemma-4-26b-a4b-it`) |
| Parametros totales | No disponible para el adaptador; el modelo base se denomina 26B |
| Parametros activos | No disponible (el modelo base es MoE, sufijo A4B sugiere ~4B activos, dato no confirmado en la informacion proporcionada) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF disponible en repositorio separado (`flintglass/Gemma-4-26B-A4B-PrismTerraform-GGUF`); cuantizaciones concretas no disponibles |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador PEFT LoRA); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (PEFT) entrenado mediante SFT sobre el modelo base `google/gemma-4-26b-a4b-it`, que es un transformer con arquitectura de mezcla de expertos (MoE). El adaptador no modifica la arquitectura del modelo base; se carga por encima de él mediante la librería `peft` de Hugging Face. El repositorio del adaptador ocupa 0,3 GB, lo que confirma que solo contiene los pesos del adaptador y no el modelo completo.

El entrenamiento se realizó sobre el corpus `flintglass/PrismTerraform-Hard-Corpus`, compuesto por 3.200 ejemplos de entrenamiento, 300 de validación y 500 de test ciego en dominios de infraestructura no vistos. Según la model card, tanto el corpus de entrenamiento como el de test se generaron de forma sintética mediante un pipeline oráculo dual con verificación por AST de `python-hcl2`, análisis de grafo de referencias cruzadas, comprobaciones de seguridad en la nube e higiene de HCL2. El checkpoint se seleccionó estrictamente sobre validación (mejor época: 1; All-Pass@1 en validación: 95,33 %). No se menciona el uso de RLHF ni DPO en la información proporcionada.

## Capacidades

- Generación de código Terraform HCL2 para AWS, GCP y Azure.
- Síntesis de infraestructura como código (IaC) con verificación sintáctica implícita (AST de `python-hcl2`).
- Gestión de referencias cruzadas entre recursos, variables, outputs y módulos de Terraform.
- Aplicación de prácticas de endurecimiento de seguridad en la nube (security hardening).
- Higiene de HCL2 moderno (formato, estructura, convenciones).
- Generación de texto en inglés.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito (etiquetas think) en la información proporcionada.

## Casos de uso

- Generación de módulos de Terraform para AWS: el adaptador puede producir definiciones HCL2 de recursos, variables y outputs para infraestructura AWS, con referencias cruzadas coherentes y prácticas de seguridad aplicadas, gracias al entrenamiento específico sobre el corpus verificado por AST.
- Provisión de infraestructura en GCP y Azure: el modelo cubre los tres proveedores cloud principales, lo que permite generar configuraciones multi-cloud desde una misma herramienta sin cambiar de modelo.
- Revisión y endurecimiento de seguridad de configuraciones Terraform existentes: el adaptador incorpora criterios de security hardening en su entrenamiento, por lo que puede proponer mejoras sobre configuraciones que no cumplen buenas prácticas.
- Integración en pipelines de CI/CD para IaC: el modelo puede generar o completar fragmentos de Terraform en flujos automatizados, reduciendo el tiempo de escritura manual de infraestructura repetitiva.
- Asistencia a equipos DevOps en la creación de módulos reutilizables: el adaptador puede generar esqueletos de módulos con estructura HCL2 moderna y referencias correctas entre variables y recursos.
- Generación de configuraciones de infraestructura para entornos de desarrollo y staging: útil para prototipar rápidamente infraestructura cloud con sintaxis válida antes de revisión humana.
- Documentación y ejemplos de Terraform: el modelo puede producir fragmentos de HCL2 comentados y estructurados para documentación técnica interna.

## Benchmarks y rendimiento

Resultados en el conjunto de test ciego `hard_test` (n = 500, dominios de infraestructura cloud no vistos, decodificación greedy con temperatura 0,0), según la model card:

| Modelo | All-Pass@1 | HCL2 valido | Refs y contrato | Seguridad cloud | Higiene HCL2 | Tokens medios |
|---|---:|---:|---:|---:|---:|---:|
| `flintglass/Gemma-4-26B-A4B-PrismTerraform` (entrenado) | 89,40 % | 92,20 % | 90,80 % | 91,20 % | 91,80 % | 1206,8 |
| `google/gemma-4-26b-a4b-it` (base) | 79,40 % | 82,20 % | 79,60 % | 82,20 % | 81,80 % | 1297,2 |
| `GPT-OSS-120B` | 87,60 % | 90,80 % | 88,20 % | 90,80 % | 90,20 % | 1220,3 |
| `Qwen3.6-35B-A3B` | 84,20 % | 87,40 % | 85,00 % | 87,20 % | 86,80 % | 1238,1 |
| `DeepSeek-V3.2` | 79,40 % | 80,80 % | 80,20 % | 80,80 % | 80,00 % | 1230,1 |
| `Qwen3.8-27B` | 72,60 % | 75,20 % | 73,20 % | 75,20 % | 74,60 % | 1174,0 |
| `Gemma-4-31B-IT` | 66,20 % | 67,80 % | 67,00 % | 67,80 % | 67,00 % | 1278,0 |

El adaptador supera al modelo base en 10,00 puntos porcentuales en All-Pass@1 y reduce la longitud media de salida en un 7,0 %. Los modelos frontera se evaluaron en cero-shot sin ajuste sobre el corpus.

## Requisitos de hardware

- VRAM para inferencia: no disponible en la información proporcionada. Al ser un adaptador LoRA sobre un modelo base de 26B, los requisitos de VRAM son los del modelo base completo más el pequeño sobrecoste del adaptador (0,3 GB en disco).
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible en la información proporcionada; depende del modelo base y de la cuantización elegida.
- Opciones de despliegue: PEFT + Transformers (según el ejemplo de la model card); llama.cpp y Ollama mediante la versión GGUF publicada en repositorio separado.
- Latencia y throughput: no disponibles. La model card reporta una reducción del 7,0 % en tokens medios generados respecto al modelo base (1206,8 frente a 1297,2), lo que sugiere una mejora proporcional en coste de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-Pass@1 (hard_test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `flintglass/Gemma-4-26B-A4B-PrismTerraform` | Adaptador LoRA sobre base 26B | No disponible | 89,40 % | Apache-2.0 | Hugging Face (adaptador + GGUF) |
| `google/gemma-4-26b-a4b-it` (base) | 26B (MoE) | No disponible | 79,40 % | No disponible en la informacion proporcionada | Hugging Face |
| `GPT-OSS-120B` | 120B | No disponible | 87,60 % | No disponible en la informacion proporcionada | No disponible |
| `Qwen3.6-35B-A3B` | 35B (MoE, ~3B activos) | No disponible | 84,20 % | No disponible en la informacion proporcionada | No disponible |
| `Gemma-4-31B-IT` | 31B | No disponible | 66,20 % | No disponible en la informacion proporcionada | No disponible |

El adaptador obtiene el mejor All-Pass@1 de la comparativa pese a apoyarse en un modelo base de menor tamaño que GPT-OSS-120B. La comparativa se limita a la tarea específica de Terraform HCL2 evaluada en el test ciego del autor.

## Limitaciones y advertencias

- El adaptador está especializado exclusivamente en Terraform HCL2 para AWS, GCP y Azure; su rendimiento en otras tareas de generación de texto o código no está documentado y probablemente se degrade respecto al modelo base.
- El modelo solo soporta inglés según la model card.
- Los datos de entrenamiento y test son sintéticos y generados por el mismo pipeline oráculo; aunque los dominios son disjuntos, esto puede introducir sesgos de distribución hacia los patrones del generador.
- No se han publicado datos sobre sesgos, tasas de alucinación fuera del dominio Terraform ni comportamiento en contextos largos.
- La longitud de contexto no está documentada en la información proporcionada.
- El uso comercial está permitido por la licencia Apache-2.0, pero el modelo base `google/gemma-4-26b-a4b-it` tiene su propia licencia que debe verificarse por separado antes de desplegar en producción.
- El adaptador requiere cargar el modelo base completo; no es un modelo autónomo.
- Los benchmarks comparativos con modelos frontera se realizaron en cero-shot sin ajuste sobre el corpus, lo que favorece al adaptador especializado en la comparación directa.

## Enlaces

- Repositorio Hugging Face del adaptador: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismTerraform
- Repositorio GGUF: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismTerraform-GGUF
- Corpus de entrenamiento y evaluación: https://huggingface.co/datasets/flintglass/PrismTerraform-Hard-Corpus
- Modelo base: https://huggingface.co/google/gemma-4-26b-a4b-it
