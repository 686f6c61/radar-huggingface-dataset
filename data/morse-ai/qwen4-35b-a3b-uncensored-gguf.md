# Morse-AI/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Morse-AI/Qwen4-35B-A3B-Uncensored-GGUF es una cuantizacion en formato GGUF de un modelo derivado del Qwen4-35B-A3B de Alibaba, publicada por el usuario Morse-AI. Se trata de una version "abliterated" o "uncensored": se han eliminado o atenuado los mecanismos de rechazo y alineacion del modelo original, de modo que responde a peticiones que el modelo base tenderia a declinar. El resultado conserva la arquitectura MoE (mixture of experts) del original, con un total de 55.518.065.792 parametros segun los safetensors del modelo base, y esta pensado para ejecucion local mediante llama.cpp y herramientas compatibles.

La relevancia de esta ficha es doble. Por un lado, documenta un caso tipico de derivado no oficial: el autor no es el desarrollador original ni mantiene relacion formal con Alibaba, y el modelo se distribuye bajo licencia Apache 2.0 heredada del base. Por otro, el acceso esta restringido (gated) en Hugging Face, lo que exige aceptar condiciones antes de descargar. El pipeline declarado es image-text-to-text, lo que sugiere capacidades multimodales heredadas del modelo base, aunque la informacion disponible no detalla su alcance.

El modelo acumula 2.270 descargas y ningun "like" en el momento de la consulta, con creacion el 4 de diciembre de 2026 y ultima actualizacion el 7 de diciembre de 2026. El repositorio ocupa 59,4 GB, coherente con una publicacion GGUF de un modelo de este tamano en varias cuantizaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) transformer, derivada de Qwen4-35B-A3B |
| Parametros totales | 55.518.065.792 (segun safetensors del modelo base) |
| Parametros activos | no disponible (el nombre sugiere 3B activos, sin confirmacion oficial) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (variantes concretas no detalladas en la informacion disponible) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria gguf) |

## Arquitectura y entrenamiento

La informacion disponible no incluye detalles sobre el entrenamiento del modelo base Qwen4-35B-A3B ni sobre el proceso de "abliteration" aplicado por Morse-AI. Por la nomenclatura y el tag `moe`, se trata de un transformer con mezcla de expertos; el sufijo A3B sugiere del orden de 3.000 millones de parametros activos por token, aunque este dato no aparece confirmado en la informacion proporcionada. El total real de parametros reportado en safetensors es de 55.518.065.792, superior al que sugiere el nombre comercial, lo que conviene tener en cuenta al planificar el despliegue.

El proceso de abliteration consiste habitualmente en identificar y neutralizar las direcciones de activacion asociadas al rechazo, sin reentrenamiento completo. La informacion disponible no documenta la metodologia concreta, el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO adicional. Tampoco se detalla si el modelo conserva el modo de razonamiento (thinking) del base.

## Capacidades

- Generacion de texto conversacional y razonamiento, segun los tags `conversational` y `reasoning`.
- Soporte declarado de tool calling y function calling (`tool-calling`, `function-calling`).
- Orientado a flujos agenticos (`agentic`), con capacidad de razonamiento multi-paso segun los tags.
- Pipeline image-text-to-text: se declara entrada de imagen y texto, aunque no se detalla la profundidad de las capacidades de vision.
- Comportamiento "uncensored"/"abliterated": responde a peticiones que el modelo base rechazaria.
- Uso en red-teaming y evaluacion de seguridad, segun el tag `red-teaming`.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Compatibilidad con endpoints (`endpoints_compatible`) y ejecucion local via llama.cpp.

## Casos de uso

