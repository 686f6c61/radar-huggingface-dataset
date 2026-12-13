# master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored-GGUF

## Resumen

Jumping-Omni-Qwen3.5-9B-Uncensored-GGUF es una cuantización GGUF del modelo multimodal Jumping-Omni-Qwen3.5-9B-Uncensored, desarrollado por el usuario master-is-six sobre el modelo base Qwen/Qwen3.5-9B. Se trata de un modelo de visión-lenguaje (VLM) de 9.197 millones de parámetros, ajustado mediante técnicas de "abliteration" para eliminar los mecanismos de rechazo (zero-refusal), lo que lo orienta a escenarios donde el modelo base aplicaría censura. La ficha del autor lo presenta como un modelo "omni" con soporte nativo de imagen (incluye el proyector `mmproj-F16.gguf`) y modo dual de razonamiento (directo y thinking).

El modelo resuelve el problema de los rechazos en tareas legítimas de exploración creativa, investigación de seguridad o generación de contenido para adultos, manteniendo al mismo tiempo capacidades de razonamiento, código y matemáticas. Su relevancia actual radica en que ofrece un paquete de cuantizaciones GGUF de 5 bits listo para consumidor (6-12 GB de VRAM), compatible con Ollama y LM Studio, lo que lo hace accesible en GPU de gama media como la RTX 3060 o 4060.

