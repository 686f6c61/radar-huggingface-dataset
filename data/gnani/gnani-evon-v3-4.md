# gnani/gnani-evon-v3.4

## Resumen

gnani-evon-v3.4 es un modelo de lenguaje de tipo Mixture of Experts (MoE) híbrido Mamba2-Transformer desarrollado por Gnani.ai, una empresa india especializada en IA conversacional. Se trata de una actualización de capacidades sobre gnani-evon-v3.3-30B-A3B, con 30.000 millones de parámetros totales y aproximadamente 3.500 millones de parámetros activos por token, manteniendo una ventana de contexto de 131.072 tokens (128K).

El modelo está diseñado específicamente para asistentes de producción que operan en inglés y en once lenguas indias (hindi, bengalí, telugu, tamil, maratí, guyaratí, canarés, malabar, odia y panyabí). Su foco principal es triple: seguir instrucciones con exactitud, ejecutar llamadas a herramientas y tareas agénticas, y hacerlo con la misma calidad en lenguas indias que en inglés. La versión 3.4 corrige el problema de la 3.3, que con frecuencia respondía en inglés a peticiones formuladas en lenguas indias.

La relevancia de esta versión radica en el salto de rendimiento en instrucciones ancladas en lenguas indias (IndicIFEval 1.5 pasa de 22,2 a 78,8) y en tareas agénticas de banca minorista india (NPCI τ de 32,3 a 59,7). La arquitectura y el formato de chat y tool calling son idénticos a los de v3.3, por lo que cualquier sistema construido sobre la versión anterior puede migrar sin cambios. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mamba2-Transformer Hybrid Mixture of Experts (Nemotron Hybrid MoE, `nemotron_h`) |
| Parametros totales | 31.749.972.288 (aproximadamente 30B) |
| Parametros activos | Aproximadamente 3.5B por token |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | en, hi, bn, te, ta, mr, gu, kn, ml, pa, or (11 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers, PyTorch) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura híbrida Mamba2-Transformer con mezcla de expertos, empaquetada como `nemotron_h`. Combina capas de espacio de estados (Mamba2) con capas de atención Transformer dentro de un esquema MoE, lo que permite 30.000 millones de parámetros totales con solo unos 3.500 millones activos por token. Esto reduce el coste computacional de inferencia frente a un modelo denso del mismo tamaño. La precisión de los pesos publicados es BF16 y el checkpoint empaquetado es una fusión lineal a partes iguales (50/50) de dos checkpoints complementarios entrenados a partir de v3.3.

El post-entrenamiento se basa en tres técnicas: aprendizaje por refuerzo con GRPO, destilación on-policy multi-profesor (MOPD) y fusión de modelos (TIES y fusión lineal). Incluye además un entrenamiento de seguridad dedicado que añade barreras de protección: el modelo aprende a rechazar peticiones dañinas y de jailbreak manteniendo respuestas a peticiones benignas, y a formular sus respuestas de seguridad en el idioma y la escritura del usuario. El autor anuncia un informe técnico con todos los detalles, aún no publicado. No se especifican en la información disponible el número de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Generación de texto conversacional en inglés y diez lenguas indias, respetando el idioma y la escritura del usuario.
- Seguimiento de instrucciones de un solo turno y multi-turno, con mejora sustancial en instrucciones ancladas en lenguas indias (grounded).
- Razonamiento matemático y científico, con mejoras en Indic JEE-Bench, Indic AIME 2026 y GPQA Diamond.
- Llamada a herramientas y function calling, con formato de chat y tool calling idéntico al de v3.3.
- Tareas agénticas multi-paso, incluyendo dominios de aerolínea, comercio minorista y telecomunicaciones (τ²-bench) y banca minorista india (NPCI τ).
- Codificación agéntica a nivel de repositorio a partir de issues en lenguas indias (Indic SWE-bench, 14 lenguajes).
- Capacidades multilingües evaluadas con Multi-IF en modo multi-turno.
- Entrenamiento de seguridad con rechazo de peticiones dañinas y de jailbreak, respondiendo en el idioma del usuario.
- No se menciona soporte de visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Asistentes de atención al cliente en lenguas indias: el modelo mantiene conversaciones multi-turno en el idioma y la escritura del usuario gracias a su ventana de 128K tokens y a la mejora en Multi-IF (69,3 a 82,9), lo que evita el cambio no deseado al inglés que lastraba a v3.3.
- Automatización de banca minorista india: con un 59,7 de éxito en NPCI τ, puede gestionar flujos agénticos de consulta de saldo, transferencias o resolución de incidencias mediante llamadas a herramientas sobre APIs bancarias.
- Agentes de soporte en aerolíneas, comercio minorista y telecomunicaciones: el rendimiento en τ²-bench (37,9 de media) permite construir agentes que encadenan varias llamadas a herramientas para resolver reservas, devoluciones o incidencias de facturación.
- Corrección de issues en repositorios a partir de descripciones en lenguas indias: Indic SWE-bench sube del 5,4% al 20,0% de resolución, lo que lo hace útil en pipelines de CI/CD donde el equipo reporta errores en su idioma nativo.
- Tutoría y resolución de problemas de matemáticas y ciencias para estudiantes indios: las mejoras en Indic JEE-Bench (62,7 a 76,8) y GPQA Diamond (65,0 a 70,5) permiten asistencia educativa en el idioma del alumno.
- Generación de contenido y respuestas conversacionales de calidad en hindi e idiomas indios: MT-Bench-Hi pasa de 4,58 a 7,78 sobre 10 e IndiVibe de 29,3 a 40,1, adecuado para chatbots de marca y asistentes de voz.
- Moderación y guardarraíles multilingües: el entrenamiento de seguridad permite desplegarlo como capa de rechazo de jailbreak y contenido dañino, respondiendo en el idioma del usuario.
- Migración sin fricción desde v3.3: al mantener arquitectura, formato de chat y tool calling, cualquier producto ya construido sobre la versión anterior puede actualizar los pesos sin cambios de integración.

