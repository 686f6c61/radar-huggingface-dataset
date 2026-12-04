# NathanCarter/krea2-protruding-nipples-slider-boosted

## Resumen

Este repositorio contiene un LoRA (Low-Rank Adaptation) de tipo slider para el modelo base krea2, desarrollado por el usuario NathanCarter. No se trata de un modelo de lenguaje ni de un modelo fundacional, sino de un adaptador de bajo rango orientado a la modificacion controlada de un atributo visual concreto en la generacion de imagenes. El autor lo publica como una variante "boosted" del slider original de Loraholic, multiplicando los tensores `lora_B` por un factor para que plataformas que solo aceptan intensidades de LoRA entre 0 y 1 puedan alcanzar el mismo efecto que con intensidades superiores en el original.

El artefacto principal es la version x5, en la que cada tensor `lora_B` se multiplica por 5, de modo que una intensidad s produce un efecto equivalente a 5 x s sobre el slider original. Tambien se menciona una copia invertida (factor negativo) que permite acceder al lado negativo del slider con una intensidad positiva. El autor original del slider base es Loraholic, y la fuente se referencia en Civitai (IDs 2554559 y 3191856) con un SHA256 parcial.

La relevancia de esta ficha es limitada en el contexto de modelos de IA generativa de proposito general: se trata de un adaptador de nicho, sin descargas ni interacciones en el momento de la consulta, con licencia "other" y sin informacion tecnica publicada sobre entrenamiento, datos o evaluacion. El repositorio ocupa 0,1 GB y fue creado y actualizado el 2026-12-01.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo base krea2; no disponible el detalle de la arquitectura del base |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; los pesos se distribuyen en safetensors |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA compuesto por pares de tensores `lora_A` y `lora_B`, segun se deduce de la descripcion del autor sobre la modificacion aplicada. La variante "boosted" no reentrena el adaptador: multiplica cada tensor `lora_B` por un factor constante (5 en la version x5) y deja `lora_A` y el resto de componentes sin cambios. Esta operacion escala linealmente el efecto del adaptador, de forma que la intensidad aplicada en plataformas limitadas al rango [0, 1] equivale a una intensidad varias veces mayor sobre el original.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de pasos, la tasa de aprendizaje, el rango del LoRA ni la composicion de las imagenes utilizadas. El autor indica que el slider original es de Loraholic, con un rango de intensidad declarado de -5 a 5, y que el archivo original se corresponde con `nipples_protruding_krea2_loraholic.safetensors` (Civitai 2554559/3191856, SHA256 395312cd80224462...). Tampoco se documenta si hubo regularizacion, captions o tecnicas de entrenamiento especificas.

## Capacidades

- Modificacion controlada de un atributo visual concreto en la generacion de imagenes con el modelo base krea2.
- Control de intensidad mediante el factor de escala del LoRA: la version x5 permite alcanzar el efecto del original con intensidades de 0 a 1.
- Acceso al lado negativo del slider mediante una copia invertida con factor negativo, util en plataformas que solo aceptan intensidades positivas.
- Compatibilidad con plataformas que cargan LoRAs en formato safetensors y limitan la intensidad al rango [0, 1].
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: no es un modelo de lenguaje.
- No dispone de modo thinking, vision ni audio como capacidades propias; su funcion es exclusivamente la modulacion de un atributo visual sobre el modelo base.

## Casos de uso

- Ajuste fino de un atributo visual concreto en flujos de generacion de imagenes con krea2: se aplica el LoRA con una intensidad baja y se incrementa gradualmente para controlar la intensidad del efecto, aprovechando el rango declarado del slider original.
- Integracion en plataformas con limite de intensidad de LoRA: al usar la version x5, una intensidad de 0,2 equivale a 1,0 sobre el original, lo que permite alcanzar efectos medios o altos sin salir del rango permitido por la interfaz.
- Exploracion del lado negativo del slider: con la copia invertida se puede reducir o suprimir el atributo aplicando una intensidad positiva, algo util en plataformas que no admiten valores negativos.
- Pruebas de sensibilidad y comparativas de escala: multiplicar `lora_B` por un factor conocido permite estudiar como escala el efecto con la intensidad y validar la linealidad del adaptador.
- Composicion con otros LoRAs sobre krea2: al ser un adaptador de bajo rango, puede combinarse con otros LoRAs del mismo modelo base para ajustar varios atributos a la vez, siempre que las plataformas lo permitan.
- Reproducibilidad de un efecto concreto: el SHA256 parcial y la referencia a Civitai permiten verificar que se esta usando el archivo original documentado por el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del modelo base krea2 y del pipeline de generacion de imagenes, no del LoRA, que ocupa 0,1 GB en disco.
- GPU recomendadas: no disponible en la informacion proporcionada; el requisito vendra determinado por el modelo base.
- Compatibilidad con GPU de consumo: no disponible; el adaptador en si es ligero (0,1 GB), pero la viabilidad depende del modelo base.
- Opciones de despliegue: plataformas que carguen LoRAs en safetensors sobre krea2; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| krea2-protruding-nipples-slider-boosted (este) | LoRA slider sobre krea2 | no disponible | no disponible | other | Hugging Face, 0 descargas |
| Slider original de Loraholic (`nipples_protruding_krea2_loraholic.safetensors`) | LoRA slider sobre krea2 | no disponible | no disponible | no disponible | Civitai 2554559/3191856 |
| Copia invertida (factor negativo) | LoRA slider sobre krea2 | no disponible | no disponible | other | Derivada de este repositorio |

No se dispone de datos de rendimiento ni de benchmarks que permitan una comparacion cuantitativa con otras alternativas.

## Limitaciones y advertencias

- Contenido para adultos: el repositorio esta marcado como `not-for-all-adversaries` y el atributo que modula es de naturaleza sexual; no es apto para todos los publicos.
- Licencia "other": no se especifican los terminos exactos, por lo que el uso comercial queda sin definir y requiere consultar al autor antes de cualquier explotacion.
- Sin informacion de entrenamiento: no se documentan datos, pasos ni evaluacion, lo que impide valorar sesgos, robustez o calidad del adaptador.
- Dependencia del modelo base: el comportamiento del LoRA depende de krea2 y de la plataforma de inferencia; los resultados pueden variar entre implementaciones.
- Riesgo de sobreajuste o artefactos: al multiplicar `lora_B` por 5, intensidades altas pueden amplificar artefactos visuales no deseados; conviene validar el rango efectivo en cada pipeline.
- Sin descargas ni interacciones: no hay evidencia de uso comunitario ni validacion independiente del adaptador.
- No es un modelo de lenguaje: no debe evaluarse con benchmarks de texto, codigo o razonamiento.

## Enlaces

- Hugging Face: https://huggingface.co/NathanCarter/krea2-protruding-nipples-slider-boosted
- Civitai del slider original: https://civitai.com/models/2554559
- Civitai (referencia secundaria): https://civitai.com/models/3191856
