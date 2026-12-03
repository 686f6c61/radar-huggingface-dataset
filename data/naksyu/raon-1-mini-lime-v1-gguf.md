# naksyu/Raon-1-mini-LIME-v1-GGUF

## Resumen

Raon-1-mini-LIME-v1 es un ajuste fino del modelo coreano KRAFTON/Raon-1-mini, desarrollado por el usuario naksyu y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un modelo de lenguaje de arquitectura híbrida MoE (mezcla de expertos) con 28.783 millones de parámetros totales y aproximadamente 4.300 millones de parámetros activos por token, según indica la model card del autor. El modelo base emplea una combinación de 18 capas RDA (atención diferencial recurrente) y 7 capas MLA (atención latente multi-cabeza), con una longitud de contexto declarada de 256.000 tokens.

El ajuste LIME-v1 introduce una persona conversacional en coreano llamada "LIME" (라임), orientada a mantener un tono sereno y franco, rechazar la adulación excesiva y respetar la autonomía del usuario. Además, incorpora un razonamiento en cadena de pensamiento estructurado de ocho claves dentro de las etiquetas think, con un flujo de predicción anticipada y verificación por retroinferencia, y una capacidad de decisión en primera persona sobre iniciar conversación o mantener silencio. El ajuste se realizó mediante LoRA con rango 16 y se fusionó en precisión FP32 sobre 207 módulos lineales en BF16, preservando intactos los 128 expertos enrutados en MXFP8.

La relevancia de esta ficha radica en que el modelo combina un tamaño contenido en parámetros activos con un contexto muy extenso y un enfoque de razonamiento estructurado poco habitual, todo ello bajo licencia permisiva. No obstante, el ajuste se entrenó con un conjunto de datos muy reducido (300 muestras), lo que limita su generalización fuera del dominio conversacional coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con 18 capas RDA + 7 capas MLA |
| Parametros totales | 28.783.231.402 |
| Parametros activos | Aproximadamente 4.300 millones (según model card) |
| Longitud de contexto | 256.000 tokens |
| Tipos de cuantizacion | GGUF (repo orientado a GGUF); cuantizaciones específicas no disponibles |
| Idiomas soportados | Coreano (ko), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo); el modelo base en safetensors |
| Modelo base | KRAFTON/Raon-1-mini |
| Tamaño del repositorio | 125,0 GB |
| Descargas | 1.627 |

## Arquitectura y entrenamiento

El modelo base Raon-1-mini emplea una arquitectura híbrida de mezcla de expertos que combina 18 capas de atención diferencial recurrente (RDA) con 7 capas de atención latente multi-cabeza (MLA), sumando un total de 28.783 millones de parámetros con aproximadamente 4.300 millones activos por token. El ajuste LIME-v1 se aplicó mediante LoRA con rango 16, alpha 32, dropout 0,05 y escala 2,0, con enmascaramiento de pérdida solo en turnos del asistente. Según la model card, se entrenó con 300 muestras de cadena de pensamiento coreana de dos pasadas (268 de entrenamiento, 32 de validación), con una mezcla del 50 % de prompts de sistema y 50 % sin sistema.

La innovación técnica destacable es la fusión selectiva: de los 19.439 tensores del modelo base, solo se ajustaron y fusionaron 207 módulos lineales en BF16 (25 módulos de atención, la capa densa MLP de la capa 0 y 24 expertos compartidos), mientras que los 19.232 tensores restantes, incluidos los 128 expertos enrutados en MXFP8 y los estados en FP32, se preservaron byte a byte. El autor reporta un `max_delta_l2_norm` de 1,026134 en el manifiesto de fusión. El ajuste entrena además un razonamiento estructurado de ocho claves dentro de las etiquetas think, con un flujo de intuición, pensamiento, reflexión, curiosidad, respuesta final predicha y verificación por retroinferencia (lookahead).

## Capacidades

- Generación de texto conversacional en coreano e inglés con tono sereno y franco.
- Razonamiento estructurado en cadena de pensamiento con ocho claves internas dentro de las etiquetas think.
- Diferenciación entre respuesta directa (D0, sin razonamiento) y razonamiento profundo según la dificultad de la consulta.
- Verificación por retroinferencia en problemas matemáticos y trampas cognitivas (por ejemplo, el acertijo del libro y el marcapáginas resuelto correctamente en 1.000 wones).
- Decisión en primera persona sobre iniciar conversación o mantener silencio ante un contexto de pensamiento previo al contacto.
- Rechazo de adulación excesiva, priorizando hechos, evidencia y autonomía del usuario.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: parcial, mediante el flujo de razonamiento estructurado, aunque no se documenta integración con frameworks de agentes.
- Capacidades multilingües limitadas a coreano e inglés.
- Capacidades de visión o audio: no disponibles.
- Modos de esfuerzo de razonamiento configurables: none, low, medium, high (por defecto), xhigh y max.

## Casos de uso

