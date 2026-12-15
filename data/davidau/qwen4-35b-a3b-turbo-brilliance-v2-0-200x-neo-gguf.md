# DavidAU/Qwen4-35B-A3B-Turbo-Brilliance-V2.0-200x-NEO-GGUF

## Resumen

Qwen4-35B-A3B-Turbo-Brilliance-V2.0-200x-NEO-GGUF es una cuantización GGUF publicada por DavidAU (David Belton) sobre el modelo base Qwen4-35B-A3B-Turbo-Brilliance-V2.0-200x, a su vez derivado de la familia Qwen 4 Mixture of Experts. Se trata de un modelo de lenguaje multimodal (pipeline image-text-to-text) con arquitectura MoE de 35.000 millones de parámetros nominales y unos 3.000 millones activos por token, orientado a razonamiento, generación de código, escritura creativa y uso como agente con tool calling.

El modelo destaca por incorporar el sistema "Turbo Brilliance 2.0" del autor, que añade 54 modos instruct, 54 modos de razonamiento bajo, 54 de razonamiento alto y 54 de razonamiento Xhigh, además de constructos preconfigurados (15 AI Constructs, 5 Super AI Constructs y 21 AGI Constructs) seleccionables mediante etiquetas en el prompt o a nivel de API. La ventana de contexto declarada alcanza 1 millón de tokens, con recomendación de trabajar con al menos 32.000 y idealmente más de 100.000 en casos complejos.

Es relevante ahora por su volumen de adopción (más de 263.000 descargas y 217 likes en el Hub) y por ofrecer cuantizaciones optimizadas para GPU de consumo: el autor indica que el cuant Q4_K_M cabe en una tarjeta de 24 GB con offload parcial a SSD/RAM y alcanza velocidades del orden de 170-195 tokens por segundo en una RTX 5090.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer, multimodal image-text-to-text |
| Parametros totales | 56.376.690.560 (según metadatos del Hub; nomenclatura comercial "35B-A3B") |
| Parametros activos | 3.000 millones (según nomenclatura A3B; no se detalla en la información disponible) |
| Longitud de contexto | Hasta 1.000.000 de tokens (máximo declarado); mínimo recomendado 32.000 |
| Tipos de cuantizacion | NEO quants y GSQ-RCO (4 variantes); IQ2_S, IQ4_XS, Q4_K_M, Q6, Q8_0, BF16; tensor NGRAM "hot swapable" entre q4_0, q5_0, Q8_0 y BF16 |
| Idiomas soportados | ar, zh, en, fr, de, hi, id, it, ja, ko, pl, pt, ru, es, th, vi (16 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos ficheros por cuant, con tensor NGRAM separado y fichero mmproj para imágenes) |

## Arquitectura y entrenamiento

El modelo base es un Qwen 4 de arquitectura Mixture of Experts con 35.000 millones de parámetros nominales y 3.000 millones activos por token (de ahí la denominación A3B). La modalidad declarada en el Hub es image-text-to-text, por lo que incorpora entrada de imagen mediante un fichero mmproj adicional que debe colocarse en la misma carpeta que los GGUF. El contexto máximo soportado es de 1 millón de tokens.

