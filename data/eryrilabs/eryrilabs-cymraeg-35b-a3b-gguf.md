# EryriLabs/EryriLabs-cymraeg-35B-A3B-GGUF

## Resumen

EryriLabs Cymraeg 35B-A3B (GGUF) es una cuantización en formato GGUF del modelo EryriLabs Cymraeg 35B-A3B, un post-entrenamiento en galés (cymraeg) de Qwen4-35B-A3B (35.000 millones de parámetros totales, 3.000 millones activos, licencia Apache 2.0). Lo desarrolla Dwain Barnes bajo el sello EryriLabs como proyecto independiente de investigación abierta, y está orientado a generar prosa en galés fluida, terminología del sector público y mutaciones consonánticas naturales (treigladau).

El repositorio distribuye dos ficheros GGUF complementarios: el backbone de pesos cuantizado en IQ4_XS (18,1 GiB) y una tabla de embeddings por capa (PLE / engram) en IQ4_NL (10,7 GiB), que se descarga a RAM del sistema. El objetivo declarado es ejecutar el modelo completo en una única GPU de 24 GB con un rendimiento de unos 65-75 tokens por segundo por slot, manteniendo la tabla engram en memoria del sistema.

Su relevancia actual radica en que cubre un hueco poco atendido: modelos de razonamiento de gran tamaño con competencia real en galés, un idioma de bajos recursos, con evaluación reproducible en CymraegBench v0.1 y mejoras medibles frente al modelo base en fluidez, intrusión de inglés y tasa de palabras inventadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE derivada de Qwen4-35B-A3B, con proyecciones de atención completa y GatedDeltaNet, más tabla de embeddings por capa (PLE / engram) |
| Parametros totales | 35B (20.480.458.752 parámetros de pesos completos según metadatos del Hub) |
| Parametros activos | 3B |
| Longitud de contexto | Hasta 16.384 tokens en la configuración de ejemplo (`-c 16384`); no se especifica la longitud máxima nativa |
| Tipos de cuantizacion | IQ4_XS (backbone) e IQ4_NL (tabla engram) |
| Idiomas soportados | Galés (cy) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp b13361+) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos por token, que combina capas de atención completa con proyecciones GatedDeltaNet. Sobre esa base, EryriLabs aplica un post-entrenamiento en dos etapas con datos abiertos permisivos.

La etapa 1 es un pre-entrenamiento continuado (CPT) en galés con 16,67 millones de tokens empaquetados en bloques de 1.024 tokens y decontaminados con n-gramas de orden 10 frente a CymraegBench. Cubre diez dominios limpios: Gobierno de Gales, Senedd, Gobierno británico en galés, prosa del sector público, memorias de traducción, material para pacientes del NHS/Cwm Taf, transcripciones habladas del norte y del sur, y TermCymru. Se usa LoRA híbrido sobre las proyecciones de atención completa y de GatedDeltaNet (`r=32`, `use_rslora=True`), y la perplejidad de validación en galés cae un 43,5% (de 9,74 a 5,50).

La etapa 2 es un ajuste supervisado (SFT) orientado a fluidez con 3.617 filas conversacionales y de prosa estrictamente libres de solapamiento (OOV-clean), procedentes de prosa abierta Apache 2.0, definiciones y ejemplos de TermCymru bajo OGL v3.0, y datos generados por reglas de mutaciones, sí/no, registro, modismos y multi-turno. La pérdida de evaluación en SFT baja un 30,0% (de 1,71 a 1,20). El modelo se fusiona a una escala calibrada de 0,55x para equilibrar las ganancias en vocabulario y fluidez en galés con el razonamiento y el seguimiento de instrucciones del Qwen 4 base. No se menciona RLHF ni DPO en la información disponible.

## Capacidades

- Generación de texto en galés e inglés, con especial énfasis en prosa galesa fluida y terminología del sector público.
- Razonamiento y resolución de problemas, con modo de razonamiento configurable mediante el parámetro `--reasoning-effort` (en las evaluaciones se usó `low`).
- Aplicación correcta de mutaciones consonánticas (treigladau) y de registro lingüístico en galés.
- Traducción inglés-galés, evaluada con BLEU en CymraegBench.
- Comprensión lectora y respuesta a preguntas en galés (suites arc-welsh, copa-cy, welsh-yes-no).
- Aritmética y problemas matemáticos en galés (suite mgsm-cy).
- Resumen con fidelidad factual y citas (suite ccc-crynhoi-dyfynnu).
- Seguimiento de instrucciones multi-turno en galés.
- Compatibilidad con plantillas de chat mediante `--jinja` en llama.cpp.
- No se documenta soporte explícito de tool calling, function calling, visión o audio en la información disponible.

