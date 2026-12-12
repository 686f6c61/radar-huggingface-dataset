# huntwter/Obsidian-1

## Resumen

Obsidian-1 es un ajuste fino mediante QLoRA del modelo microsoft/Phi-4-mini-instruct, publicado por el usuario huntwter en Hugging Face. Se presenta como un asistente de proposito general orientado a seguir instrucciones, asistencia en programacion, resolucion de problemas tecnicos y aprendizaje de ciberseguridad. El modelo hereda la arquitectura y el tamano del modelo base Phi-4-mini, con aproximadamente 3.836 millones de parametros (3,8B) en formato safetensors y un tamano de repositorio de 2,9 GB.

La relevancia de esta ficha es limitada: se trata de un modelo con muy poca traccion (9 descargas, 0 likes en el momento de la consulta) y cuya model card admite explicitamente que los nombres de los datasets de entrenamiento, los hiperparametros exactos, los resultados de evaluacion y el formato final del checkpoint no han sido verificados de forma independiente. El propio autor pide que no se presenten esos datos como hechos establecidos.

Por tanto, esta ficha documenta lo que se puede afirmar con certeza (modelo base, metodo de ajuste declarado, licencia y arquitectura heredada) y marca como "no disponible" todo aquello que no ha sido confirmado. Es un modelo para experimentacion, no para produccion critica sin una evaluacion previa propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Phi-4-mini-instruct) |
| Parametros totales | 3.836.021.760 (3,8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base solo si el checkpoint preserva la configuracion original) |
| Tipos de cuantizacion | 4-bit (bitsandbytes) en el ajuste QLoRA; cuantizaciones adicionales no disponibles |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors (posible adaptador PEFT o modelo fusionado; sin verificar) |

## Arquitectura y entrenamiento

Obsidian-1 se construye sobre microsoft/Phi-4-mini-instruct, un transformer decoder-only de la familia Phi-4. El autor declara un ajuste fino mediante QLoRA (cuantizacion 4-bit con bitsandbytes y adaptadores PEFT/LoRA), lo que reduce los requisitos de memoria durante el entrenamiento manteniendo los pesos base congelados en baja precision. El repositorio incluye la etiqueta custom_code y la dependencia de transformers >= 4.49.0, coherente con el ecosistema del modelo base.

No se dispone de informacion verificada sobre el numero de tokens de entrenamiento, la composicion del dataset, la presencia de RLHF/DPO ni innovaciones tecnicas adicionales. La model card indica explicitamente que estos datos no han sido comprobados y que no deben presentarse como establecidos. Tampoco se confirma si el repositorio contiene un adaptador PEFT (adapter_config.json + adapter_model.safetensors) o pesos fusionados; el autor ofrece instrucciones para ambos escenarios, lo que sugiere que el formato final debe verificarse inspeccionando los archivos del repositorio.

## Capacidades

- Generacion de texto y seguimiento de instrucciones conversacionales multi-turno.
- Asistencia en programacion: explicacion de conceptos, redaccion de codigo y ayuda a la depuracion.
- Razonamiento tecnico y resolucion de problemas de ingenieria.
- Educacion en ciberseguridad: conceptos de seguridad defensiva y trabajo en laboratorios autorizados.
- Soporte de plantilla de chat mediante apply_chat_template del tokenizador.
- Capacidades multilingues: no disponibles (no declaradas).
- Tool calling / function calling: no disponible (no declarado en la model card).
- Modo de razonamiento explicito (thinking): no disponible.
- Vision o audio: no disponible.

## Casos de uso

