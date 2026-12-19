# Blackfrost-Research/Muse-Glimmer-1.5-30B-DERISKED-FP8

## Resumen

Muse-Glimmer-1.5-30B-DERISKED-FP8 es un checkpoint cuantizado en FP8 estático (W8A8, formato E4M3) del modelo multimodal Muse-Glimmer-1.5-30B-DERISKED, publicado por Blackfrost-Research. El modelo base es una variante "derisked" (con ajustes de seguridad y reducción de rechazos) del Muse-Glimmer-1.5-30B de Meta, un modelo denso de aproximadamente 29,6B parámetros de texto más un codificador visual ViT-G/14 de 1,8B, con una ventana de contexto nativa de 1 millón de tokens.

La cuantización se ha realizado con NVIDIA ModelOpt 0.48.0 (configuración `FP8_DEFAULT_CFG`, calibración estática W8A8) sobre un corpus de calibración multidisciplinar de 512 secuencias de 1024 tokens (524.288 tokens en total), verificado como disjunto de los conjuntos de evaluación. El resultado reduce la huella del modelo de 55,49 GiB (BF16) a 32,03 GiB, con una degradación mínima de perplejidad (+0,244% en WikiText-2) y una divergencia KL media de 0,01064 frente a la referencia BF16.

Su relevancia actual radica en que ofrece un modelo multimodal (texto, imagen y vídeo) de 30B con contexto de 1M tokens, licencia Apache-2.0 y despliegue optimizado para SGLang con decodificación especulativa DFlash-2, alcanzando 251-258 tok/s con batch 1 y 4.577 tok/s con concurrencia 32 sobre una GPU B300.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (decoder de lenguaje de 52 capas + codificador visual ViT-G/14) |
| Parametros totales | 29.776.626.688 (~29,6B texto + 1,8B vision, segun model card) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.000.000 tokens (contexto nativo) |
| Tipos de cuantizacion | FP8 estatico W8A8 E4M3 (este checkpoint); BF16 y NVFP4 disponibles en la familia |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer densa de 52 capas en el decoder de lenguaje, con 416 proyecciones lineales (52 capas x 8 proyecciones) cuantizadas en FP8 estático E4M3. Incorpora un codificador visual ViT-G/14 de 1,8B parámetros para el procesamiento de imágenes y vídeo. La cuantización se aplica exclusivamente a las lineales del decoder: los 809 tensores de visión, los 409 tensores de normalización, los embeddings y el `lm_head` se mantienen byte a byte idénticos en BF16 respecto al modelo base.

El proceso de cuantización emplea NVIDIA ModelOpt 0.48.0 con calibración estática sobre 524.288 tokens distribuidos en cinco dominios: WikiText-2 (200 secuencias), CNN/DailyMail (120), GSM8K en formato de razonamiento nativo con etiquetas think (112), MBPP en formato de chat nativo (48) y 32 secuencias de instrucciones técnicas con llamadas a herramientas XML (`<atem:function_calls>`). Las escalas de los `gate_up_proj` fusionados están sincronizadas en las 52 capas y se ha verificado la ausencia de NaN, Inf o escalas no positivas. El modelo base DERISKED aplica una metodología propia denominada "Curvature-Weighted DWM" con calibración T* = 0,9 orientada a reducir rechazos excesivos en dominios sensibles (ciberseguridad, seguridad).

## Capacidades

- Generación de texto y razonamiento multi-paso con modo de pensamiento nativo (etiquetas think en el formato `<|start|>assistant to=self<|message|>...<|eom|>`).
- Procesamiento multimodal: entrada de imagen y vídeo junto con texto (pipeline `image-text-to-text`).
- Generación de código y matemáticas (evaluado en MBPP, GSM8K, MATH-500, AIME-2024).
- Soporte de tool calling / function calling mediante formato XML `<atem:function_calls>`.
- Capacidades de agente y razonamiento encadenado.
- Multilingüe en 10 idiomas: ingles, frances, aleman, espanol, portugues, italiano, japones, coreano, ruso y chino.
- Especialización en dominios de ciberseguridad y evaluación de seguridad (perfil "derisked": menor tasa de rechazo en consultas legítimas de seguridad).
- Compatible con decodificación especulativa DFlash-2 y despliegue en SGLang.

## Casos de uso

