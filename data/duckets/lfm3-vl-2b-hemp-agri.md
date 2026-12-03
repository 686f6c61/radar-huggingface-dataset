# Duckets/lfm3-vl-2b-hemp-agri

## Resumen

LFM3-VL-2B Hemp-Agri es un ajuste fino (fine-tune) del modelo vision-lenguaje LiquidAI/LFM3-VL-2B, publicado por el usuario Duckets en Hugging Face. El modelo parte de la base de 1.728.801.600 parámetros (~1,73 mil millones) de LiquidAI y añade un entrenamiento LoRA orientado a conocimiento agronómico, con especial énfasis en el cultivo de cáñamo y cannabis, además de interpretación de fotografías de plantas. El repositorio distribuye dos variantes (v3 y v4) en formato GGUF Q8_0, junto con el proyector multimodal oficial del modelo base.

El problema que aborda es la falta de conocimiento especializado en agricultura y cáñamo en los modelos generalistas de pequeño tamaño: el modelo base obtiene un 0 % en la categoría de producción de cáñamo de la batería de evaluación del autor, mientras que la variante v3 alcanza el 25 % y mejora la interpretación de fotografías nuevas de 0,5 a 3,5 sobre 5. La v4 corrige un fallo estructural del modo de razonamiento (etiquetas think) del modelo base, aunque a costa de retroceder en conocimiento y diagnóstico.

