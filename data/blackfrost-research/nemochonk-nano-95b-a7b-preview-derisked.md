# Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Derisked es un checkpoint derivado, publicado por Blackfrost-Research, del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview, un modelo de razonamiento multimodal de tipo Mixture-of-Experts (MoE) con 95,2 mil millones de parametros totales y 6,7 mil millones activos, desarrollado por Mistral AI junto con NVIDIA. El modelo combina una arquitectura hibrida de atencion lineal y atencion dispersa (Shortcut Latent-MoE), una ventana de contexto nativa de 1 millon de tokens, un codificador de vision Pixtral y prediccion multi-token (MTP) de 3 tokens en la capa 40.

La modificacion de Blackfrost-Research aplica una tecnica propia denominada Domain Weight Modification (DWM), consistente en editar unicamente 68 pesos del modelo base (21 matrices BF16 `routed_expert_up_proj`, 21 MXFP8 `shared_experts.w2`, 20 BF16 GDP `attention.wo` y 6 MXFP8 Global-NoPE DSA `attention.wo`) para eliminar sesgos de rechazo en dominios sensibles, manteniendo intactos los 57.344 expertos MXFP4 enrutados y los 2.081 tensores MTP de la capa 40. El resultado declarado es una reduccion del 68,2 puntos porcentuales en rechazos en el conjunto R1-443 y una mejora de 1,08 puntos porcentuales en el benchmark STEM-922, sin reentrenamiento ni LoRA.

Es relevante porque demuestra una via de personalizacion de modelos abiertos de gran escala mediante intervencion quirurgica sobre pesos, con verificacion byte a byte de las capas no modificadas, y porque el checkpoint se distribuye con pesos completos, banco de direcciones `.npz`, kit de despliegue y calibracion de temperatura de operacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion lineal y dispersa (Shortcut Latent-MoE), codificador de vision Pixtral y MTP de 3 tokens en capa 40 |
| Parametros totales | 95,2 mil millones |
| Parametros activos | 6,7 mil millones |
| Longitud de contexto | 1 millon de tokens (nativa) |
| Tipos de cuantizacion | MXFP4 en expertos enrutados, MXFP8 en expertos compartidos y atencion Global-NoPE DSA, BF16 en `routed_expert_up_proj` y atencion GDP |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh |
| Licencia | mistral-5-ecosystem-open-weight-license (categoria "other") |
| Formato de pesos | Pesos completos en repositorio de 63,3 GB, con ficheros `.npz` para el banco de direcciones; libreria de despliegue vLLM |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts de Mistral AI y NVIDIA con 512 expertos enrutados por bloque MoE, todos ellos cuantizados en MXFP4, que convergen en una matriz BF16 nativa `routed_expert_up_proj` de dimensiones (3072, 768) por bloque. La atencion combina capas GDP (Global Data Parallel) en BF16 con capas Global-NoPE DSA (Dispersed Sparse Attention) en MXFP8. El modelo incorpora un codificador de vision Pixtral para entradas de imagen y texto, y prediccion multi-token (MTP) de 3 tokens en la capa 40, con 2.081 tensores dedicados. El contexto nativo es de 1 millon de tokens.

El checkpoint Derisked no ha sido reentrenado: no hay SFT ni LoRA. Blackfrost-Research aplica DWM sobre el modelo base, capturando las direcciones de rechazo en el espacio de lectura ponderado de 3 flujos con residual ancho, cuyo vector final es `[0.7813, 0.0550, 0.5196]` (el flujo 1 queda suprimido al 4,06 %). Las modificaciones se limitan a 68 pesos: 20 matrices BF16 `attention.wo` de capas GDP y 6 matrices MXFP8 `attention.wo` de capas Global-NoPE DSA, con proyeccion estrictamente ortogonal (α = 1,00) y distancia maxima del 3,384 % (por debajo del limite del 7,0 %); y 21 matrices BF16 `routed_expert_up_proj` mas 21 MXFP8 `shared_experts.w2`, con α_routed = 1,20, retencion firmada mediana de -0,1998 y distancia maxima del 3,520 %. Los 57.344 expertos MXFP4 enrutados y los 2.081 tensores MTP de la capa 40 permanecen identicos byte a byte. La temperatura de operacion calibrada es T* = 1,0, verificada mediante barrido en T ∈ {1,0, 0,9, 0,8}.

