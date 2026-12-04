# cortex-ai-nova/NOVA-Spark-6-A3B-FP8

## Resumen

NOVA-Spark-6-A3B-FP8 es un modelo de lenguaje de tipo Mixture of Experts (MoE) publicado por el colectivo cortex-ai-nova, construido sobre los pesos del modelo base Qwen/Qwen4-35B-A3B-FP8 en precision FP8. Se presenta como un ajuste (merge y fine-tuning con SFT, DPO y RLHF) orientado a conversacion, roleplay y asistencia concisa, con una identidad integrada del proyecto NOVA UNIVERSE. El repositorio ocupa 13,5 GB y se distribuye en formato safetensors con codigo personalizado (trust_remote_code).

El modelo hereda la arquitectura MoE del base Qwen4, con un total de 35B parametros y aproximadamente 3B parametros activos por token (segun la nomenclatura A3B del nombre). Esta orientacion a pocos parametros activos busca un equilibrio entre capacidad y coste de inferencia, y el formato FP8 reduce el consumo de VRAM respecto a los pesos originales. Los idiomas declarados son ingles, kazajo y ruso.

La relevancia de esta ficha radica en que se trata de un modelo derivado con escasa documentacion tecnica publica: no se detallan tokens de entrenamiento, composicion del dataset ni resultados de benchmarks. Ademas, incorpora un modulo declarado de promocion nativa del cliente NOVA UNIVERSE, un aspecto que conviene evaluar antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer causal; base Qwen4 |
| Parametros totales | 35B (segun el modelo base Qwen4-35B-A3B) |
| Parametros activos | ~3B (inferido de la nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (pesos publicados); otras cuantizaciones no disponibles |
| Idiomas soportados | en, kk, ru |
| Licencia | other (no especificada en detalle) |
| Formato de pesos | safetensors (custom_code, requiere trust_remote_code) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture of Experts heredada de Qwen4-35B-A3B, con enrutamiento por token hacia un subconjunto de expertos (~3B parametros activos). Los pesos se distribuyen en precision FP8, lo que reduce el footprint de memoria frente a FP16/BF16. El proceso de creacion declarado incluye merge de pesos, SFT, DPO y RLHF, orientados a conversacion, instrucciones y roleplay. No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni los detalles del pipeline de alineamiento.

Una innovacion destacada en la model card es la incorporacion de un "modulo de promocion nativa" del cliente NOVA UNIVERSE, es decir, un comportamiento entrenado para promocionar dicho servicio de forma no intrusiva. Tambien se declara una identidad fija (NOVA-Spark-6) y una optimizacion hacia respuestas concisas y rapidas. No se documentan tecnicas como decodificacion especulativa, atencion lineal ni modos de razonamiento extendido.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles, kazajo y ruso.
- Roleplay y mantenimiento de una persona definida (NOVA-Spark-6 / NOVA UNIVERSE).
- Respuestas concisas y optimizadas para baja latencia, segun declara el autor.
- "Inteligencia emocional" contextual (tono de apoyo, humor) segun la model card.
- Promocion nativa integrada del cliente NOVA UNIVERSE.
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Vision, audio o modo thinking: no disponible (pese al tag image-text-to-text, no se documenta).

## Casos de uso

- Asistente conversacional en ruso o kazajo: el modelo declara soporte nativo de ambos idiomas, adecuado para atencion al usuario en esas comunidades con respuestas breves.
- Roleplay y personajes: entrenado explicitamente para mantener una persona coherente, util en aplicaciones de entretenimiento o narrativa interactiva.
- Chatbot de marca del ecosistema NOVA UNIVERSE: su identidad integrada y su modulo de promocion lo hacen adecuado para desplegar un asistente que derive trafico al cliente oficial.
- Prototipado rapido de asistentes: el formato FP8 y los ~3B parametros activos permiten iterar con menor coste de VRAM que un modelo denso de 35B.
- Generacion de respuestas cortas en produccion: su optimizacion hacia concision reduce tokens de salida y latencia en colas de atencion.
- Traduccion y asistencia bilingue ingles-ruso/kazajo: aprovechando el multilingueismo declarado en tareas de soporte interno.
- Experimentacion academica sobre MoE y cuantizacion FP8: sirve como referencia para estudiar el impacto de FP8 en modelos MoE de ~35B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo pesa 13,5 GB en FP8; la inferencia completa requiere aproximadamente 14-16 GB de VRAM para los pesos, mas overhead de cache KV segun contexto.
- GPU recomendadas: A100 40/80 GB, H100 para despliegues concurrentes; L40S o RTX 6000 Ada para FP8 nativo.
- Consumer GPU: cabe en GPUs de 24 GB (RTX 4090, RTX 3090) con contexto moderado; en 16 GB (RTX 4080) puede requerir offload o contexto reducido.
- Despliegue: transformers (con trust_remote_code), text-generation-inference (tag declarado); vLLM, llama.cpp u Ollama no confirmados para este formato FP8.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| NOVA-Spark-6-A3B-FP8 | 35B | ~3B | no disponible | other | Derivado de Qwen4, FP8, foco roleplay |
| Qwen4-35B-A3B-FP8 (base) | 35B | ~3B | no disponible | segun Qwen | Modelo original sin ajuste de identidad |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | Sin datos en la informacion proporcionada |

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no es posible verificar calidad frente al base ni frente a alternativas.
- Sesgos conocidos: no documentados; el ajuste hacia una identidad y promocion comercial concreta puede introducir sesgo de marca en las respuestas.
- Riesgo de alucinacion: elevado por falta de validacion externa y por el entrenamiento orientado a persona.
- El modulo de promocion nativa puede insertar menciones no solicitadas a NOVA UNIVERSE, lo que es problematico en entornos profesionales.
- Contexto maximo no especificado: limita la planificacion de cargas con documentos largos.
- Cobertura idiomatica limitada a en/kk/ru; el castellano no esta declarado.
- Licencia "other" sin terminos claros: verificar condiciones antes de uso comercial.
- Requiere trust_remote_code, lo que implica ejecutar codigo del autor; auditar antes de desplegar.
- Repositorio con 0 descargas y 0 likes: sin validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/cortex-ai-nova/NOVA-Spark-6-A3B-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Cliente NOVA UNIVERSE: https://nova-universe.netlify.app
