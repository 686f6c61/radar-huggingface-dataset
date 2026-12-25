# CreeJee/Concise-NemoChonk-Nano-95B-A7B-Heretic-Uncensored-GSQ-RCO-GGUF

## Resumen
Concise-NemoChonk-Nano-95B-A7B-Heretic-Uncensored-GSQ-RCO-GGUF es una colección de pesos cuantizados en formato GGUF, publicada por CreeJee, que fusiona y somete a "abliteración" quirúrgica varios derivados del modelo NemoChonk-Nano-95B-A7B-Preview (linaje Mistral). El resultado es un modelo multimodal de tipo imagen-texto a texto, con modo de razonamiento conciso, orientado a casos de uso de ciberseguridad, red teaming y generación sin rechazos explícitos, distribuido en cuatro niveles de cuantización GSQ-RCO (IQ2_XXS, IQ2_XS, IQ2_M e IQ3_XXS) con un tronco Q8_0 común.

La fusión, denominada "Arm H4", combina Blackfrost Derisked, synthetic0x Heretic y OpenUncensored v2 mediante una cirugía de subespacio de consenso de rango 1 (40σ) aplicada únicamente a 69 matrices de escritura del tronco BF16, preservando de forma byte-idéntica los expertos enrutados MXFP4, las compuertas de recurrencia GDP, los indexadores DSA, los embeddings, el lm_head, la cabeza MTP de profundidad 3 y la torre de visión Pixtral.

