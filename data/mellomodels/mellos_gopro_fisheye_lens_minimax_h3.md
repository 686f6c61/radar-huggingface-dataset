# MelloModels/Mellos_Gopro_Fisheye_Lens_Minimax_H3

## Resumen
Mello's GoPro Style Fisheye LoRA (MiniMax H3) es un adaptador LoRA de bajo rango creado por MelloModels para el modelo base de generación de vídeo MiniMaxAI/MiniMax-H3. No es un modelo independiente, sino un "look de cámara": induce en los vídeos generados la estética de una GoPro con lente ojo de pez, ángulos frontales muy abiertos, sujetos pegados a la lente y energía de selfie o POV con vídeo de aspecto VHS ruidoso. El adaptador se publicó en Hugging Face el 28 de diciembre de 2026 y ocupa 0,4 GB en el repositorio.

El problema que resuelve es acotado pero práctico: aplicar un estilo visual concreto sin reentrenar el modelo base. Se activa con la palabra de disparo `F1ish5y5` y el autor recomienda un peso de 0,85, el único valor que dice haber probado. La licencia declarada es la MiniMax-H3 Community License Agreement, heredada del modelo base, y el autor indica que puede combinarse con otros LoRAs suyos. Es relevante para creadores que buscan un look reconocible de cámara deportiva sin montar un pipeline propio: el autor ofrece demos en su propia aplicación web.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre MiniMaxAI/MiniMax-H3 (arquitectura del modelo base no disponible) |
| Parámetros totales | No disponible (repositorio de 0,4 GB; no se detalla el rango ni el número de parámetros entrenables) |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MiniMax-H3 Community License Agreement (`license: other`) |
| Formato de pesos | No disponible (no se especifica en la información publicada; el pipeline es `text-to-video`) |

## Arquitectura y entrenamiento
Se trata de un LoRA, es decir, un adaptador de bajo rango que se aplica sobre los pesos del modelo de difusión de vídeo MiniMax-H3. El autor indica que "porterizó" este adaptador desde Wan, otro modelo de generación de vídeo, y que lo consideró aceptable. Esto implica que el entrenamiento original se hizo para Wan y luego se transfirió el adaptador a los formatos esperados por MiniMax-H3, aunque la model card no detalla el proceso de transferencia, el rango, los datos de entrenamiento ni la composición del dataset.

El único hiperparámetro explícito es la palabra de disparo (`F1ish5y5`) y el peso de aplicación recomendado (0,85). No hay información sobre RLHF, DPO, número de pasos, tasa de aprendizaje, ni sobre el tamaño de los vídeos de entrenamiento. El adaptador no modifica la arquitectura del modelo base: solo ajusta los efectos de un estilo visual concreto (ángulo abierto, distorsión de aparición de ojo de pez, estética de vídeo doméstico).

## Capacidades
- Generación de vídeo de estilo GoPro con lente ojo de pez: distorsión perimetral, ángulo frontal amplio y sensación de cámara deportiva.
- Estética VHS con ruido y grano apreciable, además de cámara en mano.
- Composición de tipo selfie y POV: personas inclinándose hacia la lente, planos cercanos con gran profundidad.
- Combinabilidad con otros LoRAs del mismo autor, como se ve en los demos con personajes de Zootopia y Kung Fu Panda.
- Soporte de audio: los demos enlazados incluyen pista de sonido (`-audio.mp4`), lo que indica que el pipeline base de MiniMax-H3 puede generar audio, aunque la ficha del LoRA no documenta el control sobre este.
- No es un adaptador de personajes: el autor lo describe explícitamente como un "look de cámara", no como un LoRA de personaje.
- Capacidades de razonamiento, código, matemáticas, tool calling o agentes no aplican: no es un modelo de lenguaje.