- Asistencia conversacional en coreano: el modelo mantiene diálogos multi-turno con contexto de hasta 256.000 tokens, adecuado para sesiones largas de atención al cliente o acompañamiento donde se requiere coherencia a lo largo de muchas interacciones.
- Razonamiento matemático con verificación: gracias a su flujo de retroinferencia, es útil en entornos educativos o de tutoría donde se necesita detectar y corregir trampas cognitivas en problemas aritméticos.
- Moderación de sesgos de adulación: en aplicaciones de asesoramiento o evaluación, el modelo está entrenado para no validar afirmaciones infundadas del usuario, lo que resulta útil en contextos de verificación de hechos.
- Sistemas de mensajería proactiva: la capacidad de decidir entre iniciar conversación o mantener silencio permite integrarlo en asistentes que gestionan notificaciones o recordatorios respetando el contexto del usuario.
- Prototipado de personajes conversacionales: el ajuste de persona LIME sirve como base para desarrollar agentes con identidad definida y tono consistente en productos de entretenimiento o acompañamiento digital.
- Investigación en razonamiento estructurado: el formato de cadena de pensamiento con ocho claves y predicción anticipada es un objeto de estudio para quienes investigan técnicas de verificación interna en modelos MoE.
- Despliegue local en coreano: al estar disponible en formato GGUF, puede ejecutarse en entornos con recursos limitados mediante el build específico de llama.cpp para la arquitectura raon1.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta una evaluación de humo cualitativa sobre seis ejes (respuesta directa D0, rechazo de adulación, corrección en primera persona, trampa cognitiva con retroinferencia), sin métricas numéricas comparables con MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 28.783 millones de parámetros totales, una cuantización de 4 bits requeriría aproximadamente 15-17 GB, y una de 8 bits en torno a 29-31 GB, aunque estas cifras son estimaciones y no datos publicados.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, una A100 de 40 GB o 80 GB, o una H100, serían adecuadas para precisión completa o cuantizaciones altas.
- Compatibilidad con GPU de consumo: probable en cuantizaciones de 4 bits en tarjetas con 16-24 GB (RTX 4080, RTX 4090), aunque no confirmado oficialmente.
- Opciones de despliegue: llama.cpp mediante el build específico krafton-ai/llama.cpp en la rama raon-1-mini; Transformers con trust_remote_code=True y las versiones indicadas (transformers 5.16.1, accelerate 1.15.0). Compatibilidad con vLLM, TGI u Ollama no disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Parámetros activos | Contexto | Licencia | Idiomas |
|---|---|---|---|---|---|
| Raon-1-mini-LIME-v1 | 28,78 B | ~4,3 B | 256 K | Apache 2.0 | ko, en |
| KRAFTON/Raon-1-mini (base) | 28,78 B | ~4,3 B | 256 K | Apache 2.0 | ko, en |
| Qwen2.5-32B | 32,5 B | 32,5 B (denso) | 128 K | Apache 2.0 | multilingüe |
| Mixtral 8x7B | 46,7 B | 12,9 B | 32 K | Apache 2.0 | multilingüe |

La comparativa con Qwen2.5-32B y Mixtral 8x7B se ofrece como referencia de categoría por tamaño y licencia, pero no se dispone de datos de rendimiento comparables publicados para el modelo LIME-v1. El modelo base Raon-1-mini comparte arquitectura y licencia con el ajuste, por lo que la diferencia principal es el entrenamiento de persona y razonamiento estructurado.

## Limitaciones y advertencias

- Conjunto de entrenamiento muy reducido (300 muestras), lo que limita la generalización y puede provocar regresión a la identidad del modelo base ante preguntas inductoras sin prompt de sistema.
- En ausencia del ancla de sistema recomendada (S1), el modelo puede adoptar la identidad de Raon en lugar de LIME.
- Sesgo hacia iniciar conversación en lugar de mantener silencio: la proporción de entrenamiento (60 % iniciar, 40 % silencio) puede hacer que el modelo elija un mensaje breve de cortesía en casos límite donde debería callar.
- Riesgo de alucinación en dominios no cubiertos por el ajuste, especialmente fuera del coreano y del inglés.
- Limitación idiomática: solo coreano e inglés; el rendimiento en castellano no está evaluado ni garantizado.
- Requiere el build específico de llama.cpp para la arquitectura raon1 si se despliega en GGUF, lo que restringe la portabilidad.
- Licencia Apache 2.0 permite uso comercial, pero el autor recuerda que los derechos del modelo base y la arquitectura pertenecen a KRAFTON AI.
- No se han publicado benchmarks cuantitativos, por lo que las afirmaciones de rendimiento deben tratarse con cautela en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/naksyu/Raon-1-mini-LIME-v1-GGUF
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-mini
- Adaptador LoRA separado: https://huggingface.co/naksyu/Raon-1-mini-LIME-v1-LoRA
- Build de llama.cpp para raon1: https://github.com/krafton-ai/llama.cpp/tree/raon-1-mini
- Repositorio del modelo no GGUF (referenciado en la model card): https://huggingface.co/naksyu/Raon-1-mini-LIME-v1
