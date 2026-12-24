# mradermacher/Nemotron-Labs-Cascade-3-30B-A3B-i1-GGUF

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-i1-GGUF es la version cuantizada en formato GGUF del modelo Nemotron-Labs-Cascade-3-30B-A3B de NVIDIA, un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) con aproximadamente 31.600 millones de parametros totales y unos 3.000 millones activos por token (segun la convencion de nomenclatura A3B). La cuantizacion la realiza mradermacher, un autor conocido en el ecosistema GGUF, aplicando cuantizacion con matriz de importancia (imatrix) para preservar la calidad en tamanos reducidos.

El modelo esta orientado a razonamiento, programacion agentica y uso de herramientas (tool use), segun las etiquetas de la model card. Al ser una cuantizacion GGUF, su proposito principal es permitir la ejecucion local del modelo en hardware de consumo o en servidores sin GPU de gama alta, mediante motores como llama.cpp u Ollama, manteniendo un equilibrio entre tamano y calidad.

La relevancia actual radica en que ofrece una alternativa de despliegue local para un modelo MoE de gran tamano con capacidades de razonamiento y agentes, con un rango amplio de cuantizaciones (desde IQ1_S de 18 GB hasta Q6_K de 33,6 GB), lo que permite adaptarlo a distintos presupuestos de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer |
| Parametros totales | 31.577.940.288 (~31,6 B) |
| Parametros activos | ~3 B (segun nomenclatura A3B; no confirmado en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con imatrix: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, Q2_K_S, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | Ingles (en) |
| Licencia | openmdw-1.1 (otra) |
| Formato de pesos | GGUF (cuantizacion i1 con imatrix); el modelo base en safetensors/transformers |

## Arquitectura y entrenamiento

El modelo base, nvidia/Nemotron-Labs-Cascade-3-30B-A3B, emplea una arquitectura Mixture-of-Experts de tipo transformer, con unos 31,6 mil millones de parametros totales y aproximadamente 3 mil millones activos por token. Esta configuracion permite un coste computacional de inferencia comparable a un modelo denso de ~3 B, manteniendo la capacidad de representacion de un modelo de ~30 B. Los detalles concretos sobre el numero de expertos, la funcion de enrutamiento, la longitud de contexto original y el dataset de entrenamiento no estan disponibles en la informacion proporcionada.

La model card no detalla el proceso de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). Las etiquetas indican que el modelo esta especializado en razonamiento, programacion agentica y tool use, lo que sugiere un entrenamiento orientado a tareas de agente y seguimiento de instrucciones. La cuantizacion i1 de mradermacher utiliza una matriz de importancia (imatrix) generada a partir del modelo base, lo que mejora la retencion de calidad en cuantizaciones agresivas respecto a cuantizaciones estaticas equivalentes.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento y resolucion de problemas de varios pasos (etiquetas think, segun las etiquetas de la model card).
- Programacion agentica y generacion de codigo orientada a tareas de agente.
- Uso de herramientas (tool use / function calling), segun las etiquetas del modelo.
- Capacidades de razonamiento multi-paso para flujos de agente.
- Soporte multilingue limitado: la model card declara unicamente ingles (en).
- No se dispone de informacion sobre capacidades de vision, audio u otras modalidades.

## Casos de uso

