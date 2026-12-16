# Maddog62/liebe-unbound-krea2-lora

## Resumen

Liebe (Unbound form) es un LoRA de personaje original entrenado sobre el modelo base Krea 2 Raw, publicado por el usuario Maddog62 en Hugging Face. El adaptador permite reproducir de forma consistente al personaje Liebe en su forma "Unbound" mediante la palabra de activación `liebeUnbound`, algo que el modelo base por sí solo no puede garantizar de manera fiable.

El LoRA se entrenó con la herramienta `fal-ai/krea-2-trainer` durante 2000 pasos y está pensado para aplicarse sobre Krea 2 Turbo (por ejemplo, la variante `krea2_turbo_fp8_scaled` de Sogni) con una fuerza de aproximadamente 0.9. El repositorio ocupa 0.2 GB y se distribuye bajo la licencia comunitaria de Krea 2 (`krea-2-community-license`), lo que condiciona su uso comercial.

Su relevancia es acotada: se trata de un adaptador de nicho para generación de imágenes de un personaje concreto, no de un modelo de lenguaje. Resulta útil para creadores que trabajan con el ecosistema Krea 2 y necesitan consistencia de personaje en sus generaciones, pero no aporta capacidades de texto, razonamiento ni código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo base Krea 2 Raw |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de generación de imágenes) |
| Tipos de cuantizacion | no disponible; el autor recomienda usar la variante fp8_scaled del modelo base |
| Idiomas soportados | no disponible (no aplica; modelo de imagen) |
| Licencia | krea-2-community-license |
| Formato de pesos | no disponible (repo de 0.2 GB, presumiblemente safetensors de LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA, es decir, un conjunto de matrices de bajo rango que se inyectan en las capas del modelo base Krea 2 Raw sin modificar sus pesos originales. No se dispone de información sobre el rango, las capas objetivo ni la configuración exacta del adaptador.

El entrenamiento se realizó con `fal-ai/krea-2-trainer` durante 2000 pasos, según indica la model card. No se especifican el número de imágenes del dataset, la composición del mismo, el learning rate ni si hubo etapas de refinamiento. La única instrucción de uso relevante es aplicar el LoRA sobre Krea 2 Turbo con una fuerza cercana a 0.9 y activar el personaje con la palabra `liebeUnbound`.

## Capacidades

- Generación de imágenes del personaje Liebe en su forma "Unbound" mediante la palabra de activación `liebeUnbound`.
- Consistencia de personaje al combinarse con el modelo base Krea 2 Turbo.
- Aplicable como adaptador LoRA estándar sobre el ecosistema Krea 2.
- No soporta generación de texto, razonamiento, código, matemáticas ni visión.
- No dispone de tool calling, soporte de agentes ni capacidades multilingües.
- No incluye modo de razonamiento ni capacidades de audio.

## Casos de uso

- Ilustración de personaje consistente: usar `liebeUnbound` junto con Krea 2 Turbo a fuerza 0.9 para generar variaciones del personaje en distintas poses y escenarios manteniendo su identidad visual.
- Creación de material para cómic o narrativa serializada: el LoRA permite producir viñetas del mismo personaje a lo largo de una historia sin deriva de diseño entre imágenes.
- Diseño de referencias para encargos: generar hojas de personaje (turnarounds, expresiones) como base para ilustradores o modeladores.
- Prototipado de merchandising: producir mockups de camisetas, pósters o stickers con el personaje antes de pasar a producción.
- Contenido para redes sociales: generar ilustraciones temáticas del personaje de forma rápida con Krea 2 Turbo, que está optimizado para inferencia ágil.
- Exploración de estilo sobre el personaje: combinar el LoRA con distintos prompts de estilo para evaluar cómo se adapta el diseño del personaje a estéticas diferentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; depende del modelo base Krea 2 Turbo sobre el que se aplique el LoRA.
- GPU recomendadas: no disponible; el autor menciona la variante `krea2_turbo_fp8_scaled` de Sogni, lo que sugiere que el modelo base está pensado para GPUs con soporte de fp8.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible; el adaptador es un LoRA estándar y debería cargarse en el runtime que soporte Krea 2 (no se detalla cuál).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de otros LoRA de personaje para Krea 2 ni métricas que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Licencia `krea-2-community-license`: es una licencia comunitaria con restricciones; conviene revisar sus términos antes de cualquier uso comercial.
- El LoRA está entrenado específicamente para Krea 2 Turbo con fuerza ~0.9; usarlo con otros modelos base o con fuerzas muy distintas puede degradar el resultado.
- Sin datos sobre el dataset de entrenamiento, no es posible evaluar sesgos ni la fidelidad del personaje fuera de los casos vistos durante el entrenamiento.
- Riesgo de sobreajuste a las imágenes de entrenamiento (2000 pasos sin más contexto), lo que puede limitar la variedad de poses y expresiones.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de su calidad.
- No es un modelo de lenguaje: no debe usarse para tareas de texto, código o razonamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Maddog62/liebe-unbound-krea2-lora
- Modelo base: https://huggingface.co/krea/Krea-2-Raw
- Entrenador citado: `fal-ai/krea-2-trainer` (no se proporciona URL en la información disponible)