- Asistente de preguntas y respuestas generales: el modelo puede gestionar conversaciones de soporte y consultas cotidianas mediante su plantilla de chat, adecuado por su tamano compacto (3,8B) que permite despliegue en hardware modesto.
- Ayuda a la programacion en entornos de desarrollo: explicacion de fragmentos de codigo, generacion de ejemplos y asistencia en depuracion, integrable en editores o scripts de CLI mediante transformers.
- Formacion en ciberseguridad defensiva: generacion de explicaciones sobre conceptos de seguridad y escenarios de laboratorio autorizados, siempre con revision humana de comandos y recomendaciones.
- Prototipado rapido de aplicaciones conversacionales: al ser un modelo pequeno con licencia MIT, sirve para validar flujos de chat antes de escalar a modelos mayores.
- Base para nuevos ajustes finos: su naturaleza de adaptador QLoRA sobre Phi-4-mini lo convierte en punto de partida para experimentos de personalizacion con PEFT.
- Documentacion tecnica asistida: redaccion y resumen de notas tecnicas o explicaciones de API, con la advertencia de verificar datos generados.
- Educacion y aprendizaje guiado: explicaciones paso a paso de conceptos de programacion o seguridad para estudiantes, con supervision del instructor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no hay resultados de evaluacion verificados de forma independiente y que el ajuste fino no garantiza mejoras sobre el modelo base en todas las tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; como referencia orientativa para un modelo de 3,8B, en FP16 requeriria aproximadamente 7,7 GB solo para pesos, y en 4-bit alrededor de 2-3 GB, aunque estas cifras no estan confirmadas por el autor.
- GPU recomendadas: no disponibles. Por tamano, cabria esperar compatibilidad con GPUs consumer de gama media-alta, pero no hay datos verificados.
- Compatibilidad con GPU consumer: probable por el tamano del modelo, pero sin confirmacion oficial.
- Opciones de despliegue: transformers (con peft y accelerate), text-generation-inference (etiqueta endpoints_compatible) y, potencialmente, llama.cpp/Ollama si se generan pesos GGUF (no confirmado).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Obsidian-1 | 3,8B | no disponible | MIT | Hugging Face (9 descargas) | Ajuste QLoRA de Phi-4-mini; sin benchmarks |
| microsoft/Phi-4-mini-instruct | 3,8B | no disponible en esta ficha | MIT | Hugging Face (oficial) | Modelo base; documentacion y evaluaciones oficiales |
| Qwen2.5-3B-Instruct | 3B | 32K (segun documentacion oficial de Qwen) | Apache 2.0 | Hugging Face | Alternativa de tamano similar con contexto amplio |
| Llama-3.2-3B-Instruct | 3B | 128K (segun documentacion oficial de Meta) | Llama 3.2 Community License | Hugging Face | Alternativa popular con contexto largo y licencia con restricciones |

La comparacion con Phi-4-mini-instruct es la mas directa: Obsidian-1 es un derivado y su rendimiento real frente al base no ha sido verificado. Frente a Qwen2.5-3B y Llama-3.2-3B, la diferencia principal es la licencia (MIT frente a Apache 2.0 o licencia comunitaria) y la falta de benchmarks publicados para Obsidian-1.

## Limitaciones y advertencias

- No es una fuente de hechos garantizados: puede alucinar APIs, comandos, nombres de paquetes, CVEs y detalles tecnicos.
- Puede generar codigo inseguro, incompleto o no funcional; requiere revision antes de su uso.
- El ajuste fino no garantiza mejoras sobre el modelo base en todas las tareas.
- No hay resultados de benchmarks verificados de forma independiente.
- No debe usarse como unico responsable de decisiones de seguridad, medicas, legales o financieras.
- No se deben enviar contrasenas, claves de API ni datos sensibles a servicios de inferencia sin revisar sus terminos de tratamiento de datos.
- En usos de ciberseguridad, tratar comandos, codigo y evaluaciones de vulnerabilidades como no confiables hasta su revision independiente; probar solo sistemas con autorizacion explicita.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del modelo base Phi-4-mini-instruct, tambien MIT segun la informacion disponible.
- Idiomas soportados no declarados; el rendimiento en castellano no esta verificado.
- El estado del demo interactivo (Space) no esta confirmado como operativo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/huntwter/Obsidian-1
- Archivos del repositorio: https://huggingface.co/huntwter/Obsidian-1/tree/main
- Demo interactivo (Space): https://huggingface.co/spaces/huntwter/Obsidian
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Selector de instalacion de PyTorch: https://pytorch.org/get-started/locally/
