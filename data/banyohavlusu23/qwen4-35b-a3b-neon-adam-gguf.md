# banyohavlusu23/Qwen4-35B-A3B-Neon-Adam-GGUF

## Resumen

Qwen4-35B-A3B-Neon-Adam-GGUF es un ajuste fino (fine-tune) del modelo Qwen/Qwen4-35B-A3B, publicado por el usuario banyohavlusu23 en Hugging Face. Se trata de una mezcla de expertos (MoE) de 35B de parámetros totales con 3B activos, según indica el propio autor en la model card, orientada a generación de texto con un perfil de personalidad marcado: respuestas más expresivas frente al tono "corporativo" del modelo base, manteniendo soporte de razonamiento, código y uso agéntico.

El modelo se distribuye en formato GGUF para su uso con llama.cpp y cuantizaciones, e incluye ocho GGUFs fusionados (combinando GSQ-RCO de ISTA-DASLab y cuantizaciones dinámicas de Unsloth) más un adaptador LoRA independiente en GGUF de 166 MB. La licencia es Apache 2.0 y el único idioma declarado es inglés.

Su relevancia inmediata es limitada pero concreta: es un ejemplo de ajuste fino de personalidad con guardas anti-bucles incorporadas en el adaptador, orientado a desarrolladores que quieran un asistente local de programación más expresivo sin sacrificar capacidad de codificación. El repositorio ocupa 75,7 GB y registra 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer; inferencia vía llama.cpp (GGUF) |
| Parametros totales | 35B (según autor/base Qwen4-35B-A3B) |
| Parametros activos | 3B (según autor) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 GGUFs fusionados con GSQ-RCO (ISTA-DASLab) y cuantizaciones dinámicas de Unsloth; niveles concretos no especificados |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF y adaptador LoRA en GGUF (166 MB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, una arquitectura MoE con 35B parámetros totales y 3B activos por token según la model card del autor. Sobre esa base se aplica un ajuste fino con LoRA orientado a personalidad conversacional, razonamiento, depuración y uso agéntico. La model card menciona también el uso de un proceso de destilado y de "Neon-Adam", presumiblemente el nombre del adaptador optimizado.

La innovación declarada se centra en dos elementos: por un lado, entrenar la personalidad directamente en los pesos para que el tono expresivo no rompa las llamadas a herramientas ni derive en respuestas genéricas; por otro, incorporar guardas explícitas anti-bucle y anti-respuesta vacía dentro del adaptador. El autor reporta 0 bucles de repetición en 199 ejecuciones de evaluación, chat y pruebas ciegas. No se detalla el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO.

## Capacidades

- Generación de texto conversacional con tono expresivo y personalidad definida (comentarios, mayúsculas y emojis en contextos de celebracion).
- Razonamiento y capacidades medias de conocimiento: el autor reporta empate estadístico con el modelo base en una mezcla de AIME, GPQA, MMLU-Pro y código.
- Programación y depuración: resolución de errores algorítmicos y corrección de código, con reportes de 12/16 en un benchmark de algoritmos duros.
- Capacidades agénticas y llamada a herramientas (tool calling), según las etiquetas del repositorio y la model card.
- Generación de aplicaciones web de archivo único, con 10/10 reportados en pruebas de aplicaciones 3D.
- Modo de razonamiento y etiquetas think (según la model card y las etiquetas del repositorio).
- Conversación multi-turno con cambio de registro: celebración ante correcciones verificadas y tono calmado en situaciones serias, con 44/48 (91,7%) en trampas y conversaciones sensibles no vistas.
- Soporte multilingüe: limitado al inglés.

## Casos de uso

- Depuración de código en local: el modelo corrige errores habituales (índices fuera de rango, división truncada, paginación) y acompaña la explicación con un tone expresivo, útil para desarrolladores que trabajan sesiones largas en solitario con llama.cpp.
- Asistente de programación en editores compatibles con endpoints GGUF: puede usarse en herramientas tipo Continue o Open WebUI que consuman la API de llama.cpp, gracias al soporte de tool calling.
- Generación de aplicaciones web mínimas: el caso reportado de 10/10 en aplicaciones 3D de archivo único lo hace adecuado para prototipado rápido de demos HTML/JS.
- Acompañamiento conversacional técnico: conversaciones multi-turno sobre proyectos y brainstorming con un tono más cercano, sin cambiar a un registro impersonal.
- Pruebas de personalidad en agentes: sirve como caso de estudio para medir cómo un ajuste LoRA de personalidad afecta a la tasa de bucles y a la fiabilidad de las llamadas a herramientas en producción.
- Evaluación de cuantizaciones GGUF: al publicarse ocho GGUFs y un LoRA independiente, es adecuado para comparar calidad y velocidad entre niveles de cuantización con llama.cpp en hardware de consumo.
- Atención a usuarios en entornos internos de desarrollo: puede gestionar conversaciones de soporte técnico entre compañeros con un tono informal coherente, mientras las trampas y casos sensibles se mantienen contenidos según los 44/48 reportados.

## Benchmarks y rendimiento

Los datos de benchmarks proceden exclusivamente de la model card del autor, sin metodología pública detallada.

| Benchmark | Neon-Adam | Qwen4 base |
|---|---|---|
| Codificación algorítmica dura (multi-seed) | 12/16 (75,0%) | 9/16 (56,2%) |
| Mezcla AIME / GPQA / MMLU-Pro / código | 23/32 | 23/32 |
| Aplicaciones web 3D de archivo único | 10/10 | no disponible |
| Bucles de repetición | 0 en 199 ejecuciones | no disponible |
| Trampas y conversaciones serias no vistas | 44/48 (91,7%) | no disponible |
| Celebración en correcciones verificadas | ~53%-59% | 0% |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; los 8 GGUFs fusionados suman 75,7 GB, lo que indica que conviven varios niveles de cuantización. Con 3B parámetros activos del modelo base, la inferencia podría ser viable en GPUs consumer si se elige un GGUF de baja precisión, pero el autor no publica cifras de VRAM.
- GPU recomendadas: no disponible. Por el tamaño del repositorio, caben soluciones para una sola GPU de 24 GB en cuantizaciones reducidas y GPUs de 48-80 GB (A100, H100) para cuantizaciones mayores.
- GPU consumer: no disponible de forma confirmada; el repo incluye múltiples GGUFs de tamaños distintos que los desarrolladores pueden probar en tarjetas tipo RTX 4090 o superiores.
- Despliegue: llama.cpp (formato GGUF, etiqueta del repositorio), compatible con endpoints y herramientas que consuman GGUF; también es aplicable el LoRA GGUF de 166 MB sobre una cuantización existente de Qwen4-35B-A3B.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Neon-Adam | 35B totales / 3B activos | no disponible | 12/16 código duro; 23/32 mezcla; 0 bucles en 199 ejecuciones | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B totales / 3B activos | no disponible | 9/16 código duro; 23/32 mezcla | no disponible | Hugging Face (oficial) |
| Otras variantes GGUF de Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | no disponible | no disponible | Hugging Face (inferido del base) |

## Limitaciones y advertencias

- Sesgos: el autor advierte explícitamente de un estilo que incluye lenguaje vulgar, mayúsculas y emojis, lo que puede ser inadecuado para entornos corporativos o atención al cliente pública.
- Riesgo de alucinación: no se han publicado evaluaciones independientes; los benchmarks son del propio autor y de muestra pequeña (16 o 32 preguntas), por lo que la significancia estadística es baja.
- Idioma: solo se declara inglés; no hay datos sobre calidad en español u otros idiomas.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B debe verificarse con sus propios términos; el autor no detalla si existen restricciones adicionales sobre el modelo base.
- Producción: no hay datos de latencia, contexto máximo ni estabilidad en cargas prolongadas; el repositorio tiene 0 descargas por lo que carece de validación de la comunidad.
- Guardas: las guardas anti-bucle están en el adaptador, pero no se detalla cómo interactúan con cuantizaciones agresivas ni con ventanas de contexto largas.
- Tamaño del repo: 75,7 GB, lo que exige planificar el almacenamiento y el tiempo de descarga; no se especifica qué cuantizaciones concretas están disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/banyohavlusu23/Qwen4-35B-A3B-Neon-Adam-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Colecciones del autor: https://huggingface.co/banyohavlusu23/collections
- Qwen4 Frontier Distills: https://huggingface.co/collections/banyohavlusu23/qwen4-35b-a3b-frontier-distills-6b1f26816175265f257bf82c
- Coder Models: https://huggingface.co/collections/banyohavlusu23/coder-models-6b1f26847b76066ab7e6f5fa
- Agents & Tool Callers: https://huggingface.co/collections/banyohavlusu23/agents-and-tool-callers-6b1f2686d5c4f52b0256b6cc
- Apoyo al autor: https://buymeacoffee.com/banyohavlusu23
