# ahrazzle/SiliGoedel-V3.3-SelectiveGDN-Joint1b46-NVFP4

## Resumen

SiliGoedel-V3.3-SelectiveGDN-Joint1b46-NVFP4 es un checkpoint de cuantizacion selectiva derivado de PrincetonPLI/Goedel-Prover-V3, publicado por el usuario ahrazzle. Su proposito es escribir demostraciones formales en Lean 4 y verificar teoremas, no mantener conversaciones generales. El modelo base es un transformer hibrido con 48 capas Gated-DeltaNet (GDN) y 16 capas de atencion completa, con aproximadamente 20.612 millones de parametros segun los metadatos del Hub, y se distribuye bajo licencia Apache 2.0.

La innovacion principal es la preservacion selectiva de las proyecciones que mezclan tokens: solo se comprimen las 192 matrices MLP densas (17,11B parametros) con NVFP4 Joint1b x 4/6 (5,5625 bits por peso, SQNR de 22,2619 dB), mientras que las 144 matrices recurrentes GDN y las 64 proyecciones de atencion completa permanecen en BF16 exacto. El autor justifica esta decision con mediciones: cuantizar tambien las proyecciones de atencion degrada el Pass@1 en Lean de 29/80 a 19/80, mientras que comprimir solo los MLP mantiene 23/80 en solitario y 27/80 cuando un controlador Hone-X 24B TubeGuard deriva los pasos inciertos al modelo BF16 sin cuantizar.

