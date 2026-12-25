# Honkware/Muse-Glimmer-1.5-30B-exl3-SC-5.0bpw

## Resumen

Muse-Glimmer-1.5-30B-exl3-SC-5.0bpw es una cuantizacion EXL3-SC (self-calibrated) a 5,0 bits por peso del modelo multimodal meta-models/Muse-Glimmer-1.5-30B, publicada por Honkware. El modelo base es un modelo de vision-lenguaje (pipeline image-text-to-text) de 30B de parametros nominales, del que esta build conserva 10.446.330.240 parametros en pesos cuantizados y ocupa 20,9 GB en disco.

La cuantizacion se ha realizado con la herramienta pack-llama sobre el formato ExLlamaV3 (EXL3), aplicando una asignacion de bits sensible a la sensibilidad de cada capa y calibrando con las propias salidas del modelo en lugar de con un corpus generico. Segun la model card, esta build de 5,0 bpw obtiene una divergencia KL de 0,0049 frente a la referencia BF16 en el conjunto wiki2 y de 0,0045 en el conjunto in-domain self-gen, con una degradacion de perplejidad del +0,40 % y +0,44 % respectivamente.

Su relevancia practica es que permite ejecutar un modelo multimodal de 30B en una GPU de consumo de gama alta (15,6 GiB de VRAM segun el autor) con una perdida de calidad muy pequena respecto al BF16, y con soporte de decodificacion especulativa mediante los drafters DFlash-2 del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text; cuantizacion EXL3) |
| Parametros totales | 10.446.330.240 (pesos en la build cuantizada; el modelo base se denomina 30B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3-SC a 5,0 bpw (variante H6); el autor publica tambien builds de 2,0, 2,5, 3,0, 3,5, 4,0 y 6,0 bpw |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato EXL3 (libreria exllamav3) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base Meta-Models Muse-Glimmer-1.5-30B (tipo de transformer, atencion, numero de capas, datos de entrenamiento, uso de RLHF o DPO) en la informacion proporcionada. Lo unico documentado es que se trata de un modelo image-text-to-text, es decir, con capacidad de procesar imagenes y texto y generar texto.

En cuanto al proceso de cuantizacion, la model card indica que se ha usado ExLlamaV3 en modo EXL3-SC con la herramienta pack-llama. La calibracion es "self-calibrated": se generan las trazas de calibracion a partir de las propias salidas del modelo en lugar de un dataset externo, y la asignacion de bits es sensible a la sensibilidad de cada capa. El identificador H6 hace referencia al esquema de cuantizacion empleado. El autor publica una coleccion paralela de builds EXL3 con calibracion general para comparar ambos enfoques.

## Capacidades

- Generacion de texto conversacional (pipeline image-text-to-text, etiqueta conversational).
- Comprension de imagenes junto con texto: el pipeline declarado es image-text-to-text, por lo que acepta entradas de imagen y texto.
- Razonamiento y generacion de codigo: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (el campo de idiomas no esta informado en el Hub).
- Decodificacion especulativa: compatible con los drafters DFlash-2 de Honkware (2,8, 3,0 y 4,0 bpw), que segun la model card alcanzan factores tau de 4,11-4,13 en modo greedy, practicamente identicos al BF16.

## Casos de uso

- Asistente multimodal en local: el modelo acepta imagen y texto, por lo que puede usarse para responder preguntas sobre capturas, documentos escaneados o fotografias desde una estacion de trabajo con una GPU de 16 GB, sin depender de APIs externas.
- Analisis de documentos con imagenes: extraccion de informacion de facturas, formularios o graficos combinando la entrada visual con preguntas en texto, aprovechando que la build de 5,0 bpw conserva una KL de 0,0049 frente al BF16.
- Prototipado de aplicaciones de vision-lenguaje: al caber en 15,6 GiB de VRAM, permite iterar sobre prompts y pipelines en una RTX 4090 o similar antes de pasar a un despliegue mayor con el modelo sin cuantizar.
- Despliegue en servidor con TabbyAPI: la model card menciona TabbyAPI como servidor compatible con los drafters DFlash-2, de modo que puede exponerse como endpoint OpenAI-compatible con decodificacion especulativa activada.
- Evaluacion de calidad de cuantizaciones: el autor publica la tabla completa de builds de 2,0 a 6,0 bpw con KL y perplejidad, lo que permite elegir el punto de equilibrio entre VRAM y fidelidad para un caso concreto (por ejemplo, 3,5 bpw con 11,2 GiB de VRAM y +1,82 % de perplejidad).
- Integracion en pipelines de generacion aumentada por recuperacion con imagenes: al ser un modelo conversacional con entrada visual, puede colocarse detras de un recuperador que devuelva imagenes o paginas de documentos y generar respuestas citando el contenido visual.
- Investigacion sobre cuantizacion self-calibrated: la comparativa entre la coleccion SC y la coleccion Standard EXL3 del mismo autor sirve para estudiar el efecto de calibrar con salidas propias del modelo frente a un corpus generico.

## Benchmarks y rendimiento

La model card no incluye benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). Los unicos datos publicados son metricas de fidelidad de la cuantizacion frente a la referencia BF16, evaluadas con ExLlamaV3 `qbench` (wiki2 32x2048 sin plantilla, PPL de referencia 6,56; self-gen multi-dominio, PPL de referencia 1,55):

