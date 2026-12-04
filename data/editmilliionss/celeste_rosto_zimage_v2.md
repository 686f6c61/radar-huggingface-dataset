# editmilliionss/celeste_rosto_zimage_v2

## Resumen

Celeste — Rosto v2 es un adaptador LoRA de tipo text-to-image para el modelo base Tongyi-MAI/Z-Image-Turbo, desarrollado por el usuario editmilliionss. Su función es incorporar el rostro de un personaje ficticio concreto, "Celeste", una influenciadora digital generada íntegramente por IA, de modo que el modelo base pueda reproducir sus rasgos faciales de forma consistente en distintas generaciones. Se trata de un LoRA de personaje, no de un modelo autónomo: requiere cargarse sobre Z-Image-Turbo para funcionar.

El adaptador se activa mediante la palabra gatillo `celesteface` y está pensado para combinarse con un segundo LoRA de cuerpo del mismo personaje (`celestezx`), lo que permite generar retratos y figuras completas coherentes. El repositorio ocupa 0,2 GB y contiene un único archivo safetensors. La licencia declarada es Apache 2.0, heredada en la práctica de las condiciones del modelo base.

Es relevante para quienes trabajen con pipelines de generación de imágenes de personajes consistentes sobre Z-Image-Turbo, un modelo de difusión turbo orientado a inferencia rápida con pocos pasos. No obstante, el adaptador tiene un uso muy específico y no aporta capacidades generales más allá de la identidad facial del personaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusión Z-Image-Turbo |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, precisión no declarada) |
| Idiomas soportados | no disponible (los prompts del modelo base; la model card está en portugués) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`celeste_rosto_zimage_v2.safetensors`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA entrenado sobre Tongyi-MAI/Z-Image-Turbo, un modelo de difusión text-to-image de la familia Z-Image. El LoRA modifica un subconjunto de pesos del modelo base para especializarlo en la identidad facial del personaje Celeste. Según la model card, el entrenamiento se realizó con 77 imágenes de primer plano (close-ups): 54 generadas en distintos ángulos y 23 recortes reales, durante 3000 pasos. La configuración de entrenamiento indicada es resolución 1224×1536, 8 pasos de muestreo y CFG 1, coherente con el modo turbo del modelo base.

No se detalla el rango del LoRA, la tasa de aprendizaje, el optimizador ni la composición exacta del dataset más allá del recuento de imágenes. La fuerza recomendada de aplicación es 0,8, y se sugiere combinarlo con el LoRA de cuerpo `celestezx` a fuerza 0,5. La model card incluye además una recomendación de prompting orientada a la textura de la piel ("matte dry skin, visible pores, freckles across nose and cheeks, green-hazel eyes, no oil, no shine") y la indicación de añadir "no glasses" para evitar gafas.

## Capacidades

- Generación de retratos del personaje Celeste con identidad facial consistente mediante la palabra gatillo `celesteface`.
- Integración con el LoRA de cuerpo del mismo personaje para generar figuras completas.
- Control de rasgos faciales específicos descritos en la model card: pecas en nariz y mejillas, ojos verde-avellana.
- Ajuste de textura de piel mediante prompting negativo/positivo (piel mate, poros visibles, sin brillo).
- Generación en modo turbo: 8 pasos con CFG 1, lo que implica inferencia rápida.
- No soporta tool calling, agentes ni razonamiento multi-paso; es un adaptador exclusivamente de imagen.
- Capacidades multilingües: no disponibles; depende del tokenizador de texto del modelo base.

## Casos de uso