Sobre esta base, DavidAU aplica su sistema Turbo Brilliance 2.0, que no modifica la arquitectura sino que añade capas de instrucciones y presets en el prompt: 54 modos instruct, 54 de razonamiento bajo, 54 de razonamiento alto y 54 de razonamiento Xhigh, además de constructos especializados (Brainstorm AI Construct, Brainstorm Business AI Construct, Universal Teacher AI Construct, Agent AI Construct, Coder AI Construct) y versiones AGI. El modelo expone cuatro "modos de razonamiento" de Qwen 4 seleccionables dinámicamente vía chat, prompt o API, incluyendo un modo instruct sin tokens de razonamiento y modos con etiquetas think. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto en 16 idiomas (árabe, chino, inglés, francés, alemán, hindi, indonesio, italiano, japonés, coreano, polaco, portugués, ruso, español, tailandés y vietnamita).
- Razonamiento en cuatro niveles seleccionables: instruct (sin tokens de razonamiento), low, high y Xhigh, más el modo por defecto de Qwen 4.
- Generación de código y tareas de programación (constructo Coder AI Construct).
- Escritura creativa, ficción, roleplaying y generación de historias en múltiples géneros.
- Entrada de imágenes (pipeline image-text-to-text, requiere fichero mmproj).
- Soporte de tool calling / function calling, con recomendación del autor de usar temperatura 0,6-0,7, modos medium/high y cuantizaciones mínimas Q6/Q8 (aunque IQ4_XS/Q4_K_M pueden funcionar en algunos casos).
- Soporte de agentes y razonamiento multi-paso mediante el constructo Agent AI Construct ("007" y variantes AGI), con la advertencia de que puede reducir la velocidad.
- Sistema de ayuda interactivo: escribir "help" en un chat nuevo despliega instrucciones, ajustes y modos disponibles.
- Constructos especializados: Brainstorm AI, Brainstorm Business AI, Universal Teacher AI, Agent AI, Coder AI, entre otros.
- Modo de razonamiento activable mediante etiquetas think en el prompt.

## Casos de uso

- Atención al cliente automatizada: con 1 millón de tokens de contexto máximo y recomendación de trabajar por encima de 100.000 en conversaciones multi-turno, el modelo puede mantener historiales largos de cliente, documentación de producto y políticas en la misma ventana sin truncar.
- Generación de código en producción: el constructo Coder AI y el soporte de tool calling permiten integrarlo en pipelines de CI/CD para revisión de código, generación de tests o resolución de incidencias, usando cuantizaciones Q6/Q8 para mayor fidelidad en llamadas a herramientas.
- Agentes autónomos multi-paso: el Agent AI Construct ("007") y los modos Xhigh habilitan flujos de planificación y ejecución con llamadas a herramientas, adecuados para tareas de investigación o automatización de procesos, aceptando la posible penalización de velocidad.
- Escritura creativa y ficción: los 54 modos instruct y los constructos de brainstorm permiten generar relatos, guiones y roleplaying en 16 idiomas, con control fino del estilo mediante la selección de modo.
- Asistente educativo multilingüe: el Universal Teacher AI Construct, junto con el soporte de 16 idiomas, sirve para explicar conceptos, generar ejercicios y adaptar el nivel de razonamiento (low/high/Xhigh) según la dificultad de la pregunta.
- Análisis de documentos e imágenes: al ser image-text-to-text con mmproj, puede procesar capturas, diagramas o documentos escaneados junto con texto largo en una misma ventana de contexto.
- Despliegue en estación de trabajo con GPU de consumo: con Q4_K_M en una GPU de 24 GB y offload parcial a SSD/RAM, es viable para prototipado local, pruebas de prompts y desarrollo de aplicaciones antes de pasar a producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor menciona en la model card velocidades de inferencia (aproximadamente 170-195 tokens por segundo en una RTX 5090 con Q4_K_M) y más de 200 tokens por segundo en Q4_K_M en condiciones óptimas, pero no se aportan métricas de MMLU, HumanEval, GSM8K ni similares en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: Q4_K_M con contexto de 100.000 tokens (BF16, sin compresión) ocupa aproximadamente 23,3 GB de VRAM, con unos 14 GB del modelo descargados a SSD/RAM.
- IQ2_S: cabe en una tarjeta de 16 GB de VRAM con el mismo esquema de offload y contexto de 50.000 a 100.000 tokens sin compresión.
- GPU recomendadas: RTX 5090 (170-195 tokens/s con Q4_K_M), GPU de 24 GB para Q4_K_M, GPU de 16 GB para IQ2_S. No se especifican requisitos para A100 u H100 en la información disponible.
- Cabe en GPU de consumo: sí, en tarjetas de 16 GB (IQ2_S) y 24 GB (Q4_K_M) con offload parcial a SSD/RAM.
- Opciones de despliegue: llama.cpp / llama-server, LMStudio, Unsloth Studio, endpoints compatibles del Hub. El autor insiste en usar versiones actualizadas de la aplicación de IA y de llama.cpp.
- Ajustes sugeridos por el autor: temperatura 0,5-1, repetition penalty desactivado, TopK 64, min_p 0,05, top_p 0,95, sin caché, contexto mínimo de 32.000 tokens.
- Latencia y throughput: 170-195 tokens/s en RTX 5090 con Q4_K_M; más de 200 tokens/s en Q4_K_M según la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Turbo-Brilliance-V2.0-200x-NEO-GGUF | 56,4B totales (MoE, 3B activos) | 1M tokens | Apache 2.0 | GGUF en Hugging Face | Cuantizaciones NEO y GSQ-RCO, sistema Turbo Brilliance 2.0 |
| Qwen4-35B-A3B-Turbo-Brilliance-V2.0-200x (base) | 56,4B totales (MoE, 3B activos) | 1M tokens | Apache 2.0 | Pesos en Hugging Face | Modelo base sin cuantizar del que deriva esta ficha |
| Qwen3.8-27B-Ultimate-Heretic-Uncensored-Turbo-Brilliance-50x-AGI-NEO-GGUF | 27B (no MoE, según nomenclatura) | No disponible | No disponible | GGUF en Hugging Face | Otra variante Turbo Brilliance del mismo autor, referencia cruzada en la model card |

