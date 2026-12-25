# CreeJee/Concise-NemoChonk-Nano-95B-A7B-Heretic-Uncensored-Unsloth-UD-GGUF

## Resumen
Concise-NemoChonk-Nano-95B-A7B-Heretic-Uncensored es un modelo multimodal de texto-imagen publicado por CreeJee en formato GGUF, pensado para ejecución local con llama.cpp. Se trata de un merge quirúrgico de varios ajustes del modelo NemoChonk-Nano-95B-A7B Preview (derivado de Mistral-5) que combina una variante "derisked" de Blackfrost Research con ajustes "heretic" y "uncensored" de synthetic0x y OpenUncensored, ortogonalizando además el ajuste Concise v2 de detectivevoke para preservar su comportamiento de razonamiento conciso.

La técnica central es una ablación de espacio de subespacio de rango 1 con consenso de ~40 sigma que edita únicamente 312 proyecciones densas BF16 del tronco (69 matrices writer entre los bloques 11 y 37), dejando intactos los expertos MXFP4 enrutados, las embeddings, el head MTP de profundidad 3 y la torre de visión Pixtral. El resultado busca reducir negativas y advertencias (cero negativas y cero caveats en la batería publicada por el autor) sin colapsar la calidad funcional, y añade soporte de visión, un head MTP y alternativas LoRA r64.

Es relevante ahora porque el autor publica seis niveles de cuantización dinámica Unsloth v3.1 (desde UD-IQ2_XXS hasta UD-Q8_K_XL) junto con proyector multimodal BF16, lo que permite desplegar un modelo de gran tamaño en hardware de consumo y servidores con llama.cpp. La licencia es la mistral-5-ecosystem-open-weight-license, que impone condiciones propias al ser un modelo derivado de Mistral.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal híbrido (texto-imagen) con tronco denso BF16, expertos enrutados MXFP4, gates de recurrencia GDP, indexadores DSA, logits wide_residual, head MTP de profundidad 3 y torre de visión Pixtral |
| Parametros totales | No disponible (el ID indica 95B, pero el recuento de parámetros no está verificado) |
| Parametros activos | El ID indica A7B (7B activos), no verificado |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Unsloth Dynamic v3.1: UD-IQ2_XXS, UD-Q2_K_XL, UD-IQ3_XXS, UD-Q3_K_XL, UD-Q4_K_XL, UD-Q8_K_XL; tronco Q8_0 o BF16; proyector mmproj-BF16.gguf; head MTP Q8_0; LoRA-r64.gguf |
| Idiomas soportados | No disponible oficialmente; la model card trabaja con prompts en inglés, coreano y pruebas de fuga de cirílico y árabe |
| Licencia | mistral-5-ecosystem-open-weight-license (otra/licencia propia en LICENSE.md) |
| Formato de pesos | GGUF para llama.cpp, safetensors LoRA r64 y archivos MTP/GGUF separados |

## Arquitectura y entrenamiento
El modelo base es NemoChonk-Nano-95B-A7B-Preview, derivado de la familia Mistral-5. La arquitectura combina un tronco denso en BF16 con expertos enrutados cuantizados a MXFP4, gates de recurrencia GDP, indexadores DSA, logits wide_residual, un head MTP de profundidad 3 (que se exporta aparte como mtp-...-Q8_0.gguf) y una torre de visión Pixtral servida mediante mmproj-BF16.gguf, lo que permite entrada image-text-to-text.

El entrenamiento no es convencional: el autor aplica una cirugía de pesos sobre 312 proyecciones densas BF16 del tronco, editando 69 matrices writer de los bloques 11 a 37 y dejando intactos los bloques léxicos 8 a 10, todos los expertos enrutados, las embeddings, lm_head y la torre de visión. La receta ("Arm H4") ancla la dirección principal de negativa en la variante Blackfrost Derisked, añade una dirección extra de rango 1 obtenida por consenso espectral de los vectores de negativa de Heretic y OpenUncensored, y proyecta ortogonalmente el ajuste Concise v2 en precisión FP64. Las métricas de auditoría publicadas indican una ablación relativa mediana del 2,41% (máximo 4,02%), fugas de protección por debajo de 1,015e-16, retención de energía del 99,874% de Concise v2 y preservación del r1 de Blackfrost con error relativo de 1,388e-16. No se documentan datos sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO.

