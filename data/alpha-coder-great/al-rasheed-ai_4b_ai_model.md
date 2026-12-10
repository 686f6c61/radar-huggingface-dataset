# alpha-coder-great/Al-Rasheed-Ai_4b_ai_model

## Resumen
Al-Rasheed-AI es un modelo de lenguaje afinado y distribuido en formato GGUF por el desarrollador independiente alpha-coder-great, bajo el identificador Al-Rasheed-Ai_4b_ai_model. Segun la model card, el modelo parte de la arquitectura Llama 3 y esta especializado como asistente de conocimiento islamico, con enfasis en referencias coranicas, Sunnah y asistencia general. El proyecto se presenta como sucesor del proyecto QuranGuide y esta orientado a su uso en una aplicacion Android offline para estudiantes musulmanes con conectividad limitada.

El modelo se distribuye con un system prompt predefinido que fija su identidad, reglas anti-alucinacion y un tono respetuoso hacia las distintas escuelas de pensamiento islamico. El repositorio ocupa 2,7 GB y contiene pesos cuantizados en Q4_K_M, lo que sugiere un modelo de aproximadamente 4 mil millones de parametros (el nombre del repositorio indica "4b"), aunque este dato no se confirma de forma explicita en la informacion disponible.

La relevancia actual del modelo es limitada fuera de su nicho: se trata de un proyecto comunitario sin benchmarks publicados, sin licencia declarada y con escasa documentacion tecnica. Resulta interesante como ejemplo de ajuste fino orientado a un dominio religioso concreto y de despliegue en dispositivos de gama baja mediante cuantizacion de 4 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama 3 (segun la model card) |
| Parametros totales | no disponible (el nombre del repositorio sugiere ~4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8192 tokens (configurado en el system prompt como num_ctx) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible (la model card esta en ingles; el publico objetivo incluye usuarios de Pakistan) |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
La model card indica que el modelo esta construido sobre la arquitectura Llama 3, si bien no se especifica la variante exacta ni el checkpoint base. Se desconoce el numero de tokens de entrenamiento, la composicion del dataset de ajuste fino y si se emplearon tecnicas de RLHF o DPO. El unico artefacto documentado es el archivo al-rasheed-ai-Q4_K_M.gguf, cuantizado en 4 bits con el esquema K-quant M, lo que reduce el peso a aproximadamente 2,7 GB en disco.

El modelo incorpora un system prompt embebido que define su identidad (Al-Rasheed-AI, "The Islamic Companion"), reglas estrictas contra la fabricacion de versiculos, hadices o dictamenes, y una temperatura recomendada de 0,3 para consultas religiosas. Tambien aparece una segunda configuracion asociada al archivo quran-guide Q4_K_M.gguf con temperatura 0,7, lo que sugiere dos variantes de comportamiento o una herencia del proyecto anterior. No se documenta ninguna innovacion arquitectonica adicional como atencion lineal o decodificacion especulativa.

## Capacidades
- Generacion de texto y respuesta conversacional multi-turno en ingles (idioma principal de la model card).
- Asistencia en conocimiento islamico: referencias coranicas, Sunnah y explicaciones de practicas religiosas, con instrucciones explicitas para no inventar versiculos ni grados de autenticidad de hadices.
- Asistencia general en preguntas academicas, cientificas, matematicas y de programacion, segun el system prompt.
- Reglas anti-alucinacion integradas en el prompt: reconocer incertidumbre y recomendar consultar a estudiosos cualificados.
- Capacidad de mantener una identidad consistente y explicar su historial de desarrollo (evolucion desde QuranGuide).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso
- Aplicacion Android offline de consulta islamica: el modelo Q4_K_M de 2,7 GB cabe en la memoria de un telefono moderno y permite responder sin conexion, que es el objetivo declarado del proyecto.
- Asistente de estudio para estudiantes de madrasa: puede explicar conceptos basicos y citar referencias coranicas, con la advertencia de verificar siempre las fuentes.
- Chatbot de atencion en mezquitas o centros comunitarios: responde preguntas frecuentes sobre practicas religiosas con un tono respetuoso y derivando las cuestiones complejas a scholars.
- Herramienta educativa multilingue para comunidades de Pakistan: el proyecto declara un enfoque global y local, aunque el soporte real de idiomas no esta documentado.
- Prototipo de investigacion sobre ajuste fino en dominios religiosos: sirve como caso de estudio de como un modelo pequeno con un system prompt robusto puede reducir alucinaciones en un area sensible.
- Asistente general de bolsillo: al conservar capacidades de programacion y matematicas, puede usarse como chatbot ligero en entornos con recursos limitados.
- Base para experimentos de cuantizacion y despliegue en llama.cpp u Ollama en hardware de consumo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 3-4 GB con cuantizacion Q4_K_M (archivo de 2,7 GB mas overhead de contexto).
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 4090); tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna de 6 GB o superior; tambien en telefonos de gama media-alta mediante llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF. No se documenta soporte para vLLM o TGI (requeririan pesos sin cuantizar).
- Latencia y throughput: no disponibles. Con 4B parametros en Q4_K_M sobre CPU moderna se puede esperar una generacion usable para chat, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Al-Rasheed-AI 4B | ~4B (no confirmado) | 8192 | no disponible | GGUF Q4_K_M | Afinado para conocimiento islamico, sin benchmarks |
| Llama 3.2 3B Instruct | 3B | 128k | Llama 3.2 Community License | safetensors, GGUF | Modelo base probable, con benchmarks publicos y licencia clara |
| Qwen2.5 3B Instruct | 3B | 32k | Apache 2.0 | safetensors, GGUF | Alternativa generalista con licencia permisiva y buen rendimiento en codigo y matematicas |
| Gemma 2 2B | 2B | 8k | Gemma Terms of Use | safetensors, GGUF | Opcion ligera de Google para despliegue en dispositivo |

La comparativa es orientativa: al no existir benchmarks del modelo, no es posible afirmar que supere o iguale a estas alternativas en tareas generales. Su ventaja diferencial es el ajuste especifico al dominio islamico y el system prompt integrado.

## Limitaciones y advertencias
- Ausencia total de benchmarks: no hay evidencia publica de calidad, y el ajuste fino sin evaluacion puede degradar capacidades generales del modelo base.
- Riesgo de alucinacion en materia religiosa: aunque el system prompt lo prohibe, un modelo de ~4B puede fabricar versiculos o atribuciones; la propia model card recomienda verificar y consultar a scholars.
- Licencia no declarada: no se puede asumir uso comercial permitido; ademas, si deriva de Llama 3, heredaria las restricciones de la Llama Community License.
- Idiomas no documentados: no hay confirmacion de soporte de urdu, arabe o espanol; el prompt esta en ingles.
- Documentacion deficiente: la model card mezcla dos variantes (Al-Rasheed y QuranGuide), contiene errores de formato y no especifica el checkpoint base exacto ni el proceso de entrenamiento.
- Sesgos potenciales: al estar afinado con un enfoque religioso concreto, puede mostrar sesgos hacia determinadas interpretaciones, pese a la instruccion de respetar escuelas de pensamiento.
- Contexto limitado a 8192 tokens, suficiente para chat pero insuficiente para documentos largos.
- No apto como sustituto de dictamenes religiosos cualificados, tal como advierte el propio autor.

## Enlaces
- Hugging Face: https://huggingface.co/alpha-coder-great/Al-Rasheed-Ai_4b_ai_model
- Web del proyecto: https://mkaramrashid2012-code.github.io/Al-Rasheed-AI/
- Contacto del autor: mkaramrashid2012@gmail.com
