# DICPlay/RusMind-Znanie

## Resumen

RusMind-Znanie es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por DICPlay, un laboratorio ruso que comercializa la línea RusMind como "IA nacional". El modelo se presenta como el buque insignia de la rama abierta de la familia y está afinado específicamente para el conocimiento de la historia, la cultura, la legislación, las regiones y los pueblos de Rusia, además de las "tradiciones familiares" que el autor destaca en la model card. El modelo base declarado es google/gemma-4-26B-A4B-it, sobre el que se ha realizado un ajuste adicional.

Con aproximadamente 25.230 millones de parámetros totales y unos 4.000 millones activos por token (según la nomenclatura A4B del modelo base), RusMind-Znanie busca un equilibrio entre velocidad de inferencia y amplitud de conocimiento, lo que lo hace apto tanto para despliegue en la nube como en equipos de sobremesa con 24 GB de memoria. La distribución publicada en Hugging Face es únicamente en formato GGUF, cuantizada en Q4_K_M (15,6 GB), pensada para llama.cpp, LM Studio y Ollama.

Su relevancia actual radica en ser una de las pocas alternativas abiertas con foco explícito en el dominio ruso y en ofrecer una licencia propia (rusmind-license) que requiere contacto comercial para uso organizacional. El repositorio acumula 826 descargas y una actualización reciente en diciembre de 2026, lo que indica mantenimiento activo dentro de la familia RusMind.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) basada en google/gemma-4-26B-A4B-it; transformer con enrutado de expertos |
| Parametros totales | 25.233.142.046 (~25,2 mil millones) |
| Parametros activos | ~4 mil millones por token (nomenclatura A4B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M publicada (15,6 GB); otras cuantizaciones GGUF no disponibles en el repo |
| Idiomas soportados | Ruso (ru) e ingles (en) |
| Licencia | rusmind-license (licencia propia, marcada como "other"); se requiere licencia organizacional mediante contacto |
| Formato de pesos | GGUF (libreria gguf, compatible con llama.cpp); pesos safetensors no publicados en este repo |

## Arquitectura y entrenamiento

RusMind-Znanie se construye sobre google/gemma-4-26B-A4B-it, un transformer con arquitectura de mezcla de expertos en el que solo una fracción de los parámetros (aproximadamente 4 mil millones) se activa por token. Esta configuración permite que un modelo con 25,2 mil millones de parámetros totales mantenga un coste computacional por token comparable al de un modelo denso de 4B, lo que explica que el autor recomiende únicamente 24 GB de memoria para su ejecución en Q4_K_M.

La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset de ajuste ni si se emplearon técnicas de RLHF o DPO. El autor sí especifica que el ajuste se orienta a reforzar el conocimiento sobre historia y cultura rusas, legislación, regiones y pueblos del país, y tradiciones familiares, además de mejorar la generación de poesía en ruso. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal; las capacidades de razonamiento paso a paso parecen reservadas a otros modelos de la familia (Sokol y Vspyshka), no a Znanie.

## Capacidades

- Generación de texto conversacional en ruso e inglés, con especial énfasis en conocimiento factual sobre Rusia.
- Conocimiento profundo de historia y cultura rusas, legislación, regiones, pueblos y tradiciones familiares, según declara el autor.
- Generación de poesía en ruso, presentada como la mejor de la línea abierta RusMind.
- Respuesta a instrucciones y conversación multi-turno (pipeline text-generation, tag "conversational").
- Soporte de tool calling: la model card menciona que la familia RusMind "llama herramientas", aunque no se detalla el esquema ni se confirma explícitamente para esta variante.
- Capacidades multilingües limitadas a ruso e inglés.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito (thinking) para este modelo.

## Casos de uso

- Asistencia conversacional en ruso para atención al cliente: el modelo puede mantener diálogos multi-turno en ruso con conocimiento de normativa y contextos regionales, adecuado para empresas que operan en el mercado rusoparlante.
- Consultas sobre legislación y trámites rusos: gracias a su ajuste en leyes y regiones, puede emplearse como asistente informativo en portales administrativos o de servicios ciudadanos, siempre con revisión humana.
- Generación de contenido editorial y divulgativo sobre historia y cultura de Rusia: redacción de artículos, fichas y materiales educativos con un tono adaptado al público local.
- Creación de poesía y contenido literario en ruso: el autor lo posiciona como el mejor de la familia en este aspecto, útil para aplicaciones de escritura creativa.
- Despliegue local en estaciones de trabajo con 24 GB de memoria: al distribuirse en GGUF Q4_K_M, puede ejecutarse con llama.cpp, LM Studio u Ollama sin conexión, lo que facilita prototipos y demos privadas.
- Integración en pipelines de generación de texto vía API compatible con endpoints: la etiqueta "endpoints_compatible" sugiere su uso en servicios de inferencia estándar para tareas de resumen, clasificación o respuesta a preguntas en ruso.
- Traducción y adaptación de contenido entre ruso e inglés en dominios culturales y administrativos, con la cautela de validar terminología especializada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card incluye cifras de MERA v2 para otros modelos de la familia (Sokol 4.7 con 0,279 y Vspyshka 4.7 con 0,191), pero no proporciona ninguna puntuación para RusMind-Znanie. Tampoco se ofrecen datos de MMLU, HumanEval, GSM8K ni de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: ~16 GB para el archivo Q4_K_M publicado (15,6 GB), más overhead de contexto; el autor recomienda un equipo con 24 GB de memoria (VRAM o RAM).
- GPU recomendadas: no especificadas por el autor; por tamaño, tarjetas con 24 GB o más (RTX 3090, RTX 4090, A10G, L4 con cuantización adicional) o GPUs de datacenter (A100, H100) para mayor contexto y concurrencia.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) y potencialmente en GPUs de 16 GB con cuantizaciones más agresivas, aunque estas no se distribuyen en el repo.
- Opciones de despliegue: llama.cpp (llama-cli con `-cnv`), LM Studio, Ollama y cualquier runtime compatible con GGUF; la etiqueta endpoints_compatible sugiere compatibilidad con servidores de inferencia estándar.
- Latencia y throughput: no disponibles. Al ser un MoE con ~4B parámetros activos, se espera un rendimiento por token superior al de un denso de 25B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RusMind-Znanie | 25,2B totales / ~4B activos | no disponible | sin benchmarks publicados | rusmind-license (contacto para organizaciones) | GGUF en Hugging Face |
| google/gemma-4-26B-A4B-it (base) | ~26B totales / ~4B activos | no disponible en esta ficha | no disponible | licencia Gemma | pesos completos en Hugging Face |
| RusMind-Sokol 4.7 (misma familia) | 8,9B | no disponible | MERA v2: 0,279 | rusmind-license | pesos y GGUF en Hugging Face |
| RusMind-Vspyshka 4.7 (misma familia) | 7,5B | no disponible | MERA v2: 0,191 | rusmind-license | pesos y GGUF en Hugging Face |

