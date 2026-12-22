# farc077/Iski_Bakery_KREA2

## Resumen
Iski_Bakery_KREA2 es un LoRA (Low-Rank Adaptation) para generacion de imagenes de texto a imagen, entrenado por el usuario farc077 sobre el modelo base krea/Krea-2-Raw. Su proposito es reproducir la apariencia de una persona concreta (la creadora de contenido Iski Bakery) mediante un entrenamiento de tipo one-shot, generado con la herramienta oneshotlora.com. Se trata, por tanto, de un adaptador de identidad y no de un modelo autonomo: requiere cargar el modelo base Krea-2-Raw para funcionar.

El modelo es relevante en el contexto de la personalizacion de difusion: los LoRA de identidad permiten fijar un rostro o estilo con un trigger word y generar variaciones de vestuario, escenario e iluminacion sin reentrenar el modelo completo. Aqui el trigger word es `1SK1B4K3RY` y el pipeline declarado es text-to-image. El repositorio ocupa 0,2 GB, lo que es coherente con un adaptador de bajo rango y no con pesos completos.

No hay informacion publicada sobre arquitectura interna, datos de entrenamiento ni evaluaciones cuantitativas. La ficha refleja esa escasez de datos y marca explicitamente como no disponible todo lo que la model card no documenta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre krea/Krea-2-Raw; arquitectura del modelo base no disponible |
| Parametros totales | no disponible (repo de 0,2 GB, compatible con adaptador de bajo rango) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo text-to-image, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (las prompts de ejemplo estan en ingles) |
| Licencia | other |
| Formato de pesos | no disponible (repo de 0,2 GB; no se detalla safetensors ni GGUF) |

## Arquitectura y entrenamiento
El artefacto es un LoRA, es decir, un conjunto de matrices de bajo rango que se inyectan en las capas del modelo base krea/Krea-2-Raw para especializarlo en una identidad concreta. La model card indica que el entrenamiento se genero con oneshotlora.com, un servicio que automatiza el ajuste de LoRA a partir de un numero reducido de imagenes de referencia (de ahi la etiqueta ONESHOTLORA). No se especifica el rango del adaptador, la tasa de aprendizaje, el numero de pasos, el dataset ni si se aplicaron tecnicas de regularizacion o captioning automatico.

Tampoco se documenta la arquitectura del modelo base Krea-2-Raw (tipo de difusion, backbone, resolucion nativa, scheduler recomendado). Lo unico verificable es que el pipeline es text-to-image y que el adaptador se activa mediante el trigger word `1SK1B4K3RY`. No hay informacion sobre RLHF, DPO ni sobre innovaciones tecnicas como decodificacion especulativa o atencion lineal, que en cualquier caso no aplican a un modelo de generacion de imagen.

## Capacidades
- Generacion de imagenes fotorrealistas de una persona concreta a partir de prompts en lenguaje natural, condicionada por el trigger word `1SK1B4K3RY`.
- Control de vestuario y escenario mediante texto: los ejemplos de la model card describen camisa formal blanca con blazer negro en oficina, vestido rosa pastel con cardigan en un campo de hierba y camiseta blanca con vaqueros frente a una pared.
- Consistencia de identidad entre generaciones cuando se incluye el trigger word en la prompt.
- Generacion de variaciones de pose y encuadre (de pie, sentada, mirando a camara).
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso, ya que no es un modelo de lenguaje.
- No se documenta soporte multilingue explicito; los ejemplos estan en ingles.
- No se documenta capacidad de vision, audio ni modo de razonamiento.