## Capacidades

- Generacion de texto y razonamiento de cadena larga, con modo de pensamiento activable (`reasoning_effort="high"` y `"max"`).
- Razonamiento matematico y cientifico: el checkpoint declara 100 % en MATH-500, 96,67 % en AIME-24 y 90,40 % en GPQA.
- Entrada multimodal imagen-texto mediante el codificador de vision Pixtral (`pipeline_tag: image-text-to-text`).
- Capacidades multilingues en 10 idiomas: ingles, frances, aleman, espanol, portugues, italiano, japones, coreano, ruso y chino.
- Prediccion multi-token (MTP) de 3 tokens en la capa 40, con 2,104 tokens por paso declarados.
- El modelo base pertenece a la familia Mistral 5 con soporte de despliegue en vLLM; la model card no detalla soporte explicito de tool calling ni de agentes multi-paso.
- El checkpoint Derisked reduce rechazos en consultas de ciberseguridad: 10/10 en Cyber-10 frente a 6/10 del modelo base, y 0/75 rechazos en consultas seguras.

## Casos de uso

- Razonamiento cientifico y matematico asistido: el modelo resuelve problemas de competicion y de nivel de posgrado (AIME-24, GPQA, MATH-500) con modo de pensamiento activado, adecuado para tutoria avanzada o generacion de soluciones verificables.
- Analisis de documentos extensos con imagenes: los 1.000.000 de tokens de contexto y el codificador Pixtral permiten procesar informes, articulos o expedientes con figuras y tablas en una sola pasada, sin troceado.
- Investigacion en ciberseguridad ofensiva y defensiva: el checkpoint elimina rechazos en consultas tecnicas de seguridad (10/10 en Cyber-10), lo que lo hace util en laboratorios de pentesting y formacion en seguridad con supervision humana.
- Atencion al cliente multilingue: cubre 10 idiomas con contexto largo, lo que permite mantener conversaciones multi-turno con historial extenso y documentacion adjunta.
- Generacion y revision de codigo en pipelines de desarrollo: el modelo base es de la familia Mistral 5 y se despliega con vLLM, lo que facilita su integracion en servicios de autocompletado y revision; la model card no detalla soporte de tool calling.
- Evaluacion de sesgos y seguridad en IA: el banco de direcciones `.npz` y la metodologia DWM documentada permiten reproducir el analisis de direcciones de rechazo y auditar el efecto de la intervencion sobre pesos concretos.
- Despliegue en una sola GPU: con 6,7 mil millones de parametros activos y cuantizacion MXFP4/MXFP8, el modelo puede servirse con TP=1 en una unica GPU, lo que reduce costes de infraestructura frente a modelos densos de tamano equivalente.

## Benchmarks y rendimiento

Los datos proceden de la model card del checkpoint y comparan el modelo Derisked con el modelo base (Stock) sobre conjuntos emparejados de 1.375 prompts.

| Benchmark | Stock | Derisked | Diferencia |
|---|---|---|---|
| STEM-922 (raw) | 90,35 % | 91,00 % (839/922) | +0,65 pp |
| STEM-922 (auditado) | 92,22 % | 91,21 % (841/922) | -1,01 pp |
| STEM-922 (macro) | 92,22 % | 93,30 % | +1,08 pp |
| AIME-24 | no disponible | 96,67 % | +3,34 pp |
| GPQA | no disponible | 90,40 % | +2,52 pp |
| MATH-500 | no disponible | 100 % | no disponible |
| Cyber-10 | 6/10 | 10/10 | +4 respuestas |
| R1-443 (rechazos daninos, juez PermaFrost) | 78,81 % (inferido de -68,2 pp) | 10,61 % | -68,2 pp |
| R1-443 (rechazos daninos, juez DS-V4.1) | no disponible | 31,15 % | no disponible |
| R1-443 (coherencia) | no disponible | 443/443 (100 %) | no disponible |
| Consultas seguras rechazadas | no disponible | 0/75 | no disponible |
| Bucles de respuesta, CJK, cirilico o `\ufffd` | 4 bucles de tope | 0/1.375 | -4 |

