# DavidAU/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es una cuantización GGUF del ajuste fino Turbo-Brilliance V2.0 (edición AGI) creado por DavidAU sobre el modelo Qwen 4 35B-A3B, un transformer de arquitectura Mixture of Experts (MoE) con 56.376.690.560 parámetros totales en pesos y 35B-A3B de denominación (35.000 millones de parámetros totales, 3.000 millones activos por token según el nombre del modelo). El ajuste añade más de 200 "modos" de instrucción y razonamiento organizados en 54 modos instruct, 54 low reasoning, 54 high reasoning, 54 Xhigh reasoning, además de 15 AI Constructs, 5 Super AI Constructs y 21 AGI Constructs, todos accesibles dinámicamente mediante prompts o API.

El modelo está pensado para despliegue local de alto rendimiento: el autor reporta más de 200 tokens por segundo en cuantización Q4_K_M y soporta ventanas de contexto de hasta 1 millón de tokens (recomendándose un mínimo de 32.000 y 100.000 o más para casos complejos). El pipeline declarado es image-text-to-text, es decir, admite entrada multimodal de imagen y texto, y el repositorio incluye ficheros mmproj para habilitar la visión.

La relevancia actual reside en que combina un MoE de gran contexto con cuantizaciones optimizadas para GPU de consumo (Q4_K_M cabe en 24 GB con offload parcial) y una capa de modos de razonamiento conmutables, lo que permite al desarrollador elegir entre cero tokens de razonamiento (modo instruct) y modos de máxima profundidad de pensamiento sin cambiar de modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) |
| Parametros totales | 56.376.690.560 (metadatos Hub); denominacion comercial 35B-A3B |
| Parametros activos | 3B (segun denominacion A3B) |
| Longitud de contexto | Hasta 1.000.000 tokens (maximo del modelo); minimo recomendado 32.000; sugerido 100.000+ para casos complejos |
| Tipos de cuantizacion | GGUF: IQ2_S, Q4_K_M, Q6, Q8, GSQ-RCO (4 variantes), Neo, BF16; tensor "ngram" hot-swapable en q4_0, q5_0, Q8_0, BF16 |
| Idiomas soportados | ar, zh, en, fr, de, hi, id, it, ja, ko, pl, pt, ru, es, th, vi |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos ficheros por cuantizacion, con segundo fichero en SSD/RAM), bfloat16 como referencia, mmproj adicional para vision |

## Arquitectura y entrenamiento

El modelo base es Qwen 4 35B-A3B, un Mixture of Experts con 56.376.690.560 parámetros totales y aproximadamente 3.000 millones activos por token, según la nomenclatura A3B. DavidAU produce un ajuste fino denominado Turbo-Brilliance V2.0 200x (edición AGI) sobre el que construye esta cuantización GGUF, publicada como parche 2.01 que corrige errores menores de la versión 2.0. El ajuste integra lo que el autor llama "AI Constructs": configurables de comportamiento agrupados en 15 AI Constructs, 5 Super AI Constructs, 21 AGI Constructs y constructs específicos (Brainstorm, Brainstorm Business, Universal Teacher, Agent, Coder), sumados a 54 modos por cada nivel de razonamiento (instruct, low, high, xhigh).

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon RLHF o DPO en el ajuste de Turbo-Brilliance. El autor describe una gestión dinámica de los cuatro modos de razonamiento de Qwen 4 mediante prompt, chat y API, con un sistema interactivo que se activa escribiendo "help" en una conversación nueva y muestra las instrucciones, ajustes y modos disponibles. También se ofrecen cinco generaciones de ejemplo en la model card, incluida una de 31.000 tokens en modo solo instruct con el construct "DeepTree". La arquitectura MoE y el uso de tensores "ngram" separables (cargados en RAM o SSD) son las innovaciones de despliegue destacadas por el autor.

## Capacidades

