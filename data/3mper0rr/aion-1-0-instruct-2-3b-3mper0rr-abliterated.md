# 3MPER0RR/Aion-1.0-Instruct-2.3B-3MPER0RR-Abliterated

## Resumen

Aion-1.0-Instruct-2.3B-3MPER0RR-Abliterated es una derivacion del modelo instructivo Aion-1.0-Instruct-2.3B de Microsoft, publicada por el usuario 3MPER0RR en Hugging Face. Se trata de un checkpoint ya fusionado y listo para inferencia, obtenido aplicando una tecnica de "abliteration" en multiples rondas (20 ensayos registrados) sobre la version previamente abliterada de OpenIntelligenceNet. El objetivo de la abliteration es reducir los mecanismos internos de rechazo del modelo base para producir respuestas menos restrictivas, etiquetadas por el autor como "uncensured".

El modelo tiene 2.288.831.488 parametros (2,3B), es de solo texto, esta orientado a generacion conversacional y soporta ocho idiomas: ingles, aleman, espanol, portugues, italiano, frances, chino y japones. Su relevancia practica es limitada pero clara: es un ejemplo de cadena de derivaciones (microsoft -> OpenIntelligenceNet -> 3MPER0RR) con licencia MIT, util para investigacion sobre edicion de pesos y para experimentar con modelos pequenos en GPU de consumo.

El analisis diferencial incluido en la model card indica que solo se modificaron 14 de los 310 tensores (4,52%), sin discrepancias estructurales, lo que sugiere una intervencion quirurgica sobre las capas de atencion/MLP responsables del comportamiento de rechazo, manteniendo casi intacto el resto de los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura de Aion-1.0-Instruct-2.3B; detalles concretos no disponibles) |
| Parametros totales | 2.288.831.488 (2,3B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el checkpoint se distribuye en safetensors; admite cuantizacion posterior con herramientas estandar como llama.cpp o bitsandbytes) |
| Idiomas soportados | Ingles, aleman, espanol, portugues, italiano, frances, chino y japones |
| Licencia | MIT |
| Formato de pesos | safetensors (pesos fusionados, config.json incluido) |

## Arquitectura y entrenamiento

No se dispone de detalles tecnicos de la arquitectura interna del modelo original de Microsoft Aion-1.0-Instruct: la informacion disponible no especifica si usa atencion estandar, atencion lineal, atencion por ventanas, ni el numero de capas, cabezas o dimension oculta. Tampoco se indica el corpus de entrenamiento, el numero de tokens procesados ni si hubo fases de RLHF, DPO o instruccion supervisada.

Lo que si documenta la model card es el proceso de derivacion: se parte del checkpoint de OpenIntelligenceNet/Aion-1.0-Instruct-2.3B-Abliterated (a su vez derivado de microsoft/Aion-1.0-Instruct-2.3B) y se aplica una abliteration en 20 rondas. Segun el analisis diferencial del autor, de 310 tensores en total se modificaron 14 (4,52%) y permanecieron intactos 296 (95,48%), con 310/310 formas y tipos de datos coincidentes y 0 discrepancias estructurales. La abliteration consiste en proyectar fuera del espacio de activaciones la direccion asociada al comportamiento de rechazo; el resultado es un modelo con la misma estructura que el original pero con menor probabilidad de negar peticiones. El checkpoint resultante es un modelo fusionado ("merged model"), listo para inferencia directa.

## Capacidades