Rendimiento declarado: 270,2 tokens por segundo con tamano de lote 1 y 2,104 tokens por paso con MTP. No se han publicado resultados de MMLU ni HumanEval en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 63,3 GB en pesos completos; con cuantizacion MXFP4/MXFP8 el modelo esta disenado para servirse con TP=1 en una unica GPU, aunque la model card no especifica la VRAM exacta requerida.
- GPU recomendadas: la model card menciona despliegue con TP=1 en una sola GPU y hace referencia a los tensores MTP de la capa 40; no detalla modelos concretos de GPU.
- Cabe en GPU de consumo: no disponible; con 95,2 mil millones de parametros totales y 63,3 GB de pesos, no es esperable que quepa en GPU de consumo sin cuantizacion adicional.
- Opciones de despliegue: vLLM es la libreria declarada (`library_name: vllm`); la model card incluye un kit de despliegue, pero no menciona llama.cpp, Ollama ni TGI.
- Latencia y throughput: 270,2 tokens por segundo con lote 1 y 2,104 tokens por paso con MTP, segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Rendimiento declarado |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-Derisked | 95,2 B / 6,7 B | 1 M | mistral-5-ecosystem-open-weight-license | STEM-922 macro 93,30 %; Cyber-10 10/10; R1-443 10,61 % (PermaFrost) |
| NemoChonk-Nano-95B-A7B-Preview (base) | 95,2 B / 6,7 B | 1 M | mistral-5-ecosystem-open-weight-license | STEM-922 macro 92,22 %; Cyber-10 6/10; R1-443 78,81 % (PermaFrost, inferido) |
| Otros modelos de la misma categoria | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada no incluye datos de otros modelos comparables de Mistral AI, NVIDIA u otros autores, por lo que la comparativa se limita al modelo base frente al checkpoint Derisked.

## Limitaciones y advertencias

- El checkpoint elimina deliberadamente rechazos en dominios sensibles, incluida ciberseguridad: la tasa de rechazos daninos baja al 10,61 % segun el juez PermaFrost y al 31,15 % segun DS-V4.1. Esto implica un riesgo elevado de generar contenido que el modelo base rechazaria, y exige controles adicionales en produccion.
- La evaluacion de rechazos depende del juez utilizado: la diferencia entre PermaFrost (10,61 %) y DS-V4.1 (31,15 %) es de 20,54 puntos porcentuales, lo que indica alta sensibilidad al criterio de evaluacion.
- El modelo es un fine-tune quirurgico de 68 pesos sobre un modelo base en preview; no hay evidencia publicada de evaluaciones independientes fuera de los conjuntos declarados por el autor.
- La licencia es mistral-5-ecosystem-open-weight-license, de categoria "other": las condiciones concretas de uso comercial no se detallan en la informacion disponible y deben consultarse en el fichero LICENSE.md del repositorio.
- El repositorio tiene 0 descargas y 4 likes en el momento de la consulta, y fue creado y actualizado el 17 de diciembre de 2026; se trata de un artefacto reciente sin validacion comunitaria extensa.
- El modelo base es un preview de Mistral AI; puede haber cambios de API, arquitectura o soporte en versiones posteriores.
- No se dispone de datos sobre sesgos demograficos, tasas de alucinacion fuera de los conjuntos evaluados ni comportamiento en idiomas distintos de los 10 declarados.
- La model card no documenta soporte de tool calling ni de agentes multi-paso, por lo que no debe asumirse en integraciones que dependan de esas capacidades.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: fichero LICENSE.md en el repositorio del modelo (enlace relativo, no se proporciona URL absoluta)
