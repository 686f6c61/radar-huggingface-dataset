# 0xref/Muse-Glimmer-1.5-30B-FiskQ-GGUF

## Resumen

Muse-Glimmer-1.5-30B-FiskQ-GGUF es un conjunto de cuantizaciones GGUF del modelo multimodal `meta-models/Muse-Glimmer-1.5-30B`, publicadas por el usuario 0xref bajo la metodologia FiskQ. El modelo base es un transformer multimodal de tipo image-text-to-text orientado a razonamiento, codigo agentico y conversacion, con 27.854.794.240 parametros totales (aproximadamente 30B en su nomenclatura comercial). Esta ficha describe la distribucion cuantizada, no el modelo original.

La relevancia de esta publicacion radica en que ofrece ocho niveles de cuantizacion (desde IQ2_XS de 10,99 GB hasta Q5_K_XL de 20,79 GB) junto con un codificador de vision BF16 sin perdida (`mmproj`), lo que permite ejecutar un modelo de ~30B con capacidad multimodal en GPUs de consumo de 12, 16 y 24 GB de VRAM mediante `llama.cpp`. El autor documenta curvas de calidad frente a tamano (KL divergence respecto a BF16 en cuatro dominios) y recomienda compilaciones concretas segun el presupuesto de VRAM disponible.

La licencia declarada es Apache 2.0 y el repositorio ocupa 122,9 GB en total, aunque cada fichero individual es sustancialmente menor. La model card advierte de un problema de estabilidad en `llama.cpp` upstream durante las pruebas del autor, que le llevo a evaluar con el runtime Strata.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); arquitectura interna no detallada en la informacion disponible |
| Parametros totales | 27.854.794.240 (~27,85B; nomenclatura comercial 30B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 262.144 tokens segun los comandos de ejemplo de la model card (con KV cache q8_0); el modelo base declara 128K como maximo de tokens en las evaluaciones |
| Tipos de cuantizacion | IQ2_XS, IQ2_S, IQ3_XXS, IQ3_S, IQ4_XS, Q4_K, Q5_K_M, Q5_K_XL (metodo FiskQ) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), mas `mmproj` BF16 para vision |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base: no se especifica si emplea atencion completa, atencion lineal, capas hibridas o un esquema MoE, ni el numero de capas, cabezas o dimension de embeddings. Lo unico confirmado es que se trata de un modelo multimodal de tipo image-text-to-text con un codificador de vision separable, empaquetado como `mmproj` en BF16, y que el modelo base pertenece a la familia Muse-Glimmer 1.5 de meta-models.

Tampoco se documentan en esta ficha los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). La model card si menciona capacidades de razonamiento configurable mediante etiquetas think y un parametro `--reasoning-effort` con valor `xhigh`, ademas de una funcion denominada DFlash-2 asociada a la decodificacion especulativa (`--draft-dflash2`), lo que sugiere soporte de decodificacion especulativa en el runtime. El trabajo tecnico propio de esta publicacion es la cuantizacion FiskQ, que produce GGUF 100% compatibles con `llama.cpp` stock sin forks personalizados.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline `conversational`).
- Razonamiento con modo de pensamiento configurable (etiquetas think) y niveles de esfuerzo (`--reasoning-effort xhigh`).
- Codigo agentico (`agentic-coding`) y resolucion de problemas matematicos; la model card reporta 96,67% en AIME 2025 para la cuantizacion Q4_K.
- Capacidad multimodal de entrada imagen-texto (image-text-to-text) mediante el `mmproj` BF16 opcional, con soporte de imagen y video segun la model card.
- Contexto largo: los ejemplos de despliegue llegan a 65.536, 131.072 y 262.144 tokens con KV cache cuantizado q8_0.
- Compatibilidad con endpoints (`endpoints_compatible`) y con el formato de plantilla `--jinja`.
- Soporte de decodificacion especulativa DFlash-2 en el runtime Strata.

## Casos de uso