## Casos de uso

- Generación de prosa administrativa en galés: el modelo puede redactar documentos, comunicados y textos del sector público con terminología consistente (TermCymru) y mutaciones correctas, gracias al CPT sobre corpus del Gobierno de Gales y la Senedd.
- Traducción inglés-galés en entornos con requisitos de soberanía de datos: al ejecutarse localmente en una sola GPU de 24 GB, permite traducir documentación sensible sin enviar datos a servicios en la nube.
- Atención al ciudadano en galés: con 16.384 tokens de contexto y buen rendimiento en las suites de comprensión y sí/no, es adecuado para conversaciones multi-turno en servicios públicos bilingües.
- Resumen de documentos con citas: la suite ccc-crynhoi-dyfynnu reporta un 91,3% con fidelidad factual y citas del 100%, lo que lo hace útil para resumir informes y actas manteniendo trazabilidad.
- Asistente educativo en galés: su rendimiento en arc-welsh-easy (93,0%) y mgsm-cy (89,0%) lo hace viable para tutoría de comprensión lectora y matemáticas en escuelas galesas.
- Generación de contenido editorial y cultural: la mejora del 36% en palabras inventadas y del 25% en intrusiones de inglés frente al base lo hace apto para redacción de artículos y material divulgativo en galés.
- Prototipado e investigación en PLN de bajos recursos: al ser un GGUF ejecutable en hardware de consumo con llama.cpp, sirve como base reproducible para experimentos de evaluación y ajuste fino en galés.

## Benchmarks y rendimiento

Resultados de CymraegBench v0.1 (26 suites, 2.053 casos, `--seed 1 --max-cases 100`, `reasoning_effort = low`, GPU única de 24 GB):

| Modelo | Overall | Reasoning | Practical Welsh | Translation BLEU | Hardware |
|---|---:|---:|---:|---:|---|
| EryriLabs Cymraeg 35B-A3B (IQ4_XS, este repo) | 68,20 | 76,51 | 59,89 | 51,74 | GPU única 24 GB (18,8 GB VRAM) |
| EryriLabs Cymraeg 30B (Q4_K_M) | 71,40 | no disponible | no disponible | 60,71 | GPU única 24 GB (17,5 GB VRAM) |
| EryriLabs Cymraeg 12B (Q8_0, referencia AIsteddfod) | 62,14 | 59,84 | 64,44 | 48,94 | GPU única 24 GB |

Destaques por suite en IQ4_XS: arc-welsh-easy 93,0%, welsh-toxigen 91,0%, copa-cy 90,0%, mgsm-cy 89,0%, arc-welsh-challenge 87,0%, welsh-registers 82,0%, welsh-lexicon 48,0% (+9 puntos sobre el base Qwen4-35B-A3B), welsh-yes-no 61,0% (+4 puntos sobre el base), ccc-termau 87,5% (+6,25 puntos sobre el base), ccc-priod-ddull 90,6%, ccc-crynhoi-dyfynnu 91,3%.

Fluidez en formato largo (60 prompts largos en galés, `oov.py`) frente al base Qwen4-35B-A3B (UD-Q4_K_XL, 36,2 GB en dos GPU):

| Métrica | Base | Post-entrenado | Cambio |
|---|---:|---:|---:|
| Palabras desconocidas o inventadas por 1.000 | 50,3 | 32,3 | -36% |
| Intrusiones de inglés por 1.000 | 10,8 | 8,1 | -25% |
| Cortes prematuros (de 60) | 49 | 10 | -80% |
| Respuestas vacías (de 60) | 9 | 1 | -89% |

## Requisitos de hardware

