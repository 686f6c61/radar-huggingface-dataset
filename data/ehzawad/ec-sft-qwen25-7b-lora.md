# ehzawad/ec-SFT-qwen25-7b-lora

## Resumen

El modelo `ehzawad/ec-SFT-qwen25-7b-lora` es un adaptador LoRA de tipo PEFT desarrollado por el usuario ehzawad sobre la base de `Qwen/Qwen2.5-7B-Instruct`. Su propósito es especializar al modelo base en la resolución de consultas procedimentales relacionadas con la Comisión Electoral (EC) y el Documento Nacional de Identidad (NID) de Bangladés, en bengalí y en banglish (bengalí romanizado). No se trata de un modelo completo, sino de un repositorio de solo adaptador que debe combinarse con los pesos del modelo base Qwen2.5-7B-Instruct para funcionar.

El adaptador está pensado para asistencia ciudadana: corrección de datos del NID, registro de nuevos votantes, tarjetas perdidas o reemitidas, transferencia de área de votación y explicaciones estables de procedimientos electorales. El autor recomienda explícitamente combinarlo con recuperación sobre fuentes oficiales (services.nidw.gov.bd, ecs.gov.bd, línea de ayuda 105) y advierte que sus respuestas no deben considerarse autoritativas para hechos sujetos a cambios temporales.

La relevancia de este modelo radica en su enfoque vertical: en lugar de competir en capacidades generales, se centra en un dominio administrativo concreto y en un par de idiomas poco cubiertos por los modelos generalistas. Su licencia MIT y su formato de adaptador ligero (0,6 GB) facilitan su integración en prototipos y despliegues de bajo coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (PEFT) |
| Parametros totales | 7B en el modelo base; adaptador LoRA de tamaño no especificado (repo de 0,6 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | No disponible; el adaptador se distribuye en safetensors y el ejemplo de uso emplea bf16 |
| Idiomas soportados | Bengalí (bn) y banglish; inglés (en) como idioma secundario |
| Licencia | MIT |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); requiere el modelo base Qwen2.5-7B-Instruct |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen2.5-7B-Instruct, un transformer decoder-only de 7 mil millones de parámetros. El repositorio contiene únicamente los pesos LoRA en formato safetensors, junto con `adapter_config.json`, `system_prompt.txt`, `tokenizer.json` y `tokenizer_config.json`. El ejemplo de la model card indica que la inferencia se realiza en bf16 sobre GPU (L4 o A100), lo que sugiere que el adaptador se entrenó y evalúa en precisión completa sin cuantización.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. El nombre del repositorio (`ec-SFT`) sugiere un ajuste supervisado (SFT) sobre el modelo base, pero no se detalla la metodología. Tampoco se documentan innovaciones técnicas adicionales más allá del propio ajuste LoRA.

## Capacidades

- Generación de texto conversacional en bengalí y banglish sobre procedimientos de la Comisión Electoral y el NID.
- Respuesta a consultas multi-turno mediante un bucle de chat interactivo con streaming token a token, tal como se describe en el ejemplo de Colab.
- Explicaciones de procedimientos estables: corrección de NID, registro de votantes, reemisión de tarjetas, transferencia de área de votación y misiones en el extranjero.
- Soporte de plantilla de chat (`chat_template`) y prompt de sistema propio incluido en el repositorio.
- Capacidad de integración con recuperación (RAG) sobre fuentes oficiales, según la recomendación del autor.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistencia ciudadana sobre corrección de NID: el adaptador puede guiar al usuario paso a paso en el proceso de corrección de datos, usando el prompt de sistema incluido y el contexto de conversación multi-turno.
- Registro de nuevos votantes: responde preguntas frecuentes sobre requisitos y pasos del registro, en bengalí o banglish, adecuado para ciudadanos con distintos niveles de alfabetización digital.
- Reemisión de tarjetas perdidas: explica el procedimiento de solicitud de duplicado y los documentos necesarios, con la advertencia de que las tasas y plazos deben verificarse mediante recuperación.
- Transferencia de área de votación: orienta sobre el proceso de cambio de circunscripción, un trámite con terminología administrativa específica que el ajuste LoRA cubre.
- Consultas sobre misiones en el extranjero: responde preguntas sobre procedimientos electorales para votantes en el exterior, un caso de uso acotado que el autor menciona explícitamente.
- Prototipado de asistentes administrativos con RAG: al ser un adaptador ligero (0,6 GB) sobre un modelo de 7B, permite montar un pipeline de recuperación sobre `services.nidw.gov.bd` y `ecs.gov.bd` con coste de despliegue reducido.
- Investigación sobre ajuste LoRA en dominios administrativos de bajos recursos: sirve como caso de estudio de especialización vertical en bengalí y banglish con licencia MIT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 7B en bf16 requiere aproximadamente 14-16 GB de VRAM; el adaptador añade una cantidad marginal (repo de 0,6 GB).
- GPU recomendadas: L4 o A100 según la model card; una RTX 4090 (24 GB) debería ser suficiente para bf16.
- El autor advierte que una T4 es demasiado ajustada para 7B en bf16.
- Cabe en GPU de consumo con 24 GB o más (RTX 3090, RTX 4090); en GPUs de 16 GB requeriría cuantización del modelo base, no documentada en el repositorio.
- Opciones de despliegue: transformers + peft (ejemplo oficial en Colab), con `attn_implementation="sdpa"` y `device_map={"": 0}`. No se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| ec-SFT-qwen25-7b-lora (este) | 7B (base) + LoRA | No disponible | bn, en | MIT | Safetensors (adaptador PEFT) |
| Qwen/Qwen2.5-7B-Instruct | 7B | No disponible en la información | Multilingüe (incluye en, zh, etc.) | No disponible en la información | Safetensors |
| Alternativas específicas para bengalí | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre modelos comparables de la misma categoría (asistentes administrativos en bengalí/banglish) en la documentación proporcionada.

## Limitaciones y advertencias

- El adaptador no incluye los pesos del modelo base; sin Qwen2.5-7B-Instruct no es funcional.
- No debe usarse para hechos sujetos a cambios temporales (titulares de cargos, censos de votantes, calendarios electorales, plazos, tasas vigentes) sin recuperación sobre fuentes oficiales.
- Fuera de alcance: servicios cívicos ajenos a EC/NID (pasaporte, impuestos, sanidad, banca), persuasión política, apoyo a partidos o candidatos, y decisiones de identidad sobre personas reales.
- Riesgo de alucinación en procedimientos y cifras si se usa sin RAG; el propio autor recomienda emparejarlo con recuperación.
- Cobertura lingüística limitada a bengalí y banglish; el inglés se lista pero no se detalla su calidad.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.
- El ejemplo de Colab requiere desinstalar torchvision, bitsandbytes y torchao para evitar conflictos de extensiones CUDA, lo que indica fragilidad en el entorno de despliegue.
- Licencia MIT permite uso comercial, pero la ausencia de benchmarks y de documentación de entrenamiento limita la confianza para producción sin evaluación propia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ehzawad/ec-SFT-qwen25-7b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- DOI asociado: doi:10.57967/hf/11230
- Fuentes oficiales recomendadas por el autor: https://services.nidw.gov.bd, https://ecs.gov.bd (línea de ayuda 105)
