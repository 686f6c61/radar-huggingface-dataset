# Honkware/NemoChonk-Nano-95B-A7B-Uncensored-exl3-4.12bpw

## Resumen

NemoChonk-Nano-95B-A7B-Uncensored-exl3-4.12bpw es una cuantizacion en formato EXL3 (ExLlamaV3) del modelo OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored, realizada por Honkware con su herramienta BlockQuant. El modelo base es un modelo multimodal de tipo image-text-to-text, con arquitectura de mezcla de expertos (MoE) segun se deduce de la nomenclatura 95B-A7B (95.000 millones de parametros totales y aproximadamente 7.000 millones activos), y ha sido sometido a un proceso de "abliteration" para eliminar los rechazos de contenido (modelo uncensored).

La cuantizacion reduce el peso de los parametros a 4,12 bits por peso (bpw), lo que comprime el repositorio hasta 54,6 GB y permite la inferencia con aproximadamente 49,2 GiB de VRAM. Segun la model card, esta variante presenta una degradacion minima frente al modelo sin cuantizar: un aumento de perplejidad de solo el 0,88% (PPL 5,86 frente a 5,81 de referencia) y un KL medio de 0,0104, medidos sobre wiki2 con ventanas de 10x2048 tokens.

Su relevancia radica en que permite ejecutar localmente un modelo multimodal de gran tamano con requisitos de memoria propios de una GPU de gama alta (por ejemplo, una A100 de 80 GB o dos RTX 4090), usando el ecosistema ExLlamaV3 (TabbyAPI, text-generation-webui o la API Python directa). La licencia es la mistral-5-ecosystem-open-weight-license, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) multimodal, segun la nomenclatura 95B-A7B; detalles internos no disponibles |
| Parametros totales | 95B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | ~7B (segun el nombre del modelo; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 4,12 bpw (codebook mul1, head bits 5, vision tower 6 bits, MTP drafter 6 bits); existen variantes hermanas a 2,12, 2,60, 3,12 y 3,60 bpw |
| Idiomas soportados | no disponibles |
| Licencia | mistral-5-ecosystem-open-weight-license (hereda la del modelo base) |
| Formato de pesos | safetensors en formato EXL3 (libreria exllamav3) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con capacidades de vision, segun la etiqueta de pipeline image-text-to-text y la nomenclatura 95B-A7B. La cuantizacion EXL3 aplica 4,12 bits por peso con codebook mul1, 5 bits para las cabezas de atencion, 6 bits para el torre de vision y 6 bits para el drafter MTP (multi-token prediction), lo que sugiere que el modelo base soporta decodificacion especulativa mediante un drafter MTP. La calibracion se realizo con 250 filas y 2048 columnas usando ExLlamaV3 1.7.4 y la herramienta BlockQuant.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. El proceso de "abliteration" y "uncensored" indica que se ha modificado el modelo para reducir los mecanismos de rechazo de contenido, pero no se detallan los metodos concretos empleados.

## Capacidades

- Generacion de texto conversacional y multimodal (entrada de imagen y texto, salida de texto).
- Razonamiento y generacion de codigo: capacidades inferidas por la categoria del modelo, no verificadas con benchmarks.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (el modelo no declara idiomas soportados).
- Modo de pensamiento (thinking): no disponible.
- Decodificacion especulativa mediante drafter MTP (indicado por la configuracion de cuantizacion del MTP drafter a 6 bits).
- Contenido sin filtros de rechazo (uncensored/abliterated), orientado a usos sin restricciones de contenido.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con entrada de imagenes (por ejemplo, capturas de pantalla o documentos escaneados) gracias a su naturaleza image-text-to-text, desplegado mediante TabbyAPI con API compatible con OpenAI.
- Generacion de codigo en produccion: al ser un modelo MoE de 95B con ~7B activos, ofrece un equilibrio entre calidad y coste computacional; puede integrarse en pipelines de CI/CD a traves de la API Python de ExLlamaV3 o TabbyAPI.
- Analisis de documentos e imagenes: extraccion de informacion de capturas, diagramas o documentos escaneados en entornos locales con requisitos de privacidad, usando la torre de vision cuantizada a 6 bits.
- Investigacion sobre alineacion y seguridad: el modelo uncensored/abliterated sirve como caso de estudio para evaluar el impacto de la abliteration en el comportamiento y las capacidades del modelo.
- Despliegue local en GPU de gama alta: con 49,2 GiB de VRAM, puede ejecutarse en una A100 80GB o en configuraciones multi-GPU consumer (por ejemplo, dos RTX 4090) para prototipado y experimentacion sin depender de APIs externas.
- Generacion de contenido creativo sin restricciones: el modelo esta orientado a usos donde se requiere contenido sin filtros de rechazo, como escritura creativa o generacion de escenarios de ficcion.
- Evaluacion de cuantizacion: las variantes a distintos bpw (2,12 a 4,12) permiten estudiar el compromiso entre calidad (KL, PPL) y requisitos de memoria para elegir el punto optimo de despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo proporciona metricas de calidad de cuantizacion frente al modelo sin cuantizar:

| Metrica | Valor (4,12 bpw) |
|---|---|
| Perplejidad (wiki2, 10x2048) | 5,86 |
| Perplejidad de referencia (sin cuantizar) | 5,81 |
| Delta de perplejidad | +0,88% |
| KL mediano | 0,0047 |
| KL medio | 0,0104 |
| KL p95 | 0,0347 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 49,2 GiB en esta cuantizacion de 4,12 bpw (54,6 GB de pesos).
- GPU recomendadas: A100 80GB, H100 80GB; en consumer, configuraciones multi-GPU como dos RTX 4090 (48 GB en total, insuficiente para 49,2 GiB sin offload) o una RTX 6000 Ada / RTX A6000 con 48 GB (tambien al limite).
- No cabe en una unica GPU consumer de 24 GB; las variantes de menor bpw (2,12 bpw con 26,5 GiB o 2,60 bpw con 31,8 GiB) se acercan mas a configuraciones consumer multi-GPU.
- Opciones de despliegue: TabbyAPI (servidor HTTP compatible con OpenAI), text-generation-webui (loader ExLlamaV3), API Python directa de ExLlamaV3.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos suficientes para comparar con modelos concretos de la misma categoria. La model card solo referencia las variantes hermanas del mismo modelo a distintos bpw:

| Variante | BPW | Tamano | VRAM | Delta PPL |
|---|---|---|---|---|
| 2,12 bpw | 2,12 | 30,2 GB | 26,5 GiB | +14,5% |
| 2,60 bpw | 2,60 | 35,9 GB | 31,8 GiB | +6,08% |
| 3,12 bpw | 3,12 | 42,8 GB | 38,3 GiB | +2,85% |
| 3,60 bpw | 3,60 | 48,5 GB | 43,6 GiB | +1,41% |
| 4,12 bpw (este repo) | 4,12 | 54,6 GB | 49,2 GiB | +0,88% |

No se conocen modelos comparables externos con datos verificables en la informacion disponible.

## Limitaciones y advertencias

- El modelo ha sido sometido a abliteration/uncensored, lo que elimina los mecanismos de rechazo de contenido; esto implica riesgos de generar contenido danino o inapropiado sin salvaguardas, y no es adecuado para despliegues en produccion orientados al publico general sin filtros adicionales.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad o alucinacion; al ser un modelo cuantizado a 4,12 bpw, puede presentar degradaciones adicionales frente al original.
- Sesgos conocidos: no disponibles.
- Limitaciones de contexto e idioma: no disponibles; el modelo no declara idiomas soportados ni longitud de contexto.
- Restricciones de licencia: la licencia mistral-5-ecosystem-open-weight-license heredada del modelo base puede imponer condiciones para uso comercial; debe consultarse el repositorio upstream antes de usarlo en produccion.
- La cuantizacion EXL3 requiere el ecosistema ExLlamaV3 (no es compatible con llama.cpp, Ollama ni vLLM); esto limita las opciones de despliegue.
- El recuento de parametros (95B totales, ~7B activos) no esta verificado y procede unicamente de la nomenclatura del modelo.
- La fecha de creacion del repositorio (2026-12-19) y el bajo numero de descargas (167) indican que es un modelo reciente y poco validado por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Honkware/NemoChonk-Nano-95B-A7B-Uncensored-exl3-4.12bpw
- Modelo base: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Coleccion de cuantizaciones: https://huggingface.co/collections/Honkware/nemochonk-nano-95b-a7b-uncensored-exl3-6b264c204f572e3dc363b3f2
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- text-generation-webui: https://github.com/oobabooga/text-generation-webui
- BlockQuant: https://github.com/Honkware/blockquant