- VRAM estimada: 18,8 GB para el backbone IQ4_XS en GPU, más la tabla engram IQ4_NL de 11,5 GB en RAM del sistema (se recomienda un mínimo de 16 GB de RAM libre).
- GPU verificada: una RTX 3090 de 24 GB, con unos 5,8 GB de margen libre.
- GPU recomendadas: cualquier tarjeta de 24 GB o más (RTX 3090, RTX 4090, A5000, L4 de 24 GB); en A100/H100 de 40-80 GB se podría mantener la tabla engram también en GPU, aunque no se documentan mediciones.
- Cabe en GPU de consumo: sí, en RTX 3090 y RTX 4090 de 24 GB; no cabe en tarjetas de 16 GB o menos en esta configuración.
- Despliegue: llama.cpp b13361+ (verificado con `llama-server`), con los flags `--ple`, `-ngl 99`, `-ot per_layer_token_embd=CPU`, `--lazy-mode off`, `--jinja`, `-c 16384`, `-t 8`. No se documentan otras opciones como vLLM, Ollama o TGI.
- Rendimiento: aproximadamente 65-75 tokens por segundo por slot en RTX 3090 con 8 hilos de CPU. Con `--lazy-mode off` la tabla engram queda fijada en RAM, unas 60 veces más rápido que el paginado perezoso desde disco.
- Ambos ficheros GGUF son obligatorios y deben estar en el mismo directorio.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Overall CymraegBench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EryriLabs Cymraeg 35B-A3B (IQ4_XS) | 35B totales / 3B activos | hasta 16.384 en ejemplo | 68,20 | Apache 2.0 | GGUF en Hugging Face |
| EryriLabs Cymraeg 30B (Q4_K_M) | no disponible | no disponible | 71,40 | no disponible | GGUF en Hugging Face |
| EryriLabs Cymraeg 12B (Q8_0) | no disponible | no disponible | 62,14 | no disponible | GGUF en Hugging Face |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | inferior en suites de galés (p. ej. -9 puntos en welsh-lexicon) | Apache 2.0 | safetensors y GGUF (UD-Q4_K_XL, 36,2 GB) |

El modelo de 30B obtiene mejor puntuación global y BLEU de traducción en una sola GPU de 24 GB, por lo que es la alternativa preferida si el objetivo principal es fluidez en prosa larga y traducción. El 12B es más ligero pero rinde peor en razonamiento. Frente al Qwen4-35B-A3B base, el post-entrenamiento mejora de forma consistente las métricas específicas de galés a costa de unos pocos puntos de razonamiento abstracto por la compresión a IQ4_XS.

## Limitaciones y advertencias

- Riesgo de alucinación en dominios especializados: las suites de consulta estrecha (welsh-cefr, welsh-bilingual-placenames, welsh-obscenities) no se entrenaron deliberadamente con generadores sintéticos, por lo que su rendimiento puede ser inferior.
- La cuantización IQ4_XS reduce la precisión de razonamiento abstracto frente a la versión UD-Q4_K_XL de 36,2 GB; para máxima fluidez en prosa larga se recomienda el modelo de 30B.
- El modelo está especializado en galés e inglés; no se documenta soporte fiable de otros idiomas.
- Requiere dos ficheros GGUF y una configuración específica de llama.cpp; un uso incorrecto de `--lazy-mode` degrada el rendimiento unas 60 veces.
- Licencia Apache 2.0: permite uso comercial, pero la sección 4(d) obliga a preservar la atribución a Dwain Barnes (EryriLabs) en el fichero NOTICE de redistribuciones y obras derivadas.
- Publicación independiente de aficionado y investigación, proporcionada "tal cual" y sin garantías; no es un producto comercial ni asesoramiento profesional.
- El repositorio tiene pocas descargas (365) y cero likes en el momento de la consulta, por lo que la validación comunitaria es limitada.
- No se documentan sesgos específicos más allá de los inherentes a los corpus del Gobierno de Gales y del sector público utilizados en el entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/EryriLabs/EryriLabs-cymraeg-35B-A3B-GGUF
- Modelo base: https://huggingface.co/unsloth/Qwen4-35B-A3B
- Modelo alternativo de 30B: https://huggingface.co/EryriLabs/EryriLabs-cymraeg-30B-GGUF
- Perfil del autor: https://huggingface.co/EryriLabs
- Benchmark CymraegBench: https://huggingface.co/BangorAI/cymraeg-bench
- Tablas de evaluación: carpeta `eval/cymraegbench-v0.1/` dentro del repositorio del modelo
