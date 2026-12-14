# ArchiveStudio/Bienenelfe-Mini-SFT

## Resumen

Bienenelfe-Mini SFT es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por Aleph-Alpha (el laboratorio detrás de la familia Bienenelfe) y distribuido en el Hub a través de la cuenta ArchiveStudio. Se trata del checkpoint supervisado (SFT) de la familia Bienenelfe-Mini, entrenado a partir de Bienenelfe-Mini Base y publicado como paso intermedio antes del modelo final con refuerzo (RL). Con 11.924.513.024 parámetros totales y una arquitectura MoE, está diseñado para investigación sobre modelos de lenguaje y, en particular, sobre modelos de mezcla de expertos.

El modelo procesa texto en alemán e inglés y declara una longitud de contexto nativa de 262.144 tokens, con capacidad de extensión hasta 1.048.576 tokens (aunque el autor recomienda no superar la longitud nativa en tareas complejas). Su relevancia radica en que es un checkpoint pequeño, entrenable y ejecutable en hardware modesto, pensado como punto de partida para fine-tuning supervisado, entornos de aprendizaje por refuerzo, evaluación e interpretabilidad.

Es importante subrayar que el propio autor restringe explícitamente su uso: no está destinado a integración en sistemas de IA, producción ni despliegue comercial, y al no haber pasado por una fase de RL puede generar salidas inadecuadas o inseguras. Se distribuye bajo licencia Apache 2.0 y requiere el paquete `aleph-alpha-inference` con un plugin específico de vLLM para su ejecución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer |
| Parametros totales | 11.924.513.024 (11,9 B) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens nativos; hasta 1.048.576 tokens con posible pérdida de calidad |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors; existe una variante GGUF del modelo final RL, no de este SFT) |
| Idiomas soportados | Alemán (de) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repo: 23,9 GB) |

## Arquitectura y entrenamiento

Bienenelfe-Mini SFT emplea una arquitectura transformer con capas de mezcla de expertos (MoE), según los tags del modelo y la model card. Es el resultado de una fase de ajuste supervisado (SFT) sobre Bienenelfe-Mini Base, dentro de un pipeline de tres etapas: Base, SFT y RL. El autor publica un checkpoint tras cada etapa para que los investigadores puedan estudiar qué cambia en cada fase o reutilizarlos como punto de partida para su propio SFT o RL.

El modelo no ha pasado por una fase de aprendizaje por refuerzo, lo que el autor señala como causa de posibles salidas inadecuadas. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas como RLHF o DPO. Tampoco se especifican innovaciones técnicas concretas más allá de la propia arquitectura MoE y del soporte de razonamiento configurable (`reasoning_effort`) y tool calling a través del plugin de vLLM.

## Capacidades

- Generación de texto conversacional en alemán e inglés.
- Razonamiento con esfuerzo configurable mediante `reasoning_effort` (`none`, `low`, `medium`, `high`), que controla cuánto "piensa" el modelo antes de responder.
- Soporte de tool calling / function calling nativo a través del parser `bienenelfe1` y `--enable-auto-tool-choice` en vLLM.
- Capacidad de procesar contextos largos: 262.144 tokens nativos y hasta 1.048.576 tokens con posible degradación.
- Uso en flujos agénticos y de razonamiento multi-paso (prototipado, con revisión humana).
- Capacidades multilingües limitadas a alemán e inglés.
- No se documentan capacidades de visión, audio ni otras modalidades.

## Casos de uso

- Investigación sobre modelos MoE: el checkpoint permite estudiar el comportamiento de la mezcla de expertos, analizar activaciones y comparar etapas de entrenamiento (Base vs. SFT vs. RL).
- Punto de partida para fine-tuning supervisado: investigadores pueden reutilizar los pesos SFT como base para sus propios ajustes con datasets específicos de dominio.
- Entornos de aprendizaje por refuerzo: al ser un checkpoint intermedio sin RL, sirve como inicialización para pipelines de RL y experimentos de alineación.
- Evaluación y benchmarking: útil para construir arneses de evaluación y comparar el efecto de cada etapa de post-entrenamiento en métricas concretas.
- Interpretabilidad y análisis: permite inspeccionar salidas, sesgos y patrones internos del modelo en tareas controladas.
- Prototipado de asistentes y flujos agénticos: con contexto largo y tool calling, se puede prototipar un asistente en alemán o inglés antes de migrar a un modelo mayor, siempre con revisión humana de las salidas.
- Prototipado de sistemas de recuperación (RAG): su ventana de 262.144 tokens permite experimentar con la inclusión de grandes bloques de documentación en el contexto.

