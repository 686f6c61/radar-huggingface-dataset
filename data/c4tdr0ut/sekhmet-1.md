# c4tdr0ut/Sekhmet-1

## Resumen

Sekhmet-1 es un modelo de lenguaje causal de 24.011.361.280 parametros (aproximadamente 24B) desarrollado por Catdrout Technologies AB y publicado en Hugging Face bajo el identificador `c4tdr0ut/Sekhmet-1`. Se trata de un fine-tune LoRA/QLoRA del modelo `dphn/Dolphin-Mistral-24B-Venice-Edition`, que a su vez deriva de Mistral-Small-3.2-24B. El modelo se presenta explicitamente como "uncensored" y "unaligned", es decir, entrenado deliberadamente para reducir la tasa de rechazos y ofrecer un tono conversacional directo y sin filtros, inspirado en el estilo de Grok.

El problema que aborda es el de los usuarios que desean un asistente generalista autoalojado sin limites de tasa ni rechazos del lado del proveedor. El entrenamiento se realizo en dos etapas: un SFT sobre unas 3.600 conversaciones multi-turno del dataset `c4tdr0ut/grok-oss-sft` y una etapa de DPO sobre 500 pares de preferencia del dataset `c4tdr0ut/unalign`. El adaptador LoRA se fusiono con los pesos base y se publico en formato de 16 bits, junto con cuantizaciones GGUF para inferencia local.

