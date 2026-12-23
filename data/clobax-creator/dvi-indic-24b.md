# Clobax-Creator/Dvi-Indic-24B

## Resumen

Dvi-Indic-24B es un modelo de lenguaje de 24.000 millones de parametros orientado a generacion de texto multilingue con enfasis en lenguas indicas, desarrollado por Clobax-Creator y publicado en Hugging Face. Se construye sobre la arquitectura Mistral y toma como base los modelos sarvamai/sarvam-m y mistralai/Devstral-Small-2507, combinando el enfoque multilingue indio del primero con las capacidades de codigo y razonamiento del segundo.

El modelo se distribuye en formato BF16 con pesos safetensors y declara soporte para once idiomas: ingles, hindi, bengali, tamil, telugu, marathi, gujarati, kannada, malayo, punjabi y odia, incluyendo tanto escritura nativa como texto romanizado. Su propuesta principal es un modo de razonamiento hibrido (etiquetas think) que permite alternar entre respuestas directas y cadenas de razonamiento paso a paso mediante la plantilla de chat integrada.

Es relevante por su combinacion poco habitual de tamano medio (24B), licencia Apache 2.0 permisiva y cobertura amplia de lenguas indicas, un nicho donde la mayoria de modelos abiertos de codigo y razonamiento tienen un soporte limitado o inexistente. El modelo registra 198 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion todavia muy incipiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mistral (transformer decoder-only) |
| Parametros totales | 23.572.403.200 (23,6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 nativo; 4-bit y 8-bit mediante bitsandbytes, vLLM o conversiones GGUF |
| Idiomas soportados | en, hi, bn, ta, te, mr, gu, kn, ml, pa, or (escritura nativa y romanizada) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer decoder-only de la familia Mistral, con 23.572.403.200 parametros en precision BF16. No se trata de una arquitectura MoE: todos los parametros estan activos en cada pasada de inferencia. El modelo base declarado es sarvamai/sarvam-m, con mistralai/Devstral-Small-2507 como segundo modelo de referencia en los metadatos del Hub, lo que sugiere un proceso de ajuste o mezcla que hereda el soporte multilingue indico de sarvam-m y las capacidades de codigo y agentes de Devstral-Small.

No se ha publicado informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones tecnicas concretas como decodificacion especulativa o atencion lineal. La unica innovacion documentada es el soporte de razonamiento hibrido mediante plantilla de chat: el modelo puede operar en modo "think" (razonamiento paso a paso, con temperatura recomendada de 0,5) o en modo "non-think" (respuesta directa, con temperatura recomendada de 0,2). Tampoco se especifica la longitud de contexto soportada.

## Capacidades

- Generacion de texto general en ingles y en diez lenguas indicas, incluyendo escritura nativa (devanagari, bengali, tamil, telugu, gujarati, kannada, malayo, gurmukhi, odia) y texto romanizado.
- Razonamiento hibrido: modo de razonamiento paso a paso con etiquetas think y modo de respuesta directa, seleccionables a traves de la plantilla de chat.
- Generacion de codigo y resolucion de problemas matematicos, heredados del ajuste sobre Devstral-Small-2507.
- Seguimiento de instrucciones conversacional y formato multi-turno mediante plantilla de chat.
- Capacidad multilingue con cambio de idioma dentro de una misma conversacion.
- No se documenta soporte explicito de tool calling, function calling, uso de agentes, vision, audio ni otras modalidades.

## Casos de uso

- Atencion al cliente en lenguas indicas: el modelo puede gestionar conversaciones multi-turno en hindi, tamil, telugu o bengali con la misma plantilla de chat que en ingles, lo que permite desplegar un unico asistente para varios mercados del subcontinente sin modelos separados por idioma.
- Generacion de codigo con explicaciones en idioma local: gracias a la herencia de Devstral-Small-2507, puede escribir funciones y documentarlas o comentarlas en hindi o marathi, util para equipos de desarrollo con documentacion bilingue.
- Traduccion y adaptacion de contenido entre ingles y lenguas indicas: su soporte de escritura nativa y romanizada permite normalizar texto mixto (por ejemplo, hindi escrito en alfabeto latino) y producir la version en escritura nativa.
- Tutoria educativa con razonamiento visible: el modo think permite mostrar el paso a paso en problemas de matematicas o ciencias, util en plataformas de aprendizaje que necesitan explicaciones verificables, con temperatura de 0,5 para el modo razonamiento.
- Procesamiento de formularios y texto administrativo en India: clasificacion, resumen y extraccion de informacion de documentos en varias lenguas indicas con un unico modelo de 24B desplegable en una GPU de 80 GB en BF16 o en 16-28 GB con cuantizacion.
- Chatbot de bajo coste en produccion: con cuantizacion de 4 bits cabe en una GPU consumer de 24 GB, lo que permite servir respuestas directas (modo non-think, temperatura 0,2) con latencia baja para consultas simples.
- Generacion aumentada por recuperacion (RAG) multilingue: puede integrarse como generador en un pipeline RAG que recupere fragmentos en distintos idiomas y redacte la respuesta en el idioma del usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona "strong performance" en programacion, seguimiento de instrucciones y matematicas, pero no aporta cifras de MMLU, HumanEval, GSM8K ni de evaluaciones en lenguas indicas.

## Requisitos de hardware

- VRAM en BF16: aproximadamente 48 GB o mas (el repositorio ocupa 47,2 GB), segun indica la propia model card.
- VRAM con cuantizacion 4-bit u 8-bit: entre 16 GB y 28 GB usando bitsandbytes, vLLM o conversiones a GGUF.
- GPU recomendadas en BF16: NVIDIA A6000, A100 80GB o configuraciones multi-GPU.
- GPU consumer: con cuantizacion 4-bit cabe en tarjetas de 24 GB como la RTX 4090 o la RTX 3090; en BF16 no cabe en ninguna GPU consumer actual.
- Opciones de despliegue: transformers (ejemplo oficial con device_map="auto"), text-generation-inference (el modelo esta etiquetado como endpoints_compatible), vLLM y conversiones GGUF para llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas indicos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dvi-Indic-24B | 23,6B | no disponible | 10 lenguas indicas + en | Apache 2.0 | Hugging Face |
| sarvamai/sarvam-m | no disponible en la informacion | no disponible | si (modelo base) | no disponible en la informacion | Hugging Face |
| mistralai/Devstral-Small-2507 | no disponible en la informacion | no disponible | no orientado a indico | no disponible en la informacion | Hugging Face |

La comparativa se limita a los dos modelos base declarados, ya que la informacion proporcionada no incluye datos de contexto, rendimiento ni licencia de esos modelos. No se dispone de cifras de benchmarks que permitan comparar el rendimiento de Dvi-Indic-24B frente a alternativas.

## Limitaciones y advertencias

- Riesgo de alucinacion: la propia model card advierte de que puede generar informacion inexacta y recomienda verificar las salidas en usos criticos, legales, medicos o financieros.
- Sesgos conocidos: no se documentan sesgos especificos, pero al estar ajustado sobre datos multilingues indicos y de codigo, el equilibrio de calidad entre los once idiomas declarados no esta verificado.
- Longitud de contexto no especificada: no hay dato publicado, lo que impide planificar despliegues que dependan de ventanas largas.
- Ausencia de benchmarks: no existen cifras publicadas que respalden las afirmaciones de rendimiento en codigo, matematicas o lenguas indicas.
- Adopcion muy baja: 198 descargas y 0 likes; no hay evidencia de uso en produccion ni de validacion por terceros.
- Gobernanza del proyecto: la model card indica que el desarrollador tiene 11 anos en 2026 y que la cuenta esta gestionada y supervisada por su madre; esto plantea dudas razonables sobre el mantenimiento a largo plazo, la trazabilidad del entrenamiento y el soporte.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, pero no incluye garantias ni soporte.
- No se documenta soporte de tool calling ni de agentes, por lo que no es adecuado para pipelines que requieran function calling nativo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Clobax-Creator/Dvi-Indic-24B
- Perfil del autor: https://huggingface.co/Clobax-Creator
- Modelo base sarvam-m: https://huggingface.co/sarvamai/sarvam-m
- Modelo base Devstral-Small-2507: https://huggingface.co/Mistralai/Devstral-small-2507