- Generación de retratos de personaje consistente: usar `celesteface` a fuerza 0,8 sobre Z-Image-Turbo para producir múltiples retratos de Celeste con rasgos estables entre generaciones, útil para mantener una identidad visual en una serie de imágenes.
- Creación de contenido para redes sociales de un personaje ficticio: generar fotos de estilo realista de la influenciadora digital con la textura de piel recomendada en la model card, adecuado para publicaciones periódicas de una cuenta de personaje.
- Combinación rostro-cuerpo: cargar simultáneamente `celesteface` (0,8) y `celestezx` (0,5) para generar planos de cuerpo completo con coherencia facial, escenario para el que el autor diseñó explícitamente el adaptador.
- Variaciones de ángulo y encuadre: al haberse entrenado con 54 imágenes generadas en varios ángulos, el LoRA permite explorar poses y perspectivas del rostro manteniendo la identidad, útil en hojas de personaje o turnarounds.
- Prototipado rápido de personajes para narrativa o videojuegos: con 8 pasos y CFG 1, la generación es lo bastante rápida para iterar sobre bocetos de personaje antes de un modelado o ilustración final.
- Pruebas de pipelines de difusión turbo: sirve como caso de prueba para validar la carga de LoRAs de personaje sobre Z-Image-Turbo en herramientas como ComfyUI o Diffusers, verificando la aplicación de fuerza y palabra gatillo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma específica; depende del modelo base Z-Image-Turbo, no del LoRA (0,2 GB de pesos adicionales).
- GPU recomendadas: no disponibles en la información proporcionada; el modelo base turbo con 8 pasos y CFG 1 está orientado a inferencia ligera, pero no se confirman requisitos concretos.
- ¿Cabe en GPU de consumo? No confirmado; el reducido tamaño del LoRA (0,2 GB) no es el factor limitante, sino el modelo base.
- Opciones de despliegue: no disponibles de forma explícita; por el formato safetensors y la naturaleza del modelo base, es compatible con ecosistemas tipo Diffusers o ComfyUI, aunque la model card no lo especifica.
- Latencia y throughput: no disponibles; la configuración de 8 pasos y CFG 1 sugiere inferencia rápida, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Celeste — Rosto v2 (este LoRA) | LoRA de personaje sobre Z-Image-Turbo | no disponible | no aplica | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| LoRA de cuerpo `celestezx` (mismo autor) | LoRA de cuerpo sobre Z-Image-Turbo | no disponible | no aplica | no disponible | Hugging Face |
| Tongyi-MAI/Z-Image-Turbo (base) | Modelo de difusión text-to-image | no disponible | no aplica | no disponible | Hugging Face |

No se dispone de datos de rendimiento ni de otros LoRAs comparables en la información proporcionada, por lo que la comparación se limita a tipo, licencia y disponibilidad.

## Limitaciones y advertencias

- Adaptador dependiente del modelo base: no funciona de forma autónoma; requiere Z-Image-Turbo cargado.
- Uso restringido a un personaje: solo genera la identidad de Celeste; no es un modelo generalista.
- Datos de entrenamiento limitados (77 imágenes) y sin documentación sobre sesgos; el LoRA puede reproducir sesgos presentes en las imágenes de entrenamiento y en el modelo base.
- Riesgo de sobreajuste a los encuadres y ángulos del dataset de entrenamiento; la coherencia fuera de esos planos no está garantizada.
- La combinación con el LoRA de cuerpo requiere ajustar dos fuerzas (0,8 y 0,5) y puede producir artefactos si no se calibra.
- Licencia Apache 2.0 declarada, pero conviene verificar las condiciones del modelo base Z-Image-Turbo antes de uso comercial.
- Sin métricas, benchmarks ni validación por terceros; 0 descargas y 0 likes en el momento de la consulta.
- La model card está en portugués y no documenta parámetros técnicos del entrenamiento (rango, learning rate, optimizador), lo que dificulta la reproducibilidad.
- Riesgo de alucinación visual: como todo modelo generativo de imagen, puede producir anatomía o detalles inconsistentes, especialmente en manos, ojos o texturas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/editmilliionss/celeste_rosto_zimage_v2
- LoRA de cuerpo complementario: https://huggingface.co/editmilliionss/celeste_corpo_zimage_celestezx
- Modelo base: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
