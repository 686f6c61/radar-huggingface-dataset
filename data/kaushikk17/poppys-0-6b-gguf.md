# Kaushikk17/poppys-0.6b-gguf

## Resumen

Poppys 0.6B es un modelo de lenguaje conversacional de pequeno tamano (596 millones de parametros) derivado de Qwen3-0.6B mediante un ajuste fino con LoRA y posteriormente cuantizado a formato GGUF. Lo desarrolla el usuario Kaushikk17 y esta disenado especificamente como motor de un asistente de acompanamiento ("companion") dentro de la aplicacion Poppys, con la restriccion de ejecutarse integramente en el dispositivo del usuario, sin llamadas a servidores externos.

El modelo no pretende competir como asistente de proposito general: su objetivo es mantenerse en personaje, responder a preguntas cotidianas de forma util y aprovechar los datos que la propia aplicacion le inyecta sobre la persona con la que conversa. La cuantizacion Q4_K_M reduce el peso a 378 MB, lo que lo hace viable en telefonos moviles.

Su relevancia actual reside en la tendencia hacia modelos pequenos y especializados que se ejecutan en el borde (on-device), donde la privacidad, la latencia nula de red y el coste cero por token priman sobre la capacidad bruta de razonamiento. La licencia Apache 2.0 facilita su reutilizacion comercial, aunque el autor advierte explicitamente de sus limites: gestiona una pregunta a la vez y tiende a la vaguedad o la repeticion si se le exige mas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-0.6B) |
| Parametros totales | 596.049.920 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); el autor menciona 378 MB en esa cuantizacion |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 0,8 GB); el modelo base esta en safetensors |
| Modelo base | Qwen/Qwen3-0.6B |
| Metodo de ajuste | LoRA sobre el modelo base |
| Descargas | 228 |
| Fecha de creacion | 2026-08-28 |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B, un transformer denso de la familia Qwen3, y se ha adaptado mediante LoRA (Low-Rank Adaptation), una tecnica de ajuste eficiente en parametros que congela los pesos originales y entrena matrices de bajo rango. No se especifica en la informacion disponible el rango de las matrices LoRA, la tasa de aprendizaje, el numero de pasos ni el volumen de datos de ajuste.

Tampoco se detalla la composicion del dataset de entrenamiento, si hubo fases de RLHF o DPO, ni el numero de tokens utilizados. La model card unicamente indica el objetivo del ajuste: mantener el personaje, responder con utilidad a preguntas ordinarias y emplear los hechos que la aplicacion proporciona sobre el interlocutor. Tras el ajuste, el modelo se convirtio a GGUF y se cuantizo a Q4_K_M para su despliegue en moviles. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional de un solo turno efectivo, orientada a mantener un personaje consistente.
- Respuesta a preguntas cotidianas y de cultura general dentro de los limites de un modelo de 0,6B.
- Uso de contexto inyectado por la aplicacion: hechos sobre el usuario que el sistema pasa como parte del prompt.
- Ejecucion integramente on-device, sin dependencia de red.
- Compatibilidad declarada con endpoints (tag `endpoints_compatible`), lo que sugiere integracion con APIs de inferencia estandar.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Asistente de acompanamiento en aplicacion movil: el modelo mantiene una conversacion ligera con el usuario dentro de la app Poppys, ejecutandose en el telefono con 378 MB de pesos y sin enviar datos a la nube, lo que preserva la privacidad de las conversaciones personales.
- Prototipado rapido de chatbots de personaje: al estar disponible en GGUF y con licencia Apache 2.0, sirve para validar flujos conversacionales con memoria de contexto inyectada antes de invertir en modelos mayores.
- Aplicaciones sin conectividad: en entornos con red intermitente o inexistente (transporte, zonas rurales, modo avion), el modelo ofrece respuestas locales sin latencia de red.
- Personalizacion mediante contexto: la aplicacion puede inyectar preferencias, historial o datos del usuario en el prompt para que las respuestas sean coherentes con el perfil, un patron util en asistentes de bienestar o diarios personales.
- Filtrado y reformulacion de texto corto: tareas de reescritura de frases, generacion de respuestas sugeridas o resumen de mensajes breves en interfaces de mensajeria, donde la latencia baja importa mas que la profundidad analitica.
- Base para experimentacion con LoRA: investigadores que quieran estudiar el efecto del ajuste fino de bajo rango sobre un modelo de 0,6B pueden usar este checkpoint como referencia reproducible.
- Educacion y demos de IA en el borde: util para talleres o demostraciones de despliegue de LLM en dispositivos de gama media sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: la cuantizacion Q4_K_M ocupa 378 MB en disco; en ejecucion se necesita ademas memoria para el contexto KV, por lo que conviene reservar entre 0,8 y 1,5 GB de RAM segun la longitud de contexto configurada.
- GPU recomendadas: no requiere GPU dedicada. Puede ejecutarse en CPU en telefonos moviles modernos y en cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) sin problemas de capacidad.
- Cabe holgadamente en cualquier GPU consumer e incluso en dispositivos integrados; el cuello de botella es la velocidad de CPU, no la memoria.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el tag `endpoints_compatible` sugiere tambien su uso detras de servidores de inferencia con API compatible con OpenAI. vLLM y TGI no son la via natural para un GGUF de este tamano.
- Latencia y throughput: no disponibles en la informacion proporcionada. En un movil de gama media es razonable esperar decenas de tokens por segundo, pero no se aporta ninguna medicion oficial.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Poppys 0.6B | 596 M | no disponible | Apache 2.0 | GGUF en Hugging Face | Ajuste LoRA para personaje, on-device |
| Qwen3-0.6B (base) | 596 M | no disponible en la informacion | Apache 2.0 | Safetensors y GGUF | Modelo generalista del que deriva; sin ajuste de personaje |
| Qwen2.5-0.5B | ~500 M | no disponible en la informacion | Apache 2.0 | Safetensors y GGUF | Alternativa de la generacion anterior de Qwen para el borde |
| SmolLM2-360M | ~360 M | no disponible en la informacion | Apache 2.0 | Safetensors y GGUF | Modelo compacto de Hugging Face para ejecucion local |

La comparacion se limita a tamano, licencia y disponibilidad, ya que no hay datos de rendimiento publicados para Poppys 0.6B que permitan contrastar calidad.

## Limitaciones y advertencias

- El propio autor indica que no es un asistente de proposito general: gestiona una pregunta a la vez y se vuelve vago o repetitivo si se le exige mas.
- Riesgo elevado de alucinacion inherente a un modelo de 0,6B, especialmente en preguntas factuales o de razonamiento complejo.
- No se documentan sesgos conocidos ni evaluaciones de seguridad; al estar ajustado para un personaje concreto, puede adoptar un tono poco adecuado fuera de ese contexto.
- No hay informacion sobre idiomas soportados; aunque el modelo base Qwen3 es multilingue, el ajuste LoRA puede haber reducido la calidad en idiomas distintos del usado en el entrenamiento.
- Longitud de contexto no documentada: no se debe asumir la ventana del modelo base sin verificacion empirica.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; la responsabilidad de validacion recae en el integrador.
- El modelo esta pensado para ejecucion local en la app Poppys; su uso como servicio multiusuario no esta validado ni documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kaushikk17/poppys-0.6b-gguf
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Repositorio de Qwen3 (familia completa): https://github.com/QwenLM/Qwen3
- llama.cpp (runtime GGUF): https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