No se dispone de datos de benchmarks de Znanie que permitan una comparación cuantitativa con modelos de la misma categoría; la comparación con la familia propia se basa en el posicionamiento declarado por el autor (Znanie como buque insignia de conocimiento, Sokol y Vspyshka como modelos pequeños con modo de razonamiento).

## Limitaciones y advertencias

- Sesgos: el ajuste está orientado explícitamente a una visión cultural y normativa concreta (historia, leyes y tradiciones de Rusia), lo que puede introducir sesgos de encuadre en temas políticos, históricos o sociales.
- Alucinación: no hay benchmarks publicados que permitan estimar la tasa de alucinación; en dominios legales o administrativos requiere verificación humana.
- Contexto e idioma: la longitud de contexto no está documentada y el soporte multilingüe se limita a ruso e inglés; el rendimiento en castellano no está garantizado.
- Licencia: la licencia rusmind-license es propia y el uso organizacional requiere contacto comercial explícito (Telegram o MAX), lo que condiciona el despliegue en producción empresarial.
- Distribución limitada: solo se publica una cuantización Q4_K_M; no hay pesos safetensors ni otras cuantizaciones en este repositorio, lo que limita el ajuste fino y el despliegue en GPUs de menor memoria.
- Falta de transparencia: no se documentan datos de entrenamiento, proceso de alineación ni evaluación independiente, lo que dificulta la reproducibilidad.
- Caveat de producción: al derivar de un modelo base de Google, conviene revisar la compatibilidad de la licencia resultante con los términos del modelo original antes de un uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DICPlay/RusMind-Znanie
- Demo y servicio en la nube: https://rusmind.ru
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Modelo hermano Sokol 4.7: https://huggingface.co/DICPlay/RusMind-Sokol-4.7
- Modelo hermano Vspyshka 4.7: https://huggingface.co/DICPlay/RusMind-Vspyshka-4.7
- Modelo hermano Vspyshka: https://huggingface.co/DICPlay/RusMind-Vspyshka
- Modelo hermano Momentum: https://huggingface.co/DICPlay/RusMind-Momentum
- Modelo hermano Malysh 4.7: https://huggingface.co/DICPlay/RusMind-Malysh-4.7
- Modelo hermano Zernyshko 2.0.1: https://huggingface.co/DICPlay/RusMind-Zernyshko-2.0.1
- Leaderboard MERA v2: https://mera.a-ai.ru/ru/text/leaderboard
- Contacto del autor (Telegram): https://t.me/DanKirillin
- Contacto del autor (MAX): https://max.ru/u/f9LHodD0cOIENg5eShucR-RyhC02ijx-XXjPGcPbjBRy6_KKvmdKIu9tdQU
