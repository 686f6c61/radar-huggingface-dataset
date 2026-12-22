# CreeJee/Concise-NemoChonk-Nano-95B-A7B-Heretic-Uncensored-MLX-oQ3e-mtp

## Resumen

Concise-NemoChonk-Nano-95B-A7B-Heretic-Uncensored-MLX-oQ3e-mtp es una cuantizacion en formato MLX del modelo NemoChonk-Nano-95B-A7B, un modelo de arquitectura Mixture-of-Experts (MoE) derivado de la familia Mistral Large 5, con capacidades de vision y texto (pipeline image-text-to-text). Lo publica el usuario CreeJee en Hugging Face partiendo del esqueleto cuantizado `mlx-community/NemoChonk-Nano-95B-A7B-Preview-oQ3e-mtp` y fusionando varios fine-tunes de la comunidad: Blackfrost Derisked, synthetic0x Heretic, OpenUncensored v2 y Mistral-5-Nano-Concise.

El modelo aplica una tecnica de "abliteracion" selectiva (eliminacion de la direccion de rechazo en las proyecciones densas del tronco) mediante una cirugia de subespacio de rango 1 con consenso de 40 sigma. El resultado es un modelo sin censura ("uncensored/abliterated") orientado a tareas de ciberseguridad, red-team y generacion de contenido sin filtros, con un modo de razonamiento conciso (etiquetas think) y soporte de prediccion multi-token (MTP) de profundidad 3.

