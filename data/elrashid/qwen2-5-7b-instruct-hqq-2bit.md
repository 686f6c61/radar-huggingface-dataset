# elrashid/Qwen2.5-7B-Instruct-HQQ-2bit

## Resumen

Qwen2.5-7B-Instruct-HQQ-2bit es una versión cuantizada a 2 bits del modelo Qwen2.5-7B-Instruct de Alibaba Cloud, publicada por el usuario elrashid en Hugging Face. El modelo base es un LLM instruct de 7 mil millones de parámetros basado en la familia Qwen2.5, y esta cuantización se ha realizado mediante la biblioteca HQQ (Half-Quadratic Quantization), versión 0.2.8.post1, con group size 64 y aritmética en bfloat16. El resultado es un repo de unos 4,2 GB que permite ejecutar un modelo de esta categoría en hardware mucho más modesto del que requeriría la versión en precisión completa.

Este tipo de cuantización extrema (2 bits) es relevante para desarrolladores que necesitan desplegar modelos de 7B en GPUs de consumo o incluso en CPUs, sacrificando cierta calidad de generación a cambio de una reducción drástica de memoria. La model card indica que los pesos cuantizados son una copia guardada del modelo cuantizado en memoria a partir del original, garantizando reproducibilidad: los mismos pesos pueden regenerarse desde el modelo fuente con la misma herramienta y configuración. Al heredar la licencia Apache 2.0 del modelo base, puede usarse comercialmente sin restricciones.

Nota importante: la fecha de creación del repo (diciembre de 2026) y las versiones de las dependencias indicadas (torch 2.13.0, transformers 5.20.2) sugieren un lanzamiento muy reciente, por lo que conviene verificar la compatibilidad con versiones estables actuales de las bibliotecas antes de desplegarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (familia Qwen2.5) |
| Parametros totales | 7 mil millones (aproximadamente, heredado del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (el modelo base Qwen2.5-7B-Instruct soporta 32768 tokens, con extension hasta 131072 mediante YaRN) |
| Tipos de cuantizacion | HQQ 2 bits, group size 64, aritmética en bfloat16 |
| Idiomas soportados | no disponible en la model card (el modelo base soporta más de 29 idiomas, incluido castellano) |
| Licencia | Apache 2.0 |
| Formato de pesos | HQQ (cuantización en memoria, copia guardada de pesos cuantizados) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-7B-Instruct: un transformer decoder estándar de la familia Qwen2.5 de Alibaba, entrenado por sus autores con un extenso corpus multilingüe y refinado mediante técnicas de alineación para tareas instruct. Los datos concretos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) no se detallan en la model card de esta cuantización, por lo que no se especifican aquí; deben consultarse en la documentación del modelo base Qwen/Qwen2.5-7B-Instruct.

La innovación de esta ficha no está en la arquitectura del modelo sino en el proceso de cuantización: se emplea HQQ (Half-Quadratic Quantization) versión 0.2.8.post1 con group size 64, una técnica que cuantiza los pesos a 2 bits minimizando el error de reconstrucción. Un detalle técnico relevante es que HQQ originalmente cuantiza el modelo en memoria en cada carga; en este caso, el autor ha guardado una copia de los pesos ya cuantizados para evitar ese paso repetido, de modo que los mismos pesos pueden regenerarse de forma determinista desde el modelo fuente con la misma herramienta y configuración. La aritmética durante el proceso se realiza en bfloat16.

## Capacidades

Al ser una cuantización del modelo instruct sin cambios en las capacidades base, hereda (con posible degradación por la compresión extrema a 2 bits):

