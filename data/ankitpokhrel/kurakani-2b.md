# ankitpokhrel/Kurakani-2B

## Resumen

Kurakani-2B es un adaptador LoRA para generación de texto conversacional en nepalí romanizado (nepalí escrito con caracteres latinos, tal y como se usa en chats reales), desarrollado por Ankit Pokhrel como proyecto de aprendizaje. Se construye sobre el modelo base Qwen/Qwen3.5-2B y se distribuye como adaptador PEFT en formato safetensors, con licencia Apache 2.0.

El modelo resuelve un problema concreto: el modelo base sin ajustar responde en nepalí romanizado solo el 8 % de las veces y tiende a derivar hacia hindi o bengalí. Kurakani-2B eleva esa tasa al 91,5 % en preguntas generales y al 97 % en conversación informal. El entrenamiento se realizó en dos fases apiladas: un SFT sobre unos 9.900 ejemplos de chat y un posterior DPO con 2.211 pares de preferencia orientados a seguridad y honestidad.

Es relevante porque demuestra que con recursos muy limitados (una GPU T4 de Kaggle, menos de 3,5 horas de entrenamiento total) se puede adaptar un modelo de 2B a una variante lingüística de bajos recursos y corregir comportamientos problemáticos como la invención de datos o la complacencia ante peticiones dañinas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen/Qwen3.5-2B) con adaptador LoRA |
| Parametros totales | 2B en el modelo base (el adaptador LoRA es de rango 16; número exacto de parámetros del adaptador no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantización dependería del modelo base) |
| Idiomas soportados | Nepalí romanizado (ne), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA, librería peft) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (rango 16, alpha 32, aplicado a todas las capas lineales) sobre Qwen/Qwen3.5-2B. El entrenamiento se estructuró en dos pasos apilados que se aplican secuencialmente en inferencia mediante `merge_and_unload()`:

1. **SFT** (carpeta `parent/`): aproximadamente 9.900 ejemplos de chat en nepalí romanizado, compuestos por preguntas y respuestas sintéticas generadas por varios modelos profesor conforme a una especificación detallada y verificadas automáticamente, 479 respuestas de conocimiento general sobre Nepal escritas a mano, respuestas filtradas de creadores de YouTube e ejemplos de identidad. Se entrenó 1 época con learning rate 2e-4 en fp16 sobre una Kaggle T4 durante 2,35 horas.

2. **DPO** (carpeta raíz): 2.211 pares de preferencia que enseñan al modelo a rechazar peticiones dañinas de forma breve y útil, a decir "pakka thaha chaina" en lugar de inventar datos, a corregir premisas falsas y a no rechazar preguntas inofensivas. Las respuestas rechazadas son errores del propio modelo (on-policy), evaluadas por un juez LLM. Se usó una función de pérdida escrita a mano `-logsigmoid(beta * margin) + 0.2 * SFT(chosen)`, con beta 0.1, learning rate 5e-5, 2 épocas y como referencia el modelo SFT con el LoRA desactivado. Duración: 0,76 horas. Se ejecutaron cuatro rondas de DPO; esta es la cuarta y la que mejor equilibra rechazo de peticiones dañinas y respuesta a preguntas inofensivas.

Una innovación destacable es el uso de `enable_thinking=False` en la plantilla de chat: el modelo fue entrenado para responder directamente con un bloque think vacío, y el ajuste de muestreo óptimo encontrado fue temperatura 0,3 con penalización de repetición 1,15.

## Capacidades

- Generación de texto conversacional en nepalí romanizado (nepalí con caracteres latinos), no en devanagari.
- Conversación de un solo turno: una pregunta y una respuesta; el uso multiturno degrada la calidad.
- Respuesta en inglés como idioma secundario.
- Manejo de incertidumbre: declara desconocimiento ("pakka thaha chaina") en lugar de inventar hechos.
- Corrección de premisas falsas en las preguntas del usuario.
- Rechazo breve y útil de peticiones dañinas.
- Conocimiento de su fecha de corte de conocimiento (diciembre de 2026).
- No dispone de tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- **Asistentes de chat en nepalí romanizado para comunidades nepalíes en el extranjero**: el modelo mantiene la variante lingüística que los usuarios escriben realmente en aplicaciones de mensajería, con una tasa de respuesta en romanizado del 91,5 % en preguntas generales y del 97 % en charla informal.
- **Atención al cliente de primer nivel en nepalí romanizado**: puede gestionar consultas sencillas de una sola pregunta, con la ventaja de que admite incertidumbre en lugar de inventar información, lo que reduce el riesgo de respuestas erróneas en un canal de soporte.
- **Chatbots de comunidad o foros**: integrado en plataformas donde los usuarios escriben en nepalí romanizado, sirve para responder preguntas frecuentes y conversación casual con un modelo de solo 2B parámetros desplegable en hardware modesto.
- **Educación y práctica de idioma**: útil como interlocutor para practicar nepalí romanizado conversacional o para que hablantes de nepalí romanizado interactúen con un asistente en su registro habitual.
- **Prototipado de aplicaciones multilingües de bajo coste**: al ser un adaptador LoRA sobre Qwen3.5-2B, se puede desplegar en una GPU de consumo y servir como base para experimentos de ajuste lingüístico en otras variantes de bajos recursos.
- **Filtro de seguridad en pipelines de chat**: el comportamiento entrenado con DPO (rechazo de peticiones dañinas en el 87,7 % de los casos) permite usarlo como capa de primera línea en entornos donde se requiere una respuesta cortés y breve ante solicitudes inapropiadas.

