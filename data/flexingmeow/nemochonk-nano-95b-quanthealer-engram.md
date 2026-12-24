# Flexingmeow/NemoChonk-Nano-95B-QuantHealer-Engram

## Resumen

NemoChonk-Nano-95B-QuantHealer-Engram es un artefacto de correccion de cuantizacion desarrollado por el usuario de Hugging Face Flexingmeow. No es un modelo de lenguaje completo, sino un par de componentes ligeros: un modulo SwiGLU pre-head de 2,27 MiB en FP16 (formato `NCHEAL01 v2`, 1.188.864 parametros) y una tabla de engrama nativa `tekken` de 46,7 MiB en INT8 (formato `NCENG001 v3`). Ambos se destilan directamente del modelo profesor de precision completa `mistralai/NemoChonk-Nano-95B-A7B-Preview` sobre la version cuantizada a 32 GB `shinmegamiboson/Mistral-5-Nano-LookAtMyQuant-32GB`.

El problema que resuelve es la deriva residual de bajo rango que aparece justo antes de la capa `lm_head` al comprimir un modelo MoE hibrido de 95B parametros desde 63,3 GB hasta 32,46 GB (2,51 bpw en expertos con trellis de tasa mixta y 6 bits en `lm_head` con Lloyd-Max). El modulo corrige esa deriva con un cuello de botella residual SwiGLU regularizado de rango 128 y calibracion afin por canal, con un coste de inferencia inferior a 15 microsegundos por token.

Los resultados publicados por el autor muestran mejoras medibles frente al modelo cuantizado base sin regresiones en los dominios evaluados: reduccion del KL respecto al profesor del 7,2% en PopQA completamente fuera de distribucion y aumento de precision del 1,70%, con una variacion relativa de los pesos (`rel_d`) de solo 0,029. El repositorio, de 0,1 GB, no registra ninguna descarga ni valoracion en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Directorio de que gradiente descendente, no es un modelo de lenguaje completo: se compone de un modulo residual SwiGLU pre-head (rango 128, regularizado) y una tabla de engrama nativa `tekken` v4; el modelo base hijo es un MoE hibrido (arquitectura exacta del base no disponible) |
| Parametros totales | 1.188.864 parametros en el modulo Quant Healer (formatos `NCHEAL01 v2` y `NCENG001 v3`); el moo base tiene 95BASE y 7B activos segun el identificador, pero el repo 0,1 GB solo contiene los adaptadores, no los pesos del modelo |
| Parametros activos | 7B (según el identificador del modelo base `A7B`); los parametros del artefacto adaptador son de aplicacion completa |
| Longitud de contexto | No disponible en la model card ni en los metadatos |
| Tipos de cuantizacion | Modulo Quant Healer en FP16; tabla de engrama en INT8; el modelo base cuantizado usa trellis de tasa mixta de 2,51 bpw en expertos y `lm_head` en 6 bits Lloyd-Max (32,46 GB) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | `mistral-5-ecosystem-open-weight-license` (etiquetada como `other`) |
| Formato de pesos | No se especifican extensiones de fichero concretas; formatos internos `NCHEAL01 v2` (FP16) y `NCENG001 v3` (INT8); cannot se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El artefacto principal es un cuello de botella residual SwiGLU de rango 128 con calibracion afin por canal (`aff_scale`, `aff_bias`), inicializado a cero para garantizar paridad exacta con el modelo base en el paso 0. Se aplica sobre `h_final` (dimension 3072, tras la RMSNorm final) e introduce una perturbacion de norma relativa de 0,017 a 0,029 segun el conjunto de validacion. El autor exploró varias configuraciones en una ablation de 7 ejecuciones (desde calibracion afin de 0,01 MB hasta SwiGLU de rango 256 de 4,52 MB) y seleccionó `swiglu_r128_reg` (2,27 MiB) como ganadora por menor error relativo de perturbacion y mayor mejora media de KL.

El entrenamiento usa destilacion KL tipo profesor con 65 bins sensibles a la cola (`ce_weight = 0.0`): se alinean las probabilidades logaritmicas exactas top-64 del profesor de 63,3 GB mas el bin residual 65 (1 menos la suma de los top-64). Se usaron 655.360 tokens alineados de un solo documento con composicion de 70,8% Wikipedia/general, 25,2% codigo y 3,4% respuestas de QA. La regularizacion incluye `dropout = 0.25`, `weight_decay = 0.1` y `delta_reg = 0.05`. El autor advierte que anadir entropia cruzada sin regularizar (`ce_weight = 0.20`) o aumentar el rango sin esas regularizaciones provoca sobreajuste rápido con `rel_d > 0.40`. La innovacion tecnica principal es demostrar que el error de cuantizacion en `h_final` es suave y de bajo rango, lo que permite corregirlo con un adaptador diminuto en lugar de reentrenar los 95B parametros.

## Capacidades

