# andyoneal/Gemma-4-12B-Offscript-LoRA

## Resumen

Gemma-4-12B-Offscript-LoRA es un adaptador LoRA de rango 32 en precisión BF16 (~250 MB) desarrollado por el usuario andyoneal sobre el modelo instruct `google/gemma-4-12B-it`. Su propósito es concreto: reducir la repetición estructural entre regeneraciones ("swipes") en tareas de rol y escritura creativa, sin elevar la temperatura de muestreo ni degradar la coherencia del texto. En el modelo base, dos swipes consecutivos siguen el mismo plan narrativo aproximadamente el 78% de las veces, y subir la temperatura a 1.5 no lo mitiga (la tasa de mismo plan se mantiene cerca del 80%).

El adaptador destila una regla de dos modelos en un único LoRA: en cada token de respuesta, el modelo pretrain (`google/gemma-4-12B`) aporta la distribución de siguiente token cuando su propio token más probable tiene una confianza inferior al 50%; en caso contrario se conserva la distribución del modelo instruct. La masa de probabilidad sobre tokens especiales y aperturas de línea con nombre de personaje se preserva siempre para mantener el formato de chat.

Se trata de un checkpoint experimental ("work in progress") entrenado sobre 166 escenas de rol en unos 11 minutos en una sola GPU. El autor lo publica tal cual porque ya funciona y facilita su reproducción, pero advierte de que presenta asperezas conocidas. Es relevante ahora porque ejemplifica una técnica de destilación forward-KL para controlar la diversidad de muestreo sin tocar el decodificador, y porque demuestra que un LoRA de menos de 300 MB puede modificar un comportamiento de generación medible en un modelo de 12B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer `Gemma4UnifiedForConditionalGeneration` (modelo base `google/gemma-4-12B-it`) |
| Parametros totales | No disponible para el adaptador; el modelo base es de 12B (rango LoRA 32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible para el adaptador; el modelo base puede cuantizarse tras fusionar (GGUF, vLLM, llama.cpp) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); fusionable a checkpoint estandar Gemma 4 12B |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 en BF16 de aproximadamente 250 MB, acoplado al modelo base `google/gemma-4-12B-it`. El modelo base utiliza la clase `Gemma4UnifiedForConditionalGeneration`, que requiere `transformers >= 5.25` y `peft`. El proceso de entrenamiento destila una regla de enrutado entre dos modelos: por cada token de respuesta, si el token más probable del modelo pretrain (`google/gemma-4-12B`) tiene confianza inferior al 50%, se usa su distribución; en caso contrario, se usa la del modelo instruct. La destilación se realiza mediante forward-KL, de modo que el LoRA aprende las probabilidades del "teacher" sin necesidad de ejecutar dos modelos de 12B en inferencia.

El dataset de entrenamiento es `Gryphe/Sonnet3.5-Charcard-Roleplay`, con 166 escenas de rol, y el entrenamiento completo duró aproximadamente 11 minutos en una sola GPU. Se trata, por tanto, de un piloto experimental (nombre interno del experimento: `switch50`), no de un modelo afinado a gran escala. La innovación técnica destacable es el mecanismo de enrutado por confianza del token top (umbral 50%) combinado con la preservación de la masa de probabilidad sobre tokens especiales y aperturas de línea con nombre de personaje, lo que mantiene el formato de chat aun alterando la distribución de tokens de contenido.

## Capacidades

- Generación de texto en inglés orientada a rol y escritura creativa.
- Aumento de la diversidad de respuestas entre regeneraciones (swipes) sin subir la temperatura.
- Mantenimiento del formato de chat: tokens especiales y aperturas de línea con nombre de personaje preservados.
- Respeto del estilo de diálogo de la escena: reduce la inserción forzada de comillas cuando el personaje no las usa (del 73-77% al 36%).
- Decodificación con el sampler estándar de Gemma 4 (`temperature=1.0`, `top_k=64`, `top_p=0.95`).
- Soporte de `enable_thinking=False` para chat de rol (el modo de razonamiento se desactiva).
- Capacidades heredadas del modelo base instruct (`google/gemma-4-12B-it`): razonamiento, código, matemáticas y tool calling, aunque el adaptador no las ha sido entrenado específicamente y no se documentan en la model card.
- Fusión del adaptador (`merge_and_unload`) para inferencia independiente en vLLM, llama.cpp o GGUF.

## Casos de uso