- Generación de texto conversacional multi-turno siguiendo instrucciones.
- Razonamiento general y resolución de problemas.
- Generación y comprensión de código.
- Resolución de problemas matemáticos.
- Capacidades multilingües heredadas del modelo base (más de 29 idiomas, incluido castellano), aunque no confirmadas para esta versión cuantizada.
- Soporte de tool calling / function calling heredado del modelo base Qwen2.5-7B-Instruct, no verificado específicamente en esta cuantización.
- No incluye capacidades nativas de visión, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Prototipado en GPUs de consumo: la cuantización a 2 bits reduce el footprint a unos 4,2 GB, lo que permite cargar el modelo en GPUs con 6-8 GB de VRAM para experimentación local sin hardware de servidor.
- Despliegue en portátiles y equipos sin GPU dedicada: el tamaño reducido hace viable la inferencia en CPU, útil para demos y pruebas de concepto de asistentes locales.
- Chatbots locales y privados: para aplicaciones donde los datos no pueden salir del dispositivo (salud, legal, empresas con políticas de privacidad estrictas), ejecutando el modelo íntegramente en local.
- Integración en aplicaciones con restricciones de memoria: servicios donde varias instancias del modelo deben coexistir en una misma GPU, aprovechando que cada instancia ocupa solo unos 4 GB frente a los ~15 GB de la versión en fp16.
- Pruebas de calidad de cuantización extrema: útil como banco de pruebas para investigadores que evalúan hasta qué punto HQQ a 2 bits degrada las capacidades de razonamiento y generación frente a versiones a 4 u 8 bits.
- Agentes simples con tool calling: si la degradación por cuantización lo permite, puede usarse para pipelines con llamadas a funciones, aunque conviene validar el comportamiento del tool calling tras la cuantización extrema antes de usarlo en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye evaluaciones comparativas (MMLU, GSM8K, HumanEval ni otras) entre esta versión a 2 bits y el modelo base, por lo que no es posible cuantificar la degradación por cuantización sin pruebas propias.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,2 GB solo de pesos (tamaño del repo), más overhead de activaciones y KV cache; en la práctica, una GPU con 6 GB de VRAM debería ser suficiente para contextos moderados.
- GPUs recomendadas: cualquier GPU de consumo con 6-8 GB de VRAM (por ejemplo, RTX 3060, RTX 4060) para inferencia local; no se requieren A100 ni H100 dado el tamaño reducido.
- Consumer GPUs: sí, cabe holgadamente en GPUs de gama media y alta de consumo; incluso en GPUs de gama baja de 6 GB.
- CPU: viable en teoría dado el tamaño, aunque HQQ está orientado principalmente a inferencia en GPU; el rendimiento en CPU no está documentado.
- Opciones de despliegue: HQQ se integra con transformers y torch; el despliegue nativo vía vLLM, llama.cpp, Ollama o TGI no está documentado para este formato HQQ específico, por lo que conviene verificar la compatibilidad con la versión de HQQ 0.2.8.post1 y transformers 5.20.2 indicadas en la model card.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Tamano aprox. | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct-HQQ-2bit (este) | 7B | HQQ 2 bits | 4,2 GB | Apache 2.0 | Calidad posiblemente degradada; formato HQQ |
| Qwen/Qwen2.5-7B-Instruct (base) | 7B | bf16/fp16 | ~15 GB | Apache 2.0 | Referencia de calidad máxima; requiere más VRAM |
| Qwen2.5-7B-Instruct-GPTQ-Int4 / AWQ | 7B | 4 bits | ~5 GB | Apache 2.0 | Mejor equilibrio calidad/tamaño habitualmente; más compatible con vLLM |

En general, las cuantizaciones a 4 bits (GPTQ, AWQ) de modelos 7B son la opción más habitual para despliegues con VRAM limitada, ofreciendo mejor calidad percibida que 2 bits con un tamaño相似 (~5 GB). Esta versión a 2 bits tiene sentido solo cuando el límite de memoria es más estricto o se necesitan múltiples instancias por GPU.

## Limitaciones y advertencias

- Degradación por cuantización extrema: cuantizar a 2 bits provoca normalmente pérdidas notables de calidad en razonamiento, código y matemáticas frente al modelo base; no hay benchmarks publicados que cuantifiquen esta pérdida, por lo que es imprescindible evaluarlo con casos de uso propios antes de producción.
- Riesgo de alucinación: heredado del modelo base y probablemente agravado por la cuantización agresiva; no usar como fuente de hechos sin verificación.
- Sesgos: el modelo base puede reproducir sesgos presentes en sus datos de entrenamiento; esta cuantización no los corrige.
- Formato HQQ poco común: menos soporte ecosistémico que GGUF o GPTQ; la compatibilidad con vLLM, llama.cpp u Ollama no está garantizada y las dependencias indicadas (torch 2.13.0, transformers 5.20.2) son muy recientes.
- Descargas: el repo registra 0 descargas y 0 likes, lo que indica que apenas ha sido probado por la comunidad; no hay retroalimentación externa sobre su calidad.
- Licencia: Apache 2.0, sin restricciones para uso comercial, heredada del modelo base.
- Contexto y idiomas: la model card no confirma la ventana de contexto efectiva ni el soporte multilingüe tras la cuantización; verificar con el modelo base.

## Enlaces

- Modelo cuantizado: https://huggingface.co/elrashid/Qwen2.5-7B-Instruct-HQQ-2bit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Biblioteca HQQ: https://github.com/mobiusml/hqq
