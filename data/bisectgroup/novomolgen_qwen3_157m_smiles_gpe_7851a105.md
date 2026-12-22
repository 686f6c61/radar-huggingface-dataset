# bisectgroup/NovoMolGen_qwen3_157m_smiles_gpe_7851a105

## Resumen

NovoMolGen_qwen3_157m_smiles_gpe_7851a105 es un checkpoint de un modelo de lenguaje quimico preentrenado de la familia NovoMolGen, desarrollado por bisectgroup. Se basa en la arquitectura Qwen3 con 158,9 millones de parametros y esta especializado en generacion de moleculas representadas como cadenas SMILES, un formato textual estandar para describir estructuras quimicas. El modelo se distribuye bajo licencia Apache 2.0 y en formato safetensors compatible con la libreria transformers.

El checkpoint ha sido entrenado bajo parametrizacion muP (maximal-update parameterization) con anchura base d_base = 384, lo que implica que para esta variante con d_model = 768 es obligatorio aplicar un multiplicador de lectura logit_mult = 384 / 768 = 0.5. Sin esta correccion, la temperatura efectiva de muestreo es incorrecta. Por ello, el autor recomienda cargar el modelo mediante la funcion load_novomolgen, que instala el hook de escalado automaticamente, en lugar de usar AutoModelForCausalLM directamente.

Su relevancia radica en ser un modelo pequeno y ligero especializado en un dominio cientifico concreto (generacion molecular), lo que permite desplegarlo en hardware modesto para tareas de diseno de farmacos, filtrado de candidatos o generacion condicionada de estructuras quimicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con parametrizacion muP |
| Parametros totales | 158.906.112 (aproximadamente 159 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | no disponible (modelo de dominio quimico, no multilingue general) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer decoder-only de la familia Qwen3, con dimension de modelo d_model = 768 y 158,9 millones de parametros. Ha sido entrenado bajo parametrizacion muP (maximal-update parameterization) con anchura base d_base = 384, una tecnica que permite transferir hiperparametros de entrenamiento entre distintos anchos de red. Esto exige aplicar un factor de escala en la capa de lectura: logits = raw_logits * (384.0 / d_model), que para este checkpoint equivale a 0.5.

El dominio de entrenamiento es quimica molecular, concretamente generacion de cadenas SMILES. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El nombre del checkpoint incluye el sufijo "smiles_gpe_7851a105", que sugiere un entrenamiento especifico sobre SMILES con alguna variante de objetivo o configuracion (GPE), aunque el autor no detalla su significado en la model card.

## Capacidades

- Generacion de texto especializado en cadenas SMILES para representar moleculas.
- Generacion molecular no condicionada y potencialmente condicionada (segun el entrenamiento GPE, no detallado).
- Razonamiento de dominio quimico limitado al formato SMILES.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues generales: no disponibles (modelo de dominio).
- No se documenta modo thinking, vision ni audio.

## Casos de uso

- Generacion de moleculas candidatas en pipelines de descubrimiento de farmacos: el modelo produce cadenas SMILES que pueden filtrarse posteriormente con herramientas de quimioinformatica (RDKit) para evaluar propiedades como drug-likeness o sintetizabilidad.
- Aumento de datos para modelos predictivos de propiedades moleculares: generacion masiva de SMILES sinteticos para ampliar datasets de entrenamiento de modelos de QSAR.
- Exploracion de espacio quimico en investigacion academica: muestreo de estructuras novedosas con bajo coste computacional gracias a sus 159 M de parametros.
- Filtrado y priorizacion de librerias quimicas: generacion de variantes estructurales alrededor de scaffolds conocidos para ampliar librerias virtuales.
- Prototipado rapido en entornos con GPU consumer: su tamano permite inferencia en GPUs de gama media para experimentos de generacion molecular.
- Integracion en pipelines de quimica generativa como componente de generacion previo a validacion con docking molecular o simulacion.
- Educacion e investigacion en modelos de lenguaje cientificos: estudio de parametrizacion muP aplicada a dominios especializados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 320 MB para los pesos (159 M de parametros), mas overhead de activaciones y cache KV, tipicamente por debajo de 1-2 GB en funcion de la longitud de contexto.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema.
- Cabe en GPU consumer de gama baja y media sin dificultad.
- Opciones de despliegue: transformers con load_novomolgen (recomendado por el autor); text-generation-inference (el tag endpoints_compatible sugiere compatibilidad); llama.cpp u Ollama no estan documentados para este checkpoint.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NovoMolGen_qwen3_157m_smiles_gpe_7851a105 | 159 M | no disponible | Quimica (SMILES) | Apache 2.0 | Hugging Face |
| Qwen3 base (variantes pequenas) | ~0,6 B+ | no disponible | General | Apache 2.0 | Hugging Face |
| Modelos quimicos generativos tipo ChemGPT | no disponible | no disponible | Quimica (SMILES) | variable | Hugging Face |

No se dispone de datos comparativos de rendimiento entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El uso directo con AutoModelForCausalLM sin aplicar el multiplicador muP (logit_mult = 0.5) produce logits con temperatura efectiva incorrecta; es imprescindible usar load_novomolgen.
- Riesgo de generacion de SMILES invalidos o quimicamente inverosimiles; se recomienda validacion posterior con RDKit u otras herramientas.
- Sesgos conocidos: no documentados, pero al ser un modelo de dominio quimico entrenado sobre un dataset no descrito, puede reflejar sesgos de la distribucion de entrenamiento (por ejemplo, sesgo hacia ciertos scaffolds o familias de compuestos).
- Limitaciones de contexto e idioma: no se documenta la longitud de contexto ni el soporte multilingue; el modelo esta orientado exclusivamente a notacion SMILES.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre la validez quimica de las moleculas generadas.
- Caveat para produccion: el repo ocupa 9.5 GB pese a los 159 M de parametros, lo que sugiere la inclusion de multiples checkpoints o artefactos adicionales; verificar el contenido antes de desplegar.
- No se documenta el significado exacto del sufijo "gpe" ni el proceso de entrenamiento, lo que limita la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_157m_smiles_gpe_7851a105
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
