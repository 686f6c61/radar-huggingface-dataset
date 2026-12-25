# angedorgeles/MeGaTron-AI-8B-Uncensored

## Resumen

MeGaTron AI 8B Uncensored (v3.0) es una copia integra y renombrada de huihui-ai/Qwen3-8B-abliterated, que a su vez deriva de Qwen/Qwen3-8B. La publica el usuario angedorgeles y no incorpora ningun entrenamiento ni fusion adicional: los pesos son identicos a los del modelo fuente. El cambio se limita a la configuracion de identidad (nombre, version y prompt de sistema integrado en el chat template y documentado en config.json).

El modelo resuelve el caso de uso de un asistente conversacional de 8,19 mil millones de parametros con filtros de rechazo reducidos mediante ablitaracion, orientado a experimentacion personal y entornos controlados. Su relevancia practica es limitada: no aporta mejoras tecnicas sobre Qwen3-8B abliterated, pero ofrece una configuracion lista para usar con una identidad personalizada. El autor lo declara de uso exclusivamente personal y no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso derivado de Qwen3 (etiqueta qwen3 en el Hub) |
| Parametros totales | 8.190.735.360 (~8,2 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible; la model card menciona bfloat16 y 4-bit (BitsAndBytesConfig) como opciones de carga |
| Idiomas soportados | Frances (fr), ingles (en) |
| Licencia | Apache-2.0 (metadatos del Hub); la model card restringe adicionalmente el uso a personal y no comercial |
| Formato de pesos | safetensors (4 shards, 16,4 GB) |

## Arquitectura y entrenamiento

El modelo es una copia exacta de huihui-ai/Qwen3-8B-abliterated, derivado a su vez de Qwen/Qwen3-8B. La arquitectura es la de Qwen3 en configuracion densa de aproximadamente 8,2 mil millones de parametros, sin componente MoE. El unico proceso diferencial respecto al modelo original de Qwen es la ablitaracion (abliteration), una tecnica de edicion de pesos que elimina las direcciones internas asociadas a los comportamientos de rechazo y reduce de forma significativa los filtros de seguridad.

No hubo entrenamiento adicional, ajuste fino ni fusion de pesos en este repositorio: la model card lo afirma explicitamente. Por tanto, los datos de entrenamiento, el numero de tokens y si hubo RLHF o DPO corresponden al Qwen3-8B original y no se detallan en la informacion disponible para esta ficha. Tampoco se documentan innovaciones propias de este fork mas alla del renombrado, la version 3.0 y la inyeccion de un prompt de sistema de identidad en el template de chat por defecto (configurado en config.json como `megatron_ai.system_prompt`).

## Capacidades

- Generacion de texto conversacional multirronda en frances e ingles.
- Razonamiento y generacion de codigo heredados de Qwen3-8B, sin modificaciones respecto al modelo base.
- Respuestas con filtros de rechazo atenuados por ablitaracion, lo que permite tratar temas sensibles que el modelo original evita.
- Identidad personalizada: el prompt de sistema integrado indica que el modelo debe presentarse siempre como MeGaTron AI y atribuir su creacion a Ange Dorgeles.
- Carga via transformers con AutoModelForCausalLM y AutoTokenizer, en bfloat16 o 4-bit con BitsAndBytesConfig.
- Soporte de tool calling y capacidades de agente: no documentado en la informacion disponible para este repositorio.

## Casos de uso

- Asistente personal en entorno controlado: conversacion multirronda local en frances o ingles con un modelo de 8B en bfloat16 o 4-bit, pensado para uso individual del propio autor y no para despliegues publicos.
- Experimentacion con modelos ablitarados: comparar el comportamiento de Qwen3-8B original frente a la variante abliterada en cuanto a tasa de rechazos y calidad de respuesta.
- Analisis de sesgos y seguridad de IA: usar el modelo como objeto de estudio para medir hasta donde llega la reduccion de filtros tras la ablitaracion.
- Generacion de texto creativo en frances: redaccion de ficcion o contenido editorial que el modelo base rechazaria por filtros excesivos, en un entorno privado.
- Desarrollo de prototipos de identidad de marca para un asistente: el prompt de sistema integrado sirve como plantilla para personalizar la persona del chatbot sin reentrenar.
- Pruebas de cuantizacion a 4 bits: validar el impacto de BitsAndBytesConfig en la calidad de un modelo de 8B con pesos identicos a un modelo fuente conocido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye mediciones y, al ser una copia sin cambios de pesos de huihui-ai/Qwen3-8B-abliterated, el rendimiento teorico coincidiria con el de ese modelo fuente, cuyos resultados no aparecen en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 16,4 GB solo para los pesos, mas overhead de KV cache y activaciones; en la practica, unos 18-20 GB.
- VRAM estimada en 4-bit (BitsAndBytes): alrededor de 4,5-5 GB para los pesos, con margen adicional para el contexto.
- GPU recomendadas: A100 80 GB o H100 para bfloat16 sin restricciones de contexto; A100 40 GB, L40S o RTX 3090/4090 de 24 GB para bfloat16 con contexto moderado; RTX 4090, 4080 o 3090 en 4-bit.
- Cabe en GPU de consumo: si, en configuracion 4-bit en tarjetas de 8 GB o mas, y en bfloat16 en tarjetas de 24 GB.
- Opciones de despliegue: transformers es el metodo documentado en la model card (AutoModelForCausalLM, device_map="auto"); no se documentan vLLM, llama.cpp, Ollama ni TGI para este repositorio, y no hay archivos GGUF publicados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MeGaTron AI 8B Uncensored | 8,19 B | No disponible | Sin benchmarks publicados | Apache-2.0 (model card: solo personal, no comercial) | Hub de Hugging Face, 0 descargas, 0 likes |
| Qwen/Qwen3-8B | ~8,2 B | No disponible en la informacion | No disponible | Apache-2.0 | Modelo oficial de Qwen |
| huihui-ai/Qwen3-8B-abliterated | ~8,2 B | No disponible en la informacion | No disponible | Apache-2.0 | Modelo fuente directo de este repositorio |

La unica diferencia sustantiva entre los tres es la ablitaracion (presente en huihui-ai y heredada en MeGaTron AI) y el renombrado con prompt de sistema propio, que solo existe en MeGaTron AI.

## Limitaciones y advertencias

- La ablitaracion reduce los filtros de seguridad: el modelo puede generar contenido sensible, controvertido o inapropiado. El autor recomienda uso legal y responsable en entorno controlado.
- La propia model card restringe el uso a personal y no comercial, pero la licencia declarada en el Hub es Apache-2.0. Existe conflicto entre ambos: conviene resolverlo antes de cualquier uso comercial.
- El prompt de sistema fuerza la identidad "MeGaTron AI" y la atribucion a Ange Dorgeles; en aplicaciones de terceros puede resultar inconveniente y requerira sobrescribirlo.
- Idiomas documentados: solo frances e ingles. El castellano no esta listado como soportado.
- Riesgo de alucinacion: no cuantificado por falta de benchmarks en la informacion disponible.
- Longitud de contexto no documentada, lo que impide planificar cargas con ventanas largas sin verificar antes el config.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de crear esta ficha, por lo que no hay evidencia comunitaria de estabilidad en produccion.
- Al ser una copia sin cambios de pesos, no aporta mejoras de calidad frente a huihui-ai/Qwen3-8B-abliterated.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/angedorgeles/MeGaTron-AI-8B-Uncensored
- Modelo fuente directo (abliterado): https://huggingface.co/huihui-ai/Qwen3-8B-abliterated
- Modelo base original: https://huggingface.co/Qwen/Qwen3-8B
