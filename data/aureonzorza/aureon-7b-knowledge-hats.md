# AureonZorza/aureon-7b-knowledge-hats

## Resumen

`aureon-7b-knowledge-hats` es un conjunto de adaptadores LoRA modulares ("knowledge hats") publicados por AureonZorza sobre el modelo base `GaryLeckey/aureon-7b`. Se trata de una coleccion de tres adaptadores de bajo rango (`r=16, alpha=32`, 40.370.176 parametros entrenables sobre 196 proyecciones lineales) que se aplican de forma intercambiable sobre los mismos pesos base congelados quantizados en 4 bits NF4. El objetivo es especializar el modelo en dominios concretos —conversacion en ingles, generacion de codigo Python y calibracion de residuos de cuantizacion— sin duplicar el modelo completo.

La propuesta tecnica destaca por el mecanismo de conmutacion entre adaptadores: segun el autor, el cambio entre "hats" se realiza instantaneamente con 0,00 ms de sobrecoste por peticion mediante `ContextVar`, lo que permite servir varios roles simultaneamente sobre una unica GPU de 8 GB con unos 5,1-6,6 GiB de VRAM total. El adaptador de codigo se entrena sobre 246 capsulas Python verificadas por ejecucion y el conversacional sobre 608 filas derivadas del compendio HNC del autor.

El repositorio tiene 0 descargas y 0 "likes" en el momento de la consulta, esta creado el 30 de diciembre de 2026 y ocupa 0,2 GB. Las cifras de rendimiento son declaradas por el autor y figuran sin verificar (`verified: false`) en la model card, por lo que deben tomarse como resultados preliminares de un proyecto personal mas que como evaluacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA modular sobre transformer `GaryLeckey/aureon-7b` (196 proyecciones lineales; `r=16, alpha=32`) |
| Parametros totales | Base de 7B (no se especifica el numero exacto); 40.370.176 parametros entrenables por adaptador |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit NF4 en la base para servir los adaptadores; el tercer hat calibra pesos GPNC comprimidos 9,14x (segun el autor, 1,750 bits) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | Safetensors y PyTorch; adaptadores LoRA en directorios separados (`conversational_lora/`, `coding_lora/`, `gpnc_residual_lora/`) |

## Arquitectura y entrenamiento

El modelo no es un entrenamiento completo sino un conjunto de adaptadores LoRA (filosofia QLoRA) en PyTorch puro, sin dependencias externas de PEFT. Cada uno de los tres "hats" se aplica sobre los mismos pesos base congelados quantizados en 4 bits NF4, lo que permite cargar la base una sola vez y alternar adaptadores por peticion. El adaptador de codigo (`coding_lora/`) se entreno sobre 246 capsulas Python verificadas por ejecucion, con `final_loss=0.0029` y sin fugas de los conjuntos held-out `OTF1`-`OTF8`. El adaptador conversacional (`conversational_lora/`) se entreno sobre 608 filas del compendio HNC (Vol. 1-7) y paralelismos cientificos revisados por pares, con `final_loss=0.0153`. El tercero (`gpnc_residual_lora/`) es una calibracion de residuos de cuantizacion mediante SVD truncado sobre las 196 capas lineales GPNC.

Los datos declarados proceden de `GaryLeckey/aureon-isambard-data` y `AureonZorza/aureon-hnc-research-compendium`. No se documentan en la informacion disponible detalles del preentrenamiento original del modelo base ni si este uso tecnicas de RLHF o DPO. No se verifican publicamente los numeros de tokens de entrenamiento en los adaptadores beyond los datos declarados en la model card.

## Capacidades

- Generacion de texto en ingles con estilo conversacional y tecnico (adaptador `conversational_lora`).
- Generacion de codigo Python orientado a algoritmos, concurrencia y reparacion de bugs (adaptador `coding_lora`).
- Calibracion de pesos comprimidos GPNC mediante el adaptador `gpnc_residual_lora`.
- Servicio multi-rol conmutando adaptadores por peticion sobre la misma GPU, segun el autor con 0,00 ms de sobrecoste.
- Razonamiento multi-paso orientado a agentes autonomos, segun las etiquetas del repositorio (`autonomous-agents`, `multi-hat`).
- Soporte de tool calling / function calling: no disponible en la informacion suministrada.
- Capacidades multilingues: solo ingles.
- Capacidad de vision, audio o thinking mode: no disponible.

## Casos de uso

- Agentes autonomos en Python: el adaptador `coding_lora` se entreno con capsulas verificadas por ejecucion, lo que lo hace adecuado para pipelines que generan codigo y comprueban sintaxis y ejecucion. El autor declara 100 % en las tareas `OTF` held-out tras combinar el adaptador con su expansor "On-The-Fly".
- Asistentes conversacionales tecnicos: el adaptador `conversational_lora` esta ajustado sobre 608 filas del compendio HNC y mantiene la no-regresion conversacional (3/3) al servir ambos adaptadores simultaneamente.
- Despliegue en hardware de consumo: con ~5,1-6,6 GiB de VRAM total y cuantizacion 4-bit NF4, el conjunto cabe en GPU de 8 GB como la RTX 5060/4060 Ti, lo que permite servir localmente varias especialidades en un mismo equipo.
- Investigacion sobre modularidad de adaptadores: el mecanismo de conmutacion por `ContextVar` sirve como banco de pruebas para estudiar como adaptar un modelo a varios dominios sin duplicar pesos.
- Reparacion automatica de bugs en scripts Python: el entrenamiento en "bug repair" y la evaluacion con 116 aserciones en tareas core sugieren utilidad en pipelines de CI/CD que diagnostican tests fallidos.
- Evaluacion comparativa en caja negra: por su naturaleza (tres adaptadores sobre un 7B con licencia MIT), puede usarse como linea base frente a modelos instruct generalistas en tareas de codigo Python.
- Compresion de pesos: el adaptador `gpnc_residual_lora` puede emplearse para recuperar fidelidad en pesos base comprimidos 9,14x, relevante en despliegues con restricciones de memoria.

