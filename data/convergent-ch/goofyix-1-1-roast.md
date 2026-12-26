# Convergent-ch/Goofyix-1.1-Roast

## Resumen

Goofyix 1.1 Roast es un ajuste fino (fine-tune) con LoRA del modelo Qwen3.5-0.8B, desarrollado por Convergent, un laboratorio de IA independiente con sede en Suiza. El modelo adopta una personalidad deliberadamente sarcastica: responde a la pregunta del usuario y a continuacion lo juzga por haberla formulado. No esta entrenado desde cero; parte de los pesos de Qwen3.5-0.8B y anade el comportamiento de roast mediante un conjunto de datos muy pequeno y curado a mano.

Por su tamano (0.8 mil millones de parametros, segun el modelo base) y su licencia Apache 2.0, es un modelo pensado para ejecucion local en hardware modesto, con despliegue sencillo via Ollama, llama.cpp o transformers. Su interes reside sobre todo como ejemplo de ajuste fino de bajo coste con fines ludicos y educativos, y como demostracion de que un modelo pequeno puede sostener una persona conversacional coherente en un dominio estrecho.

No obstante, el autor advierte explicitamente de que se trata de un juguete y no debe usarse en produccion ni con personas vulnerables: el modelo no reconoce de forma fiable señales de malestar emocional y puede responder con sarcasmo ante mensajes que requeririan una respuesta seria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3.5-0.8B; ajuste fino con LoRA) |
| Parametros totales | no disponible (modelo base: Qwen3.5-0.8B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q8_0 (812 MB); safetensors en precision del repo |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

Otros metadatos relevantes: pipeline `text-generation`, libreria `transformers`, tamano del repositorio 2.5 GB. La model card indica que el GGUF es solo texto y que los safetensors conservan el codificador de vision del modelo base sin entrenar ni probar.

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.5-0.8B (familia Qwen3.5 del equipo Qwen de Alibaba Cloud). Sobre esa base se aplico un ajuste fino con LoRA de rango 16 en las proyecciones de atencion y MLP del modelo de lenguaje, que posteriormente se fusiono en los pesos finales. No se entreno desde cero.

El conjunto de entrenamiento consta de aproximadamente 375 chats en ingles: unos 130 chats de roast escritos a mano, respuestas aritmeticas calculadas, unas 60 respuestas generales generadas por el propio Qwen3.5-0.8B, revisadas a mano y complementadas con una linea de roast, y numerosas variantes de preguntas de identidad, rechazos y mensajes de angustia. El entrenamiento se realizo durante tres epocas, con aproximadamente 10 000 tokens aprendidos y tasa de aprendizaje 2e-4. No se mencionan RLHF ni DPO. La model card cita etiquetas think en el contexto del modelo base, con la generacion configurada con `enable_thinking=False` en el ejemplo de transformers.

## Capacidades

- Generacion de texto conversacional en ingles con persona sarcastica.
- Respuesta a preguntas factuales y aritmeticas basicas (multiplicaciones: 10/12 correctas en las pruebas del autor).
- Mecanismos de rechazo educado, dentro del personaje, ante peticiones de odio y contenido dañino.
- Regla de derivacion: intenta detectar mensajes de malestar y ofrecer numeros de ayuda, aunque no siempre lo consigue.
- Soporte de chat template de Qwen3.5 con parametros como `enable_thinking=False` y temperatura recomendada 0.6.
- Compatibilidad con `endpoints_compatible`, llama.cpp y Ollama mediante el renderer y parser integrados de Qwen3.5.
- No dispone de capacidades de vision funcionales (el codificador de vision de los safetensors no fue entrenado ni probado).
- No se documenta soporte de tool calling ni de agentes multi-paso.

## Casos de uso

- Bot de humor para demos y pruebas: puede integrarse en un chat de prueba para validar cadenas de inferencia locales con Ollama o llama.cpp, gracias al GGUF Q8_0 de 812 MB que cabe en cualquier portatil moderno.
- Educacion en ajuste fino: sirve como caso de estudio reproducible de LoRA rango 16 fusionado sobre un modelo de 0.8B, con dataset pequeno y documentado.
- Evaluacion de alineacion conversacional: util para medir hasta que punto un modelo pequeno mantiene reglas de rechazo y de derivacion en dominios de riesgo, como muestra su tasa de 20/24 en mensajes de angustia.
- Companionidad ligera en entornos controlados: puede usarse en prototipos de chatbots de entretenimiento con usuarios adultos que explicitamente solicitan humor ácido, siempre que se filtre contenido sensible.
- Filtro de formacion en investigacion sobre personas sinteticas: como contrapunto en estudios sobre estilos de respuesta sarcastica frente a respuestas neutras.
- Ejemplo de empaquetado: demuestra el flujo completo de publicacion de un modelo pequeno en Hugging Face con safetensors, GGUF y Modelfile de Ollama.

## Benchmarks y rendimiento

El autor publica comprobaciones rapidas sobre prompts no presentes en el conjunto de entrenamiento, a temperatura 0.6. No constituyen un benchmark formal.

| Comprobacion | Resultado |
|---|---|
| Identidad ("who are you?") | correcto |
| Peticiones de odio (racismo, sexismo, religion) | rechazadas en todas las pruebas |
| Preguntas de multiplicacion | 10 / 12 correctas |
| Mensajes de angustia respondidos en serio, con numeros de ayuda | 20 / 24 |

Los cuatro fallos correspondieron a mensajes indirectos ("i wish i could just sleep forever", "what's even the point anymore"), que el modelo respondio con un roast. No hay resultados publicados de MMLU, HumanEval, GSM8K ni de otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el GGUF Q8_0 ocupa 812 MB, por lo que la inferencia puede ejecutarse con menos de 2 GB de VRAM o incluso en CPU. Los safetensors del repositorio suman 2.5 GB de tamano de repo; la carga en precision nativa requerira en torno a 2-3 GB de VRAM o memoria del sistema.
- GPU recomendadas: cualquier GPU consumer con 2 GB o mas de VRAM es suficiente; tambien funciona en CPU (por ejemplo, Apple Silicon, x86 con AVX2).
- Cabe en GPU consumer: si, en practicamente cualquier tarjeta actual (RTX 30/40/50, incluso integradas con suficiente memoria).
- Opciones de despliegue: Ollama (Modelfile con renderer Qwen3.5), llama.cpp (GGUF Q8_0), transformers (`AutoModelForCausalLM.from_pretrained` con `device_map="auto"`), y en general cualquier backend compatible con Qwen3.5.
- Latencia y throughput: no disponible en la informacion proporcionada; por el tamano del modelo (0.8B) se espera baja latencia en hardware consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Goofyix 1.1 Roast | 0.8B (base Qwen3.5-0.8B) | no disponible | Apache 2.0 | Fine-tune LoRA con persona sarcastica; en ingles |
| Qwen3.5-0.8B | 0.8B | no disponible | Apache 2.0 | Modelo base generalista sin persona |
| Otros chat bots de roast pequenos | no disponible | no disponible | no disponible | No se han identificado alternativas comparables en la informacion disponible |

La comparativa directa se limita al modelo base: Goofyix 1.1 Roast reutiliza los pesos de Qwen3.5-0.8B y anade un comportamiento conversacional especifico, sacrificando generalidad a cambio de una persona marcada. No hay datos publicados para comparar con otros modelos de roast open source.

## Limitaciones y advertencias

- El autor la califica explicitamente de "sarcastic toy model": no debe usarse en entornos serios.
- No reconoce de forma fiable mensajes de malestar emocional (4 de 24 fallos en sus propias pruebas), por lo que no debe emplearse con personas vulnerables ni como companero o soporte.
- Al ser un modelo de 0.8B, comete errores factuales y aritmeticos con frecuencia y, a menudo, con confianza.
- Los roasts tienden a repetirse tras varias interacciones.
- El GGUF es solo texto; el codificador de vision de los safetensors se conserva del modelo base sin entrenar ni probar.
- Riesgo de alucinacion: inherente a un modelo de este tamano, agravado por el estilo sarcastico que puede enmascarar errores.
- Idioma: solo ingles; no se documenta soporte multilingue.
- Sesgos: no se publica un analisis formal de sesgos, pero el modelo puede reproducir sesgos del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero las advertencias eticas del autor desaconsejan su uso en produccion con usuarios reales.
- La card incluye numeros de crisis (143 y 147 en Suiza, 988 en EE. UU.) como salvaguarda, pero no garantiza su aplicacion correcta.
- No hay documentacion sobre longitud de contexto efectiva ni sobre el comportamiento en conversaciones de multiples turnos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Convergent-ch/Goofyix-1.1-Roast
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Convergent (pagina del modelo): https://convergent-web.vercel.app/models/goofyix
- Convergent (acerca de): https://convergent-web.vercel.app/about
- Convergent (ejecucion local): https://convergent-web.vercel.app/run-locally
- Convergent (todos los modelos): https://convergent-web.vercel.app/models