## Benchmarks y rendimiento

| Área | Benchmark | gnani-evon-v3.3 | gnani-evon-v3.4 | Cambio |
|---|---|---:|---:|---:|
| IF indio | IndicIFEval 1.5, grounded | 22,2 | 78,8 | +56,6 |
| IF indio | IndicIFEval 1.5, translated | 50,2 | 68,0 | +17,8 |
| IF indio | IFEval-Hi | 50,6 | 77,2 | +26,7 |
| IF inglés | IFEval | 82,8 | 91,1 | +8,3 |
| IF inglés | IFBench | 44,3 | 59,3 | +15,0 |
| IF multilingüe | Multi-IF (multi-turn) | 69,3 | 82,9 | +13,6 |
| Uso de herramientas | NPCI τ (banca minorista india) | 32,3 | 59,7 | +27,4 |
| Uso de herramientas | τ²-bench (media airline, retail, telecom) | 32,0 | 37,9 | +5,9 |
| Uso de herramientas | IndicBankBench | 43,5 | 49,5 | +6,0 |
| Codificación agéntica | Indic SWE-bench (14 lenguajes) | 5,4 | 20,0 | +14,6 |
| Chat | Arena-Hard v2 | 19,9 | 32,9 | +12,9 |
| Chat | MT-Bench-Hi (/10) | 4,58 | 7,78 | +3,20 |
| Chat | IndiVibe (chat indio) | 29,3 | 40,1 | +10,8 |
| Razonamiento | Indic JEE-Bench | 62,7 | 76,8 | +14,1 |
| Razonamiento | GPQA Diamond | 65,0 | 70,5 | +5,5 |

El autor indica que, de los 34 benchmarks en escala porcentual ejecutados sobre ambos modelos con ajustes idénticos, v3.4 mejora un punto o más en 25, se mantiene dentro de un punto en 3 y empeora en 6. Las caídas se concentran en traducción, razonamiento de contexto largo y búsqueda aumentada por recuperación. No se han publicado en la información disponible resultados de MMLU, HumanEval ni GSM8K con cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 63,5 GB solo para pesos (31.749.972.288 parámetros × 2 bytes), más overhead de activaciones y caché KV; requiere GPUs de 80 GB para una sola tarjeta con margen.
- Al ser un MoE con unos 3,5B parámetros activos, el coste computacional por token es mucho menor que el de un modelo denso de 30B, pero la memoria necesaria para almacenar todos los expertos sigue siendo la de un modelo de 30B.
- GPU recomendadas: A100 80 GB, H100 80 GB, H200 o configuraciones multi-GPU para servir en BF16. No se dispone de datos de cuantización publicados por el autor.
- En GPU de consumo: no cabe en BF16 en tarjetas de 24 GB (RTX 4090) ni de 32 GB; sería necesario cuantizar a 4-8 bits, opción no documentada en la información disponible.
- Opciones de despliegue: transformers (librería declarada), con compatibilidad de endpoints según los tags; no se confirman integraciones específicas con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| gnani-evon-v3.4 | 30B (MoE híbrido Mamba2-Transformer) | ~3,5B | 128K | Apache 2.0 | Foco en lenguas indias, tool calling y agentes |
| gnani-evon-v3.3-30B-A3B | 30B (MoE híbrido) | ~3,5B | 128K | Apache 2.0 | Versión base; mismo formato de chat y tool calling |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se han proporcionado datos de modelos comparables en la información disponible |

## Limitaciones y advertencias

- El autor reconoce caídas de rendimiento respecto a v3.3 en traducción, razonamiento de contexto largo y búsqueda aumentada por recuperación; no se recomienda para esas tareas sin evaluación previa.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan tasas de alucinación en la información disponible.
- Sesgos conocidos: no disponibles en la información proporcionada; conviene auditar el comportamiento en las once lenguas soportadas antes de un despliegue en producción.
- Cobertura lingüística limitada a inglés y diez lenguas indias; el rendimiento fuera de ese conjunto no está evaluado.
- El informe técnico con los detalles de entrenamiento (tokens, composición del dataset, proceso de RLHF/GRPO) está anunciado pero no publicado, lo que dificulta la reproducibilidad.
- Licencia Apache 2.0: permite uso comercial, modificación y redistribución con atribución; no se identifican restricciones adicionales en la información disponible.
- El checkpoint es una fusión lineal 50/50 de dos checkpoints, lo que puede complicar la trazabilidad de comportamientos específicos.
- El tamaño del repositorio (254 GB) implica requisitos de almacenamiento y descarga considerables.
- No se documentan opciones de cuantización oficiales, lo que limita el despliegue en hardware de consumo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gnani/gnani-evon-v3.4
- Modelo base: https://huggingface.co/gnani/gnani-evon-v3.3-30B-A3B
- Licencia: https://huggingface.co/gnani/gnani-evon-v3.4/blob/main/LICENSE
- Informe técnico: anunciado por el autor, pendiente de publicación (no disponible)
- Repositorio de código: no disponible
- Demo: no disponible