No se dispone de datos de benchmarks comparativos en la información proporcionada para establecer diferencias de rendimiento entre estas alternativas.

## Limitaciones y advertencias

- El modelo es una cuantización GGUF de una variante modificada por la comunidad (DavidAU); no es una versión oficial de Qwen y los constructos Turbo Brilliance añaden instrucciones en el prompt que pueden alterar el comportamiento respecto al modelo base.
- La nomenclatura comercial "35B-A3B" no coincide con los 56,4B parámetros reportados en los metadatos del Hub; conviene verificar el tamaño real antes de planificar hardware.
- Los constructos AGI y Agent ("007") pueden reducir la velocidad de inferencia según el propio autor.
- El tool calling requiere cuantizaciones altas (Q6/Q8 recomendadas); con IQ4_XS o Q4_K_M puede fallar en algunos casos.
- El contexto máximo de 1 millón de tokens es teórico; el autor recomienda al menos 32.000 tokens y más de 100.000 para casos complejos, lo que implica un consumo de VRAM considerable.
- No se detallan sesgos conocidos, composición del dataset de entrenamiento ni proceso de alineación (RLHF/DPO), por lo que no es posible evaluar riesgos de sesgo o alucinación con datos concretos.
- Requiere fichero mmproj adicional para entrada de imágenes y dos ficheros por cuantización (el segundo se carga en SSD/RAM), lo que complica el despliegue.
- Licencia Apache 2.0 permite uso comercial, pero al ser una modificación comunitaria conviene revisar los términos del modelo base Qwen 4 original.
- No hay benchmarks publicados en la información disponible que respalden las afirmaciones de "SOTA" o "IQ+" del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DavidAU/Qwen4-35B-A3B-Turbo-Brilliance-V2.0-200x-NEO-GGUF
- Modelo base: https://huggingface.co/DavidAU/Qwen4-35B-A3B-Turbo-Brilliance-V2.0-200x
- Perfil del autor en Hugging Face: https://huggingface.co/DavidAU
- Colecciones del autor: https://huggingface.co/DavidAU/collections
- Modelos en tendencia del autor: https://huggingface.co/models?sort=trending&search=DavidAU
- FAQs del autor: https://huggingface.co/DavidAU/support
- Variante relacionada Turbo Brilliance 50x AGI: https://huggingface.co/DavidAU/Qwen3.8-27B-Ultimate-Heretic-Uncensored-Turbo-Brilliance-50x-AGI-NEO-GGUF
- Perfil de benchmarks del autor: https://benchmarklist.com/providers/davidau/
- GitHub del autor: https://github.com/davidau
- Web personal del autor: https://davidau.com/