## Benchmarks y rendimiento

La model card incluye tablas comparativas de evaluación con etiquetas de idioma (EN/DE) que comparan Bienenelfe-Mini SFT, Bienenelfe-Mini y Bienenelfe-Mini (+OPD) con otros modelos pequeños, distinguiendo por clase de parámetros activos y tipo (MoE vs. dense). Sin embargo, los valores numéricos concretos de esas tablas no están incluidos en la información proporcionada (la tabla aparece truncada). Por tanto:

No se han publicado resultados de benchmarks completos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 11,9 B parámetros totales en safetensors (23,9 GB de repo), la inferencia en precisión completa requiere del orden de 24 GB o más; con cuantización a 8 bits o 4 bits el requisito se reduce sustancialmente, aunque no se documentan cuantizaciones oficiales para este checkpoint SFT.
- GPU recomendadas: A100 (40/80 GB) o H100 para precisión completa y contextos largos; GPUs de 24 GB (RTX 4090, A10G, L40S) para cuantización.
- Cabe en GPU de consumo: probablemente sí en RTX 4090 (24 GB) con cuantización; en precisión completa requiere GPUs profesionales.
- Opciones de despliegue: vLLM con el paquete `aleph-alpha-inference>=3` (plugin Bienenelfe) o la imagen de contenedor `ghcr.io/aleph-alpha/aleph-alpha-inference`. No se documenta soporte para llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

La model card menciona comparaciones con modelos pequeños recientes (incluyendo Gemma 4 E2B, con 2,3 B de parámetros efectivos, e Inkling 2 Mini, de mayor clase), pero los datos numéricos no están disponibles en la información proporcionada.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Bienenelfe-Mini SFT | 11,9 B totales (MoE) | 262.144 nativos | Apache 2.0 | Hugging Face (vLLM + plugin) |
| Bienenelfe-Mini (RL) | no disponible | no disponible | Apache 2.0 | Hugging Face (incl. GGUF) |
| Gemma 4 E2B | 2,3 B efectivos | no disponible | no disponible | no disponible |
| Inkling 2 Mini | clase superior | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El autor restringe explícitamente el uso: no debe integrarse en sistemas de IA, producción, despliegue comercial ni sistemas de apoyo a decisiones.
- Al no haber pasado por RL, puede producir salidas inadecuadas, inseguras, dañinas o inapropiadas.
- Riesgo de alucinación inherente a modelos de este tamaño y etapa de entrenamiento.
- Idiomas limitados a alemán e inglés; no se garantiza calidad en otros idiomas.
- La calidad puede degradarse en tareas complejas con contextos superiores a 262.144 tokens, pese a soportar hasta 1.048.576.
- Requiere un plugin específico de vLLM (`aleph-alpha-inference`), lo que limita la portabilidad frente a pesos estándar.
- No se documentan cuantizaciones oficiales para este checkpoint SFT, lo que complica su despliegue en hardware de consumo.
- Sesgos conocidos: no documentados en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ArchiveStudio/Bienenelfe-Mini-SFT
- Modelo final RL (referencia del autor): https://huggingface.co/Aleph-Alpha/Bienenelfe-Mini
- Modelo Base: https://huggingface.co/Aleph-Alpha/Bienenelfe-Mini-Base
- Variante GGUF del modelo RL: https://huggingface.co/Aleph-Alpha/Bienenelfe-Mini-GGUF
- Variante (+OPD): https://huggingface.co/Aleph-Alpha/Bienenelfe-Mini/tree/rl-opd-step2000-fp8
- Modelo de referencia Bienenelfe 1.1: https://huggingface.co/Aleph-Alpha/Bienenelfe-1.1
- Repositorio del paquete de inferencia: https://github.com/Aleph-Alpha/aleph-alpha-inference
