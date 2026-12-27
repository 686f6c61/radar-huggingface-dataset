# invincibleambuj/llama-3.2-3b-legal-india-qlora-v2

## Resumen
`invincibleambuj/llama-3.2-3b-legal-india-qlora-v2` es un adaptador LoRA entrenado con QLoRA sobre `unsloth/Llama-3.2-3B-Instruct`, desarrollado por Ambuj Kumar Tripathi, especializado en consultas legales de la India (IPC, CrPC y Constitución de la India). Cubre los idiomas inglés y hindi y se distribuye como adaptador PEFT en safetensors.

Resuelve un nicho muy concreto: dar respuestas sobre secciones legales indias con el formato de pregunta y respuesta del dominio legal. Se presentó como experimento de coste cero (2x Tesla T4 en Kaggle) para validar el flujo QLoRA → GGUF de principio a fin. La versión 1.0 supone un ajuste de 1.820 pasos (una época completa) sobre 14.543 pares QA, con una pérdida que convergió de 4,18 a 0,695.

La relevancia es limitada pero honesta: el autor advierte que el conjunto es reducido y que el modelo puede alucinar números de sección y errores factuales, por lo que no debe emplearse en asesoramiento legal real ni en procedimientos judiciales. Su interés práctico está en usarlo como base de experimentación con RAG y en sistemas legales con verificación humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Llama 3.2), adaptador LoRA sobre `unsloth/Llama-3.2-3B-Instruct` |
| Parametros totales | 3,24 B (base); 24,3 M adicionales entrenables en el adaptador (0,75 %) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la ficha; el ejemplo de uso fija `max_seq_length=2048` |
| Tipos de cuantizacion | 4 bits (QLoRA); el autor referencia una variante GGUF para CPU |
| Idiomas soportados | Inglés (`en`) y hindi (`hi`) |
| Licencia | llama3.2 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); variante GGUF publicada por separado |

## Arquitectura y entrenamiento
La arquitectura subyacente es la de Llama 3.2 3B Instruct, un transformer decoder-only con 3,24 B de parámetros. El repositorio no incluye los pesos completos del modelo base, sino un adaptador LoRA de rango 16, lo que representa 24,3 M de parámetros entrenables (0,75 % del total). La cuantización a 4 bits (QLoRA) es la técnica que permite entrenar en 2x Tesla T4 con memoria limitada.

El entrenamiento duró 1.820 pasos, una época completa sobre un dataset de 14.543 pares de pregunta y respuesta sobre criminal law indio (IPC, CrPC) y Constitución. La pérdida final fue de 0,695 tras converger desde 4,18. No se documenta la composición detallada del dataset ni si hubo fases de alineamiento (RLHF/DPO); la model card sí menciona que los datos provienen de recursos públicos de aprendizaje legal y de un dataset de Kaggle usado con fines no comerciales. Tampoco se detalla la strategia de enmascarado del prompt ni la tokenización del adaptador.

## Capacidades
- Generación de texto en inglés y hindi orientada a consultas legales indias (IPC, CrPC, Constitución).
- Comprender el formato de pregunta jurídica del dominio y responder dentro de un esquema asistente-sanitario típico de Llama 3.
- Mantenimiento de conversaciones multi-turno con plantilla de chat de Llama 3 (cabeceras `start_header_id`).
- Inferencia en 4 bits y carga como adaptador PEFT, integrable en el ecosistema Unsloth/PEFT.
- Tamaño compacto (3B) que permite ejecutarlo junto con un LLM local más grande o en un servidor modesto.
- No se documentan capacidades de visión, audio, tool calling, agentes ni razonamiento multi-paso.

## Casos de uso
- Asistente educativo de consulta legal india: como sistema de demostración para estudiantes de derecho que preguntan por secciones del IPC o CrPC y reciben un borrador de explicación antes de verificar en el BOE criminal indio o en el texto oficial del IPC.
- Etiquetado y pre-segmentación en pipelines de documentos legales: clasificar y extraer preguntas frecuentes sobre secciones particulares antes de un revisión humana, aprovechando el dominio acotado.
- Evaluación de la viabilidad del flujo QLoRA → GGUF en GPUs gratuitas: su demostrador natural es una prueba de concepto para validar un procedimiento reproducible de entrenamiento y cuantización con coste cero.
- Chatbot de soporte interno para despachos con RAG: usar el adaptador como generador de respuestas ancladas en documentos retrievados, con citas verificables y un umbral de confianza para derivar a un abogado humano.
- Prototipado de corpus de QA jurídico indio: generar pares de pregunta-respuesta sintéticos para ampliar el dataset y luego filtrar con un juez LLM más grande.
- Módulo de respuesta en aplicaciones de información legal abierta: integrarlo detrás de una interfaz web o de una CLI local con GGUF, with un aviso visible de que el contenido es educativo y no asesoramiento legal.
- Uso como baseline en investigación sobre fine-tuning de bajo rango: un experimento de referencia de 3B con QLoRA en un dominio muy restringido.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

La única métrica de entrenamiento reportada es la pérdida: 4,18 → 0,695 en 1.820 pasos. No hay resultados de MMLU, HumanEval, GSM8K, ni de evaluaciones legales indias (por ejemplo, Indian Legal Bench o LAWSUIT). El autor declara además que la pérdida del entrenamiento no es una métrica fiable de calidad legal y que el modelo puede alucinar números de sección.

