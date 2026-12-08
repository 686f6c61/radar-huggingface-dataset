# divinetribe/Vision-Narrator-0.8B-4bit-mlx

## Resumen

Vision Narrator 0.8B (4-bit MLX) es un modelo de visión-lenguaje afinado por divinetribe a partir de Qwen/Qwen3.5-0.8B, con 852.985.920 parámetros totales (unos 853 millones). Su propósito es responder, en una sola frase hablada, a las preguntas que personas ciegas o con baja visión hacen sobre lo que tienen delante: si una luz está encendida, cuánto suma una factura o qué dice una pantalla. Es el modelo que impulsa la aplicación RealTime AI Cam, disponible en App Store y Google Play, y que funciona íntegramente en el dispositivo.

La relevancia del modelo está en su tamaño y en su enfoque de entrenamiento: en lugar de describir la imagen completa, la versión v09 se ha reentrenado con el conjunto VizWiz para colocar la respuesta primero (un sí/no, un número, un color o el texto impreso) y añadir contexto solo si aporta. El resultado es un modelo de aproximadamente 620 MB que cabe en un teléfono de 2022 (probado en un iPhone 14 Pro Max) y que responde sin conexión.

Técnicamente combina una torre de visión a precisión completa con una mitad lingüística cuantizada a 4 bits (afín, tamaño de grupo 64), empaquetada en formato MLX para Apple Silicon. La licencia es Apache 2.0 y el idioma declarado es únicamente inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language basada en transformer Qwen3.5 (tag `qwen3_5`), torre de visión a precisión completa más LLM cuantizado |
| Parámetros totales | 852.985.920 (unos 853 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 4 bits en la mitad lingüística (afín, group size 64); torre de visión a precisión completa; el autor documenta que 8 bits en visión baja la precisión al 96,2 % y 4 bits al 91,5 % |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX (`mlx`, `safetensors`); repositorio de 1,3 GB |
| Modelo base | Qwen/Qwen3.5-0.8B (relación: finetune) |
| Ajuste | LoRA sobre el modelo base |
| Pipeline | image-text-to-text |
| Tamaño en dispositivo | Aproximadamente 620 MB |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-0.8B y le añade una torre de visión, manteniendo esta última en precisión completa mientras la parte lingüística se cuantiza a 4 bits con cuantización afín y tamaño de grupo 64. El autor justifica esta decisión con datos: comprimir la visión degrada la lectura de importes monetarios, con una precisión del 96,2 % a 8 bits y del 91,5 % a 4 bits frente a la precisión completa. El ajuste se realizó mediante LoRA sobre el modelo base, según los tags del repositorio.

El entrenamiento de la versión v09 se centró en preguntas reales que personas ciegas formularon sobre fotos tomadas por ellas mismas, extraídas del conjunto VizWiz VQA. El objetivo era corregir el comportamiento de versiones anteriores, que describían la escena completa independientemente de la pregunta. No se especifican en la información disponible el número de tokens de entrenamiento, la composición completa del dataset ni si se emplearon técnicas de RLHF o DPO. El autor sí documenta una evaluación sobre 295 preguntas de VizWiz cuyas fotos quedaron fuera del entrenamiento, con la métrica estándar de VizWiz (acuerdo con 10 respuestas humanas).

## Capacidades

- Generación de texto e image-to-text: descripción de escenas, objetos y su localización espacial.
- Respuesta a preguntas visuales (VQA) con la respuesta en primer lugar: sí/no, números, colores, nombres o texto impreso.
- Lectura de documentos: identificación de qué es un documento, quién lo envía, el importe y las consecuencias de no pagarlo.
- Modo de descripción de escena con referencias espaciales ("a tu izquierda", "justo delante").
- Reconocimiento de que no puede responder: declara explícitamente cuando la foto es demasiado oscura, está cortada o no muestra la respuesta, y sugiere cómo repetir la captura.
- Conversación de un solo turno orientada a accesibilidad, con dos system prompts predefinidos (modo pregunta y modo descripción).
- Ejecución totalmente offline en dispositivo (Apple Silicon, iOS y Android mediante MLX).
- Capacidades multilingües: no disponibles; solo inglés.
- Tool calling, function calling, agentes y razonamiento multi-paso: no documentados en la información disponible.

## Casos de uso

- Asistencia a personas ciegas o con baja visión: el modelo responde en una frase corta a preguntas como "¿está encendida esta luz?" o "¿está llena esta taza?", con la respuesta primero, lo que permite consumirla por voz de forma inmediata.
- Lectura de correspondencia y facturas: identifica el tipo de documento, el remitente, el importe y la fecha de vencimiento, y advierte de las consecuencias del impago; útil para gestionar correo físico sin ayuda externa.
- Verificación de estado de electrodomésticos: comprueba si un piloto está encendido, si un depósito necesita agua o si un dispositivo muestra algún indicador luminoso, con respuestas de sí/no de alta precisión (62,5 % en preguntas de sí/no en la evaluación del autor).
- Lectura de pantallas y displays: determina si una pantalla está encendida, apagada o muestra texto, y avisa cuando la imagen es demasiado borrosa para leerla.
- Aplicaciones móviles de accesibilidad en producción: al ocupar unos 620 MB y ejecutarse offline en un iPhone 14 Pro Max, puede integrarse en apps iOS y Android sin depender de la nube ni de la conectividad del usuario.
- Descripción de entornos para orientación: describe qué hay delante y a los lados con referencias espaciales, lo que ayuda a situarse en una habitación o a localizar objetos cercanos.
- Revisión de calidad de captura: el modelo indica cuándo la foto está cortada o mal iluminada y sugiere cómo repetirla, lo que reduce la frustración en flujos de captura guiada.

## Benchmarks y rendimiento

Evaluación sobre 295 preguntas de VizWiz con fotos excluidas del entrenamiento, métrica estándar de VizWiz (acuerdo con 10 respuestas humanas):

| Métrica | v08 | v09 |
|---|---|---|
| Precisión global | 46,1 % | 66,4 % |
| Preguntas de sí/no | 10,9 % | 62,5 % |
| Preguntas numéricas | 47,3 % | 61,3 % |
| Otras preguntas | 50,2 % | 60,7 % |
| Acierta al decir "no puedo saberlo" en fotos sin respuesta | 78,0 % | 92,0 % |
| Coloca la respuesta primero | 34,6 % | 65,8 % |

Prueba de descripción de escenas: 192/200 hechos correctos en v09 frente a 194/200 en v08. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: el modelo pesa aproximadamente 620 MB en su formato de 4 bits, por lo que la inferencia requiere del orden de 1 GB de memoria unificada o VRAM, sin contar el contexto y los buffers de la torre de visión.
- GPU recomendadas: Apple Silicon (probado en iPhone 14 Pro Max); el formato MLX está orientado a chips de Apple. Para GPU NVIDIA no se documenta soporte en la información disponible.
- Cabe en GPU de consumo: sí, por tamaño; en el ecosistema Apple cabe en iPhone y iPad recientes. No se documenta compatibilidad con RTX 4090, A100 o H100.
- Opciones de despliegue: `mlx-vlm` (librería declarada, con `load`, `generate` y `apply_chat_template`); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor solo indica que funciona completamente offline en un iPhone 14 Pro Max.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vision Narrator 0.8B 4-bit MLX | 853 M | No disponible | VQA de accesibilidad, on-device, inglés | Apache 2.0 | Hugging Face, app iOS y Android |
| Qwen/Qwen3.5-0.8B (base) | 0,8 B | No disponible | LLM multimodal base sin ajuste específico | No disponible en la información | Hugging Face |
| Otros modelos de accesibilidad visual de tamaño similar | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- Idioma: solo inglés; no hay soporte documentado de castellano ni de otros idiomas.
- Punto débil conocido: la dirección del ascensor. Ante "¿el ascensor sube o baja?" suele responder que no puede saberlo; con la pregunta reformulada ("¿qué flecha está iluminada?") acierta la mayoría de las veces. El autor anuncia que la próxima versión abordará los indicadores de dirección.
- Precisión global limitada: un 66,4 % en VizWiz implica que aproximadamente uno de cada tres casos no coincide con el consenso humano; no es adecuado como única fuente de información en decisiones críticas.
- Riesgo de alucinación mitigado pero no eliminado: el modelo está entrenado para decir "no puedo saberlo" (92 % de acierto en fotos sin respuesta), pero sigue siendo un modelo generativo y puede producir descripciones plausibles e incorrectas.
- Dependencia de la calidad de la imagen: fotos oscuras, borrosas o recortadas degradan la respuesta; el modelo lo advierte, pero no lo corrige.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-0.8B y de los datos de VizWiz empleados en el ajuste.
- Ecosistema restringido: el formato MLX limita el despliegue a hardware Apple; no se documentan alternativas GGUF, ONNX o para GPU NVIDIA.
- Sin datos publicados de contexto máximo, latencia ni throughput, lo que dificulta planificar despliegues en producción más allá del escenario móvil documentado.
- Audiencia específica: el modelo está optimizado para accesibilidad y respuestas breves; no es una elección adecuada para tareas generales de razonamiento, código o matemáticas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/Vision-Narrator-0.8B-4bit-mlx
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Código fuente en GitHub: https://github.com/nicedreamzapp/RealTimeAICam
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- App Store (iPhone): https://apps.apple.com/us/app/realtime-ai-cam/id6751230739
- Google Play (Android): https://play.google.com/store/apps/details?id=com.mattmacosko.realtimeaicam
- Dataset VizWiz VQA: https://vizwiz.org/tasks-and-datasets/vqa/
- Paper VizWiz (arXiv:1802.08218): https://arxiv.org/abs/1802.08218
- Paper relacionado (arXiv:2002.08565): https://arxiv.org/abs/2002.08565