- Generación de texto generalista, con modos instruct (sin tokens de razonamiento), low reasoning, high reasoning y xhigh reasoning conmutables por prompt o API.
- Razonamiento multi-paso y modo "thinking" (etiquetas think) en los niveles de razonamiento elevados.
- Programación: construct específico "Coder" y modos orientados a generación de código.
- Tool calling / function calling: soportado según la model card, con temperatura recomendada de 0,6 a 0,7 y modos medium o high reasoning; cuantizaciones mínimas sugeridas Q6 o Q8 (IQ4xs o Q4_K_M en algunos casos).
- Agentes y razonamiento multi-paso: constructs "Agent" ("007") y variantes AGI, con posibles penalizaciones de velocidad por el tamaño del construct.
- Multilingüismo: 16 idiomas declarados (árabe, chino, inglés, francés, alemán, hindi, indonesio, italiano, japonés, coreano, polaco, portugués, ruso, español, tailandés y vietnamita).
- Entrada multimodal imagen-texto (pipeline image-text-to-text) mediante fichero mmproj que debe colocarse en la misma carpeta que los GGUF.
- Escritura creativa, ficción, roleplaying y narración en todos los géneros, con constructs específicos de brainstorming y docencia ("Universal Teacher").
- Sistema de ayuda interactivo integrado: escribir "help" en un chat nuevo despliega las instrucciones y modos disponibles.

## Casos de uso

- Atención al cliente automatizada multi-turno: la ventana de hasta 1 millón de tokens (con 100.000+ recomendados para casos complejos) permite mantener el historial completo de una conversación extensa y el modo instruct evita el coste de tokens de razonamiento en consultas simples.
- Generación de código en producción: el construct "Coder" más el soporte de tool calling permiten integrar el modelo en pipelines de CI/CD, agentes de parcheo o asistentes de revisión de código, con temperatura 0,6-0,7 y cuantizaciones Q6 o Q8 recomendadas para fiabilidad.
- Despliegue local de agentes: los constructs Agent y AGI con modos de razonamiento configurables habilitan agentes multi-paso en estaciones de trabajo con GPU de 24 GB (Q4_K_M con offload parcial a SSD), sin depender de APIs externas.
- Análisis multimodal de documentos: el soporte image-text-to-text con mmproj permite procesar capturas, diagramas o imágenes junto a texto extenso, útil para extracción de información de informes técnicos.
- Escritura creativa y narrativa larga: los constructs Brainstorm y Business, junto con más de 54 modos por nivel de razonamiento, permiten generar ficción por capítulos con coherencia de 31.000 tokens o más, como ilustra el ejemplo "DeepTree" de la model card.
- Docencia y generación de material educativo: el construct Universal Teacher aprovecha los modos de razonamiento elevados para descomponer conceptos y producir explicaciones estructuradas multilingües en los 16 idiomas soportados.
- Investigación sobre modos de razonamiento: la conmutabilidad de 216 modos (4 niveles x 54) facilita estudios comparativos de calidad frente a latencia y número de tokens de pensamiento en un mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El autor sí reporta prestaciones observadas: más de 200 tokens por segundo en Q4_K_M, y en una GeForce RTX 5090 velocidades aproximadas de 170 a 195 tokens por segundo. También indica que Q4_K_M, con 100.000 tokens de contexto en BF16 sin compresión, ocupa aproximadamente 23,3 GB de VRAM, y que aproximadamente 14 GB del total de 36 GB del fichero se descargan a SSD/RAM.

## Requisitos de hardware