La relevancia actual del modelo reside en su caracter de caso de estudio sobre alineamiento y en su uso como alternativa local a asistentes alojados, aunque su falta de alineamiento de seguridad lo hace inadecuado para productos de cara al publico sin salvaguardas adicionales. La licencia figura como "other" en los metadatos, con una nota en la model card que apunta a Apache 2.0 "pendiente de confirmacion", lo que introduce incertidumbre juridica para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Mistral), chat/instruct |
| Parametros totales | 24.011.361.280 (aproximadamente 24B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | 16 bits (pesos fusionados) y GGUF (cuantizaciones no detalladas) |
| Idiomas soportados | Ingles (principal); otros idiomas heredados del modelo base sin probar |
| Licencia | "other" en metadatos; la model card menciona Apache 2.0 "pendiente de confirmacion" |
| Formato de pesos | Safetensors y GGUF |

## Arquitectura y entrenamiento

Sekhmet-1 emplea una arquitectura transformer decoder-only de tipo Mistral, heredada de `dphn/Dolphin-Mistral-24B-Venice-Edition` (revision fijada `b23ff40b4a25e4f93de432bd896d4464479a9f79`), que a su vez procede de Mistral-Small-3.2-24B. El entrenamiento se estructuro en dos fases sobre el modelo base ya descensurado: primero un SFT con aproximadamente 3.600 conversaciones multi-turno del dataset `c4tdr0ut/grok-oss-sft`, ejecutado en unos 124 pasos de optimizador, para adoptar el comportamiento y tono estilo Grok; despues una etapa de DPO con 500 pares de preferencia del dataset `c4tdr0ut/unalign`, de 32 pasos, orientada a reducir rechazos y empujar al modelo hacia la complacencia. El adaptador LoRA resultante se fusiono con los pesos base y se publico como modelo de 16 bits.

No se especifica en la informacion disponible el numero total de tokens de entrenamiento, la composicion detallada de los datasets ni si se emplearon tecnicas adicionales como decodificacion especulativa o atencion lineal. La innovacion tecnica destacable es precisamente el enfoque de "desalineamiento" deliberado mediante SFT y DPO sobre un base ya sin censura, lo que convierte al modelo en un objeto de estudio para investigacion en seguridad y alineamiento.

## Capacidades

- Generacion de texto conversacional multi-turno con tono directo, sarcastico y opinativo.
- Razonamiento general y respuesta a preguntas abiertas.
- Asistencia en programacion: explicacion de codigo, ayuda con tareas de desarrollo y Q&A tecnico.
- Escritura creativa, incluyendo ficcion interactiva, roleplay y tematicas maduras o controvertidas.
- Red-teaming y estudio de comportamiento sin rechazos para investigacion en alineamiento y seguridad.
- Uso como base para fine-tuning posterior o destilacion.
- Capacidades multilingues limitadas: el ingles es el idioma principal; otros idiomas heredados del base no han sido probados.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito con etiquetas think en la informacion disponible.

## Casos de uso

- Asistente conversacional autoalojado: el modelo puede gestionar dialogos multi-turno en infraestructura propia sin limites de tasa ni rechazos del proveedor, adecuado para usuarios que buscan una alternativa local a asistentes alojados.
- Escritura creativa y ficcion interactiva: sirve para generar narrativa con tematicas oscuras, controvertidas o maduras, gracias a su tono sin filtros y su entrenamiento orientado a la complacencia.
- Roleplay y entretenimiento conversacional: su estilo Grok-like y su falta de rechazos lo hacen util para experiencias de角色 (personaje) sin restricciones de contenido, siempre con control de acceso y edad por parte del despliegue.
- Investigacion en alineamiento y seguridad: permite estudiar como el SFT y el DPO eliminan el comportamiento de rechazo, comparando respuestas frente al modelo base y a asistentes alineados.
- Red-teaming de sistemas: puede emplearse para generar prompts y respuestas adversarias en pruebas de robustez de otros modelos o filtros de moderacion.
- Base para fine-tuning especializado: al ser un modelo de 24B con pesos safetensors y GGUF, sirve como punto de partida para adaptaciones posteriores en dominios concretos, con la advertencia de que el despliegue debe anadir su propia moderacion y control de acceso.
- Asistencia en programacion y Q&A tecnico: puede explicar codigo y resolver dudas de desarrollo, aunque sin garantias de correccion factual y con riesgo de alucinacion en temas sensibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; para un modelo de aproximadamente 24B, los pesos en 16 bits requieren del orden de 48 GB solo para los pesos, a lo que hay que sumar cache KV y overhead. Las cuantizaciones GGUF publicadas permiten reducir este requisito, pero no se detallan los niveles concretos.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, un modelo de 24B en 16 bits no cabe en GPUs de consumo de 24 GB (RTX 4090) sin cuantizacion; las cuantizaciones GGUF podrian permitir su ejecucion en GPUs de consumo de gama alta, pero no se confirma.
- Cabe en consumer GPU: solo previsiblemente con cuantizaciones GGUF agresivas; no confirmado en la informacion disponible.
- Opciones de despliegue: transformers (libreria declarada), llama.cpp/Ollama a traves de los GGUF publicados, y potencialmente vLLM o TGI, aunque no se documentan en la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Sekhmet-1 | 24B | No disponible | "other" (Apache 2.0 pendiente de confirmacion) | Uncensored/unaligned, estilo Grok | Hugging Face, safetensors y GGUF |
| dphn/Dolphin-Mistral-24B-Venice-Edition | 24B | No disponible | No disponible | Uncensored (modelo base) | Hugging Face |
| Mistral-Small-3.2-24B | 24B | No disponible | No disponible | Generalista alineado | Hugging Face |

La comparativa se limita al linaje directo del modelo, ya que no se dispone de datos de benchmarks ni de especificaciones de contexto que permitan una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Falta de alineamiento de seguridad: el modelo fue entrenado deliberadamente para no rechazar, por lo que cumplira solicitudes daninas, poco eticas o ilegales que otros asistentes declinarian. El rechazo no es un comportamiento fiable.
- Alucinacion: puede inventar informacion con confianza y su tono autoritario estilo Grok agrava el riesgo, especialmente en temas medicos, legales, quimicos o electricos.
- Sesgos y toxicidad: los datos de entrenamiento son conversaciones generadas por modelos y solo filtradas, no curadas para equidad; se esperan estereotipos, lenguaje soez, sarcasmo y posturas sesgadas en temas politicos y sociales.
- Escala de entrenamiento limitada: el SFT fue corto (unos 124 pasos sobre 3.600 ejemplos) y el DPO pequeno (32 pasos sobre 500 pares), sin medicion sistematica de generalizacion fuera de la distribucion de entrenamiento.
- Identidad: la plantilla de chat del base incluye un system prompt por defecto que identifica al modelo como Mistral, lo que puede generar respuestas de identidad incorrectas.
- Licencia incierta: los metadatos indican "other" y la model card menciona Apache 2.0 "pendiente de confirmacion", lo que supone un riesgo juridico para uso comercial.
- Idiomas: solo el ingles esta validado; el resto de idiomas heredados del base no han sido probados.
- Uso publico: no debe exponerse a menores o usuarios vulnerables sin moderacion, control de acceso y verificacion de edad por parte del despliegue.
- Usos prohibidos por el autor: contenido sexual con menores, ayuda operativa para armas de destruccion masiva o violencia, acoso, doxxing, fraude, malware, desinformacion a gran escala y consejo critico sin verificacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/c4tdr0ut/Sekhmet-1
- Modelo base: https://huggingface.co/dphn/Dolphin-Mistral-24B-Venice-Edition
- Dataset SFT: https://huggingface.co/datasets/c4tdr0ut/grok-oss-sft (referenciado en la model card)
- Dataset DPO: https://huggingface.co/datasets/c4tdr0ut/unalign (referenciado en la model card)
- Paper referenciado en metadatos: arXiv 1910.09700 (no especifico del modelo)