## Casos de uso
- Creacion de contenido para redes sociales: generar imagenes de la persona con distintos atuendos y localizaciones para publicaciones, usando el trigger word y prompts descriptivos como los del widget de la model card.
- Pruebas de concepto de identidad de marca personal: validar como se ve un personaje concreto en escenarios corporativos, casuales o exteriores antes de producir un shooting real.
- Prototipado de vestuario y estilismo: iterar combinaciones de ropa y fondo (blazer en oficina, vestido en exterior) para decidir direccion creativa sin sesion fotografica.
- Generacion de material para moodboards y presentaciones: crear un conjunto coherente de imagenes de una misma persona en distintos contextos para pitches creativos.
- Automatizacion de pipelines de imagen en ComfyUI: los nombres de los archivos de ejemplo (`ComfyUI_temp_...`) indican que el flujo se probo en ComfyUI, por lo que encaja en flujos de generacion por lotes con prompts en plantilla.
- Educacion y demostracion tecnica: ilustrar en talleres o articulos como funciona un LoRA de identidad one-shot y que grado de consistencia se obtiene con un trigger word.
- Generacion de avatares y retratos de perfil: producir variantes de retrato con fondo neutro o exterior para uso en perfiles y fichas, siempre que se cuente con consentimiento de la persona representada.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas (FID, CLIP score, similitud facial, evaluaciones humanas) ni comparaciones con otros LoRA de identidad.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Depende del modelo base Krea-2-Raw, cuyos requisitos no se documentan; el adaptador en si ocupa 0,2 GB.
- GPU recomendadas: no disponible. Al no conocerse el modelo base, no se puede indicar si requiere A100, H100 o una RTX consumer.
- Compatibilidad con GPU consumer: no disponible.
- Opciones de despliegue: ComfyUI esta confirmado implicitamente por los nombres de los archivos de ejemplo (`ComfyUI_temp_...`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que en general no aplican a modelos de difusion.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Modelo base | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| farc077/Iski_Bakery_KREA2 | LoRA de identidad (text-to-image) | krea/Krea-2-Raw | no disponible (repo 0,2 GB) | no aplica | other | Hugging Face, 0 descargas, 0 likes |
| krea/Krea-2-Raw | Modelo base de difusion | no aplica | no disponible | no aplica | no disponible | Hugging Face |
| Otros LoRA de identidad one-shot | LoRA de identidad | variable | no disponible | no aplica | variable | no disponible |

No se dispone de datos de rendimiento ni de especificaciones detalladas de alternativas comparables en la informacion proporcionada, por lo que la comparativa se limita a la relacion adaptador-modelo base.

## Limitaciones y advertencias
- Licencia "other": no se detallan los terminos concretos, por lo que el uso comercial queda sujeto a la licencia del modelo base krea/Krea-2-Raw y a las condiciones del autor; hay que revisarlas antes de producir.
- Riesgo de suplantacion de identidad: el modelo reproduce la apariencia de una persona real (Iski Bakery). Su uso para difamacion, fraude, contenido sexual no consentido o publicidad enganosa puede ser ilegal en muchas jurisdicciones.
- La model card declara explicitamente que los usuarios son los unicos responsables de cumplir las leyes locales, nacionales e internacionales aplicables y que no debe usarse con fines ilicitos.
- Riesgo de alucinacion visual: como cualquier modelo de difusion, puede generar artefactos en manos, texto, joyas y fondos, y desviaciones de identidad cuando la prompt se aleja de los ejemplos de entrenamiento.
- Consistencia de identidad no cuantificada: al ser un entrenamiento one-shot, la fidelidad facial puede degradarse con cambios fuertes de angulo, iluminacion o edad aparente.
- Dependencia del trigger word: sin `1SK1B4K3RY` la identidad no se activa; su uso excesivo o combinado con otros LoRA puede saturar la generacion.
- Sin documentacion de sesgos: no se han publicado analisis de sesgo demografico ni de representacion.
- Sin datos de evaluacion: no hay benchmarks ni comparativas que permitan estimar calidad objetiva frente a otros LoRA.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la probabilidad de que exista soporte de la comunidad o correcciones posteriores.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/farc077/Iski_Bakery_KREA2
- Modelo base: https://huggingface.co/krea/Krea-2-Raw
- Herramienta de entrenamiento citada por el autor: https://oneshotlora.com