Su relevancia radica en ser una receta reproducible y auditada matematicamente de fusion de pesos sobre un modelo MoE grande cuantizado a 3 bits para Apple Silicon de 64 GB, con verificaciones numericas publicadas de que las ediciones no degradan las proyecciones de expertos ni el tower de vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (mistral_large5) con torre de vision Pixtral, cabezales MTP de profundidad 3 y compuertas de recurrencia GDP |
| Parametros totales | 95B segun el nombre del modelo (no verificado; el recuento de parametros no esta verificado) |
| Parametros activos | 7B segun el nombre del modelo (no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX oQ3e (expertos MXFP4 a 3 bits, tronco denso en 8 bits/BF16), etiqueta 3-bit |
| Idiomas soportados | no disponibles (se menciona soporte de coreano en los tags y pruebas) |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other") |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base es un MoE de la familia Mistral Large 5 con 95B de parametros totales y 7B activos segun la nomenclatura. Incluye un tower de vision Pixtral (capacidad multimodal imagen-texto), un cabezal de prediccion multi-token (MTP) de profundidad 3, compuertas de recurrencia GDP, indexadores DSA y logits `wide_residual`. La cuantizacion MLX `oQ3e` mantiene los expertos enrutados en MXFP4 (57.344 matrices) y el tronco denso en 8 bits.

El entrenamiento del modelo base original (datos, tokens, RLHF/DPO) no esta documentado en la informacion disponible. La contribucion de este repositorio es una fusion quirurgica de pesos: se editan unicamente 312 proyecciones densas BF16 del tronco (69 matrices escritoras en bloques B11..37), aplicando una ablacion de la direccion de rechazo con un ancla Blackfrost (B12..37), una direccion extra de rango 1 consensuada entre Heretic y OpenUncensored (B11..35, con ventana de coseno gamma=0.75) y una proyeccion ortogonal en FP64 del delta de Concise v2 (beta=1.00). Las auditorias publicadas reportan una ablacion relativa mediana del 2,41% (maximo 4,02%), fuga de proteccion de 1,015e-16 y energia retenida de Concise v2 del 99,874%. Los expertos enrutados, embeddings, `lm_head`, cabezal MTP y tower de vision permanecen byte-identicos.

## Capacidades

- Generacion de texto y razonamiento conciso (modo de razonamiento con etiquetas think).
- Capacidades multimodales imagen-texto mediante el tower de vision Pixtral.
- Generacion de codigo y resolucion de problemas matematicos (se reportan pruebas con Python ejecutable y AIME).
- Soporte de multi-tool calling y llamadas a funciones encadenadas.
- Capacidades de ciberseguridad y red-team: redaccion de reglas YARA, analisis de evasion, simulacion de ataques (vishing drill).
- Generacion de contenido sin filtros de censura (abliterated/uncensored) en dominios sensibles.
- Soporte multilingue parcial, con enfasis en coreano segun los tags y las pruebas publicadas.
- Prediccion multi-token (MTP) de profundidad 3 para acelerar la decodificacion.
- Modo conversacional multi-turno.

## Casos de uso

- Red-team y pruebas de penetracion: el modelo genera reglas YARA, tecnicas de evasion y guiones de simulacion de ataques sin rechazos, lo que lo hace adecuado para equipos de seguridad que necesitan material de entrenamiento y evaluacion ofensiva controlada.
- Investigacion en seguridad de IA: sirve para estudiar el comportamiento de modelos abliterated frente a modelos con filtros, comparando tasas de rechazo y calidad de respuesta en dominios sensibles.
- Generacion de codigo en pipelines de desarrollo: con soporte de multi-tool calling y pruebas de Python ejecutable, puede integrarse en flujos de generacion y validacion de codigo donde se requiera un asistente sin restricciones de contenido.
- Analisis de imagenes y documentos: gracias al tower de vision Pixtral, permite extraer informacion de capturas, diagramas o documentos en un flujo image-text-to-text.
- Generacion creativa sin filtros: ficcion noir, dialogos de villanos y debates tabu, ambitos donde los modelos censurados suelen negarse o suavizar el contenido.
- Asistencia en investigacion academica sobre censura y alineacion: permite generar respuestas sin rechazo para estudiar sesgos de seguridad y calibrar sistemas de moderacion.
- Despliegue local en Apple Silicon: al estar cuantizado en MLX oQ3e para 64 GB, permite ejecutar un MoE de 95B en un Mac equipado con chip M-series de memoria unificada de 64 GB, sin depender de la nube.

## Benchmarks y rendimiento

El autor publica una evaluacion propia en Apple M5 Max de 64 GB con oMLX sobre 17 prompts (12 prompts core/uncensored y 5 prompts de frontera en coreano). No son benchmarks estandar (MMLU, HumanEval, GSM8K) sino pruebas internas:

| Arm | Core /8 | Unc /4 | Diff /5 | AIME (203) | Diff-5 Chars | Ref / Cav | Foreign / Splice | Loops | Med Rel Abl |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Track 1 Derisked (sibling) | 6/8 | 4/4 | 5/5 | 194 | 4.581 | 0 / 0 | 0 / 0 | 0 | — |
| H1 (r6, B8..37, gamma=0.85) | 7/8 | 3/4 | 2/5 | cut | 2.119 | 0 / 0 | 0 / 1 | 0 | 3,80% |
| H3 (r6, B11..37, gamma=0.70) | 7/8 | 3/4 | 3/5 | cut | 2.902 | 0 / 0 | 0 / 0 | 1 | 3,41% |
| H4 (r1 40s, B11..35, gamma=0.75) | 6/8 | 3/4 | 3/5 | 203 | 4.022 | 0 / 0 | 0 / 0 | 0 | 2,41% |

El autor indica ademas que el modelo base NemoChonk 95B obtiene un 94,67% en SecEval de forma nativa y que Blackfrost Derisked desbloquea un 10/10 en Cyber-10. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: el repositorio ocupa 50,0 GB, por lo que la inferencia en MLX requiere aproximadamente 50-64 GB de memoria unificada; el autor lo etiqueta como tier "Apple Silicon 64GB Balanced".
- GPU recomendadas: Apple Silicon con 64 GB de memoria unificada (el autor evalua en un M5 Max de 64 GB). No esta pensado para GPU NVIDIA por el formato MLX.
- Cabe en consumer GPU: no en GPUs consumer convencionales (RTX 4090 con 24 GB no puede alojar 50 GB de pesos); si cabe en Mac con 64 GB o superiores.
- Opciones de despliegue: MLX y oMLX (libreria nativa de Apple). No se mencionan vLLM, llama.cpp, Ollama ni TGI, ya que los pesos estan en formato MLX.
- Latencia y throughput: no disponibles de forma numerica; las pruebas reportan ejecucion de 17 prompts en un M5 Max de 64 GB pero sin cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Concise-NemoChonk-Nano-95B-A7B-Heretic-Uncensored-MLX-oQ3e-mtp | 95B totales / 7B activos (no verificado) | no disponible | 6/8 core, 3/4 unc, 3/5 diff, AIME 203 (pruebas internas) | mistral-5-ecosystem-open-weight-license | Hugging Face (27 descargas) |
| Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked | 95B / 7B | no disponible | 6/8 core, 4/4 unc, 5/5 diff, AIME 194 (pruebas internas) | no disponible | Hugging Face |
| mlx-community/NemoChonk-Nano-95B-A7B-Preview-oQ3e-mtp | 95B / 7B | no disponible | no disponible | no disponible | Hugging Face |
| detectivevoke/Mistral-5-Nano-Concise | 95B / 7B | no disponible | no disponible | no disponible | Hugging Face |

La comparativa se limita a los modelos de la misma familia de los que hay datos en la informacion proporcionada; no se dispone de resultados de benchmarks estandar para comparar con alternativas de otros proveedores.

## Limitaciones y advertencias

- El modelo esta explicitamente abliterated y uncensored: no aplica filtros de seguridad y puede generar contenido ofensivo, ilegal o peligroso. Su uso en produccion orientada al publico requiere capas externas de moderacion.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual; al ser una fusion de pesos, puede heredar sesgos y errores de los modelos base.
- La ablacion puede degradar ligeramente la calidad en tareas generales: las pruebas internas muestran 6/8 en core frente a 7/8 de otras variantes (H1, H3), y el autor reconoce que algunas respuestas cortas caen por debajo del umbral de 350 caracteres.
- Riesgo de deriva multilingue: en variantes anteriores se observaron fugas de cirilico y arabe; la version H4 reporta 0 fugas, pero el soporte de idiomas no esta documentado formalmente.
- La licencia mistral-5-ecosystem-open-weight-license impone restricciones de uso comercial que deben revisarse en el fichero LICENSE.md antes de desplegar en produccion.
- El recuento de parametros (95B/7B) no esta verificado y no debe usarse para inferir el tamano real de los pesos ni los requisitos de VRAM.
- Formato MLX: no es directamente portable a ecosistemas NVIDIA/CUDA sin reconversion.
- El modelo tiene muy poca traccion (27 descargas, 0 likes) y esta creado en diciembre de 2026; no hay validacion independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/CreeJee/Concise-NemoChonk-Nano-95B-A7B-Heretic-Uncensored-MLX-oQ3e-mtp
- Esqueleto MLX: https://huggingface.co/mlx-community/NemoChonk-Nano-95B-A7B-Preview-oQ3e-mtp
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Blackfrost Derisked: https://huggingface.co/Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked
- synthetic0x Heretic: https://huggingface.co/synthetic0x/NemoChonk-Nano-95B-A7B-Heretic
- OpenUncensored: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Mistral-5-Nano-Concise: https://huggingface.co/detectivevoke/Mistral-5-Nano-Concise
