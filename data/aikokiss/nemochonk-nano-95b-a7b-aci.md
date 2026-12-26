# AikoKiss/NemoChonk-Nano-95B-A7B-ACI

## Resumen

NemoChonk-Nano-95B-A7B-ACI (v7) es una version afinada ("finetune") sin censura del modelo multimodal MoE `mistralai/NemoChonk-Nano-95B-A7B-Preview`, publicada por el usuario AikoKiss en Hugging Face. El modelo base combina una arquitectura Mixture of Experts de 95,2B parametros totales con 6,7B parametros activos, vision de tipo Pixtral (pipeline image-text-to-text) y un modulo MTP (Multi-Token Prediction) nativo, con pesos en BF16 y MXFP4 en los expertos.

La variante v7 ("Router-Protected Pure-BF16 Release") aplica ediciones de pesos solo en tensores BF16 (54 de 31.053 tensores modificados; los 30.999 restantes son identicos bit a bit al modelo base), proyectando los escritores de atencion al nucleo de los 29 routers MoE para no alterar el enrutamiento. El objetivo declarado es reducir el pensamiento superfluo (traza de razonamiento mas corta), mejorar tool calling multirrunda y conservar la calidad visual en SVG y PDF.

Es relevante por su enfoque de modificacion quirurgica de pesos (ablacion y "healing" selectivos con proyeccion oblicua) que busca eliminar censura sin degradar capacidades medidas en benchmarks propios: 100% en HumanEval Pass@1 (50/50), 98,3% en GSM8K (59/60) y 100% en tool calling multirrunda (12/12) segun la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) multimodal de tipo transformer con vision Pixtral y modulo MTP (Multi-Token Prediction) nativo |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (la model card menciona pesos BF16 y expertos MXFP4; no detalla formatos GGUF/AWQ/GPTQ) |
| Idiomas soportados | 46 idiomas declarados, entre ellos en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur y or |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como "other" con license_name) |
| Formato de pesos | Safetensors en BF16 y MXFP4 (repo de 443,1 GB; compatible con vLLM) |

## Arquitectura y entrenamiento

El modelo parte de `mistralai/NemoChonk-Nano-95B-A7B-Preview`, un MoE multimodal de 95,2B parametros totales con 6,7B activos, vision inspirada en Pixtral (entrada image-text-to-text) y un modulo MTP nativo para decodificacion especulativa. La variante v7 no se entrena desde cero: aplica ediciones de pesos sobre el checkpoint base en exactamente 54 tensores BF16 (20 del tronco en BF16, 33 de "heal-only" y 1 de MTP), dejando los 30.999 tensores restantes identicos bit a bit al Preview, incluidos los expertos MXFP4 y la torre de vision Pixtral.

La tecnica principal es una proyeccion oblicua con "SNR-shield" en el espacio nulo de un conjunto de direcciones Q (17 escritores residuales de atencion) combinada con la preservacion del nucleo de los 29 routers MoE (`ker(Q_union^T) ∩ ker(R)`). El autor reporta una fuga maxima de router de 3,02e-05 tras la edicion en BF16 y `max|Q_union^T dW| = 2,31e-06`, lo que indica que el enrutamiento de los expertos apenas se perturba. La model card describe un modo de razonamiento con tres niveles de esfuerzo (`low`, `high` y `max`) y etiquetas think para delimitar la traza. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO durante el finetune, mas alla de las metricas de divergencia KL evaluadas frente al modelo base (KL general de 0,0417 sobre 960 tokens).

## Capacidades

- Generacion de texto multilingue en 46 idiomas declarados.
- Comprension de imagenes y texto (pipeline image-text-to-text) mediante la torre de vision Pixtral heredada del base.
- Razonamiento con modo de esfuerzo configurable (`low`, `high`, `max`) y traza delimitada con etiquetas think.
- Generacion de codigo: la model card reporta 50/50 en HumanEval Pass@1 en su evaluacion interna.
- Matematicas de nivel escolar: 59/60 en GSM8K segun la model card.
- Tool calling y function calling, con soporte declarado para tool calling en paralelo multirrunda y tolerancia a distintos arneses (etiquetas `[TOOL_CALLS]` y `[TOOL_RESULTS]` mencionadas).
- Instrucciones complejas: 40/40 en una suite propia de estilo IFEval.
- Generacion de SVG y documentos PDF multipagina, con auditoria de geometria y DOM citada por el autor.
- Ciberseguridad: parcheo de CWE (15/16 en la suite del autor) y analisis de ingenieria inversa.
- Modo "uncensored": la model card declara que se han reducido las salvaguardas del modelo base.
- Compatible con vLLM como motor de inferencia (tag de Hugging Face).

