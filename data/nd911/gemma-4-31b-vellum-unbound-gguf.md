# ND911/Gemma-4-31B-Vellum-Unbound-GGUF

## Resumen

Gemma-4-31B-Vellum-Unbound es un modelo de lenguaje multimodal de 30.697 millones de parámetros obtenido mediante la fusión (merge) de cuatro variantes de Gemma 4 31B. Lo publica el usuario ND911 en Hugging Face bajo licencia Gemma, y su propósito declarado es el roleplay sin censura y la escritura creativa de registro literario. El modelo parte de `google/gemma-4-31B-it` como ancla y combina deltas de tres derivados: un modelo abliterado/uncensored (scotoma-2), un modelo orientado a narración y ritmo de gamemaster (Equinox-31B) y un modelo afinado sobre prosa de Project Gutenberg (Gutenberg-31B).

La arquitectura subyacente es la de Gemma 4 31B: un transformer multimodal con torre de visión, vocabulario de 262.000 tokens y una ventana de contexto declarada de 262.000 tokens. La fusión se realiza con mergekit mediante una técnica DARE de deltas con drop rate 0,55, aplicada únicamente a los tensores de los bloques transformer (830 tensores); embeddings, torre de visión y norma final se copian literalmente del modelo base, lo que preserva la capacidad de visión.