El checkpoint ocupa 31,47 GB (29,31 GiB) en 8 shards y reduce el almacenamiento del backbone lineal en 1,8481x respecto al BF16 (26,33 GB frente a 48,65 GB). Es relevante ahora porque combina cuantizacion de 4 bits con un mecanismo de escalado causal que recupera el 93,1% del rendimiento BF16 (27/80 frente a 29/80) en un dominio donde los errores de cuantizacion se amplifican a lo largo de demostraciones multi-paso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con 48 capas Gated-DeltaNet (GDN) y 16 capas de atencion completa; backbone lineal de 400 matrices |
| Parametros totales | 20.612.407.168 (metadatos del Hub) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 Joint1b x 4/6 (5,5625 bpw en MLP, 8,6578 bpw en el backbone lineal); GDN y atencion completa en BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (8 shards; 31,47 GB / 29,31 GiB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura hibrida de Goedel-Prover-V3: 48 capas con matrices recurrentes Gated-DeltaNet y 16 capas de atencion completa, con 400 matrices lineales en total (192 MLP, 144 GDN y 64 proyecciones de atencion q/k/v/o). Sobre esa base, la cuantizacion se aplica exclusivamente a las 192 proyecciones MLP densas (17,11B parametros) mediante el esquema Joint1b x 4/6 NVFP4, que almacena bloques de 4 bits con escala compartida y permite gastar 4 o 6 bits de forma adaptativa (5,5625 bits por peso de media). El empaquetado es bit-exacto: los mismos bytes siempre desempaquetan los mismos numeros.

El checkpoint desciende de ahrazzle/Goedel-Prover-V3-PCWSC-DRQ-LoRA-SchmittTrigger-v3.2-mlabs, que a su vez parte de PrincetonPLI/Goedel-Prover-V3. La model card no detalla el dataset de entrenamiento original ni el numero de tokens, aunque incluye Salesforce/wikitext como dataset de evaluacion de perplejidad. El componente de escalado Hone-X 24B TubeGuard es un controlador de 24 bytes con aritmetica entera de punto fijo que compara la distancia entre las dos mejores opciones de siguiente token y deriva solo los pasos inciertos al modelo BF16, con un presupuesto objetivo del 5% (4,79% realizado) y sin acceder a informacion posterior al token generado. Se probo tambien una sonda esferica de rescate de 320,25 KiB en int8 que supero al control aleatorio en 3 teoremas pero no alcanzo el umbral preregistrado, por lo que no se incluye en el checkpoint.

## Capacidades

- Generacion de demostraciones formales en Lean 4 y verificacion de teoremas.
- Razonamiento multi-paso sobre contextos de prueba largos, apoyado en las capas GDN recurrentes y la atencion completa.
- Generacion de texto en ingles (pipeline text-generation, tarea conversacional).
- Escalado causal opcional con el controlador Hone-X 24B TubeGuard para derivar pasos inciertos al modelo BF16.
- No soporta tool calling ni function calling segun la informacion disponible.
- No dispone de vision: el checkpoint tiene el ViT eliminado y es text-only.
- No es un modelo de chat general ni un sustituto del verificador Lean.

## Casos de uso

- Generacion de pruebas Lean 4 en pipelines de investigacion: el modelo produce tacticas y demostraciones que se validan con leanchecker --fresh y cero axiomas, lo que permite integrarlo en flujos de formalizacion de matematicas.
- Verificacion formal en proyectos de software critico: se pueden generar lemas de correccion y comprobar su validez con Lean 4.36.0 antes de incorporarlos a una base de pruebas.
- Reduccion de coste de inferencia en servidores con GPU: el checkpoint de 31,47 GB frente a 53,80 GB del BF16 permite desplegar el modelo en GPUs con menos memoria, aceptando una perdida de 6 de 80 teoremas en solitario.
- Escalado selectivo en produccion: con el controlador TubeGuard al 5% de presupuesto, se recuperan 27/80 teoremas frente a 23/80 sin escalado, manteniendo el coste medio cerca del modelo cuantizado.
- Evaluacion comparativa de tecnicas de cuantizacion: el checkpoint sirve como referencia reproducible para medir el impacto de comprimir MLP frente a proyecciones de atencion en tareas de razonamiento largo.
- Formalizacion asistida en entornos de investigacion: investigadores que trabajan con Lean 4 pueden generar borradores de demostraciones y revisarlos manualmente, aprovechando la ventana de contexto y las capas recurrentes para pruebas extensas.
- Docencia y experimentacion en verificacion formal: el modelo permite generar ejemplos de demostraciones para cursos, siempre que se validen con el verificador Lean.

## Benchmarks y rendimiento

| Metrica | Este checkpoint | BF16 (referencia) |
|---|---|---|
| Lean 4.36.0 Pass@1 (80 teoremas) | 23/80 en solitario; 27/80 con escalado Hone-X 24B al 5% | 29/80 |
| Recuperacion respecto a BF16 | 93,1% con escalado | 100% |
| Tasa de flip de tokens en pruebas (teacher-forced) | 1,62% (68/4.208 tokens) | 0% |
| AUROC de flip con margen negativo | 0,9844 | No aplica |
| Perplejidad WikiText-2 | 8,5983 | 8,4030 |
| SQNR de cuantizacion | 22,2619 dB | No aplica |
| Velocidad de decodificacion | 134,24 tok/s (prueba de recarga en frio publicada) | No disponible |
| Conteo de manipulacion de enunciados | 29 (igual que BF16) | 29 |
| Bucles de tacticas | 0 | 1 |
| Presupuesto de escalado | 4,79% realizado (objetivo 5%) | No aplica |

## Requisitos de hardware

- VRAM estimada para inferencia: al menos 31,47 GB para el checkpoint en NVFP4; si se usa la ruta de escalado, se necesita ademas memoria para el modelo BF16 sin cuantizar (53,80 GB segun la model card).
- GPU recomendadas: NVIDIA H200 de 141 GB para las ejecuciones publicadas; el checkpoint cabe en GPUs con 40 GB o mas si no se usa el escalado.
- GPU de consumo: no cabe en tarjetas consumer de 24 GB (RTX 4090) ni en 32 GB, dado el tamano del checkpoint.
- Opciones de despliegue: transformers (libreria declarada); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 134,24 tok/s en la prueba de recarga en frio publicada sobre H200; no hay datos de latencia por token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento Lean | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SiliGoedel-V3.3-SelectiveGDN-Joint1b46-NVFP4 | 20,61B | No disponible | 23/80 solo; 27/80 con escalado | Apache 2.0 | Hugging Face (153 descargas, 1 like) |
| Goedel-Prover-V3 (BF16, base) | No disponible | No disponible | 29/80 | No disponible en la informacion | Hugging Face (PrincetonPLI) |
| Goedel-Prover-V3-PCWSC-DRQ-LoRA-SchmittTrigger-v3.2-mlabs | No disponible | No disponible | 29/80 (BF16 de referencia) | No disponible en la informacion | Hugging Face (ahrazzle) |
| Goedel-Prover-V3 MLP-only (comparativa citada) | No disponible | No disponible | 21/80 | No disponible en la informacion | No disponible |

## Limitaciones y advertencias

- Perdida de rendimiento frente al BF16: 23/80 en solitario frente a 29/80, es decir, 6 teoremas menos; incluso con escalado se queda en 27/80.
- Dependencia del escalado: recuperar 27/80 exige cargar tambien el modelo BF16 sin cuantizar, lo que anula parte del ahorro de memoria.
- Solo ingles y solo texto: el checkpoint tiene el ViT eliminado y no soporta otros idiomas ni vision.
- No es un modelo de chat general: su uso previsto es la generacion de pruebas Lean 4, y no sustituye la verificacion con Lean.
- Riesgo de alucinacion en demostraciones: la model card advierte de manipulacion de enunciados (29 casos, igual que BF16), por lo que toda prueba debe validarse con leanchecker.
- La sonda esferica de rescate no se incluye porque no alcanzo el umbral preregistrado, lo que limita las mejoras disponibles.
- La cuantizacion de las proyecciones de atencion completa degrada el Pass@1 a 19/80, por lo que no debe aplicarse a esas capas.
- Sin datos publicados de longitud de contexto, tool calling ni soporte de agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahrazzle/SiliGoedel-V3.3-SelectiveGDN-Joint1b46-NVFP4
- Modelo base: https://huggingface.co/PrincetonPLI/Goedel-Prover-V3
- Modelo intermedio: https://huggingface.co/ahrazzle/Goedel-Prover-V3-PCWSC-DRQ-LoRA-SchmittTrigger-v3.2-mlabs
- Dataset de evaluacion: https://huggingface.co/datasets/Salesforce/wikitext