- Escritura de ficción interactiva por capítulos: el adaptador permite regenerar respuestas manteniendo la coherencia pero con planes narrativos distintos (48-52% de pares con mismo plan frente al 78% del base), lo que sirve para explorar variantes de una escena sin perder el tono.
- Generación de diálogos de personaje en videojuegos y novelas visuales: respeta el estilo de diálogo de cada personaje (incluida la ausencia de comillas) y evita que el modelo fuerce convenciones que el personaje no usa.
- Herramientas de rol con interfaz de "swipe": aplicaciones que ofrecen al usuario varias alternativas de respuesta pueden usar este LoRA para reducir respuestas redundantes sin tocar los parámetros de muestreo.
- Investigación sobre diversidad de muestreo: sirve como caso reproducible de destilación forward-KL para comparar el efecto del LoRA frente a subir la temperatura con el mismo presupuesto KL (0.93 nats/token en ambos casos).
- Evaluación de técnicas de destilación de modelos: el pipeline de dos modelos (pretrain/instruct) con regla de confianza es reutilizable para validar métodos de enrutado en otros modelos base.
- Servido con vLLM o llama.cpp: al fusionar el adaptador en un checkpoint estándar de Gemma 4 12B, se puede cuantizar y desplegar en producción con los motores habituales, aunque el uso previsto es investigación.

## Benchmarks y rendimiento

Evaluación sobre 46 escenas de rol no vistas durante el entrenamiento, comparando el base stock, el base "aplanado" con temperatura equivalente en KL (T = 3.54) y este LoRA. Las tasas de mismo plan se midieron por pares de swipes.

| Modelo / condicion | Pares con mismo plan | KL respecto a stock (nats/tok) | Respuestas rotas (de 460) | Añade comillas cuando el personaje no las usa (32 escenas) |
|---|---:|---:|---:|---:|
| Stock (`gemma-4-12B-it`, T=1.0) | 78% | 0.02 | ~14/460 | 73% |
| Stock aplanado con KL equivalente (T=3.54) | 66% | 0.93 | 27/460 | 77% |
| **Offscript LoRA (T=1.0)** | **48% - 52%** | **0.93** | **8/460** | **36%** |

Conclusiones del autor: el LoRA supera el aplanado por temperatura con el mismo presupuesto KL (14 puntos menos de pares con mismo plan, p = 0.003) y con muchas menos roturas de formato (8 frente a 27). No hay benchmarks estándar (MMLU, HumanEval, GSM8K) publicados en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base `google/gemma-4-12B`; no se proporcionan medidas concretas en la model card.
- GPU recomendadas: no especificadas. El entrenamiento del adaptador (166 escenas) se realizó en una sola GPU en 11 minutos; la inferencia con el modelo base fusionado requiere hardware capaz de alojar 12B en BF16.
- Cabe en GPU de consumo: no disponible; la viabilidad depende de la cuantización del checkpoint fusionado (GGUF), no documentada.
- Opciones de despliegue: `transformers` + `peft` para usar el adaptador en vivo; tras `merge_and_unload()` se obtiene un checkpoint estándar compatible con vLLM, llama.cpp y GGUF. Algunos motores aún no soportan overlays LoRA en vivo sobre `Gemma4UnifiedForConditionalGeneration`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en rol | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-12B-Offscript-LoRA (este) | LoRA r32 sobre 12B (~250 MB) | No disponible | 48-52% mismo plan; 8/460 roturas | Apache-2.0 | Hugging Face (16 descargas) |
| `google/gemma-4-12B-it` (base) | 12B | No disponible | 78% mismo plan; ~14/460 roturas | No disponible en la model card | Hugging Face (base) |
| `google/gemma-4-12B` (pretrain) | 12B | No disponible | 36% pares mismo plan en las mismas escenas | No disponible en la model card | Hugging Face (base) |
| Stock aplanado por temperatura (T=3.54) | 12B | No disponible | 66% mismo plan; 27/460 roturas | No disponible | Configuración de decodificación |

El resto de adaptadores LoRA de rol comparables no se ha identificado en la información disponible.

## Limitaciones y advertencias

- Checkpoint experimental ("work in progress"): entrenado con 166 escenas en 11 minutos; el autor advierte de asperezas conocidas.
- Solo inglés: la model card declara únicamente `en` como idioma. Hay riesgo de caracteres o scripts extranjeros en la generación (en el base stock se observaron ~14/460 respuestas con roturas de formato; el LoRA lo reduce a 8/460, pero no lo elimina).
- Riesgo de alucinación: no evaluado en la model card; las métricas miden diversidad y formato, no veracidad.
- Sesgos: no documentados. El dataset de entrenamiento es de rol y puede heredar sesgos de los personajes y del modelo base.
- Licencia Apache-2.0 en el adaptador, pero el uso comercial depende también de los términos del modelo base `google/gemma-4-12B-it`, que no se detallan en la información disponible.
- Requiere `transformers >= 5.25` y `peft`; el uso en vivo del LoRA sobre `Gemma4UnifiedForConditionalGeneration` no está soportado en todos los motores de inferencia y obliga a fusionar los pesos.
- No se especifican longitud de contexto, cuantizaciones validadas ni requisitos de VRAM; la calidad en producción con cuantización del checkpoint fusionado no está verificada.
- Las métricas de evaluación proceden de 46 escenas y 460 respuestas, una muestra pequeña con una única evaluación del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/andyoneal/Gemma-4-12B-Offscript-LoRA
- Modelo base instruct: https://huggingface.co/google/gemma-4-12B-it
- Dataset de entrenamiento: https://huggingface.co/datasets/Gryphe/Sonnet3.5-Charcard-Roleplay
