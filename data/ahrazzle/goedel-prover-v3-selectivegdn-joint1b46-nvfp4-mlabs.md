# ahrazzle/Goedel-Prover-V3-SelectiveGDN-Joint1b46-NVFP4-mlabs

## Resumen

SiliGoedel-V3.3-SelectiveGDN-Joint1b46-NVFP4 es un checkpoint cuantizado de Goedel-Prover-V3, un modelo especializado en demostracion automatica de teoremas en Lean 4. Lo publica el usuario ahrazzle a partir de PrincetonPLI/Goedel-Prover-V3 y de su propia variante intermedia Goedel-Prover-V3-PCWSC-DRQ-LoRA-SchmittTrigger-v3.2-mlabs. El modelo es solo texto (se ha eliminado la torre de vision) y su objetivo es generar pruebas formales verificables con `leanchecker`, no mantener conversaciones generales.

La innovacion principal es una cuantizacion selectiva: solo se comprimen las 192 matrices densas de MLP (17,11B parametros) a NVFP4 con empaquetado Joint1b x 4/6 (5,5625 bits por peso, 22,2619 dB de SQNR), mientras que las 208 matrices de mezcla de tokens (144 matrices recurrentes Gated-DeltaNet y 64 proyecciones de atencion completa) permanecen en BF16 exacto. El autor documenta que cuantizar esas proyecciones degrada Pass@1 en Lean de 29/80 a 19/80, por lo que la preservacion selectiva es un compromiso deliberado entre tamano y calidad.

El checkpoint ocupa 31,47 GB en 8 shards, frente a los 53,80 GB del modelo BF16 (1,7095x de ahorro). Por si solo resuelve 23 de 80 teoremas de prueba; con el controlador Hone-X 24B TubeGuard (24 bytes, aritmetica entera fija) que escala los pasos inciertos al modelo BF16 con un presupuesto del 5%, alcanza 27/80, el 93,1% del rendimiento BF16 (29/80). La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida transformer: 48 capas con Gated-DeltaNet (GDN) recurrente y 16 capas de atencion completa; backbone de 400 matrices lineales |
| Parametros totales | 20.612.407.168 (~20,6B) segun metadatos del Hub |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 Joint1b x 4/6 en MLP (5,5625 bpw); BF16 en GDN y atencion completa |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (8 shards, 31,47 GB / 29,31 GiB) |

## Arquitectura y entrenamiento

El modelo base Goedel-Prover-V3 emplea una arquitectura hibrida con dos tipos de capas: 48 capas con Gated-DeltaNet (GDN), un mecanismo recurrente con estado, y 16 capas de atencion completa. En total el backbone contiene 400 matrices lineales, de las cuales 144 son matrices recurrentes GDN, 64 son proyecciones de atencion completa (q/k/v/o) y 192 son proyecciones densas de MLP. La variante publicada elimina la torre de vision (ViT-stripped) y trabaja solo con texto.

El proceso de cuantizacion fue iterativo y experimental. El autor compara tres brazos: cuantizar todas las matrices lineales mantiene la perplejidad en WikiText-2 (8,5983 frente a 8,4030 en BF16) pero hunde el Pass@1 en Lean a 19/80; mantener solo las GDN en BF16 (Arm C, 7,9379 bpw, 2,0156x de compresion) tampoco recupera el rendimiento (19/80, 20/80 con escalado); solo el Arm B, que preserva GDN y atencion completa en BF16 y comprime unicamente los MLP, alcanza 23/80 en solitario y 27/80 con escalado. El empaquetado Joint1b x 4/6 es bit-exacto: cada bloque puede usar 4 o 6 bits de forma adaptativa con una escala compartida. El controlador Hone-X 24B TubeGuard es una regla causal de 24 bytes en enteros de punto fijo que compara el margen entre las dos mejores elecciones de siguiente token y deriva el paso al modelo BF16 cuando la incertidumbre supera el umbral, sin acceso a informacion posterior al token generado.

## Capacidades

- Generacion de demostraciones formales en Lean 4 verificables con `leanchecker --fresh` y sin axiomas.
- Razonamiento multi-paso sobre contextos de prueba largos gracias a la combinacion de capas recurrentes GDN y atencion completa.
- Modo de escalado causal opcional con Hone-X 24B TubeGuard que enruta pasos inciertos a un modelo BF16 de respaldo.
- Generacion de texto en ingles; pipeline `text-generation` y `conversational` declarados en el Hub.
- No incluye vision (ViT eliminado), audio ni tool calling documentado.
- No se documentan capacidades de function calling ni de agentes fuera del bucle de demostracion.

## Casos de uso

