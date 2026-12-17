# Nbunberry/zaza

## Resumen

Nbunberry/zaza es un adaptador LoRA de tipo DreamBooth para el modelo de generación de imágenes Krea 2, entrenado sobre Krea 2 RAW y pensado para usarse sobre Krea 2 Turbo. Lo publica el usuario Nbunberry en Hugging Face bajo licencia Apache 2.0. El adaptador no es un modelo completo: es un conjunto de pesos de bajo rango que se carga sobre el pipeline base para enseñar un concepto visual concreto, activado mediante el token `zara_char`.

El repositorio ocupa 1,0 GB, está etiquetado con la librería diffusers y el pipeline text-to-image, y sigue la plantilla estándar `template:sd-lora`. Su relevancia es la habitual en adaptadores personalizados: permite fijar la identidad o apariencia de un personaje concreto en la generación texto-imagen sin reentrenar el modelo base, y reutilizarlo después en distintos prompts y escenarios.

La información publicada por el autor es mínima: no hay datos sobre el dataset de entrenamiento, número de pasos, learning rate, rango del LoRA ni evaluación cuantitativa. La model card solo documenta el token disparador, el modelo base y tres prompts de ejemplo generados con Krea 2 Turbo a 8 pasos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusión texto-imagen Krea 2 |
| Parametros totales | no disponible (tamano del repositorio: 1,0 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo texto-imagen, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | pesos de LoRA compatibles con diffusers (safetensors presumible, no confirmado en la model card) |

## Arquitectura y entrenamiento

Se trata de un LoRA de DreamBooth, es decir, un adaptador de bajo rango que se inyecta en las capas del modelo de difusión base Krea 2 para especializarlo en un concepto visual. El entrenamiento se realizó sobre Krea 2 RAW, aunque la inferencia de ejemplo se muestra sobre Krea 2 Turbo con 8 pasos de muestreo y `guidance_scale=0.0`, lo que indica que el adaptador es compatible con la variante destilada de pocos pasos.

No se ha publicado información sobre el número de imágenes del dataset, los pasos de entrenamiento, el rango del LoRA, los hiperparámetros, la resolución de entrenamiento ni si se aplicaron técnicas de regularización. El único mecanismo documentado es el token disparador `zara_char`, que activa el concepto aprendido cuando aparece en el prompt.

## Capacidades

- Generación de imágenes texto-imagen condicionada a un concepto concreto mediante el token `zara_char`.
- Integración con el pipeline `Krea2Pipeline` de diffusers mediante `load_lora_weights`.
- Compatibilidad declarada con Krea 2 Turbo a 8 pasos de inferencia y `guidance_scale=0.0`.
- Personalización de identidad o apariencia de un personaje en distintos escenarios (interior, exterior, primer plano).
- No dispone de capacidades de lenguaje, visión por entrada, tool calling, agentes ni razonamiento multi-paso: es un adaptador puramente generativo de imagen.

## Casos de uso

- Generación de retratos consistentes de un personaje: el LoRA fija la apariencia de `zara_char` y permite producir variaciones en interiores, exteriores o fondos neutros manteniendo la identidad entre imágenes.
- Creación de material de marca o mascota: al ser un adaptador Apache 2.0, puede integrarse en flujos de generación de ilustraciones de un personaje recurrente para redes, web o merchandising.
- Prototipado rápido de conceptos visuales: con Krea 2 Turbo a 8 pasos, se pueden generar borradores en segundos para validar una idea antes de pasar a un pipeline de mayor calidad con Krea 2 RAW.
- Integración en pipelines de diffusers: el adaptador se carga con `pipe.load_lora_weights("Nbunberry/zaza")` y puede combinarse con otros LoRA o prompts en un servicio de generación de imágenes.
- Generación de escenas contextuales para narrativa o cómic: el token `zara_char` permite situar al personaje en distintos entornos descritos en el prompt sin perder consistencia.
- Experimentación en investigación sobre personalización: sirve como ejemplo reproducible de DreamBooth-LoRA sobre Krea 2 para estudiar el efecto del token disparador y la transferencia de RAW a Turbo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma específica para el LoRA; depende del modelo base Krea 2 y de la precisión usada (la model card emplea `torch.bfloat16`).
- GPU recomendadas: no disponible; el ejemplo de la model card usa `cuda` con `bfloat16`, lo que apunta a GPU con soporte bfloat16 (Ampere o superior).
- Cabe en GPU de consumo: no confirmado; el adaptador ocupa 1,0 GB en disco, pero el requisito real lo marca el modelo base Krea 2.
- Opciones de despliegue: diffusers (`Krea2Pipeline` con `load_lora_weights`); no se documentan otras opciones como ComfyUI, llama.cpp u Ollama (no aplicables a un LoRA de difusión en este formato).
- Latencia y throughput: no disponible; la model card indica 8 pasos de inferencia con Krea 2 Turbo, sin cifras de tiempo.

## Comparativa con modelos similares

No se dispone de información sobre otros LoRA de DreamBooth para Krea 2 en la información proporcionada, por lo que no se puede establecer una comparativa cuantitativa fiable.

| Modelo | Tipo | Base | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nbunberry/zaza | LoRA DreamBooth | krea/Krea-2-Raw | Apache 2.0 | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| Alternativas LoRA para Krea 2 | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card no documenta el dataset de entrenamiento; no se puede evaluar el sesgo ni la representatividad de las imágenes usadas.
- Riesgo de alucinación visual y de deriva de identidad fuera de los escenarios de ejemplo (interior, exterior, primer plano); no hay evaluación de robustez.
- El concepto solo se activa con el token `zara_char`; su uso sin el token o con prompts muy alejados de los ejemplos puede degradar el resultado.
- Compatibilidad verificada solo sobre Krea 2 Turbo a 8 pasos y `guidance_scale=0.0`; el comportamiento sobre Krea 2 RAW u otros schedulers no está documentado.
- Licencia Apache 2.0 permite uso comercial del adaptador, pero el uso del modelo base Krea 2 queda sujeto a la licencia de dicho modelo, que no se detalla en la información disponible.
- Repositorio con 0 descargas y 0 likes: no hay evidencia comunitaria de calidad ni de reproducibilidad.
- No se especifican requisitos de hardware ni tiempos de inferencia, lo que dificulta planificar un despliegue en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Nbunberry/zaza
- Modelo base: https://huggingface.co/krea/Krea-2-Raw
- Variante Turbo usada en los ejemplos: https://huggingface.co/krea/Krea-2-Turbo
- Librería diffusers: https://github.com/huggingface/diffusers