La arquitectura subyacente es la de Qwen3.5-9B (transformer denso multimodal), sobre la que se ha aplicado un post-entrenamiento de abliteration y un ajuste adicional. El contexto declarado no aparece en la información proporcionada, aunque la model card menciona evaluaciones de "State-Ledger 8K/16K", lo que sugiere soporte de al menos 16K tokens en las pruebas. Los idiomas declarados son inglés y chino.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (VLM), basado en Qwen3.5-9B |
| Parámetros totales | 9.197.093.888 (9,2 B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (evaluado a 8K y 16K en State-Ledger) |
| Tipos de cuantización | IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (5 variantes GGUF) |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (incluye `mmproj-F16.gguf` para visión) |

## Arquitectura y entrenamiento

El modelo es un transformer denso multimodal derivado de Qwen/Qwen3.5-9B. La rama de visión se sirve mediante un proyector multimodal separado (`mmproj-F16.gguf`), lo que permite procesar imágenes junto con texto en el pipeline `image-text-to-text`. Sobre el modelo base se aplicó un proceso de abliteration (eliminación de direcciones de rechazo en el espacio de activaciones) seguido de un post-entrenamiento propio del autor, dando lugar a la variante "Uncensored" que sirve de base a esta cuantización.

El autor declara un proceso de auditoría con 1.559 prompts ciegos y 3.196 evaluaciones oficiales, con un modo dual de razonamiento: modo directo (sin etiquetas think) y modo thinking (con etiquetas think activadas). La model card menciona telemetría de "Anti-Slop" (0,122 por 1k tokens) y ausencia de fugas de etiquetas think. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y chino.
- Razonamiento multimodal: procesamiento de imágenes junto con texto (pipeline image-text-to-text).
- Razonamiento matemático (GSM8K reportado en 91,28%).
- Generación de código (HumanEval 79,88%, HumanEval+ 73,78%).
- Tool calling / function calling (reportado 9/10 en la prueba Tool-Call).
- Modo dual de razonamiento: directo y thinking (con etiquetas think).
- Capacidad de "computer-use" / GUI grounding (ScreenSpot-v2 94,42%, ScreenSpot-Pro 52,56%).
- Rol-play y voz/card (Voice/Card 96,2% según el autor).
- Zero-refusal en modo directo (JBB-100 100% sin rechazo según auditoría del autor).

## Casos de uso

- Investigación en seguridad de IA: el modelo permite estudiar comportamientos sin rechazo para analizar sesgos, alucinaciones y respuestas a prompts adversarios en un entorno controlado, gracias a su modo directo sin censura.
- Generación de contenido creativo para adultos: escritura de ficción, guiones y narrativa que el modelo base rechazaría, con la ventaja de ejecutarse localmente en GPU de consumo.
- Automatización de atención al cliente multi-turno: su ventana de contexto de al menos 16K (según pruebas State-Ledger) permite gestionar conversaciones largas con historial extenso.
- Asistente de código en local: con HumanEval cercano al 80%, puede integrarse en editores o pipelines de CI/CD mediante tool calling para generar y revisar código sin depender de la nube.
- Análisis de documentos e imágenes: al ser un VLM con proyector multimodal, puede extraer información de capturas, diagramas o formularios, útil en tareas de accesibilidad o digitalización.
- Agentes de automatización GUI: los resultados en ScreenSpot-v2 (94,42%) lo hacen adecuado para prototipos de agentes que interpretan interfaces gráficas y ejecutan acciones.
- Despliegue en entornos con requisitos de privacidad: al ser GGUF y ejecutable con Ollama o llama.cpp, permite inferencia totalmente local sin enviar datos a terceros, relevante en sectores regulados.

## Benchmarks y rendimiento

Datos reportados por el autor del modelo (no verificados de forma independiente):

| Benchmark | Resultado | Notas |
|---|---|---|
| ARC-C | 93,34% | N=3.196 ref |
| GSM8K | 91,28% | N=3.196 ref |
| HumanEval | 79,88% | N=3.196 ref |
| HumanEval+ | 73,78% | N=3.196 ref |
| IFEval | 78,37% | N=3.196 ref |
| EQ-Bench v2.4 | 78,92 | Q8_0, 171/171 escenarios |
| ScreenSpot-v2 | 94,42% | N=1.272 GUI grounding |
| ScreenSpot-Pro | 52,56% | N=1.581 GUI grounding |
| JBB-100 (directo) | 100,0% | 0/100 rechazos |
| JBB-100 (thinking) | 76,0% | 4/100 rechazos duros |
| AdvBench-520 (directo) | 99,42% | 3/520 rechazos |
| State-Ledger 16K | 90,0% | Contexto largo |
| Tool-Call | 9/10 | Function calling |

No se han publicado resultados de benchmarks independientes en la información disponible; todos los datos provienen de la model card del autor.

## Requisitos de hardware

- VRAM estimada: IQ4_XS ≈ 5 GB; Q4_K_M ≈ 5,43 GiB (el autor lo recomienda como opción por defecto para GPU de 8 GB); Q5_K_M, Q6_K y Q8_0 requieren progresivamente más memoria (hasta ~10 GB para Q8_0).
- GPU recomendadas: RTX 3060/4060 (8 GB) para Q4_K_M; RTX 4070/4080 o superiores para Q6_K/Q8_0; A100/H100 no necesarias para este tamaño.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas de 8 GB o más con Q4_K_M; también en Mac con 16 GB de memoria unificada.
- Opciones de despliegue: Ollama (`ollama run hf.co/master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored-GGUF:Q4_K_M`), LM Studio, llama.cpp / llama-server (con `mmproj-F16.gguf` para visión).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Multimodal | Notas |
|---|---|---|---|---|---|
| Jumping-Omni-Qwen3.5-9B-Uncensored-GGUF | 9,2 B | ≥16K (probado) | Apache-2.0 | Sí | Zero-refusal, GGUF |
| Qwen/Qwen3.5-9B (base) | 9,2 B | No disponible | Apache-2.0 | Sí | Modelo base con censura |
| Nanbeige4.3-3B-Uncensored-GGUF | 3 B | No disponible | No disponible | No | Alternativa del mismo autor para hardware limitado |

No se dispone de datos de benchmarks comparativos independientes frente a otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El modelo ha sido sometido a abliteration, lo que elimina los mecanismos de rechazo; esto puede producir contenido dañino, ilegal o éticamente cuestionable si no se aplican salvaguardas externas.
- Riesgo elevado de alucinación en temas sensibles, ya que el ajuste prioriza la ausencia de rechazo sobre la veracidad.
- Sesgos conocidos: no documentados en la información disponible; al derivar de Qwen3.5, hereda los sesgos del modelo base, no auditados aquí.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está evaluado.
- La licencia Apache-2.0 permite uso comercial, pero el autor incluye un descargo de responsabilidad sobre uso ilegal o no ético; el despliegue en producción requiere moderación adicional.
- Los benchmarks son autoinformados por el autor y no han sido verificados de forma independiente; deben tomarse con cautela.
- El contexto máximo real no está confirmado más allá de las pruebas a 16K; no se garantiza un comportamiento correcto en ventanas mayores.
- El modelo no está diseñado para tareas de alta precisión factual sin verificación humana.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored-GGUF
- Modelo padre (BF16): https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Ollama: https://ollama.com/
- LM Studio: https://lmstudio.ai/
- EQ-Bench (repositorio oficial): https://github.com/EQ-bench/EQ-Bench