- Red-teaming y evaluacion de seguridad: el modelo sirve como contraparte para probar filtros y clasificadores de moderacion, ya que su naturaleza abliterated permite generar respuestas que un modelo alineado bloquearia, facilitando la construccion de conjuntos de prueba adversarios.
- Investigacion sobre alineacion y abliteration: permite estudiar empiricamente que capacidades se degradan y cuales se preservan al eliminar los mecanismos de rechazo, comparando respuestas contra el Qwen4-35B-A3B original.
- Despliegue local en estaciones de trabajo: al estar en GGUF, se puede ejecutar con llama.cpp u Ollama en hardware de gama alta, sin depender de APIs externas, lo que resulta util para entornos con requisitos de privacidad.
- Generacion de codigo y automatizacion de tareas: los tags de tool calling y agentic sugieren su uso en pipelines que requieren invocar funciones externas, aunque la ausencia de benchmarks publicados obliga a validar el rendimiento antes de produccion.
- Prototipado de asistentes conversacionales sin restricciones tematicas: util en entornos de escritura creativa o simulacion donde el equipo necesita explorar respuestas sin los sesgos de rechazo del modelo base.
- Experimentacion multimodal: el pipeline image-text-to-text permite probar flujos de descripcion de imagenes o VQA en local, siempre que se verifique la calidad real de la componente visual, no documentada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con 55.518 millones de parametros, una cuantizacion Q4_K_M ronda los 30-35 GB; Q5_K_M en torno a 38-40 GB; Q8_0 cerca de 58-60 GB. Las cifras exactas dependen de las variantes incluidas en el repo, no detalladas.
- GPU recomendadas: A100 80 GB o H100 para cuantizaciones altas y contexto largo; RTX 4090 (24 GB) solo admite cuantizaciones bajas con offloading parcial a RAM.
- Cabe en GPU de consumo: parcialmente. Una RTX 4090 o RTX 3090 puede ejecutar cuantizaciones Q2/Q3 con descarga de capas a memoria del sistema, a costa de latencia.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF. vLLM y TGI no son la via natural para GGUF, aunque existen soportes parciales.
- Latencia y throughput: no disponibles. Al ser MoE con pocos parametros activos por token, el throughput por token puede ser superior al de un denso del mismo tamano total, pero la memoria requerida sigue siendo la del total.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Morse-AI/Qwen4-35B-A3B-Uncensored-GGUF | 55.518.065.792 | no disponible | Apache 2.0 | GGUF | Derivado abliterated, acceso gated |
| Qwen/Qwen4-35B-A3B (base) | 55.518.065.792 | no disponible | Apache 2.0 | safetensors y otros | Modelo original alineado |
| Alternativas abliterated de la familia Qwen | no disponible | no disponible | Apache 2.0 | GGUF, safetensors | No verificadas en la informacion disponible |

## Limitaciones y advertencias

- La abliteration puede degradar la coherencia, la utilidad general y la capacidad de seguir instrucciones complejas; no hay evaluaciones publicadas que cuantifiquen esa perdida.
- Riesgo elevado de generar contenido danino, sesgado o inexacto: el modelo no incorpora los filtros del base, por lo que no es apto para aplicaciones de cara al publico sin moderacion adicional.
- Riesgo de alucinacion no evaluado; la ausencia de benchmarks impide estimar su fiabilidad en tareas factuales.
- Idiomas soportados y longitud de contexto no documentados: no se puede garantizar el comportamiento multilingue ni el manejo de contextos largos.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar, lo que anade friccion a pipelines automatizados.
- El autor es un tercero no oficial; no hay garantia de mantenimiento, soporte ni trazabilidad del proceso de cuantizacion.
- La licencia Apache 2.0 permite uso comercial, pero el uso de un modelo abliterated en produccion puede entrar en conflicto con politicas de plataforma, terminos de servicio de proveedores cloud o normativa sectorial.
- El repositorio de 59,4 GB requiere espacio en disco y ancho de banda considerables; conviene verificar que variantes GGUF incluye antes de descargar.

## Enlaces

- Hugging Face: https://huggingface.co/Morse-AI/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- No se han encontrado en la informacion disponible papers, blogs, repositorios ni demos adicionales.