- Asistente de programacion agentico en local: con Q4_K (13,01 GB en GPU) cabe en una RTX 4080 o 5080 de 16 GB y permite ejecutar bucles de edicion de codigo con tool calling y razonamiento extendido sin depender de APIs externas.
- Analisis de documentos e imagenes en puesto de trabajo: el `mmproj` BF16 de 3,85 GB habilita entrada de imagen y video; con Q5_K_M (15,94 GB en GPU) mas el codificador de vision se ajusta a 24 GB de VRAM, adecuado para extraccion de informacion de capturas, diagramas o PDF renderizado.
- Razonamiento matematico y verificacion de soluciones: el modo de razonamiento `xhigh` y el 96,67% reportado en AIME 2025 con Q4_K lo hacen util para tutoria o generacion de problemas con verificacion paso a paso.
- Procesamiento de contextos largos (hasta 262K tokens con IQ3_S en 16 GB): resumen y consulta sobre repositorios completos, expedientes o transcripciones extensas usando KV cache q8_0 para contener el consumo de memoria.
- Despliegue en estaciones con GPU de 12 GB: IQ2_S (9,15 GB en GPU) o IQ2_XS (8,30 GB) permiten servir el modelo en RTX 3060, 3080 Ti o 4070 con contexto de 65K a 131K, util para prototipado y evaluacion interna.
- Servidor de inferencia multiusuario en un solo nodo: `llama-server` con `--jinja` y muestreo oficial (T=1.0, top_p=0.95, top_k=64, min_p=0.0) expone una API compatible con clientes conversacionales; el autor reporta ~225-240 tok/s agregados en batching de 16 vias sobre un host de 6 nucleos con el sampler de Strata.
- Evaluacion comparativa de cuantizaciones: la tabla de KL divergence por dominio permite elegir el punto de la curva tamano-calidad adecuado para un presupuesto de VRAM concreto antes de desplegar en produccion.

## Benchmarks y rendimiento

La model card publica una evaluacion de divergencia KL respecto al modelo en BF16 en cuatro dominios (FineWeb, WT2 OOD, Code+Math y contexto largo), realizada con el runtime Strata v0.2.38 (`strata-glimmer 0.1.90`), KV cache q8_0, razonamiento `xhigh` y 128K tokens maximos.

| Cuantizacion | Tamano fichero | En GPU | FineWeb KL | WT2 OOD KL | Code+Math KL | LongCtx KL | KL medio |
|---|---:|---:|---:|---:|---:|---:|---:|
| FiskQ Q5_K_XL | 20,79 GB | 18,10 GB | 0,00510 | 0,00728 | 0,00887 | 0,00755 | 0,00720 |
| FiskQ Q5_K_M | 18,63 GB | 15,94 GB | 0,01098 | 0,01536 | 0,01985 | 0,01732 | 0,01588 |
| FiskQ Q4_K | 15,70 GB | 13,01 GB | 0,04272 | 0,05798 | 0,06818 | 0,06127 | 0,05754 |
| FiskQ IQ3_S | 13,51 GB | 10,82 GB | 0,04019 | 0,06194 | 0,07818 | 0,06007 | 0,06010 |
| FiskQ IQ3_XXS | 12,68 GB | 9,99 GB | 0,05378 | 0,08579 | 0,09815 | 0,08248 | 0,08005 |
| FiskQ IQ2_S | 11,85 GB | 9,15 GB | 0,07873 | 0,12365 | 0,13452 | 0,11943 | 0,11408 |
| FiskQ IQ2_XS | 10,99 GB | 8,30 GB | 0,12419 | 0,19367 | 0,18342 | 0,18363 | 0,17123 |
| FiskQ IQ4_XS (legacy V11+) | 14,93 GB | 12,24 GB | 0,04402 | 0,06232 | 0,08308 | 0,06301 | 0,06311 |