## Casos de uso
- Contenido de acción para redes sociales: generar clips de deportes extremos con estética de cámara de casco (enduro, skate, escalada) usando la palabra de disparo `F1ish5y5` en el prompt y el peso recomendado de 0,85.
- Publicidad con formato selfie/POV: anuncios de productos donde el protagonista se acerca a la cámara y habla al objetivo, con planes amplios y distorsión de ojo de pez que refuerzan la sensación de inmediatez.
- Vlogs de viaje con look retro: aplicar ruido VHS y grano sobre escenas de viaje para conseguir una estética deliberadamente analógica y amateur.
- Prototipado de storyboards visuales: equipos de producción pueden generar referencias con la estética exacta que quieren recrear con una GoPro física antes de rodar, ahorrando costes de localización y pruebas de cámara.
- Contenido de terror o found footage: el ángulo de ojo de pez y el ruido VHS son la combinación clásica del subgénero; el adaptador permite generar pruebas de plano con furgonetas, tormentas o colapsos, como en los demos.
- Combinación de estilos con LoRAs de personaje: el autor muestra demos de personajes de Zootopia y Kung Fu Panda con el look de cámara GoPro, útil para equipos de marketing que quieren mantener un personaje de marca con un estilo visual concreto.
- Generación de clips de cocina o manualidades desde el punto de vista del operador: el demo "Stir fry POV" ilustra el encuadre típico de una cámara frontal sobre la encimera, práctico para recetarios en vídeo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El autor no aporta métricas cuantitativas, comparativas numéricas ni evaluaciones automáticas; solo enlaza demos cualitativos en vídeo y en Civitai.

## Requisitos de hardware
- VRAM estimada: no disponible. El adaptador pesa 0,4 GB, pero los requisitos vienen determinados por el modelo base MiniMax-H3, del que no se publican cifras en la información proporcionada.
- GPUs recomendadas: no disponible. El autor sugiere ejecutar los demos en su servicio web si no se dispone de hardware local.
- Cabe en GPU de consumo: no disponible, depende del modelo base y de la precisión de ejecución, datos no publicados.
- Opciones de despliegue: no se documenta en la ficha; la etiqueta de librería es `minimax-h3` y el pipeline `text-to-video`, pero no se listan vLLM, llama.cpp, Ollama, TGI ni ComfyUI en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|
| Mello's GoPro Style Fisheye LoRA (MiniMax H3) | LoRA sobre MiniMax-H3 | MiniMax-H3 Community License | Hugging Face, 39 descargas, 2 likes | Adaptador de estilo de cámara portado desde Wan |
| LoRA GoPro original para Wan | LoRA sobre Wan | No disponible | No disponible | El autor indica que este adaptador es un "port" de un LoRA suyo anterior para Wan; no se enlaza en la información proporcionada |
| Modelo base MiniMaxAI/MiniMax-H3 | Modelo de text-to-video | MiniMax-H3 Community License | Hugging Face | Modelo sobre el que se aplica el adaptador; specs no disponibles en esta ficha |

No se dispone de más comparativas fiables: no se conocen otras LoRAs de lente ojo de pez publicadas para MiniMax-H3 en la información disponible.

## Limitaciones y advertencias
- Es un adaptador de estilo, no un modelo completo: requiere descargar y ejecutar MiniMax-H3 con los pesos y el formato correctos, algo no documentado aquí.
- Sesgos conocidos: no documentados; los demos muestran mayoritariamente gatos, escenas de acción y personajes antropomórficos, sin análisis de sesgo.
- Riesgo de alucinación visual: como todo modelo de difusión de vídeo, puede producir anatomías incorrectas, texto ilegible y continuidad deficiente entre fotogramas; el ruido VHS puede enmascarar parcialmente esos defectos.
- El peso recomendado (0,85) es el único que el autor declara haber probado; con otros valores el efecto puede degradarse.
- Licencia: hereda la MiniMax-H3 Community License Agreement, que puede imponer restricciones al uso comercial; conviene revisar el enlace oficial antes de usarla en producción.
- El autor advierte de que los pesos no están documentados en detalle (no hay formato, rango ni proceso de entrenamiento), lo que dificulta reproducir o auditar el adaptador.
- El idioma de las instrucciones no está especificado; las capacidades multilingües del modelo base no se detallan.
- La ficha no incluye el prompt de ejemplo completo ni los parámetros de inferencia (sampler, pasos, resolución), excepto el trigger y el peso.

## Enlaces
- Hugging Face del adaptador: https://huggingface.co/MelloModels/Mellos_Gopro_Fisheye_Lens_Minimax_H3
- Modelo base MiniMaxAI/MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Licencia: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
- Demos y aplicación del autor: https://app.melloai.art/
- Prompts de los demos en Civitai: https://civitai.red/models/3096923/