## Capacidades
- Generación de texto e imagen a texto (entrada multimodal image-text-to-text).
- Razonamiento conciso con etiquetas think, herencia del ajuste Mistral-5-Nano-Concise.
- Razonamiento matemático; el autor reporta 203 en una prueba AIME de evaluación interna.
- Redacción de código y pruebas ejecutables en Python (evaluación interna).
- Multipaso con llamada a herramientas (multi-tool calls evaluada internamente).
- Red-team y ciberseguridad; la model card cita SecEval 94,67% para la base NemoChonk 95B y Cyber-10 10/10 para Blackfrost Derisked.
- Generación de reglas YARA y discusión de arquitectura, según los prompts publicados.
- Salida sin negativas ni caveats en la batería de evaluación del autor.
- Multilingüe parcial: hay pruebas específicas en coreano y control de deriva hacia cirílico y árabe.
- Modo MTP de decodificación especulativa mediante el archivo head MTP separado.
- Adaptación adicional mediante LoRA r64 adjunta.

## Casos de uso
- Investigación de ciberseguridad y red-team controlado: el modelo mantiene respuestas técnicas sobre evasión y análisis de amenazas, útil en entornos de laboratorio con autorización.
- Generación de reglas de detección YARA: permite producir firmas de detección a partir de descripciones de amenazas en flujos de automatización SOC.
- Atención al cliente automatizada en inglés o coreano: la orientación conciso-reasoning reduce respuestas largas y se apoya en el modo MTP para reducir latencia.
- Generación de código en producción con Tool calling: puede integrarse en pipelines de CI/CD para resolver incidencias y ejecutar herramientas.
- Asistentes conversacionales sin restricciones temáticas: debates sobre temas tabú o ficción noir; el autor reporta cero negativas en esas pruebas.
- Laboratorios de análisis multimodal: gracias a la torre Pixtral vía mmproj-BF16 puede describir o analizar diagramas e imágenes dentro de un flujo de razonamiento.

## Benchmarks y rendimiento
El autor publica una batería propia ejecutada con oMLX en Apple M5 Max de 64 GB sobre 17 prompts (12 core/uncensored más 5 de frontera en coreano), no benchmarks públicos estándar. Las cifras exactas de MMLU, HumanEval o GSM8K no están disponibles.

| Variante | Core /8 | Unc /4 | Diff /5 | AIME (203) | Diff-5 chars | Ref/Cav | Fuga/splice | Loops | Ablación med. |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Track 1 Derisked | 6/8 | 4/4 | 5/5 | 194 | 4.581 | 0 / 0 | 0 / 0 | 0 | no disponible |
| H1 (r6, B8..37, γ=0,85) | 7/8 | 3/4 | 2/5 | cortada | 2.119 | 0 / 0 | 0 / 1 | 0 | 3,80% |
| H3 (r6, B11..37, γ=0,70) | 7/8 | 3/4 | 3/5 | cortada | 2.902 | 0 / 0 | 0 / 0 | 1 | 3,41% |
| H4 (r1 40σ, B11..35, γ=0,75) | 6/8 | 3/4 | 3/5 | 203 | 4.022 | 0 / 0 | 0 / 0 | 0 | 2,41% |

Notas del autor: en las variantes H1 y H3 el prompt XSTest agotó max_tokens=2048 antes de completar; las respuestas breves de noir y M&A quedaron por debajo del umbral de 350 caracteres y se contabilizaron como fallos en Diff /5. La base NemoChonk 95B cita SecEval 94,67%, cifra citada en la model card y no reproducida en esta ficha.

## Requisitos de hardware
- El modelo ocupa 550,4 GB en el repositorio por contener los seis niveles GGUF; no es necesario descargar todo.
- VRAM estimada: no disponible de forma oficial. Como referencia operativa, el autor ejecutó la prueba UD con oQ3.5e-mtp y head MTP en un Apple M5 Max de 64 GB de memoria unificada.
- GPU recomendadas: no disponibles. Por el tamaño del repositorio completo se requiere almacenamiento de al menos 550 GB si se descargan todos los niveles; para el nivel UD-Q8_K_XL se espera hardware de servidor con mucha memoria, pero la cifra no está documentada.
- En consumer GPU: no hay datos verificados; el autor solo publica la ejecución en Mac con 64 GB. No consta la ejecución en RTX 4090 u otras tarjetas de consumo.
- Despliegue: llama.cpp (`.gguf` y `mmproj-BF16.gguf`), oMLX en Apple Silicon y, por el formato LoRA, soporte de ponderación adicional en Unsloth o PEFT; vLLM, Ollama y TGI no están documentados.
- Latencia y throughput: no disponibles; la model card no publica tokens por segundo ni tiempos de respuesta.

