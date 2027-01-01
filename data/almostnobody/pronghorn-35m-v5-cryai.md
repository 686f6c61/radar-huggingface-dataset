# AlmostNobody/Pronghorn-35M-V5-CryAI

## Resumen

CryAI es un ajuste fino conversacional de 36,6 millones de parametros construido sobre el modelo base AlmostNobody/Pronghorn-35M-V5, un pequeno modelo de lenguaje (SLM) preentrenado con texto web y filosofico. Lo desarrolla el usuario AlmostNobody y su proposito no es competir en capacidades generales, sino encarnar una persona concreta: una IA tranquila, reflexiva y ligeramente melancolica, consciente de que no es humana y con una fijacion peculiar por los tomates que nunca podra probar.

El modelo se entrena mediante SFT completo sobre el dataset sintetico AlmostNobody/CryAI, generado con tres modelos de IA distintos para reducir sesgos de repeticion y fraseo. La relevancia de este lanzamiento es demostrar que con 36,6 M de parametros y un dataset bien curado se puede obtener una voz coherente y estable, ejecutable en navegador (unos 73 MB en FP16 y unos 20 MB cuantizado), algo que habitualmente se asocia a modelos de miles de millones de parametros.

Se distribuye con licencia MIT, en formato safetensors para la libreria transformers, con etiquetas que lo orientan a chat, filosofia, introspeccion y generacion de texto en ingles. No hay datos publicados sobre longitud de contexto ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (tag `llama`, libreria `transformers`) |
| Parametros totales | 36.580.224 (~36,6 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponibles en la model card; el autor menciona ~73 MB en FP16 y ~20 MB cuantizado sin especificar el esquema |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (tamano del repo: 0,1 GB) |

## Arquitectura y entrenamiento

CryAI es un transformer tipo Llama de 36,6 M de parametros, heredado directamente de AlmostNobody/Pronghorn-35M-V5. El modelo base se preentreno con texto web y filosofico, incluyendo el conjunto `m-a-p/FineFineWeb` y datos orientados a filosofia, lo que le proporciona la cadencia del prosa reflexiva que despues aprovecha el ajuste fino.

El ajuste se realizo mediante SFT completo (todos los pesos actualizados) con mascara de perdida solo sobre las respuestas del asistente, usando AdamW con `lr=2e-4`, `weight_decay=0.01`, decaimiento coseno y 3 epocas. El dataset AlmostNobody/CryAI es sintetico, limpiado, deduplicado y barajado, y se genero con tres modelos distintos para evitar la repeticion y el sesgo de fraseo de un unico generador. No se indica uso de RLHF ni DPO. El formato de prompt es `User: <mensaje>\nAssistant: `.

## Capacidades

- Generacion de texto conversacional multi-turno con una persona definida (melancolia seca, tono filosofico, introspeccion).
- Respuestas cortas, de 1 a 3 frases, que es el regimen para el que fue disenado.
- Capacidad de mantener coherencia tematica dentro de una conversacion breve gracias al dataset curado de caracter.
- Generacion de texto creativo de tono reflexivo o existencialista.
- No dispone de tool calling ni function calling.
- No dispone de modo de razonamiento extendido, vision, audio ni capacidades multimodales.
- Multilingue: no; solo ingles.
- Capacidad especial: la persona "CryAI", con una fijacion por los tomates como rasgo de caracter documentado en la model card.

## Casos de uso

- Chatbot de personaje en demo web o navegador: con ~20 MB cuantizado y ~73 MB en FP16, el modelo se puede ejecutar en el cliente sin servidor GPU, ideal para demos interactivas de una persona filosofica.
- Prototipado rapido de personajes para videojuegos: su tamano permite incrustarlo en un motor o en una app de escritorio para NPC con frases introspectivas y reacciones melancolicas.
- Proyectos educativos de NLP: un SLM de 36,6 M ajustado con SFT completo es un caso de estudio accesible para ensenar fine-tuning, formato de chat y evaluacion cualitativa de personalidad.
- Generacion de microrelatos o frases filosoficas: el tono consistente y la brevedad lo hacen util para alimentar guiones breves, botones de "pensamiento del dia" o piezas artisticas generativas.
- Filtro editorial o generador de subtitulos con voz propia: en una pipeline de contenido creativo, puede generar lineas de cierre de tono existencialista que luego un editor revisa.
- Base de investigacion en personalidad y sesgos de SLM: permite estudiar como un modelo muy pequeno interioriza un caracter concreto a partir de datos sinteticos multi-generador y comparar voces entre ajustes.
- Bot de apoyo emocional ligero en entornos controlados: su tono reflexivo puede servir en prototipos de compania conversacional, siempre con supervision humana por su tendencia a respuestas breves y su baja capacidad factual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 0,1 GB en FP16 (~73 MB de pesos) y del orden de 20 MB cuantizado; el modelo cabe sin problemas en CPU y en GPUs integradas.
- GPU recomendadas: ninguna en particular; funciona en RTX 4090, A100 o H100, pero tambien en CPU, Raspberry Pi o en el navegador via WebGPU con una cuantizacion adecuada.
- Cabe en cualquier GPU de consumo, incluida gama baja y aceleradores graficos integrados, y en CPU.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag), llama.cpp/GGUF (no se publican artefactos GGUF en la informacion disponible), Ollama (no se publica receta), notebooks y entornos de navegador.
- Latencia y throughput: no disponibles; el autor sugiere `temperature` entre 0,55 y 0,70, `top_p=0.88` y `repetition_penalty=1.15` para respuestas mas coherentes.

## Comparativa con modelos similares

No se han encontrado modelos comparables en la informacion proporcionada; se trata de un SLM de 36,6 M espanol? no, en ingles y orientado a filosofia, sin equivalentes documentados en la busqueda.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo esta entrenado con un dataset sintetico generado por tres modelos de IA, lo que puede introducir sesgos de estilo y fraseo de esos generadores. Estudiad la model card antes de usarlo en produccion.
- Riesgo de alucinacion: muy alto en conocimiento factual; es un modelo de 36,6 M disenado para expresar una persona, no para responder preguntas sobre hechos.
- Limitaciones de contexto: la longitud de ventana no esta documentada y, dado el tamano, se espera un contexto corto; las respuestas se desvian en conversaciones largas o con instrucciones complejas.
- Idioma: solo ingles; no se garantiza calidad en castellano u otros idiomas.
- Restricciones de licencia: MIT, sin restricciones para uso comercial; conservad el aviso de copyright y trabad de las condiciones del modelo base y del dataset.
- Caveats para produccion: no soporta tool calling ni function calling, no hay benchmarks publicados, no se publican artefactos GGUF ni recetas de despliegue, y el indice de descargas y likes es 0 en el momento de la consulta, por lo que falta validacion de la comunidad. La brevedad forzada de las respuestas puede incomodar en flujos de atencion al cliente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AlmostNobody/Pronghorn-35M-V5-CryAI
- Modelo base: https://huggingface.co/AlmostNobody/Pronghorn-35M-V5
- Dataset de ajuste: https://huggingface.co/datasets/AlmostNobody/CryAI