| Build | Huella | VRAM | KL wiki2 | PPL wiki2 (delta) | KL self-gen | PPL self-gen (delta) |
|---|---|---|---|---|---|---|
| SC 2,0 bpw (H4) | 11,4 GB | 6,7 GiB | 0,2161 | 7,78 (+18,47 %) | 0,1855 | 1,86 (+20,00 %) |
| SC 2,5 bpw (H5) | 13,1 GB | 8,3 GiB | 0,1019 | 7,08 (+7,90 %) | 0,0874 | 1,68 (+8,73 %) |
| SC 3,0 bpw (H5) | 14,6 GB | 9,7 GiB | 0,0518 | 6,81 (+3,74 %) | 0,0442 | 1,61 (+4,34 %) |
| SC 3,5 bpw (H6) | 16,2 GB | 11,2 GiB | 0,0263 | 6,68 (+1,82 %) | 0,0230 | 1,58 (+2,15 %) |
| SC 4,0 bpw (H6) | 17,8 GB | 12,7 GiB | 0,0151 | 6,63 (+0,97 %) | 0,0127 | 1,56 (+1,12 %) |
| SC 5,0 bpw (H6) | 20,9 GB | 15,6 GiB | 0,0049 | 6,59 (+0,40 %) | 0,0045 | 1,55 (+0,44 %) |
| SC 6,0 bpw (H6) | 24,1 GB | 18,5 GiB | 0,0013 | 6,58 (+0,20 %) | 0,0013 | 1,55 (+0,10 %) |

Rendimiento de decodificacion especulativa con drafters DFlash-2 (factor tau, porcentaje respecto a BF16):

| Drafter | Tamano | Greedy tau (% BF16) | t=0,6 tau (% BF16) |
|---|---|---|---|
| 2,8 bpw | 1,3 GB | 4,13 (100,3 %) | 3,74 (97,9 %) |
| 3,0 bpw | 1,3 GB | 4,12 (100,1 %) | 3,79 (99,2 %) |
| 4,0 bpw | 1,6 GB | 4,11 (99,9 %) | no disponible |

## Requisitos de hardware

- VRAM estimada: 15,6 GiB segun el autor para esta build de 5,0 bpw (20,9 GB en disco). Las builds alternativas van de 6,7 GiB (2,0 bpw) a 18,5 GiB (6,0 bpw).
- GPU recomendadas: el autor indica que la build cabe en 15,6 GiB, lo que encaja en RTX 4090 (24 GB), RTX 3090 (24 GB) y en GPU de datacenter como A100 o H100. No se especifican modelos concretos en la informacion disponible.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB o mas con la build de 5,0 bpw; para tarjetas de 8-12 GB habria que bajar a builds de 2,5-3,5 bpw.
- Opciones de despliegue: ExLlamaV3 (libreria nativa del formato), TabbyAPI (mencionado en la model card para el uso de drafters) y, segun la model card, versiones de ExLlamaV3 >= 1.7.5 para soportar el parametro `draft_model`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son compatibles con el formato EXL3.
- Latencia y throughput: no se publican valores absolutos de tokens por segundo. La unica referencia de rendimiento es el factor tau de decodificacion especulativa (4,11-4,13 en greedy con los drafters DFlash-2), que implica una aceleracion cercana a 4x respecto a la generacion sin drafter.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La unica comparativa posible es interna, entre las distintas builds de la misma familia:

| Build | Huella | VRAM | KL wiki2 | PPL wiki2 (+delta) | Licencia |
|---|---|---|---|---|---|
| SC 2,0 bpw | 11,4 GB | 6,7 GiB | 0,2161 | 7,78 (+18,47 %) | Apache 2.0 |
| SC 3,0 bpw | 14,6 GB | 9,7 GiB | 0,0518 | 6,81 (+3,74 %) | Apache 2.0 |
| SC 5,0 bpw | 20,9 GB | 15,6 GiB | 0,0049 | 6,59 (+0,40 %) | Apache 2.0 |
| SC 6,0 bpw | 24,1 GB | 18,5 GiB | 0,0013 | 6,58 (+0,20 %) | Apache 2.0 |

El autor mantiene ademas una coleccion EXL3 con calibracion general (Standard) para el mismo modelo base, pero no se incluyen sus metricas en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documentan en la informacion proporcionada.
- Riesgo de alucinacion: no evaluado en la model card; las metricas publicadas son de fidelidad de cuantizacion (KL y perplejidad), no de exactitud factual.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan informados en el Hub ni en la model card.
- Restricciones de licencia: Apache 2.0, lo que permite uso comercial sin restricciones adicionales conocidas, siempre que se respeten las condiciones de la licencia (atribucion y aviso de cambios).
- El formato EXL3 solo es utilizable con ExLlamaV3 y servidores compatibles (TabbyAPI); no es portable a llama.cpp, vLLM u Ollama sin reconvertir a otro formato.
- La cuantizacion introduce una perdida de calidad medible: +0,40 % de perplejidad en wiki2 y +0,44 % en self-gen frente al BF16; para tareas sensibles a la fidelidad exacta conviene valorar la build de 6,0 bpw o el modelo sin cuantizar.
- El modelo base es de terceros (meta-models); esta build es una cuantizacion no oficial, por lo que los problemas del modelo original se heredan.
- La model card incluye el campo `inference: false`, lo que indica que el repositorio no esta pensado para ejecutarse con la libreria `transformers` estandar.
- El numero de descargas (52) y likes (1) es muy bajo, por lo que hay poca validacion comunitaria de esta build concreta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-SC-5.0bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Coleccion de todas las variantes EXL3-SC: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-exl3-sc-6b273f9fa3e4fc79afbf9046
- Coleccion Standard EXL3 (calibracion general): https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-exl3-6b25bb4c2d51fcef685abb9c
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- pack-llama: https://github.com/Honkware/pack-llama
- Drafter DFlash-2 2,8 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-2.8bpw
- Drafter DFlash-2 3,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-3.0bpw
- Drafter DFlash-2 4,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-4.0bpw