Es relevante ahora porque documenta de forma inusualmente transparente el ciclo de entrenamiento guiado por fallos (failure-driven training loop): cada resultado de benchmark, carencia e iteración queda registrado y se convierte en datos de entrenamiento de la siguiente versión. El modelo es pequeño (2B), cuantizado a Q8_0 y desplegable en hardware de consumo, lo que lo hace útil para prototipos de diagnóstico agrícola asistido por imagen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (base LiquidAI/LFM3-VL-2B); ajuste LoRA solo sobre el modelo de lenguaje, torre de visión congelada |
| Parametros totales | 1.728.801.600 (~1,73 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q8_0 (v3 y v4) |
| Idiomas soportados | no disponible (la model card está en inglés; no se declaran idiomas) |
| Licencia | other (heredada del modelo base; consultar términos de LiquidAI) |
| Formato de pesos | GGUF (lfm3vl-unsloth-v3-q8_0.gguf, lfm3vl-unsloth-v4-q8_0.gguf) + proyector mmproj-LFM3-VL-2B-Q8_0.gguf |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base LiquidAI/LFM3-VL-2B, un transformer multimodal con torre de visión y proyector. El ajuste se realizó con LoRA de rango 32 y alpha 64 aplicado únicamente al modelo de lenguaje; la torre de visión quedó congelada, por lo que se emplea el proyector mmproj oficial de LiquidAI sin modificaciones. El entrenamiento se ejecutó en Unsloth Studio sobre un conjunto principal de 15.241 filas de texto de temática agronómica y de cáñamo, más 56 filas de corrección redactadas específicamente contra los fallos detectados en la evaluación de la versión anterior (diferenciales de diagnóstico, comprobaciones de riego y decaimiento, movilidad de nutrientes, datos de semilla de cáñamo y unidades de dosis de siembra). No hubo entrenamiento con imágenes: lo enseñado es el conocimiento para interpretar lo que ve el modelo base.

La variante v4 se reentrenó para corregir un defecto estructural del modo de razonamiento: la plantilla de chat de esta familia abre un bloque think en el prompt de generación y el entrenamiento de v3 colocaba las respuestas dentro de ese bloque abierto, lo que en LM Studio con razonamiento activado podía dejar la respuesta vacía. v4 entrena con completaciones que cierran primero el bloque think, más 300 trazas de razonamiento redactadas a mano. El autor publica ambas versiones para que el compromiso sea inspeccionable. El método completo se documenta en el repositorio "The Failure-Driven Training Loop".

## Capacidades

- Generación de texto y respuesta a preguntas sobre producción de cáñamo, cannabis y agricultura general.
- Interpretación de fotografías de plantas (diagnóstico visual) usando la torre de visión del modelo base; en el conjunto de fotos nuevas retenidas alcanza 3,5/5, el mejor de su familia según el autor.
- Diagnóstico diferencial de problemas de cultivo (clorosis interveinal, riego, movilidad de nutrientes).
- Conocimiento de datos de semilla de cáñamo y unidades de dosis de siembra.
- Modo de razonamiento (etiquetas think) con corrección estructural en v4.
- Conversación multi-turno (etiqueta conversational en el repositorio).
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible más allá del modo think.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Asistente de diagnóstico agronómico por imagen: el productor sube una foto de una hoja o planta y el modelo propone un diferencial (por ejemplo, clorosis interveinal frente a deficiencia de nitrógeno), apoyándose en la torre de visión congelada y en el conocimiento agronómico inyectado por LoRA.
- Consulta de producción de cáñamo: responder preguntas sobre densidad de siembra, dosis de semilla y manejo del cultivo; la v3 es la versión recomendada para conocimiento y diagnóstico según el autor.
- Triaje de riego y estrés hídrico: comprobaciones de decaimiento (droop) y pautas de "comprobar antes de regar", entrenadas explícitamente en las filas de corrección.
- Prototipado en hardware de consumo: al ser un GGUF Q8_0 de ~2B, puede ejecutarse en portátiles o estaciones con GPU modesta para demos y validación de producto antes de escalar a modelos mayores.
- Evaluación comparativa de pipelines de ajuste: sirve como caso de estudio reproducible del ciclo fallo-entrenamiento-evaluación, útil para equipos que diseñan sus propios bucles de mejora con LoRA y Unsloth.
- Base para futuros ajustes especializados: al estar en GGUF y con el proyector oficial separado, se integra en flujos de llama.cpp/Ollama/LM Studio para añadir capas de conocimiento de dominio sin reentrenar la visión.

## Benchmarks y rendimiento

Resultados del banco juzgado de 28 preguntas (acierto = 1, parcial = 0,5), más AgXQA-30 y un conjunto retenido de 5 fotos verificadas como ausentes de los datos de entrenamiento:

| Modelo | Ponderado /28 | Ag general | Diagnóstico | Conocimiento | Producción cáñamo | AgXQA /30 | Fotos nuevas /5 |
|---|---|---|---|---|---|---|---|
| MiniCPM5-2B hemp-agri v5 (referencia) | 20,5 | 71,4 % | 72,2 % | 85,0 % | 25,0 % | 29 | — (solo texto) |
| LFM3-VL-2B hemp-agri v3 (este modelo) | 17,0 | 42,9 % | 66,7 % | 75,0 % | 25,0 % | 22 bruto | 3,5 |
| LFM3-VL-2B hemp-agri run 1 | 16,0 | 57,1 % | 50,0 % | 65,0 % | 50,0 % | 22 bruto (≥26 sustantivo) | 1,5 |
| LFM3-VL-2B base | 15,5 | 57,1 % | 66,7 % | 55,0 % | 0,0 % | 30 | 0,5 |
| LFM3-VL-2B MLX tune (mismos datos) | 14,5 | 28,6 % | 50,0 % | 75,0 % | 25,0 % | 23 | 1,5 |

La v4 obtuvo 14,0/28: corrige estructuralmente el problema del bloque think, sube producción de cáñamo del 25 % al 50 % y AgXQA de 22 a 23/30, pero retrocede en conocimiento (75 % → 55 %), diagnóstico (66,7 % → 50 %) y lectura de fotos nuevas (3,5 → 1,0/5). Fallos persistentes registrados: aritmética de productos fertilizantes (confunde el total de nutrientes con la cantidad de producto), una identificación de plaga plana frente a los signos descritos, un ítem de motas blancas sin tratarse como diferencial, una dosis de tratamiento de semilla y un VPD cuya conversión es correcta pero cuya fórmula falla.

## Requisitos de hardware

- VRAM estimada: un GGUF Q8_0 de ~1,73 B ocupa del orden de 2 GB para los pesos del lenguaje, más el proyector mmproj Q8_0 y el contexto; en la práctica, unos 3-4 GB de VRAM para inferencia cómoda (estimación a partir del tamaño del archivo, no dato publicado).
- GPU recomendadas: cualquier GPU de consumo con 6-8 GB o más (RTX 3060, 4060, 4070, 4090); en profesional, A100/H100 sobran para este tamaño.
- Cabe en GPU de consumo: sí, con margen amplio incluso en tarjetas de gama media.
- Opciones de despliegue: llama.cpp, LM Studio (el autor prueba explícitamente en LM Studio con razonamiento activado), Ollama y otros runners compatibles con GGUF; requiere cargar el mmproj junto al modelo para visión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Ponderado /28 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-VL-2B hemp-agri v3 (este) | ~1,73 B | no disponible | 17,0 | other | GGUF en HF |
| LFM3-VL-2B hemp-agri v4 (este) | ~1,73 B | no disponible | 14,0 | other | GGUF en HF |
| LFM3-VL-2B base (LiquidAI) | ~1,73 B | no disponible | 15,5 | other | HF |
| MiniCPM5-2B hemp-agri v5 (referencia del autor) | ~2 B | no disponible | 20,5 | no disponible | no disponible |
| LFM3-VL-2B MLX tune (mismos datos) | ~1,73 B | no disponible | 14,5 | no disponible | no disponible |

El modelo de referencia MiniCPM5-2B hemp-agri v5 supera a este en el banco ponderado (20,5 frente a 17,0) y en AgXQA (29 frente a 22), aunque es solo texto y no interpreta fotos.

## Limitaciones y advertencias

- La licencia es "other" y hereda las condiciones del modelo base LiquidAI/LFM3-VL-2B; es imprescindible revisar los términos de LiquidAI antes de cualquier uso comercial.
- Riesgo de alucinación en datos agronómicos concretos: el propio autor registra fallos persistentes en aritmética de fertilizantes, dosis de tratamiento de semilla y una fórmula de VPD, por lo que no debe usarse como única fuente en decisiones de dosificación.
- Regresión en conocimiento y diagnóstico en v4 respecto a v3; el autor recomienda v3 para conocimiento y diagnóstico y v4 solo por la corrección del modo think.
- El ajuste es solo de texto: la torre de visión no se entrenó, de modo que la interpretación de imágenes depende enteramente del modelo base.
- Caída del rendimiento en agricultura general (57,1 % → 42,9 % en v3): el lote de corrección penaliza lo que no ataca directamente.
- Idiomas soportados no declarados; la model card y los datos están en inglés, por lo que el rendimiento en castellano no está verificado.
- Longitud de contexto no disponible; conviene validarla empíricamente antes de usarla en conversaciones largas.
- El modo de razonamiento puede dejar respuestas vacías en v3 con thinking activado en LM Studio; usar v4 o desactivar el razonamiento.
- Sesgos conocidos: no documentados en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Duckets/lfm3-vl-2b-hemp-agri
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Caso de estudio del sistema de entrenamiento (Failure-Driven Training Loop): https://github.com/Franzferdinan51/small-model-training-system