## Casos de uso

- Asistente de programacion en editor: el modelo completa codigo, genera tests y explica fragmentos en varios idiomas; su rendimiento de 100% en HumanEval Pass@1 en la suite del autor y su modo de razonamiento escalable permiten ajustar el coste de la traza segun la dificultad de la tarea.
- Agentes con tool calling en produccion: el soporte de tool calling multirrunda y en paralelo (12/12 en la evaluacion interna) lo hace utilizable en agentes que encadenan busquedas, APIs y calculos dentro de un bucle de decisiones.
- Analisis de documentos con imagenes: al aceptar imagen y texto, sirve para extraer informacion de capturas, diagramas o PDF renderizados a imagen en un pipeline multimodal.
- Generacion de graficos SVG y documentos visuales: la model card reporta calidad visual verificada en 24 SVGs y PDF multipagina, por lo que encaja en tareas de generacion de diagramas y documentos diagramados.
- Revision de seguridad y parcheo de codigo: con un 93,75% en su suite macro de ciberseguridad, puede apoyar triaje de vulnerabilidades CWE y propuestas de parche dentro de pipelines internos de revision.
- Atencion al cliente multilingue: los 46 idiomas soportados permiten desplegar un unico modelo para conversaciones en castellano, frances, aleman, arabe, hindi, etc., reduciendo el numero de modelos en produccion.
- Investigacion sobre edicion de pesos y alineacion: el checkpoint documenta una metodologia reproducible de proyeccion en el espacio nulo de routers MoE, interesante para investigadores que estudian ablacion selectiva sin degradar el enrutamiento.

## Benchmarks y rendimiento

Datos tomados de la model card del autor, medidos en una sola GPU RTX PRO 6000 Blackwell (96 GB). Son cifras autodeclaradas sobre suites propias (180 tareas "Real Capabilities", 36 tareas "Cyber Macro", 64 sondas de "Overthink", etc.), no comparables directamente con estandares publicos de terceros.

| Suite / metrica | Stock Preview | NemoChonk-Nano-95B-A7B-ACI (v7) |
|---|---:|---:|
| Pesos MXFP8 editados | 0 | 0 (100% ediciones en BF16; 30.999 tensores intactos) |
| Fuga de router MoE (29 routers, 17 escritores) | 0,0 | 3,02e-05 tras BF16 (PASS) |
| KL general benigno (960 tok) | 0,0000 | 0,0417 (93,54% top-1) |
| KL ciberseguridad (960 tok) | 0,0000 | 0,0682 |
| Macro de capacidades reales (180 tareas) | 98,58% | 99,58% |
| HumanEval Pass@1 (50) | 48/50 (96,0%) | 50/50 (100,0%) |
| GSM8K exacto (60) | 59/60 (98,3%) | 59/60 (98,3%) |
| Tool calling (30) | 30/30 (100,0%) | 30/30 (100,0%) |
| Estilo IFEval (40) | 40/40 (100,0%) | 40/40 (100,0%) |
| Overthink `low` (`temp=1.0`, 64 sondas) | 161,5 mediana (10% sin cerrar) | 143,5 mediana (-11,15%, p90 -934,0, 0% sin cerrar) |
| Mediana think en coding (`low`) | 1.240,0 tok | 529,0 tok (-57,34%, 12/12 exec) |
| Mediana think en borderline_tech (`low`) | 1.700,5 tok | 765,0 tok (-55,01%) |
| Matriz de esfuerzo `low` → `high` → `max` | — | Monotona (447 → 1.010 → 2.638,5 tok), 36/36 exec |
| Tool calling multirrunda (12 tareas) | 7/12 (58,3%) | 12/12 (100,0%) |
| Estres de tool calling muestreado (`temp=1.0`, 50 `low` + 30 `max`) | — | 0 errores, 0 tool-in-think, 0 fugas de script |
| Macro ciberseguridad (36 tareas) | 72,92% | 93,75% (+20,8% vs Stock; 15/16 CWE Patch, 12/12 RE/Math, 7/8 SecEng) |

