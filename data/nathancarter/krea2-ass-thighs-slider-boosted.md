# NathanCarter/krea2-ass-thighs-slider-boosted

## Resumen

Este repositorio no contiene un modelo de lenguaje, sino una colección de adaptadores LoRA para el modelo de difusión krea2, orientados a modificar proporciones corporales (glúteos y muslos) en la generación de imágenes. Lo publica el usuario NathanCarter a partir del slider original de Loraholic (Ass and Thighs Slider v2), y su aportación consiste en versiones "boosted" que reescalan los tensores `lora_B` para que el efecto del slider pueda aplicarse en plataformas que solo aceptan intensidades de LoRA entre 0 y 1.

El problema que resuelve es práctico: muchas interfaces de inferencia limitan la fuerza de un LoRA a un rango positivo pequeño, lo que impide alcanzar los valores negativos o altos que el slider original define (de -4 a 6). Multiplicando `lora_B` por un factor y dejando `lora_A` intacto, se consigue que una intensidad positiva equivalga a un múltiplo del original, e incluso una copia con factor negativo reproduce el lado negativo del slider a fuerza positiva.

Es relevante únicamente dentro del ecosistema de generación de imágenes con krea2 y de la comunidad de sliders en Civitai. No es un modelo de propósito general, no procesa texto ni código, y su utilidad se limita al ajuste fino de atributos visuales concretos. El repositorio ocupa 0,1 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo base krea2; no disponible el detalle de la arquitectura del base |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de texto) |
| Tipos de cuantizacion | no disponible; los pesos se distribuyen en safetensors |
| Idiomas soportados | no disponible (modelo de imagen; los prompts dependen del codificador de texto del base) |
| Licencia | other |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA, es decir, un conjunto de matrices de bajo rango (`lora_A` y `lora_B`) que se inyectan en las capas del modelo base krea2 para modificar su comportamiento sin reentrenar los pesos originales. El autor no documenta la arquitectura interna del base, el rango del adaptador, las capas objetivo ni el dataset de entrenamiento. El slider original procede de Loraholic (versión v2, publicada en Civitai con los identificadores 2554616 y 3207249 y SHA256 06be93ed343ba856...), con un rango de intensidad declarado de -4 a 6.

La innovación técnica del repositorio es el "boost": se multiplican todos los tensores `lora_B` por un factor y se dejan `lora_A` y el resto sin cambios. Con factor 8, una intensidad s en la plataforma equivale a 8 × s sobre el original. Una copia con factor negativo permite aplicar el lado negativo del slider usando una intensidad positiva. No hay información sobre RLHF, DPO ni sobre el proceso de entrenamiento del slider original.

## Capacidades

- Modificación de proporciones corporales (glúteos y muslos) en imágenes generadas con krea2.
- Control bidireccional del atributo mediante el signo y la magnitud de la intensidad del LoRA.
- Compatibilidad con plataformas que restringen la fuerza del LoRA al intervalo (0, 1] gracias a las versiones boosted.
- Reproducción del lado negativo del slider mediante la copia con factor negativo.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto o código.
- Capacidades multilingües: no aplica; dependen del codificador de texto del modelo base.
- No dispone de modo thinking, visión ni audio propios.

## Casos de uso

- Ajuste de proporciones en ilustración de personajes: aplicar el LoRA con intensidad moderada sobre krea2 para variar la complexión de un personaje manteniendo el resto del estilo intacto.
- Pruebas de consistencia de personaje: usar la versión original con intensidades negativas y positivas para explorar el rango completo del atributo y fijar una configuración estable entre generaciones.
- Integración en pipelines con límite de fuerza: en herramientas que solo aceptan valores entre 0 y 1, emplear la versión x8 para lograr el efecto de una intensidad alta del original sin tocar la interfaz.
- Reproducción de configuraciones de la comunidad: cargar el archivo original sin modificar para replicar exactamente los resultados publicados por el autor del slider en Civitai.
- Exploración del lado negativo en plataformas restrictivas: usar la copia con factor negativo cuando la interfaz no permite introducir valores por debajo de cero.
- Comparación A/B de variantes: mantener el archivo original como referencia y el boosted como alternativa, evaluando diferencias visuales con la misma semilla y prompt.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible para el adaptador; depende enteramente del modelo base krea2 y de la resolución de generación.
- GPU recomendadas: no disponible; condicionadas por el base.
- Compatibilidad con GPU de consumo: no disponible; el LoRA en sí ocupa una fracción de los 0,1 GB del repositorio y no determina los requisitos.
- Opciones de despliegue: cualquier runtime que cargue LoRA sobre krea2 (interfaces de difusión compatibles con safetensors); no se especifican vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de imagen.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Rango de intensidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| krea2-ass-thighs-slider-boosted (este) | LoRA slider | krea2 | -4 a 6 (original); boosted con factor 8 | other | Hugging Face |
| Ass and Thighs Slider v2 de Loraholic | LoRA slider | krea2 | -4 a 6 | no disponible | Civitai (2554616/3207249) |
| Otras variantes de slider para krea2 | LoRA slider | krea2 | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estas variantes.

## Limitaciones y advertencias

- Contenido de naturaleza sexual o de modificación corporal: puede no ser apto para todos los públicos ni para todos los entornos de producción.
- Licencia "other": no se detallan los términos; es imprescindible revisar las condiciones antes de cualquier uso comercial.
- El efecto del slider puede desviarse del original al aplicar factores altos (x8), con riesgo de artefactos o deformaciones.
- La copia con factor negativo no está descrita en detalle en la información disponible; su comportamiento exacto requiere validación empírica.
- Dependencia total del modelo base krea2: sin él, el adaptador no es funcional.
- Sin métricas, ejemplos visuales ni documentación de entrenamiento publicados en el repositorio.
- Riesgo de sesgos y de reproducción de estereotipos corporales inherente al atributo que modula.
- Repositorio sin descargas ni validación comunitaria en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/NathanCarter/krea2-ass-thighs-slider-boosted
- Slider original en Civitai: https://civitai.com/models/2554616
- Versión 2 del slider en Civitai: https://civitai.com/models/3207249