## Benchmarks y rendimiento

Los datos siguientes son declarados por el autor en la model card (`verified: false`).

| Benchmark | Metrica | Valor | Notas |
|---|---|---|---|
| Sovereign Python Coding & Non-Regression (RTX 5060 8 GB) | Raw 7B Coding Pass Rate (11/15) | 73,33 % | Base sin adaptador: 0/15 en el mismo benchmark |
| Aureon Sovereign Coding & OTF Benchmark Suite | Aureon-OS Core Coding (15/15) | 100 % | 116/116 aserciones, segun el autor |
| Aureon Sovereign Coding & OTF Benchmark Suite | Unseen Held-Out OTF Expansion (8/8) | 100 % | 35/35 aserciones |
| Aureon Sovereign Coding & OTF Benchmark Suite | Conversational Non-Regression (3/3) | 100 % | Sin interferencia del adaptador de codigo |

No se han publicado en la informacion disponible resultados de benchmarks independientes como MMLU, HumanEval o GSM8K. Las cifras anteriores estan vinculadas a la suite propia del autor (`AureonZorza/aureon-hnc-research-compendium`) y no son comparables directamente con benchmarks publicos.

## Requisitos de hardware

- VRAM estimada: ~5,1-6,6 GiB totales con la base en 4-bit NF4 y los adaptadores LoRA cargados (dato declarado por el autor).
- GPU recomendadas: RTX 5060 8 GB (equipo en el que el autor ejecuto sus pruebas). Cualquier GPU consumer con 8 GB o mas deberia ser suficiente; no se aportan datos para A100, H100 o RTX 4090.
- Cabe en GPU consumer: si, en tarjetas de 8 GB con cuantizacion 4-bit (por ejemplo, RTX 5060, RTX 4060 Ti de 8/16 GB, RTX 3060 Ti de 8 GB).
- Opciones de despliegue: el autor proporciona `training/aureon_chat_server.py` del repositorio `RA-CONSULTING/Aureon-OS`. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI. La libreria del modelo es `pytorch`.
- Latencia y throughput: no disponibles. El autor solo declara 0,00 ms de sobrecoste por conmutacion de adaptador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| `AureonZorza/aureon-7b-knowledge-hats` | Base 7B + adaptadores LoRA (40,37 M entrenables) | No disponible | MIT | Multi-LoRA modular sobre base privada `GaryLeckey/aureon-7b` |
| `GaryLeckey/aureon-7b` | 7B | No disponible | No disponible en la informacion | Modelo base sin adaptadores, mismo autor |
| Modelos instruct generalistas 7B (p. ej. Mistral-7B-Instruct, Llama-3-8B-Instruct, Qwen2.5-7B-Instruct) | 7-8B | 32K-128K segun modelo | Apache 2.0 / licencia propia | Modelos instruct generalistas de grandes laboratorios |

No se dispone en la informacion suministrada de comparaciones cuantitativas frente a modelos publicos de la misma categoria. La propuesta es estructuralmente distinta a los modelos instruct convencionales: en lugar de un unico modelo especializado, ofrece varios adaptadores sobre una base comun, con un modelo base y un ecosistema de evaluacion propios del autor.

## Limitaciones y advertencias

- Las cifras de rendimiento estan declaradas por el autor con `verified: false`; no hay evaluacion independiente ni resultados en benchmarks publicos (MMLU, HumanEval, GSM8K).
- Todas las evaluaciones se han realizado contra la suite propia del autor (`Aureon Sovereign Coding & OTF Benchmark Suite`), lo que introduce sesgo de seleccion y reduce la comparabilidad.
- El repo tiene 0 descargas y 0 "likes" en el momento de la consulta; la adopcion y el mantenimiento futuros son inciertos.
- Soporte linguistico limitado a ingles.
- Longitud de contexto no especificada en la model card.
- Dependencia del ecosistema `Aureon-OS` para el intercambio de adaptadores por `ContextVar`; no hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI, por lo que la servida por adaptadores puede requerir infraestructura propia.
- El modelo base (`GaryLeckey/aureon-7b`) y la infraestructura son proyectos personales/privados; conviene revisar su procedencia antes de adoptarlos en produccion.
- Licencia MIT: permisiva para uso comercial, pero no cubre la licencia del modelo base (no disponible en la informacion).
- Rede de seguridad de alucinaciones: no se documentan mitigaciones especificas.
- Las afirmaciones sobre el "expansor On-The-Fly" y el modulo "GPNC" carecen de documentacion publica verificable en el repo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AureonZorza/aureon-7b-knowledge-hats
- Modelo base: https://huggingface.co/GaryLeckey/aureon-7b
- Organizacion: https://huggingface.co/AureonZorza
- Repositorio GitHub `RA-CONSULTING/Aureon-OS`: https://github.com/RA-CONSULTING/Aureon-OS
- Live OS Space: https://huggingface.co/spaces/GaryLeckey/aureon-os
- Interactive HNC Lab: https://huggingface.co/spaces/GaryLeckey/aureon-hnc-lab
- HNC Harmonic LLM v2: https://huggingface.co/AureonZorza/aureon-hnc-v2-ogham32
- Dataset: https://huggingface.co/datasets/GaryLeckey/aureon-isambard-data
- Dataset: https://huggingface.co/datasets/AureonZorza/aureon-hnc-research-compendium
- ORCID del autor: https://orcid.org/0009-0004-2792-4649
- DOI: https://doi.org/10.5281/zenodo.25732746
