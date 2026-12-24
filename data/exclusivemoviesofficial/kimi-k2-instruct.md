# ExclusiveMoviesOfficial/Kimi-K2-Instruct

## Resumen

Kimi-K2-Instruct es la variante post-entrenada para instrucciones del modelo Kimi K2, desarrollado por Moonshot AI. Se trata de un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) con 1 billón de parámetros totales y 32.000 millones de parámetros activos por token, entrenado sobre 15,5 billones de tokens. El repositorio analizado (`ExclusiveMoviesOfficial/Kimi-K2-Instruct`) es un espejo del modelo oficial publicado por Moonshot AI, con identificador de versión actualizado a `moonshotai/Kimi-K2-Instruct-0905`.

El modelo está disenado específicamente para capacidades agénticas: uso de herramientas, razonamiento multi-paso y resolución autónoma de problemas, además de rendimiento destacado en tareas de código. Según los datos publicados, obtiene 53,7 en LiveCodeBench v6 y 85,7 en MultiPL-E, por encima de DeepSeek-V3-0324 y Qwen3-235B-A22B en la mayoría de benchmarks de código. Es relevante ahora porque combina un contexto de 128K tokens, licencia modificada tipo MIT y pesos en formato safetensors con cuantización FP8, lo que permite despliegues a gran escala con requisitos de VRAM elevados pero gestionables en clústeres.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con atención MLA y función de activación SwiGLU |
| Parametros totales | 1.026.408.235.864 (~1 T) |
| Parametros activos | 32.000 millones (32B) por token |
| Longitud de contexto | 128K tokens |
| Tipos de cuantizacion | FP8 (formato nativo del repositorio) |
| Idiomas soportados | no disponible |
| Licencia | kimi-k2-modified-mit-license (Modified MIT) |
| Formato de pesos | safetensors |

Otros datos arquitectónicos: 61 capas (1 capa densa), dimensión oculta de atención de 7168, 64 cabezas de atención, 384 expertos con 8 expertos seleccionados por token, 1 experto compartido, dimensión MoE de 2048 por experto y vocabulario de 160K tokens.

## Arquitectura y entrenamiento

Kimi K2 es un transformer MoE de gran escala: 61 capas, 384 expertos por capa con 8 seleccionados por token y un experto compartido, atención con Multi-head Latent Attention (MLA) y SwiGLU como activación. El entrenamiento se realizó sobre 15,5 billones de tokens con el optimizador Muon, aplicado a una escala sin precedentes; Moonshot AI desarrolló la técnica MuonClip para resolver inestabilidades al escalar el entrenamiento, logrando estabilidad sin incidentes.

La variante Instruct es un modelo post-entrenado "reflex-grade" sin modo de pensamiento largo, pensado para chat de propósito general y flujos agénticos. El repositorio incluye `custom_code`, tokenizer actualizado (soporta tokens especiales como EOS codificados a sus IDs) y una plantilla de chat robusta que ha recibido parches para multi-turn tool calls y mensajes con campo `name`.

## Capacidades

- Generación de texto conversacional en modo chat.
- Razonamiento y resolución de problemas multi-paso.
- Generación y comprensión de código en múltiples lenguajes (evaluado en LiveCodeBench, OJBench y MultiPL-E).
- Tool calling / function calling, con correcciones específicas para multi-turn tool calls en la plantilla de chat.
- Comportamiento agéntico: diseñado para uso autónomo de herramientas y problemas complejos.
- Soporte de contexto largo (128K tokens) para conversaciones extensas y documentos grandes.
- Formato FP8 nativo y compatibilidad con endpoints.
- No se documentan capacidades de visión, audio ni thinking mode en la información disponible.

## Casos de uso

- Asistente agéntico de desarrollo: el modelo puede ejecutar bucles de tool calling para consultar documentación, editar código y verificar resultados, con soporte multi-turn corregido en la plantilla de chat; su rendimiento en SWE-bench (datos parciales en la model card) lo hace adecuado para tareas de ingeniería de software real.
- Generación de código en producción: con 85,7 en MultiPL-E y 53,7 en LiveCodeBench v6, puede integrarse en pipelines de CI/CD para generación de parches, tests y refactorizaciones, usando el modo FP8 para reducir huella de memoria.
- Atención al cliente multi-turno: ventana de 128K tokens que permite mantener historiales largos y contexto de cliente sin truncamento agresivo.
- Agentes autónomos de investigación: razonamiento multi-paso con tool calling para descomponer consultas, ejecutar búsquedas y sintetizar resultados.
- Análisis de repositorios de código: al combinar contexto largo y capacidad de código, puede revisar ficheros extensos y proponer cambios coherentes con el estilo del proyecto.
- Automatización de tareas administrativas con herramientas: el soporte de function calling permite conectar el modelo a APIs internas (calendario, ticketing, CRM) en flujos agénticos.
- Evaluación comparativa de modelos abiertos: al ser un MoE de 1T con licencia modificada MIT, sirve como referencia para investigaciones sobre optimizadores (Muon/MuonClip) y escalado de MoE.