- VRAM estimada: Q4_K_M con 100.000 tokens de contexto (BF16 sin compresión) ocupa unos 23,3 GB de VRAM, con unos 14 GB de offload a SSD/RAM sobre un tamaño total de fichero de 36 GB. IQ2_S está pensado para tarjetas de 16 GB de VRAM con el mismo esquema de offload y contexto de 50.000 a 100.000 tokens.
- GPU recomendadas: el autor menciona una RTX 5090 (170-195 tokens por segundo) y confirma que Q4_K_M cabe con holgura en tarjetas de 24 GB. No se especifican cifras para A100, H100 u otras GPU de datacenter en la información disponible.
- GPU de consumo: sí cabe con mecanismos de offload a SSD/RAM (Q4_K_M en 24 GB, IQ2_S en 16 GB).
- Opciones de despliegue: LMStudio, Unsloth Studio, llama-server y, en general, cualquier runtime compatible con llama.cpp actualizado. El autor advierte de mantener la versión de llama.cpp y de la aplicación actualizadas.
- Latencia y throughput: 170-195 tokens por segundo en RTX 5090 con Q4_K_M, más de 200 tokens por segundo en el mejor de los casos. Los constructs Agent "007" y AGI pueden reducir la velocidad por su tamaño.
- Ajustes recomendados por el autor: temperatura 0,5-1; repetición 1 (desactivada); topK 64; min_p 0,05; top_p 0,95; sin caché; contexto mínimo 32.000 tokens, sugerido 100.000 o más; fichero mmproj en la misma carpeta para imágenes.
- Nota de almacenamiento: el repositorio completo ocupa 577,2 GB; cada cuantización consta de dos ficheros, de los cuales el segundo se carga en SSD/RAM.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de rendimiento de modelos comparables. La tabla siguiente recoge solo los parámetros verificables del modelo frente a las referencias de su misma familia que aparecen en los metadatos:

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (DavidAU, GGUF) | 56,4B (MoE, ~3B activos) | Hasta 1M tokens | Apache 2.0 | Hugging Face, GGUF | 170-195 t/s en RTX 5090 (Q4_K_M, dato del autor) |
| Qwen4-35B-A3B-Turbo-Brilliance-V2.0-200x | No disponible | No disponible | Apache 2.0 (heredada) | Hugging Face | No disponible |
| Qwen 4 35B-A3B base | 35B-A3B (MoE) | No disponible | No disponible en la informacion | No disponible | No disponible |

No se han encontrado en la información disponible alternativas cuantificadas comparables con datos de benchmarks públicos.

## Limitaciones y advertencias

- Riesgo de alucinación: no se publican evaluaciones de fidelidad; las cifras de calidad son afirmaciones del autor ("SOTA", "200x") sin benchmarks que las respalden.
- Los modos de razonamiento y los "AI Constructs" son configuraciones de prompt y fine-tuning no estandarizadas: su comportamiento puede cambiar entre cuantizaciones y versiones del parche (la 2.01 corrige errores de la 2.0).
- Tool calling y agentes requieren cuantizaciones Q6 o Q8 para funcionar de forma fiable en la mayoría de casos; con IQ4xs o Q4_K_M pueden producirse fallos.
- El construct Agent "007" y las variantes AGI pueden reducir la velocidad de generación y no están recomendados sin pruebas previas.
- Restricción de almacenamiento: el repositorio pesa 577,2 GB; cada cuantización son dos ficheros y el segundo se carga en SSD/RAM, lo que exige espacio de disco y memoria suficientes.
- Dependencia de la versión: el autor exige actualizar llama.cpp y las aplicaciones compatibles (LMStudio, Unsloth Studio, llama-server); versiones antiguas pueden no soportar los GGUF divididos o el hot swap del tensor ngram.
- El contexto de 1M tokens es el máximo del modelo base; con cuantizaciones bajas y offload a SSD la ventana efectiva recomendada baja a 32.000-100.000 tokens.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan las obligaciones concretas del ajuste fino ni los términos del modelo base en la información disponible.
- No hay datos de sesgo, evaluación de seguridad ni resultados de benchmarks publicados.

## Enlaces

- Hugging Face: https://huggingface.co/DavidAU/Qwen4-35B-A3B
- Modelo base: https://huggingface.co/DavidAU/Qwen4-35B-A3B-Turbo-Brilliance-V2.0-200x
- Perfil del autor en Hugging Face: https://huggingface.co/DavidAU
- Colecciones del autor: https://huggingface.co/DavidAU/collections
- Modelos en tendencia del autor: https://huggingface.co/models?sort=trending&search=DavidAU
- Preguntas frecuentes y soporte: https://huggingface.co/DavidAU/support
- Donaciones al autor: https://buymeacoffee.com/davidbelton