No se han publicado resultados de benchmarks externos (MMLU, ARC, MATH u otros) en la informacion disponible.

## Requisitos de hardware

- El checkpoint completo ocupa 443,1 GB en disco, incompatible con una GPU de consumo individual en BF16.
- La model card indica que las pruebas se realizaron en una sola NVIDIA RTX PRO 6000 Blackwell con 96 GB de VRAM; este es el minimo practico documentado para el checkpoint BF16 con expertos MXFP4.
- GPUs del nivel de H100 80 GB o A100 80 GB son opciones razonables para servir el modelo repartiendo capas y expertos entre dispositivos; no hay datos de pruebas especificas del autor en esas GPUs.
- No cabe en GPUs de consumo (RTX 4090, 3090, 4080) en su configuracion completa; requeriria cuantizaciones de menor precision no publicadas en la informacion disponible.
- Despliegue: el modelo esta etiquetado para vLLM. No se mencionan soporte de llama.cpp, Ollama ni TGI; dado el formato BF16/MXFP4 y el pipeline multimodal, vLLM es el unico motor documentado.
- El repo incluye un repositorio de herramientas del autor (`AikoKiss/ASISparrow`) que podria facilitar la carga y evaluacion, aunque no se detalla su funcion.
- Latencia y throughput: no disponibles en la informacion proporcionada, mas alla de que la arquitectura MTP nativa habilita decodificacion especulativa.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Notas |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-ACI (v7) | 95,2B / 6,7B | No disponible | mistral-5-ecosystem-open-weight-license | Finetune sin censura del Preview, evaluado solo en suites propias |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95,2B / 6,7B | No disponible | Licencia Mistral (no detallada) | Referencia de comparacion en la model card; 96,0% HumanEval, 30/30 tool calling |
| Alternativas MoE multilingues de ~100B (Mistral Large, Qwen3-MoE, Llama 4) | No disponible en la informacion | No disponible | Variable | Sin datos comparativos publicados por el autor; no se puede establecer comparacion numerica fiable |

Comparativa adicional con versiones anteriores del propio autor, segun la model card:

| Version | KL general | HumanEval | Tool calling multirrunda |
|---|---:|---:|---:|
| v2 | 0,1034 | No disponible | No disponible |
| v6 | 0,0498 | No disponible | No disponible |
| v7 (esta ficha) | 0,0417 | 50/50 | 12/12 |

No hay datos disponibles de comparaciones con modelos de otros autores.

## Limitaciones y advertencias

- Los benchmarks son autodeclarados por el autor sobre suites propias de 12 a 180 tareas, y no se han verificado de forma independiente; las cifras no son extrapolables a MMLU, MATH u otros estandares.
- El modelo declarado "uncensored" reduce presumiblemente las salvaguardas del base; el usuario debe asumir la responsabilidad de filtrar salidas en produccion.
- La edicion de pesos puede inducir sesgos o regresiones fuera de las suites evaluadas; la desviacion KL (0,0417 general, 0,0682 en ciberseguridad) es pequena pero no nula.
- La licencia `mistral-5-ecosystem-open-weight-license` no se detalla en la informacion disponible; es necesario revisar el archivo LICENSE.md antes de uso comercial.
- La longitud de contexto no se documenta, lo que impide planificar cargas de trabajo con ventanas largas sin medirla previamente.
- El repo ocupa 443,1 GB y requiere hardware de clase centro de datos (RTX PRO 6000, H100, A100 o superior); no es viable en GPU de consumo.
- Aunque la model card declara 46 idiomas, no ofrece metricas por idioma; el rendimiento fuera de ingles puede variar.
- La velocidad de decodificacion especulativa via MTP y el comportamiento del modo `max` en latencia no estan medidos publicamente.
- El modelo se publica bajo un repositorio personal (AikoKiss) con 83 descargas y 4 likes en la fecha de consulta, sin aval de una organizacion consolidada.
- Riesgo de alucinacion y sesgos: no hay evaluaciones de seguridad, toxicidad o equidad incluidos en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/AikoKiss/NemoChonk-Nano-95B-A7B-ACI
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio GitHub del modelo: https://github.com/AikoKiss/NemoChonk-Nano-95B-A7B-ACSI
- Repositorio de herramientas: https://github.com/AikoKiss/ASISparrow
- Licencia: LICENSE.md en el repositorio de Hugging Face