- Generacion de texto condicionada por el modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`; el artefacto no genera por si mismo.
- Correccion de la deriva de cuantizacion en la capa previa al `lm_head` del modelo base cuantizado a 32 GB (`nano-lamq32`).
- Aplicacion de una tabla de engrama nativa `tekken` v4 en INT8 de 46,7 MiB como acompanamiento al healer.
- Mejora medida en QA de libro cerrado (TriviaQA) y en entidades fuera de distribucion (PopQA), sin degradacion en codigo ni en Wikipedia.
- Salida de logits alineados con el profesor de precision completa (acuerdo top-1 del 84,42% al 85,21% en PopQA).
- Soporte de tool calling, agentes, vision, audio o modo de razonamiento: no disponible; el modelo base es solo texto y el artefacto no anade esas capacidades.

## Casos de uso

- Despliegue en produccion de `Mistral-5-Nano-LookAtMyQuant-32GB` en GPU con 32 GB de VRAM o superior: aplicar el Quant Healer de 2,27 MiB tras la ultima RMSNorm reduce el KL respecto al profesor sin cambiar el grafo ni el coste de memoria, con menos de 15 microsegundos por token de sobrecoste.
- Servicios de QA de libro cerrado sobre entidades poco frecuentes: el aumento de precision del 1,70% en PopQA fuera de distribucion es directamente aplicable a asistentes que responden preguntas factuales sobre entidades no vistas durante el entrenamiento.
- Sistemas de busqueda y generacion aumentada (RAG) con restricciones de presupuesto: el healer corrige la distorsion de distribucion en el decodificador final, lo que reduce respuestas alucinadas en recuperacion de documentos reales (los conjuntos `wiki_lead` y `triviaqa` actuan como proxy).
- Asistentes de programacion empaquetados en 32 GB: la evaluacion en `val_code_doc` muestra descenso de NLL de 0,0024 y de PPL de 3,221 a 3,213 sin regresion, por lo que el artefacto es seguro en dominios de codigo.
- Plataformas de evaluacion de cuantizaciones: el pipeline publicado (`tools/eval_v4_dual.py`) y los JSON completos en `benchmarks/` permiten reproducir la comparativa profesor contra estudiante con fronteras de documento alineadas `bos=1`, util para investigadores que comparan esquemas de cuantizacion.
- Integracion de destilacion con bin residual 65: la tecnica de KL sensible a la cola (`ce_weight = 0.0`) es reutilizable para otros pares profesor-estudiante cuantizados con vocabularios grandes, ya que evita el sobreajuste al formato de la entropia cruzada.
- Aplicacion de engramas compactos en modelos destilados: la tabla `NCENG001 v3` de 46,7 MiB en INT8 demuestra un formato alternativo de memoria asociativa en modelos de lenguaje que otros desarrolladores pueden reutilizar para trabajar con nombres propios y entidades de cola.

## Benchmarks y rendimiento

Todos los numeros se midieron con `tools/eval_v4_dual.py` contra el profesor de 63,3 GB `mistralai/NemoChonk-Nano-95B-A7B-Preview`, con fronteras de documento `bos=1`. Los JSON en bruto estan en `benchmarks/`.

Artefacto recomendado para produccion: Branch A Quantization Healer (`swiglu_r128_reg`, 2,27 MiB).

| Conjunto de validacion | Tokens (N) | NLL base a healer (dNLL) | PPL base a healer | tKL base a healer (dTKL) | Precision base a healer | Acuerdo top-1 con el profesor | rel_d |
|---|---:|---:|---:|---:|---:|---:|---:|
| `val_wiki_lead` | 24.407 | 1,4964 a 1,4967 (+0,0003) | 4,466 a 4,467 | 0,0715 a 0,0716 (+0,0001) | 65,89% a 65,93% (+0,04%) | 90,52% a 90,52% (+0,00%) | 0,019 |
| `val_triviaqa` | 3.476 | 1,2403 a 1,2243 (-0,0160) | 3,457 a 3,402 | 0,0694 a 0,0658 (-0,0037 / -5,3%) | 57,59% a 58,31% (+0,72%) | 89,15% a 89,15% (+0,00%) | 0,027 |
| `val_popqa_ood` (100% OOD) | 4.070 | 3,7647 a 3,7730 (+0,0083) | 43,15 a 43,51 | 0,0676 a 0,0627 (-0,0049 / -7,2%) | 24,03% a 25,72% (+1,70%) | 84,42% a 85,21% (+0,79%) | 0,029 |
| `val_code_doc` | 24.328 | 1,1696 a 1,1672 (-0,0024) | 3,221 a 3,213 | 0,0258 a 0,0257 (-0,0001) | 73,73% a 73,74% (+0,01%) | 94,96% a 94,91% (-0,05%) | 0,017 |

Ablation de la rama A (7 ejecuciones sobre 655.360 tokens del profesor):

| Ejecucion | Tamano (FP16) | dTKL wiki_lead | dTKL triviaqa | dTKL popqa_ood | dTKL code_doc | dTKL medio | dNLL medio | dT1 medio | rel_d max |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `affine_6k_lr2e3` | 0,01 MB | +0,0004 | -0,0011 | -0,0032 | +0,0000 | -0,0010 | +0,0035 | +0,15% | 0,038 |
| `affine_vb_lr1e3` (con sesgo de vocabulario) | 0,54 MB | +0,0003 | -0,0011 | -0,0031 | -0,0000 | -0,0010 | +0,0014 | +0,15% | 0,032 |
| `linear_r64_reg` | 0,80 MB | +0,0002 | -0,0026 | -0,0036 | -0,0001 | -0,0015 | -0,0017 | +0,16% | 0,050 |
| `swiglu_r64_reg` | 1,19 MB | +0,0002 | -0,0032 | -0,0037 | -0,0001 | -0,0017 | -0,0010 | +0,02% | 0,036 |
| `swiglu_r128_reg` (ganadora) | 2,27 MiB | +0,0001 | -0,0037 | -0,0049 | -0,0001 | -0,00214 | -0,00246 | +0,18% | 0,029 |
| `swiglu_r256_reg` (3 ep, lr 1,5e-4) | 4,52 MiB | +0,0003 | -0,0037 | -0,0037 | -0,0001 | -0,00180 | -0,00690 | +0,03% | 0,028 |
| `swiglu_r128_csd05_ep4` (con CSD 0,05) | 2,27 MiB | +0,0005 | -0,0038 | -0,0039 | +0,0000 | -0,00178 | -0,00177 | -0,09% | 0,034 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K y similares) en la informacion disponible; las metricas son especificas del autor frente al profesor.

## Requisitos de hardware

- El artefacto de Adaptadores ocupa 0,1 GB en disco (2,27 MiB el healer y 46,7 MiB la tabla de engrama) y no ejecuta inferencia de lenguaje por si solo: requiere cargar el modelo base cuantizado de 32,46 GB.
- VRAM estimada para el modelo cuantizado base completo: no disponible; el nombre del artefacto indica 32 GB de perfil, por lo que se espera que quepa en GPU con 32 GB o mas (por ejemplo A6000, L40S, H100, A100 de 40/80 GB). No se especifica en la model card.
- Sobrecarga del healer en inferencia: menos de 15 microsegundos por token en FP16 y 1.188.864 parametros; el impacto en VRAM es de 2,27 MiB.
- Capacidad en GPU de consumo: no disponible para el modelo base; no se enumeran RTX 4090 u otras consumer GPU.
- Opciones de despliegue: no disponible; el autor solo referencia su herramienta `tools/eval_v4_dual.py`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible salvo el coste del healer (menos de 15 microsegundos por token).

## Comparativa con modelos similares

No disponible. El autor no publica comparativa con libros de modelos similares; los unicos puntos de referencia son el modelo base completo `mistralai/NemoChonk-Nano-95B-A7B-Preview` (profesor de 63,3 GB) y la cuantizacion `shinmegamiboson/Mistral-5-Nano-LookAtMyQuant-32GB`. No hay ejercicios con cifras de benchmarks estandar que permitan comparar con alternativas de la misma categoria.

## Limitaciones y advertencias

- El repositorio no contiene pesos de un modelo de lenguaje completo; solo los articulos de correccion de cuantizacion. No puede utilizarse como modelo independiente sin cargar `mistral-5-nano-look-at-my-quant-32gb`.
- Solo se declara el idioma ingles (`en`); no se informa de soporte multilingue.
- La longitud de contexto no se informa en la model card ni en los metadatos; no debe asumirse heredada del modelo base.
- Riesgo de alucinacion: el artefacto reduce la deriva de cuantizacion, pero no elimina el riesgo de alucinacion inherente al modelo base; en PopQA la precision sigue en el 25,72% tras la correccion.
- La evaluacion se limita a 655.360 tokens de entrenamiento y a cuatro conjuntos internos; no hay resultados en benchmarks publicos (MMLU, HumanEval, GSM8K), por lo que la generalizacion a otras tareas no esta demostrada.
- La licencia es `mistral-5-ecosystem-open-weight-license` (etiqueta `other`): las condiciones concretas de uso comercial no se detallan en la informacion disponible y deben consultarse en el texto de la licencia antes de desplegar.
- Efecto no uniforme: el NLL empeora ligeramente en PopQA OOD (+0,0083) y el PPL sube de 43,15 a 43,51 pese a la mejora de precision y de KL; el autor no explica esa brecha.
- Efecto de sobresobreajuste documentado: anadir entropia cruzada (`ce_weight = 0.20`) o subir el rango sin `delta_reg`/`dropout` produce `rel_d > 0.40`; cualquier reentrenamiento debe respetar la configuracion regularizada ganadora.
- No hay senales de mantencion: 0 descargas, 0 likes y creacion y actualizacion el mismo dia (24-12-2026).

## Enlaces

- Hugging Face: https://huggingface.co/Flexingmeow/NemoChonk-Nano-95B-QuantHealer-Engram
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Modelo base cuantizado: https://huggingface.co/shinmegamiboson/Mistral-5-Nano-LookAtMyQuant-32GB
- Repositorio de evaluacion y benchmarks dentro del autor: `tools/eval_v4_dual.py` y `benchmarks/` del propio repositorio de Hugging Face.