## Requisitos de hardware
- Inferencia: el adaptador propiamente representa 24,3 M de parámetros; los pesos base de Llama 3.2 3B en 4 bits ocupan aproximadamente 2 a 2,5 GB de VRAM, más el KV cache (dependiente de la longitud de contexto, `max_seq_length=2048` en el ejemplo).
- En GPU consumidoras cabe: RTX 3060 (12 GB), RTX 4060 Ti (16 GB) y RTX 4090 (24 GB) con holgura; también una Tesla T4 (16 GB) como la usada en entrenamiento.
- En FP16 el peso base ronda los 6,5 GB, por lo que una RTX 4090 o una A100 40 GB permiten mayor contexto y throughput.
- Opciones de despliegue: `unsloth.FastLanguageModel` (ejemplo de la ficha), PEFT/Hugging Face Transformers; el autor publica además una versión GGUF (`Ambuj-Tripathi-Indian-Legal-Llama-3B-GGUF`) para CPU con llama.cpp u Ollama, y menciona LM Studio como runtime local.
- vLLM y TGI no se documentan en la ficha; serían viables si se fusiona el adaptador o se usa el mecanismo LoRA de vLLM, pero no hay datos.
- Latencia y throughput estimados: no disponibles. No se reportan mediciones de tokens/s ni de tiempo de得 primera token.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `invincibleambuj/llama-3.2-3b-legal-india-qlora-v2` | 3,24 B base + LoRA 24,3 M | No disponible (ejemplo a 2048) | llama3.2 | Hugging Face, adaptador PEFT | Especializado en derecho indio; experimento 1.0 |
| `unsloth/Llama-3.2-3B-Instruct` | 3,24 B | 128 k según modelo base | llama3.2 | Hugging Face | Modelo base generalista; sin especialización legal |
| `invincibleambuj/llama-3.2-1b-legal-india-qlora` | 1 B | No disponible | llama3.2 | Hugging Face, adaptador PEFT | Variante 1B del mismo autor |
| `invincibleambuj/llama-3.1-8b-legal-india-qlora-v2` | 8 B | No disponible | llama3.1 | Hugging Face, adaptador PEFT | Variante 8B del mismo autor |

No hay evaluación cuantitativa comparable entre estas variantes en la información disponible. En términos estructurales, la versión 3B equilibra coste de despliegue y calidad respecto a la 1B, mientras que la 8B exige más VRAM y el modelo base carece de especialización en derecho indio.

## Limitaciones y advertencias
- Sesgos: no se documentan evaluaciones de sesgo. El corpus legal indio puede reflejar sesgos de sus fuentes y del idioma predominante en inglés frente a hindi.
- Alucinación: el autor advierte explícitamente de posibles errores factuales y de alucinaciones en números de sección; el texto recomienda verificar siempre en fuentes oficiales.
- Calidad de entrenamiento: 14.543 pares QA es un conjunto pequeño para un dominio legal; el propio autor indica que un sistema de producción necesitaría del orden de lakhs (cientos de miles) de ejemplos.
- Idioma y contexto: solo inglés y hindi; no se documenta cobertura de otros idiomas de la India. La longitud de contexto no se especifica en la ficha.
- Licencia: licencia `llama3.2`, sujeta a la licencia comunitaria de Llama 3.2; el autor restringe además el uso a fines educativos, de investigación y de desarrollo de habilidades, y lo declara no comercial.
- Uso legal: no debe usarse como asesoramiento legal ni en procedimientos, cumplimiento normativo o decisiones reales. El autor rechaza explícitamente afirmaciones de terceros que lo presentan como sustituto de un abogado.
- Atribución: la model card advierte de que el modelo puede mencionar nombres de creadores incorrectos procedentes de datos heredados y pide tratarlos como artefactos; la atribución correcta es Ambuj Kumar Tripathi.
- Artefactos en GGUF: en runtime locales puede emitir tokens especiales o formatos crudos; recomienda usar un system prompt estricto y temperatura baja.
- Producción: es una versión 1.0 experimental validada sobre GPUs gratuitas; no hay benchmarks, no hay evaluación de robustez y no está preparado para tráfico real sin supervisión humana.

## Enlaces
- Hugging Face (modelo): https://huggingface.co/invincibleambuj/llama-3.2-3b-legal-india-qlora-v2
- Variante GGUF 3B: https://huggingface.co/invincibleambuj/Ambuj-Tripathi-Indian-Legal-Llama-3B-GGUF
- Variante 8B: https://huggingface.co/invincibleambuj/llama-3.1-8b-legal-india-qlora-v2
- Variante 1B: https://huggingface.co/invincibleambuj/llama-3.2-1b-legal-india-qlora
- Perfil del autor en Hugging Face: https://huggingface.co/invincibleambuj
- Repositorio GitHub del autor: https://github.com/Ambuj123-lab
- Portfolio del autor: https://ambuj-ai-portfolio.vercel.app
- Proyecto Indian Legal AI Expert: https://indian-legal-ai-expert.onrender.com
- Proyecto Agentic Financial Intelligence Parser: https://agentic-rag-financial-parser.onrender.com
- Repositorio Unsloth: https://github.com/unslothai/unsloth