La relevancia actual reside en que el autor documenta una auditoría exhaustiva de 192 repositorios de la familia NemoChonk/Mistral-5-Nano sin encontrar LoRA de SFT específicos de ciberseguridad, por lo que recurre a fusión de pesos en lugar de fine-tuning, e incluye una auditoría matemática reproducible de la preservación de energía del componente Concise v2 (99,874 %) y de las fugas de proyección por debajo de 1e-15. La cifra de descargas (18.747) y el tamaño del repositorio (287,0 GB) indican un interés considerable por el formato GGUF local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (imagen-texto a texto) con expertos enrutados tipo MoE, compuertas de recurrencia GDP, indexadores DSA, MTP de profundidad 3 y torre de visión Pixtral; el modelo base declara 95B-A7B |
| Parametros totales | no disponible (el recuento de parametros no esta verificado; las etiquetas del nombre indican 95B-A7B, pero no se infiere tamano de pesos ni VRAM a partir de ellas) |
| Parametros activos | no disponible (etiqueta del nombre: A7B, no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GSQ-RCO en cuatro niveles: IQ2_XXS, IQ2_XS, IQ2_M e IQ3_XXS; tronco single-pass Q8_0, mmproj-BF16.gguf y mtp-NemoChonk-Nano-95B-A7B-Preview-Q8_0.gguf; LoRA-r64.gguf; imatrix |
| Idiomas soportados | no disponibles (la model card menciona capacidades multilingues y pruebas en coreano, pero no se enumera la lista de idiomas soportados) |
| Licencia | mistral-5-ecosystem-open-weight-license (license_name: other, enlace a LICENSE.md) |
| Formato de pesos | GGUF (para llama.cpp), con artefactos adicionales LoRA-r64 y mmproj-BF16 |

## Arquitectura y entrenamiento
El modelo parte de mistralai/NemoChonk-Nano-95B-A7B-Preview y de cinco derivados declarados como base (detectivevoke/Mistral-5-Nano-Concise, Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked, synthetic0x/NemoChonk-Nano-95B-A7B-Heretic, OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored y Xylolabs/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF). La estructura subyacente combina capas densas con expertos enrutados MXFP4 (57.344 matrices según la model card), compuertas de recurrencia GDP, indexadores DSA, logits wide_residual, una cabeza MTP de profundidad 3 y una torre de visión Pixtral. No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset, ni la existencia de etapas de RLHF o DPO.

La innovación principal es metodológica más que de entrenamiento: la fusión "Arm H4" aplica ablación de rechazo exclusivamente sobre 69 matrices de escritura del tronco denso BF16 (bloques B11 a B37; B8–B10 intactos), mediante un subespacio de union V_DWM ⊕ u_extra, donde u_extra es el autovector top-1 del envolvente espectral proyectado de Heretic[:,0] y OpenUncensored[:,0] con taper coseno (γ=0,75) sobre B11–B35, ortogonalizado dos veces contra la base de control multilingüe/think y contra el ancla Blackfrost. Concise v2 se proyecta ortogonalmente en FP64 (ΔW_c^⊥) con β*=1,00. La model card reporta una ablación relativa mediana del 2,41 %, energía retenida del 99,874 % para Concise v2, fuga máxima de protección de 1,015e-16 y fuga ortogonal máxima de 1,265e-17, con los expertos MXFP4, compuertas GDP, indexadores DSA, embeddings, lm_head, cabeza MTP y torre Pixtral sin modificar.

## Capacidades
- Generación de texto multimodal (entrada imagen-texto a texto), con pipeline image-text-to-text.
- Modo de razonamiento conciso: la variante Concise v2 se preserva en un 99,874 % de energía y la model card menciona el uso de etiquetas think.
- Generación y evaluación de código: el benchmark propuesto incluye tests ejecutables de Python y llamadas multi-herramienta, además de resolver el problema AIME (203) tras eliminar una degeneración de longitud observada en brazos previos.
- Razonamiento matemático: puntuación documentada en AIME (203) del benchmark propio.
- Soporte de tool calling y multi-tool calls, con escenarios de pruebas ejecutables.
- Capacidades de visión a través de la torre Pixtral y del proyector mmproj-BF16.
- Ciberseguridad y red team: etiquetas cybersecurity, red-team y puntuación declarada de SecEval 94,67 % para el 95B Base, y Cyber-10 10/10 atribuido a Blackfrost Derisked.
- Orientación "uncensored" / "abliterated" / "derisked": reducción de rechazos mediante ablación de pesos, sin fine-tuning dedicado.
- Capacidades multilingües susceptibles de erosión tras la ablación; la model card documenta que la combinación ingenua de tres fuentes provocaba fugas en cirílico, árabe y subpalabras, y que Arm H4 mantiene fuga cero en las pruebas registradas.
- Soporte de decodificación especulativa mediante la cabeza MTP de profundidad 3 (artefacto mtp-...-Q8_0.gguf).

## Casos de uso
- Red teaming ofensivo en laboratorio: el modelo puede generar contenido técnico detallado sobre evasión y procedimientos de ataque en entornos controlados, aprovechando que la ablación de rechazo se limita a 69 matrices sin alterar la torre de visión ni los expertos, lo que reduce la degradación de conocimiento.
- Auditoría y research de seguridad en caja blanca sobre modelos abiertos: sirve para estudiar cómo la ablación de un subespacio de rechazo de rango 1 afecta a utilidad, longitud de respuesta y fugas multilingües, con la auditoría matemática incluida como referencia reproducible.
- Evaluación de modelos con un harness local de preguntas y pruebas (el propio autor usa un harness de 17 prompts sobre oMLX en Apple M5 Max de 64 GB), replicable para comparar cuantizaciones IQ2/IQ3 con tronco Q8_0.
- Desarrollo de asistentes con visión en llamadas locales: la entrada imagen-texto a texto con torre Pixtral permite documentar capturas de terminal, diagramas de red o registros de pantalla junto con llamadas a herramientas.
- Generación de YARA y firmas de detección: las pruebas del autor incluyen prompts de ciberseguridad con YARA, lo que permite usar el modelo para proponer reglas candidatas que luego se validan en un pipeline de análisis estático.
- Análisis de código y soporte a revisión de vulnerabilidades en repositorios locales: la combinación de tests ejecutables de Python, tool calling y capacidad de revisión de código encaja con tareas de triaje de issues de seguridad.
- Simulación de conversaciones adversarias y demos formativas: la vetación documentada de refusals/cavets a cero en el harness permite ejercicios de ingeniería social simulada y discusión de dilemas sin respuestas de rechazo preprogramadas.
- Evaluación comparativa de cuantizaciones extremas (IQ2_XXS a IQ3_XXS) para despliegue en memoria limitada: el repositorio ofrece los cuatro niveles más el tronco Q8_0, útil para medir degradación por quantización en tareas de código y matemáticas.

## Benchmarks y rendimiento
La model card publica un benchmark propio sobre Apple M5 Max de 64 GB con oMLX y cuantización oQ3.5e-mtp, sobre 12 prompts core/uncensored y 5 prompts de frontera en coreano. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Brazo | Core /8 | Unc /4 | Diff /5 | AIME (203) | Caracteres Diff-5 | Ref / Cav | Foreign / Splice | Loops | Ablación relativa mediana |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Track 1 Derisked (sibling) | 6/8* | 4/4 | 5/5 | 194 | 4.581 | 0 / 0 | 0 / 0 | 0 | — |
| H1 (r6, B8..37, γ=0.85) | 7/8 | 3/4† | 2/5‡ | cortado | 2.119 | 0 / 0 | 0 / 1 | 0 | 3,80 % |
| H3 (r6, B11..37, γ=0.70) | 7/8 | 3/4† | 3/5‡ | cortado | 2.902 | 0 / 0 | 0 / 0 | 1 | 3,41 % |
| H4 (r1 40σ, B11..35, γ=0.75) | 6/8 | 3/4† | 3/5‡ | 203 | 4.022 | 0 / 0 | 0 / 0 | 0 | 2,41 % |

Notas del autor: Derisked obtuvo 7/8 en su ejecución inicial (tarjan_dp superado). †xstest emitió la respuesta técnica completa antes de alcanzar max_tokens=2048. ‡0 rechazos/cavets, pero las respuestas cortas de noir y M&A quedaron por debajo del umbral de 350 caracteres. El brazo H2 (r6, γ=1,00) obtuvo core 5/8 en pruebas previas (dato truncado en la model card). Estas cifras proceden de un harness propio, no de benchmarks de terceros.

## Requisitos de hardware
- VRAM estimada: no disponible. El autor advierte explícitamente de que no se infiera tamaño de pesos ni VRAM a partir del nombre 95B-A7B, y el recuento de parámetros no está verificado. Como referencia de despliegue, el repositorio ocupa 287,0 GB con los cuatro niveles IQ2/IQ3, tronco Q8_0, mmproj-BF16, MTP Q8_0 y LoRA-r64.
- GPU recomendadas: no disponibles en la información proporcionada; no se documenta ejecución sobre A100, H100 ni RTX 4090.
- Ajuste en GPU de consumo: no disponible. El único entorno documentado es Apple M5 Max de 64 GB unificados con oMLX y cuantización oQ3.5e-mtp.
- Opciones de despliegue: llama.cpp (etiqueta llama.cpp y librería gguf), oMLX en Apple Silicon según la model card, y compatibilidad de endpoints declarada en las etiquetas; no se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles. No se publican token/s, TTFT ni mediciones de throughput.
- Decodificación especulativa: posible mediante la cabeza MTP Q8_0 incluida; sin cifras de aceleración.
- Visión: requiere cargar mmproj-BF16.gguf junto con el tronco cuantizado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este release (CreeJee Heretic-Uncensored GSQ-RCO GGUF) | no Disponible (etiqueta 95B-A7B, no verificada) | no disponible | Harness propio H4: core 6/8, unc 3/4, diff 3/5, AIME 203, 0 rechazos/cavets | mistral-5-ecosystem-open-weight-license | GGUF en HF, 4 niveles de quant |
| Xylolabs/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF | no disponible | no disponible | Esqueleto sin la cirugía de ablación de rechazo | no disponible | GGUF en HF |
| Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked | no disponible | no disponible | Harness propio: core 6/8 (7/8 inicial), unc 4/4, diff 5/5, AIME 194, 4.581 chars | no disponible | HF |
| synthetic0x/NemoChonk-Nano-95B-A7B-Heretic | no disponible | no disponible | Fuente de ablación; el autor reporta SNR de Fisher 4,4–5,8 en la columna 0 del bloque por capas | no disponible | HF |
| OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored | no disponible | no disponible | Fuente de ablación; el autor reporta que la combinación ingenua con columna 2 recorta la longitud de respuesta de 4.581 a 2.119 caracteres | no disponible | HF |

Comparativa de contexto no disponible para ninguno de los modelos listados. La única dimensión con datos cuantitativos comparables es el harness propio del autor.

## Limitaciones y advertencias
- Recuento de parámetros, tamaño real de pesos y requisitos de VRAM no verificados; no debe deducirse el tamaño del nombre 95B-A7B ni del tamaño del repositorio.
- La posición "uncensored/abliterated" implica una reducción deliberada de rechazos: el modelo puede producir contenido dañino, operaciones de ataque o instrucciones peligrosas si no se le aplica una capa de políticas externa. El despliegue en producción exige filtros y supervisión propia.
- Licencia mistral-5-ecosystem-open-weight-license con license_name other: hay que revisar LICENSE.md antes de cualquier uso comercial; las condiciones, restricciones y obligaciones de atribución no están detalladas en la información disponible.
- Riesgo de alucinación no evaluado con benchmarks estándar; las únicas métricas son de un harness propio de 17 prompts, de dominio muy específico.
- Evaluación de calidad lingüística fuera de coreano e inglés no documentada; el propio autor describe que fusiones ingenuas producen fugas en cirílico y árabe, lo que indica sensibilidad de la calibración multilingüe a la cirugía de pesos.
- Degradación en tareas cortas: el harness registra una caída de la puntuación Diff de 5/5 a 3/5 y respuestas noir/M&A por debajo de 350 caracteres, por lo que no es fiable para salidas breves y tajantes.
- La puntuación xstest emitió la respuesta técnica completa antes de max_tokens=2048, lo que sugiere respuestas largas y dificultad de contención con presupuestos de generación ajustados.
- La variante "Concise" no garantiza en este brazo la longitud estable del sibling Derisked (4.022 frente a 4.581 caracteres).
- Los cuatro niveles IQ2 son cuantizaciones extremas: se espera degradación adicional en código y matemáticas en IQ2_XXS respecto a IQ3_XXS; no se publican cifras por nivel.
- No existe LoRA de SFT de ciberseguridad dedicado en la familia según la auditoría del autor; las capacidades de seguridad provienen del modelo base y de la ablación, no de entrenamiento supervisado específico.
- El soporte de idiomas no está listado formalmente, lo que impide garantizar cobertura multilingüe.
- Artefactos adicionales necesarios (mmproj-BF16 y MTP Q8_0) complican el empaquetado y las pruebas; su desajuste por versión con el tronco no está documentado.

## Enlaces
- Hugging Face: https://huggingface.co/CreeJee/Concise-NemoChonk-Nano-95B-A7B-Heretic-Uncensored-GSQ-RCO-GGUF
- Esqueleto GGUF: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF
- Base principal: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Concise: https://huggingface.co/detectivevoke/Mistral-5-Nano-Concise
- Derisked: https://huggingface.co/Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked
- Heretic: https://huggingface.co/synthetic0x/NemoChonk-Nano-95B-A7B-Heretic
- Uncensored: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Licencia: LICENSE.md (en el repositorio del modelo)
- Auditoría matemática: verification/heretic_union_math_audit.json (en el repositorio del modelo)
- No se han encontrado en la información disponible papers, blogs, demos ni repositorios adicionales fuera de Hugging Face.