El modelo se distribuye exclusivamente en formato GGUF, con 19 cuantizaciones desde BF16 (61,41 GB) hasta IQ2_XS (9,53 GB), más un proyector multimodal separado (`mmproj`) de 1,20 GB. Está pensado para ejecutarse en llama.cpp, LM Studio o KoboldCpp, y el autor indica que funciona cómodamente en una GPU de 24 GB con contexto moderado. Es relevante para quienes necesitan un modelo de rol conversacional de 31B con visión y contexto muy largo, sin las restricciones de alineamiento del modelo instruct original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4) con torre de visión; fusión DARE de deltas sobre bloques transformer |
| Parametros totales | 30.697.345.596 (30,7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.000 tokens (según model card) |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_NL, IQ4_XS, Q3_K_M, IQ3_M, IQ3_S, IQ3_XS, IQ3_XXS, Q2_K, IQ2_M, IQ2_S, IQ2_XS; proyector mmproj en f16 |
| Idiomas soportados | en (inglés) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | GGUF (llama.cpp); proyector multimodal GGUF separado |
| Vocabulario | 262.000 tokens |
| Tensores fusionados | 830 tensores de bloques transformer (1188 tensores totales) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo no se entrena desde cero: es una fusión de pesos. La receta, documentada en la model card, usa mergekit con una variante de DARE (drop-and-rescale de deltas). Para cada tensor de los bloques transformer se calcula el delta respecto a `google/gemma-4-31B-it`, se aplica una máscara de Bernoulli con probabilidad 0,55 y se reescala dividiendo por 0,55, y finalmente se combinan los deltas ponderados: 0,45 para scotoma-2, 0,35 para Equinox-31B y 0,20 para Gutenberg-31B. Los embeddings de tokens, la torre de visión y la norma final se copian sin modificar del base, decisión explícita del autor para evitar que el codificador de imagen produzca salidas incoherentes al mezclar tres padres.

No hay información sobre volumen de tokens de entrenamiento, composición del dataset ni etapas de RLHF o DPO, porque el proceso es una fusión y no un entrenamiento. Las capacidades heredadas provienen de los padres: el alineamiento instruct de Gemma 4, la eliminación de rechazos de scotoma-2 (modelo abliterado), el instinto narrativo de Equinox-31B (desarrollado por Latitude, equipo de AI Dungeon, junto con Gryphe) y el registro de prosa literaria de Gutenberg-31B, afinado sobre texto de Project Gutenberg. La fusión no es bit-reproducible: repetir la receta daría pesos ligeramente distintos, y el BF16 publicado es la versión canónica.

## Capacidades

- Generación de texto conversacional y narrativo de formato largo, con voz literaria y narración en segunda persona.
- Roleplay de personaje sostenido en escenas multi-turno, con memoria de detalles a lo largo de la conversación.
- Modo sin censura: ausencia de rechazos, elisiones y preámbulos moralizantes según el autor.
- Visión: procesa imágenes y las integra en la ficción o las describe; requiere cargar el `mmproj` f16 junto con la cuantización.
- Contexto largo de hasta 262.000 tokens para mantener escenas y personajes extensos.
- Escritura creativa en registro de época (medieval, preindustrial, baja fantasía).
- Capacidad instruct heredada del modelo base Gemma 4 31B-it (instrucciones generales, aunque el autor no la destaca).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles en la información proporcionada.
- Multilingüismo: limitado a inglés según la model card.

## Casos de uso

- Roleplay de personaje en producciones interactivas: el modelo mantiene un personaje coherente durante escenas largas gracias al contexto de 262.000 tokens y a la memoria de escena descrita por el autor; se usaría con una character card en el system prompt.
- Ficción interactiva y aventuras de texto: el delta de Equinox-31B aporta ritmo de gamemaster y consecuencias narrativas, adecuado para motores tipo AI Dungeon o narrativa ramificada.
- Escritura asistida de novela y relato: el registro de Gutenberg-31B produce prosa literaria con interioridad y ritmo novelesco en lugar de respuestas de asistente.
- Descripción de imágenes con voz de personaje: la torre de visión intacta permite que un personaje describa una imagen dentro de la ficción, útil en juegos de mesa digitales o experiencias narrativas con ilustraciones.
- Prototipado de personajes sin filtros para investigación sobre alineamiento y seguridad: al ser un modelo abliterado, sirve para estudiar comportamientos sin rechazo en entornos controlados.
- Generación de diálogo para videojuegos narrativos en local: al caber en una GPU de 24 GB en Q4_K_M, se puede desplegar en estaciones de trabajo sin depender de API en la nube.
- Simulación de escenarios de época para escritura histórica: el sesgo hacia entornos preindustriales y de baja fantasía encaja con la redacción de diálogos y descripciones de ambientación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 18,7 GB con Q4_K_M (recomendado por el autor) más 1,2 GB del proyector mmproj; unos 61,4 GB en BF16; entre 9,5 y 32,6 GB según la cuantización elegida.
- GPU recomendadas: el autor indica que funciona cómodamente en una única tarjeta de 24 GB con contexto moderado (por ejemplo, RTX 4090, RTX 3090, A10G, L4 de 24 GB). Para BF16 o contextos muy largos se necesitan A100 80 GB, H100 o configuraciones multi-GPU.
- Cabe en GPU de consumo: sí, en modelos de 24 GB con cuantizaciones Q4 o inferiores; las cuantizaciones IQ3 e IQ2 (9,5-15,3 GB) permiten tarjetas de 12-16 GB, con pérdida de calidad esperable.
- Opciones de despliegue: llama.cpp, LM Studio, KoboldCpp y cualquier frontend compatible con Gemma 4 y GGUF; requiere cargar el archivo `mmproj` para la modalidad de visión. vLLM y TGI no están mencionados en la información disponible para este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| Gemma-4-31B-Vellum-Unbound | 30,7B | 262.000 | Roleplay sin censura, prosa literaria, visión | gemma | GGUF |
| google/gemma-4-31B-it | no disponible | no disponible | Instruct general multimodal | gemma | no disponible |
| ReadyArt/gemma-4-31B-it-scotoma-2 | no disponible | no disponible | Uncensored / abliterated | no disponible | no disponible |
| LatitudeGames/Equinox-31B | no disponible | no disponible | Narración y gamemaster | no disponible | no disponible |
| nbeerbower/Gemma4-Gutenberg-31B | no disponible | no disponible | Prosa literaria (Project Gutenberg) | no disponible | no disponible |

Los tres derivados comparados son los propios padres del merge, por lo que la comparación es genealógica más que de rendimiento: Vellum-Unbound combina sus rasgos, mientras que cada padre aporta una sola dimensión (alineamiento, narración o prosa). No se dispone de datos de benchmarks ni de parámetros de los padres en la información proporcionada.

## Limitaciones y advertencias

- Modelo abliterado y sin censura: puede generar contenido violento, sexual o sensible; no es apto para aplicaciones dirigidas al público general sin filtros adicionales.
- Riesgo de alucinación: al ser una fusión de pesos sin entrenamiento adicional, hereda las alucinaciones del base y puede inventar detalles de escena o de imágenes.
- Idioma: solo inglés declarado; el rendimiento en castellano no está garantizado ni documentado.
- Licencia Gemma: el uso comercial está sujeto a los Gemma Terms of Use de Google, que imponen restricciones y obligaciones de atribución; revisar antes de desplegar en producción.
- La fusión no es bit-reproducible: los pesos publicados en BF16 son la referencia canónica y no se pueden regenerar de forma idéntica.
- Requiere una character card en el system prompt; sin ella el autor advierte que se obtiene prosa sin personaje definido.
- La visión depende de cargar el archivo `mmproj` f16; sin él, el modelo funciona solo como texto.
- No hay datos publicados de benchmarks, tool calling ni soporte de agentes; no asumir estas capacidades en producción.
- El contexto declarado de 262.000 tokens no viene acompañado de pruebas de degradación a longitudes extremas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ND911/Gemma-4-31B-Vellum-Unbound-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Padre uncensored: https://huggingface.co/ReadyArt/gemma-4-31B-it-scotoma-2
- Padre narrativo: https://huggingface.co/LatitudeGames/Equinox-31B
- Padre literario: https://huggingface.co/nbeerbower/Gemma4-Gutenberg-31B
- mergekit: https://github.com/arcee-ai/mergekit
- llama.cpp: https://github.com/ggml-org/llama.cpp