- Verificacion formal de lemas en proyectos Lean 4: el modelo genera tacticas y demostraciones que se validan con `leanchecker`, encajando en pipelines de CI que comprueban cada commit contra el kernel de Lean.
- Asistencia a matematicos en formalizacion: dado un enunciado en Lean, el modelo propone una demostracion completa que el investigador revisa y refina dentro de su entorno de desarrollo.
- Generacion de pruebas para bibliotecas de matematicas (Mathlib): automatizar lemas auxiliares repetitivos en un repositorio grande, usando el escalado Hone-X para los pasos mas inciertos.
- Evaluacion de tecnicas de cuantizacion: el checkpoint sirve como caso de estudio reproducible de cuantizacion selectiva con metricas publicadas (Pass@1, SQNR, tasa de flips) para investigadores que comparan esquemas NVFP4.
- Despliegue en servidores con GPU H200: con 31,47 GB de checkpoint y 134,24 tok/s de decodificacion en la comprobacion publicada, permite servir generacion de pruebas en lote sobre conjuntos de teoremas.
- Investigacion en escalado especulativo: el controlador TubeGuard de 24 bytes es un componente ligero y causal que puede integrarse como capa de enrutamiento entre un modelo cuantizado y uno BF16 en sistemas de inferencia hibrida.
- Generacion de datos sinteticos de demostraciones: producir pares (enunciado, prueba) para entrenar o evaluar otros modelos de demostracion, siempre que las pruebas se filtren con Lean.

## Benchmarks y rendimiento

| Metrica | SiliGoedel-V3.3 (NVFP4 selectivo) | SiliGoedel-V3.3 + Hone-X 5% | BF16 (V3.2) |
|---|---|---|---|
| Lean 4.36.0 Pass@1 (80 teoremas) | 23/80 (28,75%) | 27/80 (33,75%) | 29/80 (36,25%) |
| Perplejidad WikiText-2 | 8,5983 (cuantizacion completa de 400 matrices) | no aplica | 8,4030 |
| SQNR de cuantizacion | 22,2619 dB | no aplica | no aplica |
| Tasa de flips teacher-forced vs BF16 | 1,62% (68/4.208 tokens) | no aplica | referencia |
| AUROC de flip con margen negativo | 0,9844 | no aplica | no aplica |
| Presupuesto de escalado | no aplica | 4,79% realizado (objetivo 5%) | no aplica |
| Velocidad de decodificacion | 134,24 tok/s (H200, recarga en frio) | no disponible | no disponible |
| Prueba McNemar (27/80 vs 29/80) | no aplica | p = 0,7266 (dos colas) | referencia |

El autor tambien reporta que el brazo con solo GDN en BF16 (Arm C) se queda en 19/80 en solitario y 20/80 con escalado, y que cuantizar las 400 matrices lineales baja a 19/80.

## Requisitos de hardware

- VRAM estimada para inferencia: al menos 31,47 GB para el checkpoint NVFP4; si se usa la ruta de escalado Hone-X hay que sumar el modelo BF16 sin comprimir (53,80 GB de checkpoint), por lo que la configuracion completa exige del orden de 85 GB o mas.
- GPU recomendadas: NVIDIA H200 (141 GB) es la plataforma de las ejecuciones publicadas; una H100 de 80 GB puede alojar el checkpoint solo, pero no el par NVFP4 + BF16 completo.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en tarjetas de 32 GB sin offloading; no se documentan variantes GGUF ni de menor precision.
- Opciones de despliegue: libreria `transformers` con safetensors; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 134,24 tok/s de decodificacion en H200 en la comprobacion de recarga en frio publicada; no hay datos de latencia por peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Lean Pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SiliGoedel-V3.3 NVFP4 selectivo | ~20,6B | no disponible | 23/80 (27/80 con escalado) | Apache 2.0 | Hugging Face (97 descargas) |
| SiliGoedel-V3.2 BF16 | ~20,6B (53,80 GB) | no disponible | 29/80 | Apache 2.0 | Hugging Face (repo base del autor) |
| Goedel-Prover-V3 (PrincetonPLI) | no disponible | no disponible | no disponible (el autor cita 21/80 para MLP-only stock) | no disponible en la informacion | Hugging Face |
| SiliGoedel-V3.3 Arm C (solo GDN en BF16) | ~20,6B | no disponible | 19/80 (20/80 con escalado) | Apache 2.0 | variante experimental del autor |

## Limitaciones y advertencias

- Perdida de calidad medible: 23/80 frente a 29/80 del BF16 en solitario; el escalado recupera hasta 27/80 pero requiere cargar tambien el modelo BF16, anulando parte del ahorro de memoria.
- No es un modelo de chat general: esta entrenado para Lean 4 y no debe usarse como asistente conversacional.
- Las pruebas generadas deben verificarse siempre con Lean; el modelo puede producir demostraciones invalidas o manipular enunciados (el autor reporta 29 casos de statement tampering, igual que en BF16).
- Solo ingles; no hay soporte multilingue documentado.
- La cuantizacion selectiva depende de la arquitectura concreta (GDN + atencion completa); no es directamente transferible a otros modelos.
- El controlador Hone-X 24B TubeGuard no esta incluido en el checkpoint y debe implementarse aparte; la sonda esferica de rescate se probo pero no se incluyo por no alcanzar el umbral preregistrado.
- No hay datos de longitud de contexto ni de comportamiento con prompts muy largos.
- El repo tiene muy poca traccion (97 descargas, 1 like) y fecha de creacion en diciembre de 2026; conviene validar la reproducibilidad antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/ahrazzle/Goedel-Prover-V3-SelectiveGDN-Joint1b46-NVFP4-mlabs
- Modelo base: https://huggingface.co/PrincetonPLI/Goedel-Prover-V3
- Variante intermedia: https://huggingface.co/ahrazzle/Goedel-Prover-V3-PCWSC-DRQ-LoRA-SchmittTrigger-v3.2-mlabs
- Dataset citado: https://huggingface.co/datasets/Salesforce/wikitext