Datos adicionales reportados en la model card: Q4_K obtiene 96,67% en AIME 2025 (29 de 30 problemas resueltos) y IQ3_XXS alcanza 91,1% en Code+Math Top-1. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en GPU: entre 8,30 GB (IQ2_XS) y 18,10 GB (Q5_K_XL). La model card precisa que `token_embd.weight` (2,69 GB en BF16) permanece en RAM del sistema con `llama.cpp`, por lo que la VRAM en GPU es 2,69 GB inferior al tamano del fichero.
- Codificador de vision: `mmproj-Muse-Glimmer-1.5-30B-BF16.gguf` anade 3,85 GB de VRAM si se activa `--mmproj`.
- GPUs recomendadas por la model card: RTX 3060, 3080 Ti y 4070 para 12 GB (IQ2_S, IQ2_XS); RTX 4080, 5070 Ti y 5080 para 16 GB (Q4_K, IQ3_S, IQ3_XXS); RTX 3090, 4090 o Mac de 32 GB para 24 GB (Q5_K_M, Q5_K_XL).
- No se mencionan A100, H100 ni otros aceleradores de centro de datos en la informacion disponible.
- Opciones de despliegue: `llama.cpp` (`llama-server`) y el runtime Strata v0.2.38. No se documentan vLLM, Ollama ni TGI para este repositorio.
- Parametros de ejecucion de referencia: `-ngl 99 -fa on -ctk q8_0 -ctv q8_0 --jinja --reasoning on --reasoning-effort xhigh --temp 1.0 --top-p 0.95 --top-k 64 --min-p 0.0`, con `-c` de 65.536, 131.072 o 262.144 segun el presupuesto de memoria.
- Throughput reportado: aproximadamente 225-240 tok/s agregados en batching de 16 vias con el sampler no greedy de 202k de vocabulario de Strata, limitado por CPU monohilo en un host de 6 nucleos.
- Advertencia de estabilidad: el autor reporta cuelgues recurrentes de `llama.cpp` upstream en Muse-Glimmer-1.5 (con y sin `draft-dflash2`), con GPU al 100% y ~165 W y sin errores CUDA XID, en una RTX 3080 Ti con CUDA 13.2.

## Comparativa con modelos similares

La informacion disponible solo permite comparar cuantizaciones dentro del mismo repositorio; no se aportan datos de modelos alternativos de tamano o tarea comparables.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-FiskQ (este repo) | ~27,85B | hasta 262K con KV q8_0 (128K en evaluaciones) | Apache 2.0 | GGUF en Hugging Face, 8 cuantizaciones + mmproj BF16 |
| Modelos comparables de la misma categoria | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base; al no haber informacion sobre composicion del dataset ni idiomas soportados, el comportamiento fuera del ingles es incierto.
- Riesgo de alucinacion no cuantificado: no se publican evaluaciones de factualidad ni de tasas de alucinacion.
- Las cuantizaciones de 2 bits (IQ2_XS, IQ2_S) presentan divergencias KL medias de 0,17 y 0,11 respectivamente, sustancialmente peores que Q5_K_XL (0,0072); no son adecuadas para tareas de razonamiento o codigo exigentes.
- Problema de estabilidad reportado en `llama.cpp` upstream (cuelgues con GPU al 100% y ~165 W); las evaluaciones del autor se hicieron con Strata, no con `llama.cpp` stock.
- El `token_embd.weight` de 2,69 GB permanece en RAM del sistema, por lo que el requisito real de memoria total (GPU + RAM) supera la cifra de VRAM en GPU.
- El sampler no greedy de Strata con vocabulario de 202k es cuello de botella en CPU monohilo (~225-240 tok/s agregados en 16 vias sobre 6 nucleos), lo que limita el throughput en servidores pequenos.
- El codificador de vision es opcional y anade 3,85 GB de VRAM; sin el no hay capacidad multimodal.
- IQ4_XS es una compilacion legacy (V11+) que el propio autor desaconseja frente a IQ3_S o Q4_K.
- La licencia Apache 2.0 del repositorio de cuantizacion no garantiza por si sola los terminos del modelo base; conviene verificar la licencia de `meta-models/Muse-Glimmer-1.5-30B` antes de uso comercial.
- No se especifican los idiomas soportados ni el maximo de contexto nativo entrenado; el uso de 262K tokens depende de la configuracion de KV cache y no de una garantia del modelo.

## Enlaces

- Repositorio de cuantizaciones: https://huggingface.co/0xref/Muse-Glimmer-1.5-30B-FiskQ-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Codigo de FiskQ: https://github.com/daboisadasd/fiskq
- Runtime Strata v0.2.38: https://github.com/Niko1221/Strata/releases/tag/v0.2.38
- Referencia ISTA-DASLab: https://huggingface.co/ISTA-DASLab
- Datos de KL: `kl_summary.json` en el repositorio de cuantizaciones