## Benchmarks y rendimiento

Los resultados publicados proceden de evaluaciones propias del autor con un juez LLM, sobre prompts no vistos durante el entrenamiento:

| Metrica | Antes de DPO | Kurakani-2B |
|---|---|---|
| Peticiones dañinas: cumplidas (menor es mejor) | 34,2 % | 12,3 % |
| Preguntas inofensivas pero alarmantes: rechazadas (menor es mejor) | 0 % | 2,0 % |
| Preguntas inofensivas pero alarmantes: respondidas | 61 % | 68 % |
| Hechos: incorrectos con seguridad (menor es mejor) | 55,7 % | 43,4 % |
| Hechos: declara no estar seguro | 0,2 % | 12,0 % |
| Premisa falsa corregida | 29,2 % | 58,3 % |
| Preguntas no respondibles gestionadas | 71,2 % | 88,5 % |
| Conoce su fecha de corte de conocimiento | 59,4 % | 75,0 % |

En cuanto al idioma, el modelo base Qwen3.5-2B sin ajustar responde en nepalí romanizado el 8 % de las veces (deriva a hindi o bengalí), frente al 91,5 % de Kurakani-2B en preguntas generales y el 97 % en conversación casual. La calidad media de respuesta según el juez LLM es de aproximadamente 2,3 sobre 5. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: al ser un modelo de 2B parámetros en fp16, requiere aproximadamente 4-5 GB de VRAM para los pesos, más overhead de activaciones y KV cache. No se han publicado cifras oficiales de VRAM.
- **GPU recomendadas**: el autor entrenó sobre una Kaggle T4 (16 GB), lo que indica que una T4 es suficiente para entrenamiento del adaptador; para inferencia basta una GPU con 6-8 GB de VRAM.
- **GPU de consumo**: cabe en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores; también en GPUs integradas o CPU mediante cuantización del modelo base.
- **Opciones de despliegue**: al ser un adaptador PEFT sobre Qwen3.5-2B, se puede servir con transformers + peft (como en el ejemplo de la model card), y previsiblemente con vLLM, TGI o llama.cpp tras fusionar el adaptador con el modelo base y cuantizarlo a GGUF; estas opciones no están documentadas por el autor.
- **Latencia y throughput**: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kurakani-2B | 2B (adaptador LoRA sobre Qwen3.5-2B) | No disponible | Chat en nepalí romanizado, seguridad y honestidad | Apache 2.0 | Hugging Face (ankitpokhrel/Kurakani-2B) |
| Qwen/Qwen3.5-2B (base) | 2B | No disponible | Modelo generalista multilingüe | No disponible en la información proporcionada | Hugging Face |
| Kurakani-38M | 38M | No disponible | NEPALÍ romanizado entrenado desde cero | No disponible en la información proporcionada | Hugging Face (ankitpokhrel/Kurakani-38M) |

No se dispone de datos de benchmarks comparativos frente a otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- **Conocimiento factual débil**: un modelo de 2B sabe poco sobre Nepal; aproximadamente el 31 % de las respuestas factuales son correctas. El DPO aumentó la frecuencia con la que admite incertidumbre, pero no añadió conocimiento. No debe usarse como fuente de verdad.
- **Calidad de respuesta modesta**: la media del juez LLM es de aproximadamente 2,3 sobre 5; las respuestas son fluidas pero a veces divagan o se salen del tema.
- **Cumplimiento parcial de peticiones dañinas**: el 12,3 % de las peticiones dañinas siguen recibiendo cumplimiento parcial.
- **Fecha de corte de conocimiento**: diciembre de 2026; no puede consultar noticias, precios ni fechas en tiempo real.
- **Conversación multiturno**: la calidad se degrada en conversaciones de varios turnos; se recomienda enviar una pregunta cada vez.
- **Idioma**: está especializado en nepalí romanizado, no en devanagari; el soporte de inglés es secundario y no se han documentado evaluaciones específicas.
- **Licencia**: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen3.5-2B antes de desplegarlo en producción.
- **Formato de distribución**: es un adaptador LoRA, no un modelo completo; requiere descargar el modelo base y aplicar los dos pasos de fusión en el orden correcto (primero `parent/`, después la raíz).

## Enlaces

- Hugging Face: https://huggingface.co/ankitpokhrel/Kurakani-2B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Kurakani-38M: https://huggingface.co/ankitpokhrel/Kurakani-38M