- Asistente de programacion local para desarrolladores: el modelo puede ejecutarse en estaciones de trabajo con GPU de consumo usando cuantizaciones Q4_K_M (24,6 GB) o IQ4_XS (18,1 GB), ofreciendo generacion de codigo y razonamiento sobre repositorios sin depender de APIs externas.
- Agentes autonomos con tool calling: gracias a su especializacion en tool use y razonamiento multi-paso, puede integrarse en pipelines de agentes que invocan funciones externas (busqueda, ejecucion de codigo, APIs) en entornos controlados.
- Automatizacion de tareas de CI/CD: el modelo puede revisar diffs, sugerir correcciones o generar scripts dentro de un pipeline, ejecutandose en un servidor con GPU A100/H100 o incluso en una RTX 4090 con cuantizacion Q4_K_S (22 GB).
- Prototipado de aplicaciones de razonamiento en local: investigadores pueden desplegar el modelo con llama.cpp u Ollama para experimentar con tecnicas de razonamiento y evaluar su comportamiento sin coste de API.
- Atencion al cliente tecnica en ingles: el modelo puede gestionar conversaciones multi-turno en ingles con razonamiento, aunque la longitud de contexto no esta documentada, por lo que habria que validarla antes de produccion.
- Evaluacion comparativa de cuantizaciones: el amplio rango de cuantizaciones (de 18 GB a 33,6 GB) permite a equipos de investigacion medir el impacto de la cuantizacion en tareas de razonamiento y codigo.
- Despliegue en entornos con restricciones de conectividad: al ser un modelo local en GGUF, es adecuado para entornos air-gapped donde no se permite el acceso a APIs en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion, sin contar overhead de contexto):
  - i1-IQ1_S / IQ1_M: ~18 GB
  - i1-IQ2_XXS a i1-Q2_K: ~18 GB
  - i1-IQ3_XXS a i1-Q3_K_S: ~18 GB
  - i1-IQ4_XS: ~18,1 GB
  - i1-Q4_K_S: ~22 GB
  - i1-Q4_K_M: ~24,6 GB
  - i1-Q5_K_M: ~26,1 GB
  - i1-Q6_K: ~33,6 GB
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para cuantizaciones Q4_K_S o inferiores. Las cuantizaciones Q5_K_M y Q6_K requieren GPUs de 32 GB o mas (A100 40 GB, H100).
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con cuantizaciones hasta Q4_K_M (24,6 GB, al limite) o Q4_K_S (22 GB) con margen para contexto. En GPUs de 16 GB no cabe ninguna cuantizacion completa, salvo offloading parcial a CPU/RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. Para el modelo base en transformers: vLLM, TGI o transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B (i1-GGUF) | ~31,6 B totales, ~3 B activos (MoE) | no disponible | openmdw-1.1 | GGUF en Hugging Face |
| Modelo base nvidia/Nemotron-Labs-Cascade-3-30B-A3B | ~31,6 B totales, ~3 B activos (MoE) | no disponible | openmdw-1.1 | Pesos originales en Hugging Face |
| Cuantizaciones estaticas mradermacher/Nemotron-Labs-Cascade-3-30B-A3B-GGUF | ~31,6 B totales, ~3 B activos (MoE) | no disponible | openmdw-1.1 | GGUF estatico en Hugging Face |

No se dispone de informacion sobre modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Idioma: la model card declara unicamente ingles; el rendimiento en castellano u otros idiomas no esta documentado y probablemente sea inferior.
- Contexto: la longitud de contexto no esta disponible, lo que impide garantizar el comportamiento en conversaciones o documentos largos.
- Cuantizacion: las cuantizaciones muy agresivas (IQ1_S, IQ1_M, IQ2_XXS, Q2_K_S) degradan notablemente la calidad; el propio autor las etiqueta como "for the desperate" o "very low quality". Para uso en produccion se recomienda Q4_K_M o superior.
- Licencia: openmdw-1.1 es una licencia "other"; es necesario revisar sus terminos completos antes de uso comercial.
- Alucinacion: no hay datos publicados sobre tasas de alucinacion; como todo modelo generativo, requiere validacion en tareas criticas.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible.
- Modelo cuantizado por un tercero: la cuantizacion la realiza mradermacher, no NVIDIA; la calidad final depende del proceso de cuantizacion y de la imatrix utilizada.
- Etiquetas think: el modelo puede emplear etiquetas think para razonamiento; en produccion conviene gestionar su visibilidad y el coste de tokens asociado.

## Enlaces

- Hugging Face (cuantizacion i1-GGUF): https://huggingface.co/mradermacher/Nemotron-Labs-Cascade-3-30B-A3B-i1-GGUF
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Nemotron-Labs-Cascade-3-30B-A3B-GGUF
- Pagina de resumen del autor: https://hf.tst.eu/model#Nemotron-Labs-Cascade-3-30B-A3B-i1-GGUF
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
