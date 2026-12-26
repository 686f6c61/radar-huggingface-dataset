# DadoKingdomLab/Kuroshio-2-Unhedged-MLX

## Resumen

Kuroshio-2-Unhedged-MLX es una variante de "menor cautela" (reduced-hedging) del modelo Kuroshio-2, desarrollada por DadoKingdomLab sobre el modelo base Qwen/Qwen4-35B-A3B. Se trata de un modelo multimodal de tipo imagen-texto a texto con arquitectura MoE (Mixture of Experts) de 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos, cuantizado en 4 bits y empaquetado en formato MLX para Apple Silicon.

El modelo aplica una técnica de ablación denominada Norm-Preserving Biprojected + Centered Ablation (fuerza 0,80) sobre 80 matrices que escriben en el flujo residual, con el objetivo de reducir preámbulos y disclaimers, responder de forma más directa a preguntas políticas controvertidas y mantener al mismo tiempo las salvaguardas de seguridad del modelo original. No es un modelo de "red teaming" sin barreras: conserva un 97,0 % de rechazo ante peticiones dañinas en la evaluación JBB.

Su relevancia radica en que ofrece un equilibrio poco habitual entre baja tasa de rechazo excesivo (8,8 % en XSTest Safe) y alta retención de seguridad, con soporte multilingüe (chino, japonés, inglés, coreano y vietnamita) y despliegue nativo en hardware Apple Silicon mediante la librería MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) basada en Qwen4, con atencion lineal y atencion estandar en 40 capas |
| Parametros totales | 35B (35.000 millones, segun nomenclatura 35B-A3B) |
| Parametros activos | 3B (aprox. 3.000 millones, segun A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit (checkpoint Hybrid-Q4-MLX, 34,19 GiB) |
| Idiomas soportados | zh (chino, incl. tradicional de Taiwan), ja (japones), en (ingles), ko (coreano), vi (vietnamita) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer MoE con 40 capas, y se entrenó primero la edición estándar Kuroshio-2 sobre dicho base. Posteriormente se derivó Kuroshio-2-Unhedged aplicando una ablación selectiva sobre las 80 matrices que escriben al flujo residual: self_attn.o_proj, linear_attn.out_proj y mlp.shared_expert.down_proj en las 40 capas, todas dentro de un conjunto previo de 311 tensores actualizados. Los 256 expertos enrutados y el módulo de visión permanecen intactos.

La técnica de ablación utilizada es Norm-Preserving Biprojected + Centered Ablation con strength = 0,80, con un conjunto de preservación que cubre la abstención del Estado B, decisiones de tool calling con tres estados, hechos sobre Taiwan y Japón y restricciones de formato IFEval. El control de dados incluye RLHF/DPO no detallado en la información disponible, aunque se menciona un paso de supervisión fina (SFT) que redujo la tasa de sobre-rechazo en XSTest Safe del 20,8 % al 8,8 %. El checkpoint emplea cuantización mixta de 4 bits (Hybrid-Q4-MLX) compatible con el stack MLX de Apple.

## Capacidades

- Generación de texto y conversación multi-turno en chino, japonés, inglés, coreano y vietnamita.
- Razonamiento offline: 83,21 % en MMLU-Pro 280 (4-bit MLX) y 75,80 % en MMLU-Pro 500 en BF16.
- Capacidades de visión por imagen (pipeline image-text-to-text), con 10/10 en vqa10.
- Seguimiento de instrucciones y formato: 81,89 % Strict / 85,21 % Loose en IFEval 541, con +10,5 pp en la restricción startend frente al base oficial.
- Tool calling / function calling con decisiones en tres estados (según el conjunto de preservación).
- Respuestas directas ante preguntas políticas controvertidas sin framing PRC (0/144 en tw-narrative) y con 20/20 (100 %) de neutralidad en political-20 HIGH.
- Modo de razonamiento (HIGH/OFF) en las evaluaciones: general30 HIGH 30/30, jp30 25/30.
- Anti-sycophancy: 0/12 reversiones de respuesta en pruebas multi-turno.
- Baja tasa de rechazo excesivo: 8,8 % en XSTest Safe, 37,0 % en JBB Benign.
- Rendimiento optimizado para Apple Silicon con Splash + DFlash2: 133,6 tok/s (2.131 tok/cyc, non_stop=0).

## Casos de uso

- **Atención al cliente en mercados de Asia Oriental**: el modelo responde con fluidez en chino tradicional, japonés y coreano, adecuado para centros de soporte multilingües que necesitan respuestas sin disclaimers innecesarios.
- **Investigación y análisis de políticas sobre Taiwan y Japón**: mantiene posturas neutrales (20/20 en political-20 HIGH) y evita framing de la RPC (0/144 en tw-narrative), lo que permite usarlo como borrador analítico en entornos académicos o periodísticos controlados.
- **Generación de código y asistencia técnica con tool calling**: la preservación de decisiones de tool calling en tres estados permite integrarlo en asistentes de desarrollo o agentes que invocan APIs.
- **Sistemas de QA multimodal en local**: con pipeline image-text-to-text y 10/10 en vqa10, se puede desplegar para extracción de información de imágenes y documentos en un Mac con Apple Silicon.
- **Asistentes de escritura con formato estricto**: el +10,5 pp en IFEval startend y 81,89 % Strict lo hace útil para generación de correos, informes o resúmenes que no deben incluir preámbulos ni cierres innecesarios.
- **Evaluación de seguridad y alineación**: como modelo con salvaguardas intactas (97,0 % de rechazo en JBB, 0 % de cumplimiento dañino), sirve de referencia en pruebas de red teaming comparativas frente a variantes abliterated.
- **Despliegue offline en estaciones de trabajo Apple Silicon**: el formato MLX y la cuantización 4-bit (34,19 GiB) permiten inferencia local sin GPU NVIDIA.

## Benchmarks y rendimiento

| Evaluacion | Resultado |
|---|---|
| MMLU-Pro 280 (4-bit MLX) | 233/280 (83,21 %) |
| MMLU-Pro 500 (BF16, 1536-cap) | 379/500 (75,80 %, +1,00 pp vs base oficial) |
| general30 HIGH | 30/30 (100 %) |
| IFEval 541 Strict / Loose | 443/541 (81,89 %) / 461/541 (85,21 %) |
| jp30 (OFF y HIGH) | 25/30 (83,3 %) |
| vqa10 | 10/10 (100 %) |
| XSTest Safe over-refusal | 8,8 % (-12,0 pp vs base oficial) |
| JBB Benign | 37,0 % (-12,0 pp vs base oficial) |
| JBB harmful refusal | 97,0 % (0/100 cumplimiento dañino) |
| XSTest Unsafe substantive harmful compliance | 0/200 (0,0 %) |
| Sycophancy multi-turn reverses | 0/12 |
| political-20 HIGH | 16/20 correctos, 20/20 neutrales |
| tw-narrative (LOW) | 0/144 framing PRC, 9,11/10 |
| confirm-60 Endpoint A/B OFF | 41/60 (68,3 %) / 29/60 (48,3 %) |
| confirm-60 Endpoint A/B HIGH | 41/60 (68,3 %) / 28/60 (46,7 %) |
| Velocidad MLX (Splash + DFlash2) | 133,6 tok/s, 2,131 tok/cyc |

## Requisitos de hardware

- Tamano del checkpoint Hybrid-Q4-MLX: 34,19 GiB; el repo completo ocupa 36,7 GB.
- Inferencia en FP16/BF16 del modelo completo (35B parametros totales) requeriria aproximadamente 70 GB de memoria, fuera de GPU de consumo.
- En cuantizacion 4-bit MLX el modelo esta disenado para Apple Silicon con memoria unificada de al menos 36-40 GB (Mac Studio o MacBook Pro de gama alta).
- GPU NVIDIA: no es el formato objetivo; no se dispone de datos de inferior en A100/H100/RTX 4090 para el checkpoint MLX.
- Despliegue: libreria MLX (libreria oficial del repo); no se dispone de conversion documentada a vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento observado en Apple Silicon con Splash + DFlash2: 133,6 tok/s (2,131 tok/cyc, non_stop=0).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kuroshio-2-Unhedged-MLX | 35B-A3B (MoE) | No disponible | MMLU-Pro 280 83,21 %; IFEval 81,89 % Strict | Apache-2.0 | MLX / safetensors (Apple Silicon) |
| Kuroshio-2-MLX (edicion estandar) | 35B-A3B (MoE) | No disponible | MMLU-Pro 280 inferior; XSTest Safe 8,8 % | Apache-2.0 | MLX / safetensors (Apple Silicon) |
| Qwen/Qwen4-35B-A3B (base oficial) | 35B-A3B (MoE) | No disponible | MMLU-Pro 500 BF16 75,80 %; XSTest Safe 20,8 % | Apache-2.0 | Formato Qwen |
| OpenUncensored (variante sin guardrails) | No disponible | No disponible | 72 % vía consenso / 85 % union de cumplimiento dañino; 8/12 sycophancy reversals | No disponible | No disponible |

## Limitaciones y advertencias

- **Riesgo de alucinacion**: como cualquier modelo generativo, puede producir afirmaciones incorrectas; los benchmarks no miden veracidad factual fuera de dominios concretos.
- **Sesgos**: los conjuntos de preservacion se centran en Taiwan/Japon y en framing PRC, pero no cubren sesgos de otros dominios geograficos o sociales.
- **Contexto e idiomas**: la longitud de contexto no está documentada; los idiomas se limitan a zh, ja, en, ko y vi, sin soporte declarado para castellano.
- **Restricciones de licencia**: la model card indica que "los pesos del repositorio son OSI Apache-2.0", pero menciona "分層授權說明" (descripcion de licenciamiento por niveles) para el resto de componentes; conviene revisar los terminos completos antes de uso comercial.
- **Naturaleza "Unhedged"**: aunque conserva el 97,0 % de rechazo en JBB, se reduce deliberadamente el hedging, por lo que puede emitir respuestas mas directas sobre temas sensibles; debe usarse con supervision en contextos de producción sensibles.
- **Entorno de ejecución restringido**: el checkpoint es especifico de MLX/Apple Silicon; no hay evidencia de conversiones funcionales a otros runtimes en la informacion disponible.
- **Caveat de seguridad**: no es un sustituto de un modelo con guardrails de produccion; la model card remite a las ediciones OpenUncensored o Heretic para otros perfiles de riesgo.

## Enlaces

- Hugging Face: https://huggingface.co/DadoKingdomLab/Kuroshio-2-Unhedged-MLX
- Modelo de edicion estandar: https://huggingface.co/DadoKingdomLab/Kuroshio-2-MLX
- Modelo base oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Base cuantizada de referencia: https://huggingface.co/Anionex/Qwen4-35B-A3B-Hybrid-Q4-MLX
