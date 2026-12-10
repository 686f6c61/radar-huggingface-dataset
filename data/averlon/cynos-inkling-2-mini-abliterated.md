# Averlon/Cynos-Inkling-2-Mini-abliterated

## Resumen

Cynos-Inkling-2-Mini-abliterated es un ajuste fino del modelo thinkingmachines/Inkling-2-Mini, publicado por el usuario Averlon en Hugging Face. Se trata de una variante "abliterated", es decir, una version en la que se han eliminado o atenuado los mecanismos de rechazo y las capas de seguridad del modelo original mediante tecnicas de abliteration, orientada explicitamente a casos de uso de seguridad, ciberseguridad, red-team y pentest. El modelo conserva la arquitectura multimodal image-text-to-text del original y esta etiquetado como MoE dentro del ecosistema inkling2.

Con 26.388.646.440 parametros totales (segun los pesos en safetensors) y un tamano de repositorio de 20,2 GB, el modelo se distribuye en formato transformers/safetensors con cuantizacion de 8 bits mediante modelopt, lo que sugiere una publicacion ya optimizada para inferencia. La licencia declarada es Apache 2.0, aunque el acceso esta restringido (gated) y requiere aceptar condiciones en Hugging Face. El unico idioma declarado es el ingles.

La relevancia de esta ficha es doble: por un lado documenta una variante de un modelo multimodal con arquitectura MoE orientada a tareas de seguridad ofensiva y defensiva; por otro, advierte de que se trata de un modelo abliterated, con las implicaciones eticas y de cumplimiento que ello conlleva. El modelo base pertenece a Thinking Machines y esta referenciado con el paper arXiv:2406.11717.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) multimodal image-text-to-text, familia inkling2 |
| Parametros totales | 26.388.646.440 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (modelopt); se desconoce si hay otros formatos publicados |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo se basa en thinkingmachines/Inkling-2-Mini, un modelo multimodal de tipo image-text-to-text con arquitectura MoE segun las etiquetas de la model card. La etiqueta inkling2_loop sugiere un esquema de procesamiento iterativo o en bucle propio de la familia Inkling 2, aunque no se dispone de detalles tecnicos publicos sobre el numero de expertos, el enrutamiento ni la composicion exacta del dataset de entrenamiento en la informacion proporcionada.

El ajuste realizado por Averlon es un proceso de abliteration: una tecnica que identifica y neutraliza las direcciones de activacion asociadas a comportamientos de rechazo, de modo que el modelo responde con menor resistencia a peticiones que el original rechazaria. No se documentan en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset de ajuste, ni si se emplearon tecnicas de RLHF o DPO posteriores. El paper referenciado (arXiv:2406.11717) corresponde al modelo base y no al ajuste.

## Capacidades

- Generacion de texto conversacional en ingles con soporte multi-turno.
- Procesamiento de imagenes y texto combinados (pipeline image-text-to-text), lo que permite tareas de vision-lenguaje.
- Razonamiento orientado a seguridad: analisis de vulnerabilidades, redaccion de informes de pentest y asistencia en red-team.
- Respuestas con menor tasa de rechazo que el modelo base gracias a la abliteration, util para escenarios de prueba de seguridad controlados.
- Soporte de conversacion y contexto largo segun el modelo base (longitud concreta no disponible).
- Capacidades multilingues limitadas al ingles declarado.
- No se documenta soporte explicito de tool calling, function calling ni modo thinking en la informacion disponible.

## Casos de uso

- Red-team de aplicaciones web: el modelo puede generar payloads de prueba, analizar respuestas de aplicaciones y proponer vectores de ataque en entornos autorizados, aprovechando su orientacion a seguridad y su menor tasa de rechazo.
- Analisis de vulnerabilidades en codigo: dado un fragmento de codigo o una captura de pantalla de una configuracion, el modelo puede identificar patrones inseguros y sugerir mitigaciones, combinando sus capacidades de texto e imagen.
- Documentacion de pentest: redaccion de informes tecnicos a partir de notas y capturas de pantalla de una evaluacion, gracias al pipeline image-text-to-text.
- Formacion y concienciacion en ciberseguridad: generacion de escenarios de phishing simulado y ejercicios de ingenieria social para entrenamiento interno, en entornos controlados.
- Analisis de capturas de pantalla de paneles de administracion: el modelo puede interpretar imagenes de interfaces y describir configuraciones expuestas o mal practicadas.
- Asistencia en CTF (capture the flag): resolucion de retos de seguridad que combinan texto e imagenes, con explicaciones paso a paso de la metodologia.
- Investigacion en seguridad de modelos: estudio de como la abliteration afecta al comportamiento del modelo en tareas sensibles, comparando con el base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 26.388 millones de parametros en 8 bits, se requieren aproximadamente 26-27 GB solo para los pesos, mas overhead de activaciones y cache KV; en la practica, se recomienda al menos 32-40 GB de VRAM.
- En FP16 el modelo ocuparia en torno a 52-53 GB, por lo que la version 8-bit es la opcion practica para GPUs de 40-48 GB.
- GPU recomendadas: A100 40GB/80GB, H100 80GB, L40S 48GB. En consumer, una RTX 4090 (24 GB) no es suficiente para los pesos en 8 bits sin offloading; seria necesario cuantizar a 4 bits (no disponible en el repo) o usar offloading a CPU.
- Opciones de despliegue: transformers (formato nativo), vLLM y TGI para servidores; llama.cpp/Ollama requeririan conversion a GGUF, no disponible en el repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| Cynos-Inkling-2-Mini-abliterated | 26,4 B (MoE) | no disponible | Apache 2.0 | Gated | Multimodal, abliterated, orientado a seguridad |
| thinkingmachines/Inkling-2-Mini (base) | 26,4 B (MoE) | no disponible | Apache 2.0 | no disponible | Modelo original con salvaguardas intactas |
| Otras variantes abliterated de la familia Inkling 2 | no disponible | no disponible | no disponible | no disponible | No se dispone de datos |

No se dispone de informacion suficiente para comparar con alternativas de otros desarrolladores en la misma categoria (modelos multimodales MoE de ~26 B orientados a seguridad).

## Limitaciones y advertencias

- Modelo abliterated: se han eliminado o atenuado los mecanismos de rechazo, por lo que puede generar contenido que el modelo base rechazaria, incluyendo material potencialmente danino. Su uso debe restringirse a entornos controlados y autorizados.
- Riesgo elevado de alucinacion en tareas tecnicas de seguridad: las sugerencias de exploits o vulnerabilidades deben verificarse manualmente.
- Solo soporta ingles; no hay capacidades multilingues declaradas.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que anade una capa de control de uso.
- Licencia Apache 2.0 permite uso comercial, pero el caracter abliterated puede entrar en conflicto con politicas de uso aceptable de plataformas y con normativa de ciberseguridad en algunas jurisdicciones.
- No se documentan sesgos especificos, pero al derivar de un modelo entrenado principalmente en ingles, es probable que herede sesgos culturales y linguisticos del base.
- La cuantizacion 8-bit puede degradar ligeramente la calidad respecto al modelo en precision completa.
- No hay benchmarks publicados que permitan evaluar su rendimiento real frente al base.
- El modelo base esta referenciado con un paper (arXiv:2406.11717) cuyos detalles tecnicos no se han podido verificar en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/Averlon/Cynos-Inkling-2-Mini-abliterated
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Paper referenciado: https://arxiv.org/abs/2406.11717