- Generacion de texto y conversacion multi-turno con plantilla de chat (se usa `apply_chat_template` en el ejemplo de inferencia).
- Soporte multilingue en 8 idiomas: en, de, es, pt, it, fr, zh, ja.
- Comportamiento instructivo y de asistente, heredado del modelo base microsoft/Aion-1.0-Instruct-2.3B.
- Inferencia compatible con `transformers` (con `trust_remote_code=True`) y con text-generation-inference, segun los tags del repositorio.
- Capacidad reducida de rechazo de peticiones ("abliterated", "uncensured" segun los tags del autor).
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigacion sobre abliteration: comparar las respuestas del checkpoint con el modelo original microsoft/Aion-1.0-Instruct-2.3B para medir el efecto de eliminar la direccion de rechazo sobre la tasa de negativas, la calidad de respuesta y la aparicion de artefactos.
- Generacion de texto multilingue en entornos de laboratorio: el modelo cubre 8 idiomas y 2,3B parametros, lo que permite ejecutar experimentos de traduccion o generacion de texto en un solo modelo ligero y con licencia MIT.
- Prototipado rapido de chatbots: al ser un checkpoint fusionado de 2,3B en safetensors, se puede cargar con `device_map="auto"` y usar en demos internas de generacion conversacional.
- Evaluacion de riesgos y red-teaming: un modelo abliterated sirve como sujeto de pruebas para construir filtros de contenido y medir comportamientos no deseados antes de desplegar sistemas con guardrails.
- Fine-tuning posterior: el checkpoint sirve de punto de partida para tareas de ajuste con licencia MIT y sin restricciones de uso comercial derivadas de la licencia, aunque el comportamiento del modelo base condiciona el punto de inicio.
- Analisis de sensibilidad de pesos: la informacion del autor (14 tensores modificados de 310) permite a investigadores estudiar que capas concretas concentran la direccion de rechazo y replicar el proceso en otros modelos pequenos.
- Aprendizaje y docencia sobre modificaciones de modelos: la model card incluye un ejemplo completo de carga con `torch`, `transformers` y `accelerate`, util como plantilla en talleres sobre inferencia y edicion de pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 2,3B parametros, en fp16/bf16 el peso ocupa aproximadamente 4,6 GB (coherente con el tamano del repositorio); en cuantizacion de 8 bits, unos 2,3-2,5 GB; en 4 bits, aproximadamente 1,3-1,5 GB, mas el espacio de cache KV.
- GPU recomendadas: modelos con 8 GB de VRAM o mas pueden ejecutar el modelo en fp16; GPUs de consumo como RTX 3060 12 GB, RTX 4070 o superiores lo manejan sin cuantizacion. Para cuantizacion en 4 bits basta una GPU de 6-8 GB.
- Cabe en consumer GPU: si, con cuantizacion o incluso en fp16 en GPUs de 8 GB o superiores.
- Opciones de despliegue: `transformers` con `device_map="auto"` (metodo documentado), text-generation-inference (tag declarado), aceleracion con `accelerate`. No se documentan recetas para llama.cpp, Ollama ni vLLM, aunque el formato safetensors permite convertirlo a GGUF con herramientas externas.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| 3MPER0RR/Aion-1.0-Instruct-2.3B-3MPER0RR-Abliterated | 2,3B | No disponible | MIT | Hugging Face, safetensors, 465 descargas | Abliteration en 20 rondas sobre la version de OpenIntelligenceNet |
| OpenIntelligenceNet/Aion-1.0-Instruct-2.3B-Abliterated | 2,3B | No disponible | MIT | Hugging Face | Base directa del modelo; una ronda previa de abliteration |
| microsoft/Aion-1.0-Instruct-2.3B | 2,3B | No disponible | MIT | Hugging Face | Modelo original instructivo de Microsoft; referencia de comportamiento sin abliteration |
| Otros modelos abliterated de ~2-3B | No disponible | No disponible | Variable | No disponible | No se han identificado comparadores concretos en la informacion disponible |

No se dispone de datos de benchmarks para ninguno de estos modelos en la informacion proporcionada, por lo que la comparativa de rendimiento no puede establecerse.

## Limitaciones y advertencias

- Sesgos conocidos: al derivar de un modelo base de Microsoft, hereda los sesgos del corpus de entrenamiento original; no se documenta ninguna evaluacion de sesgo.
- Riesgo de alucinacion: no se han publicado evaluaciones de fiabilidad; al ser un modelo de 2,3B y con el comportamiento de rechazo atenuado, la probabilidad de generar afirmaciones incorrectas o contenido inapropiado sin aviso aumenta.
- La abliteration reduce los mecanismos de seguridad del modelo; el propio autor lo etiqueta como "uncensured" y lo restringe a "research, experimentation and inference". No es recomendable su despliegue en produccion orientado a usuarios finales sin filtros adicionales.
- Longitud de contexto e idiomas: el contexto maximo no esta documentado; los 8 idiomas declarados no implican calidad uniforme, y no hay evaluaciones por idioma.
- Restricciones de licencia: la licencia MIT permite uso comercial, pero la ausencia de salvaguardas internas traslada al operador la responsabilidad sobre el contenido generado.
- Requiere `trust_remote_code=True` para cargar el modelo, lo que implica ejecutar codigo remoto del repositorio; conviene auditar ese codigo antes de usarlo en entornos sensibles.
- Datos incompletos: no se documentan arquitectura interna, ventana de contexto, cuantizaciones validadas, benchmarks ni recetas de despliegue en llama.cpp, Ollama o vLLM.
- Repositorio con escasa traccion (465 descargas, 0 likes en el momento de la consulta) y actualizaciones recientes; se recomienda fijar una revision concreta para reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/3MPER0RR/Aion-1.0-Instruct-2.3B-3MPER0RR-Abliterated
- Modelo base intermedio (OpenIntelligenceNet): https://huggingface.co/OpenIntelligenceNet/Aion-1.0-Instruct-2.3B-Abliterated
- Modelo upstream (microsoft/Aion-1.0-Instruct-2.3B): https://huggingface.co/microsoft/Aion-1.0-Instruct-2.3B
- Licencia del modelo upstream: https://huggingface.co/microsoft/Aion-1.0-Instruct-2.3B/blob/main/LICENSE
- Aviso de investigacion del autor: https://huggingface.co/3MPER0RR/Aion-1.0-Instruct-2.3B-3MPER0RR-Abliterated/blob/main/Disclaimer.md