## Benchmarks y rendimiento

Los datos publicados en la model card para Kimi K2 Instruct frente a modelos comparables:

| Benchmark | Metrica | Kimi K2 Instruct | DeepSeek-V3-0324 | Qwen3-235B-A22B (non-thinking) | Claude Sonnet 4 (sin extended thinking) | Claude Opus 4 (sin extended thinking) | GPT-4.1 | Gemini 2.5 Flash Preview (05-20) |
|---|---|---|---|---|---|---|---|---|
| LiveCodeBench v6 | Pass@1 | 53,7 | 46,9 | 37,0 | 48,5 | 47,4 | 44,7 | 44,7 |
| OJBench | Pass@1 | 27,1 | 24,0 | 11,3 | 15,3 | 19,6 | 19,5 | 19,5 |
| MultiPL-E | Pass@1 | 85,7 | 83,1 | 78,2 | 88,6 | 89,6 | 86,7 | 85,6 |

La model card citada aparece truncada en SWE-bench y en benchmarks de razonamiento/conocimiento, por lo que no se muestran esos resultados. Los datos anteriores son los únicos verificables en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia estructural, un modelo de 1 billón de parámetros con pesos FP8 exige aproximadamente 1 TB de memoria en disco; el peso vivo en memoria depende del despliegue (paralelismo tensorial/experto).
- GPU recomendadas: no disponibles de forma explícita; por el tamaño del modelo se requiere despliegue multi-GPU (H100/H200/A100 de alto VRAM). No cabe en tarjetas consumer (RTX 4090, etc.).
- Opciones de despliegue: no se documentan en la ficha; el repositorio usa librería `transformers` con `custom_code` y es compatible con endpoints.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad | Rendimiento codigo (LiveCodeBench v6) |
|---|---|---|---|---|---|
| Kimi-K2-Instruct | 1 T / 32 B | 128K | Modified MIT | Hugging Face (repo oficial y espejos) | 53,7 |
| DeepSeek-V3-0324 | no disponible en la info | no disponible | no disponible en la info | no disponible en la info | 46,9 |
| Qwen3-235B-A22B (non-thinking) | 235 B / 22 B (según nombre) | no disponible | no disponible en la info | no disponible en la info | 37,0 |
| Claude Sonnet 4 (sin extended thinking) | propietario | no disponible | propietario | API | 48,5 |

## Limitaciones y advertencias

- El repositorio analizado es un espejo de terceros (`ExclusiveMoviesOfficial`) con solo 692 descargas y 0 likes; se recomienda usar el repositorio oficial `moonshotai/Kimi-K2-Instruct-0905` para producción.
- Licencia Modified MIT con condiciones adicionales: revisar los términos de `kimi-k2-modified-mit-license` antes de uso comercial, ya que no es una MIT estándar.
- Modelo Instruct sin modo de pensamiento largo: tareas que requieran razonamiento extendido pueden beneficiarse de variantes con thinking.
- La model card no detalla composición del dataset ni sesgos conocidos; no hay información sobre cobertura de idiomas.
- Riesgo de alucinación propio de un modelo de lenguaje de este tamaño; la card no reporta evaluaciones de fiabilidad factual.
- Requisitos de hardware muy elevados (modelo de ~1 TB en FP8), lo que limita su despliegue a infraestructura de clúster.
- El tamaño del repositorio (1029,2 GB) implica tiempos de descarga y almacenamiento significativos; usar cuantizaciones adicionales no está documentado en la información proporcionada.

## Enlaces

- Hugging Face (repositorio analizado): https://huggingface.co/ExclusiveMoviesOfficial/Kimi-K2-Instruct
- Hugging Face (oficial): https://huggingface.co/moonshotai
- Tech blog: https://moonshotai.github.io/Kimi-K2/
- Paper: https://github.com/MoonshotAI/Kimi-K2/blob/main/tech_report.pdf
- GitHub: https://github.com/moonshotai/Kimi-K2
- Licencia: https://github.com/moonshotai/Kimi-K2/blob/main/LICENSE
- Homepage: https://www.moonshot.ai
- Chat: https://www.kimi.com
- Twitter: https://twitter.com/kimi_moonshot
- Discord: https://discord.gg/TYU2fdJykW