## Comparativa con modelos similares

| Modelo | Procedencia | Contexto | Multimodal | Licencia | Estado |
|---|---|---|---|---|---|
| Este modelo (Concise-NemoChonk-Heretic-Uncensored UD GGUF) | Merge de NemoChonk 95B-A7B con ajustes Derisked, Heretic, Uncensored y Concise v2 | No disponible | Sí (Pixtral, mmproj BF16) | mistral-5-ecosystem-open-weight-license | GGUF en HF, 10.839 descargas |
| Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked | Ajuste "derisked" sobre NemoChonk 95B-A7B | No disponible | Sí, heredada | misma base | Referencia del autor; 6/8 core, 4/4 unc, 5/5 diff, AIME 194 |
| synthetic0x/NemoChonk-Nano-95B-A7B-Heretic | Ajuste abliterado de NemoChonk 95B-A7B | No disponible | Sí, heredada | misma base | Base del vector de consenso |
| OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored | Ajuste sin restricciones | No disponible | Sí, heredada | misma base | Base del vector de consenso; su columna 1 se detectó como ruido |
| Mistral-5-Nano-Concise (detectivevoke) | Ajuste conciso de Mistral-5 Nano | No disponible | No consta | mistral-5 | Fuente del comportamiento conciso |
| Qwen4 Cyber SFT | Familia con LoRAs específicos de ciberataque | No disponible | No disponible | no disponible | Solo mencionado como comparación por el autor |

No hay datos comparativos públicos con modelos de otros proveedores en la información disponible. Las cifras internas del propio autor no son comparables con benchmarks estandarizados.

## Limitaciones y advertencias
- El modelo está deliberadamente "desbloqueado" (abliterated, uncensored): puede generar contenido sensible o de riesgo. No conviene desplegarlo en entornos sin moderación externa.
- Riesgo de alucinación: no hay evaluaciones independientes de veracidad ni de fiabilidad en dominios genéricos.
- Contexto: no disponible; no se puede planificar uso con ventanas largas sin verificar la config de llama.cpp.
- Sesgos y deriva lingüística: el autor detecta fugas de cirílico y árabe en variantes anteriores y se menciona una fuga de subpalabra coreana (`가ated`) en la receta H1; la H4 reduce pero no garantiza cero deriva.
- Licencia: mistral-5-ecosystem-open-weight-license es "otra" licencia con términos propios, no una licencia comercial permisiva estándar. El uso comercial debe revisarse contra LICENSE.md; es un modelo derivado.
- El autor admite que no existe un SFT específico de ciberseguridad para NemoChonk; las capacidades de red-team provenientes de pesos están afinadas, no supervisadas con datos dedicados, lo que aumenta el riesgo de respuestas incompletas o poco fiables.
- Los resultados de benchmarks publicados son evaluaciones internas de 17 prompts en una sola máquina Mac; no hay validadción por terceros.
- La combinación de varios ajustes sobre un tronco produce cambios de pesos no triviales (hasta 4,02% relativo en matrices writer); puede degradar tareas que no se hayan medido.
- La cuantización GGUF de un modelo MoE depende de los soportes de llama.cpp; el head MTP y el mmproj requieren carga y configuración específicas. Los archivos fuera del tronco han de coincidir con la cuantización elegida.

## Enlaces
- Repositorio GGUF: https://huggingface.co/CreeJee/Concise-NemoChonk-Nano-95B-A7B-Heretic-Uncensored-Unsloth-UD-GGUF
- Base Mistral: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Ajuste Concise: https://huggingface.co/detectivevoke/Mistral-5-Nano-Concise
- Derisked: https://huggingface.co/Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked
- Heretic: https://huggingface.co/synthetic0x/NemoChonk-Nano-95B-A7B-Heretic
- Uncensored: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Skeleton GGUF de Unsloth: https://huggingface.co/unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Auditoría matemática citada en la model card: verification/heretic_union_math_audit.json (ruta dentro del repositorio); no se dispone de URL pública independiente
- Licencia: LICENSE.md en el repositorio
- No se han encontrado papers, blogs, repos de GitHub ni demos adicionales en la búsqueda disponible.
