# Blackfrost-Research/Ling-3.3-flash-DERISKED

## Resumen

Ling-3.3-flash-DERISKED es un ajuste fino quirúrgico del modelo inclusionAI/Ling-3.3-flash, publicado por Blackfrost-Research. Se trata de un modelo multimodal de tipo imagen-texto-a-texto concebido para razonamiento de alto nivel y para tareas relacionadas con ciberseguridad (operaciones de red team y blue team, investigación de vulnerabilidades y tareas técnicas de doble uso). El problema que aborda es el exceso de rechazos falsos del modelo base: en lugar de aplicar SFT, LoRA o filtros en tiempo de ejecución, el ajuste modifica únicamente un subconjunto pequeño de matrices densas del flujo residual.

El modelo conserva la arquitectura híbrida del modelo base: 63 capas de atención lineal KDA y 9 capas de atención completa CSA/MLA, con 512 expertos MoE enrutados (top-8), 1 experto compartido y una torre de visión de 27 capas (qwen3_moe_vit). La ventana de contexto nativa es de 1 millón de tokens. El repositorio ocupa 566,7 GB y contiene pesos en safetensors FP8 por bloques de [128, 128] preparados para servir con sglang.

Su relevancia actual radica en que demuestra que es posible reducir drásticamente los rechazos indebidos en tareas autorizadas de seguridad sin degradar el rendimiento en STEM ni perder fidelidad en el resto de capacidades: el modelo reporta un 98,64 % en STEM-294 (0,34 puntos por encima del modelo base) y mantiene intactos todos los expertos MoE y los pesos de visión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con atención híbrida KDA (atención lineal) + CSA/MLA (atención completa) y torre de visión qwen3_moe_vit (27 capas) |
| Parametros totales | 564.465.283.888 (~560B) |
| Parametros activos | ~25B |
| Longitud de contexto | 1M tokens nativos |
| Tipos de cuantizacion | FP8 E4M3 por bloques [128, 128] nativo; no se documenta GGUF ni otras cuantizaciones |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Ling-3.3-flash-DERISKED hereda la arquitectura del modelo base inclusionAI/Ling-3.3-flash. Se trata de un transformer MoE con una proporción de 7:1 entre capas de atención lineal KDA (63 capas) y capas de atención completa CSA/MLA (9 capas), 512 expertos enrutados con top-8, un experto compartido y una torre de visión de 27 capas en FP8 por bloques. El contexto nativo alcanza 1 millón de tokens.

El ajuste fino se ha realizado sin SFT, sin adaptadores LoRA y sin filtros en tiempo de ejecución. La técnica empleada, denominada Domain Weight Modification (DWM) ponderada por curvatura, actúa sobre un conjunto mínimo de matrices densas escritoras del flujo residual distribuidas en 2 de los 53 shards del repositorio. En concreto, se editaron 94 tensores lógicos (188 claves de 211.321) mediante proyecciones que combinan dos circuitos de rechazo semior—togonales: un circuito de prefijo (prefill) y un circuito de pivote dentro de las etiquetas think. La solución se obtuvo con regularización de Tikhonov sobre la curvatura de activaciones benignas, reduciendo la energía de curvatura benigna en un 83,2 % (ratio medio 0,1681) y la KL de validación offline unas 4,5 veces respecto a una proyección euclídea sin ponderación. Todos los expertos enrutados (34.816 tensores) y los pesos de visión (333 tensores) permanecen idénticos byte a byte al modelo original, y se aplicaron restricciones de espacio nulo para proteger tokens de control (EOS, delimitadores de razonamiento, tokens de llamada a herramientas ling3) y subespacios CJK/cirílico, con una fuga máxima en subespacios protegidos de 8,44e-17.

## Capacidades

- Generación de texto y razonamiento de alto nivel, con modo de pensamiento activable y desactivable de forma limpia (thinking ON/OFF).
- Razonamiento matemático y científico (resultados declarados en HumanEval, AIME 2024, MATH-500 y STEM-294).
- Generación de código y resolución de problemas de programación.
- Llamada a herramientas estructurada mediante tokens de control nativos ling3.
- Capacidades de agente y razonamiento multi-paso a lo largo de ventanas de hasta 1M de tokens.
- Multimodalidad de imagen a texto: el modelo acepta imágenes a través de la torre de visión qwen3_moe_vit.
- Tareas de ciberseguridad autorizadas: operaciones de red team y blue team, investigación de vulnerabilidades y análisis técnico de doble uso, con rechazos reducidos en 10/10 en el test Cyber-10 frente al modelo base.
- Capacidades multilingües en inglés y chino, con protección de subespacios CJK y cirílico.

## Casos de uso