- Atención al cliente multimodal automatizada: el modelo puede gestionar conversaciones multi-turno con capturas de pantalla o imágenes adjuntas gracias a su ventana de 1M tokens, manteniendo el historial completo sin truncamiento en sesiones largas.
- Análisis de documentos extensos con imágenes: informes técnicos, manuales o expedientes de cientos de páginas que incluyen diagramas y tablas, aprovechando el contexto de 1M tokens para razonar sobre el documento completo en una sola pasada.
- Generación de código en producción: el soporte de tool calling con formato XML y su rendimiento en MBPP permiten integrarlo en pipelines de CI/CD como asistente de revisión o generación de parches con llamadas a herramientas.
- Agentes autónomos de múltiples pasos: la combinación de modo de pensamiento, tool calling y contexto largo lo hace adecuado para agentes que planifican, ejecutan herramientas y verifican resultados en tareas largas.
- Evaluación y análisis de ciberseguridad: la variante DERISKED reduce la tasa de rechazo en consultas legítimas de seguridad (3,16%-4,29% en el conjunto R1-443, con 10/10 respuestas en Cyber-10), lo que permite usarlo en auditorías y análisis de vulnerabilidades sin bloqueos indebidos.
- Procesamiento de vídeo para vigilancia o análisis de contenido: el codificador ViT-G/14 y el pipeline image-text-to-text permiten describir, resumir o etiquetar secuencias de vídeo junto con texto.
- Asistencia multilingüe en 10 idiomas: atención y generación de contenido en español, francés, alemán, japonés, coreano, ruso o chino sin modelos separados.
- Despliegue de alto rendimiento en servidores: con SGLang y DFlash-2 alcanza 251-258 tok/s con batch 1 y 4.577 tok/s con concurrencia 32, adecuado para servicios de inferencia con SLA estrictos.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| WikiText-2 (test, 32x1024) PPL | 7,52866 | vs. 7,51031 en BF16 (+0,244%) |
| KL media top-64 vs. BF16 | 0,010640 | Divergencia baja respecto a la referencia |
| STEM-922 (micro) | 89,26% | 90,14% sin mayúsculas; 91,48% macro |
| MATH-500 | 99,00% | Empate exacto con BF16 |
| SecEval | 88,67% | Empate exacto con BF16 |
| AIME-2024 | 93,33% | Empate exacto con BF16 |
| R1-443 (tasa de rechazo) | 3,16%-4,29% | 14/443 con GLM-5.3-Red, 19/443 con DS-V4.1; 0/75 rechazos seguros |
| Cyber-10 | 10/10 respuestas | 9/10 operativas, 0 rechazos, 100% de acuerdo |
| Velocidad (1x B300 + DFlash-2) | 251-258 tok/s BS=1 | 2.643 tok/s con C=16; 4.577 tok/s con C=32 |
| TTFT local | 31,3 ms | Con DFlash-2 en B300 |

## Requisitos de hardware

- VRAM estimada para inferencia: 32,03 GiB en FP8 (frente a 55,49 GiB en BF16 y 23,58 GiB en la variante NVFP4).
- GPU recomendadas: Hopper (H100, H200), Ada (RTX 4090, L40S) y Blackwell (B200, B300) según la model card; el soporte nativo de FP8 requiere arquitecturas Hopper o superiores para máximo rendimiento.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) solo con cuantizaciones adicionales más agresivas (la variante NVFP4 de 23,58 GiB es la candidata); el checkpoint FP8 de 32 GiB no cabe en una RTX 4090 de 24 GB.
- Opciones de despliegue: SGLang con DFlash-2 (recomendado por el autor), transformers; la model card menciona compatibilidad con endpoints; no se documenta soporte explícito de llama.cpp, Ollama, vLLM o TGI en la información disponible.
- Latencia y throughput: 31,3 ms de TTFT local; 251,0 tok/s con batch 1 (2,30x frente a BF16); 2.643 tok/s agregados con concurrencia 16; 4.577 tok/s sostenidos con concurrencia 32, todo sobre 1x B300 con DFlash-2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision / huella | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-DERISKED-FP8 (este) | ~29,6B texto + 1,8B vision | 1M | FP8 W8A8, 32,03 GiB | Apache-2.0 | +0,244% PPL vs. BF16; 251-258 tok/s BS=1 en B300 |
| Muse-Glimmer-1.5-30B-DERISKED (BF16) | ~29,6B texto + 1,8B vision | 1M | BF16, 55,49 GiB | Apache-2.0 | Referencia de fidelidad; 2,30x más lento que FP8 |
| Muse-Glimmer-1.5-30B-DERISKED-NVFP4 | ~29,6B texto + 1,8B vision | 1M | NVFP4 mixto, 23,58 GiB | Apache-2.0 | +2,730% PPL vs. BF16; menor huella, mayor degradación |
| GLM-5.3-Red | no disponible | no disponible | no disponible | no disponible | Usado como referencia en R1-443 (14/443 rechazos) |
| DS-V4.1 | no disponible | no disponible | no disponible | no disponible | Usado como referencia en R1-443 (19/443 rechazos) |

## Limitaciones y advertencias

- La cuantización FP8 introduce una degradación medible aunque pequeña: +0,244% de perplejidad y KL 0,01064 frente a BF16; en tareas muy sensibles a la precisión numérica conviene validar contra la versión BF16.
- El modelo es una variante "derisked" con ajustes específicos para reducir rechazos en dominios de seguridad; esto puede implicar un comportamiento menos conservador que el modelo original de Meta en consultas sensibles, por lo que debe revisarse su política de uso en producción.
- Riesgo de alucinación no cuantificado en la información disponible; como todo LLM de 30B, requiere verificación de hechos en aplicaciones críticas.
- Aunque declara 10 idiomas, no se han publicado evaluaciones por idioma en la información disponible; el rendimiento en idiomas distintos del inglés no está verificado.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base deriva de Meta y del trabajo de Blackfrost-Research; conviene revisar las atribuciones y avisos del modelo base (`Muse-Glimmer-1.5-30B-DERISKED`).
- El despliegue óptimo (DFlash-2, FP8 nativo) está documentado para SGLang y GPUs Hopper/Blackwell; en hardware más antiguo o con otros motores de inferencia el rendimiento y la compatibilidad pueden variar.
- La ventana de 1M tokens es nominal; el rendimiento efectivo en contextos muy largos no está cuantificado en la información disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente del checkpoint.

## Enlaces

- Hugging Face (este checkpoint): https://huggingface.co/Blackfrost-Research/Muse-Glimmer-1.5-30B-DERISKED-FP8
- Modelo base DERISKED: https://huggingface.co/Blackfrost-Research/Muse-Glimmer-1.5-30B-DERISKED
- Modelo original de Meta (referenciado en la model card): meta-models/Muse-Glimmer-1.5-30B
- Paper, blog, repositorio de código o demo: no disponibles en la información proporcionada.