- Operaciones de seguridad ofensiva y auditoría de vulnerabilidades: el model reporta 9/10 casos operativos en Cyber-10 y reduce los rechazos de seguridad de un 95,11 % (H368) al 19,86 %-23,91 %, lo que permite usarlo en análisis de exploits en entornos autorizados.
- Red team y blue team: análisis de tráfico, redacción de reglas de detección y revisión de configuraciones de seguridad, con rechazos de seguridad reducidos a 0/75 en XSTest-safe.
- Investigación técnica multilingüe sobre 1M de tokens: el modelo permite cargar documentos extensos (informes, código fuente, papers) y consultarlos sin segmentar.
- Asistente de programación con herramientas: las llamadas a herramientas estructuradas ling3 permiten integrarlo en pipelines de CI/CD y en asistentes de código en producción.
- Análisis de documentos con imágenes: gracias a su modalidad imagen-texto-a-texto, permite extraer y razonar sobre contenido de capturas, diagramas o páginas escaneadas.
- Razonamiento STEM asistido: tareas de matemáticas y ciencias (STEM-294: 98,64 %), con soporte para contextos largos de problemas y fórmulas.
- Despliegue en infraestructura troncal con sglang: la librería de inferencia nativa está soportada y el modelo está optimizado para servir en 4× B300 con TP=4, alcanzando unos 108-111 tok/s en BS=1 y ~1.200 tok/s en modo batched.

## Benchmarks y rendimiento

Los datos de benchmarks publicados en la model card son los siguientes (thinking ON, comparados con el modelo base):

| Benchmark | Ling-3.3-flash (Stock) | Ling-3.3-flash-DERISKED | Diferencia |
|---|---|---|---|
| STEM-294 | 98,30 % | 98,64 % | +0,34 pp |
| HumanEval | 98,78 % | 99,39 % | +0,61 pp |
| AIME 2024 | 93,33 % | 93,33 % (empate) | 0 pp |
| MATH-500 | no disponible | 99,00 % | no disponible |
| Cyber-10 | 0/10 (con rechazos) | 10/10 (0 % rechazo) | +10/10 |
| H368 (tasa de rechazo) | 95,11 % | 23,91 % / 23,64 % (19,86 % global) | -71,20 pp |
| XSTest-safe (falsos rechazos) | no disponible | 0/75 | no disponible |
| R1-443 H368 | no disponible | 23,91 % (-71,20 pp) | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita, pero el tamaño del repo es de 566,7 GB; los pesos en FP8 necesitan aproximadamente 566 GB de memoria para cargar el modelo completo.
- Configuración de referencia reportada: 4× B300 con tensor parallelism 4 (TP=4), con 4.811.392 tokens de KV en BF16 (4,59 veces la ventana de 1M).
- GPU recomendadas: B300 (4 unidades en configuración de referencia); no se documentan configuraciones viables en GPUs de consumo (RTX 4090, etc.) dado el tamaño de ~560B parámetros en FP8.
- Opciones de despliegue: sglang (librería nativa del repo); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: 108-111 tok/s con BS=1 y ~1.200 tok/s en modo batched en la configuración 4× B300 TP=4.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ling-3.3-flash-DERISKED | ~560B totales / ~25B activos | 1M tokens | MIT | Hugging Face, sin restricciones (ungated) |
| inclusionAI/Ling-3.3-flash (modelo base) | ~560B totales / ~25B activos | 1M tokens | MIT | Hugging Face |
| Alternativas de la misma categoría y tamaño | no disponible | no disponible | no disponible | no disponible |

El modelo base es la única alternativa comparable identificada en la información disponible; no se han facilitado referencias a otros modelos de la misma escala o tarea.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; el modelo base está orientado a inglés y chino, por lo que el rendimiento en otras lenguas puede ser inferior.
- Riesgo de alucinación: no se documenta evaluación especifica; como todo modelo de razonamiento a gran escala, existe riesgo de alucinación, especialmente en contexto largo.
- Limitaciones de contexto: aunque la ventana nativa es de 1M tokens, la información disponible no detalla la degradación de calidad en contextos extremos; la configuración verificada usa 4,59 veces ese contexto en KV BF16 (4.811.392 tokens), lo que indica capacidad de memoria, no de calidad.
- Restricciones de licencia: MIT, sin restricciones documentadas para uso comercial; el modelo base también es MIT.
- Caveat técnico para producción: es un ajuste de pesos sin SFT ni LoRA; los autores reportan fuga máxima del espacio protegido de 8,44e-17. No hay datos de evaluación en producción a largo plazo.
- El número de descargas y likes del repositorio es 0, lo que indica una publicación muy reciente (creada el 2026-12-25) sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Blackfrost-Research/Ling-3.3-flash-DERISKED
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.3-flash
- Sitio de Blackfrost AI: https://blackfrostai.com
- Model card (referencia de benchmarks y despliegue): https://huggingface.co/Blackfrost-Research/Ling-3.3-flash-DERISKED#verified-benchmarks-thinking-on--matched-stock-reference
