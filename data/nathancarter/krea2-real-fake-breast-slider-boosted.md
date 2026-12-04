# NathanCarter/krea2-real-fake-breast-slider-boosted

## Resumen

Krea 2 real / fake breast slider es un LoRA (Low-Rank Adaptation) desarrollado por NathanCarter para el modelo base krea2, orientado a modificar la apariencia del pecho en imágenes generadas: el lado positivo del slider produce un resultado más firme y artificial, mientras que el lado negativo tiende a un resultado más natural y caído. El autor original del slider es Loraholic, y esta publicación redistribuye el archivo original junto con dos variantes "boosted" que multiplican todos los tensores `lora_B` por un factor, pensadas para plataformas que solo aceptan intensidades de LoRA entre 0 y 1. El repositorio ocupa 0,1 GB y no registra descargas ni likes en el momento de la consulta.

Técnicamente es un adaptador de bajo rango, no un modelo completo: no tiene parámetros totales ni contexto propios más allá de los del modelo base krea2 sobre el que se aplica. Su relevancia es acotada y de nicho: resuelve el problema concreto de aplicar un slider con rango negativo (de -8 a 8) en interfaces que no permiten fuerzas negativas, mediante copias invertidas y escaladas del adaptador. La información pública disponible es muy escasa: no hay pipeline declarado, idiomas, benchmarks ni especificaciones de entrenamiento más allá de lo que indica la model card.

La licencia figura como "other", sin que la model card detalle los términos concretos, lo que obliga a verificar las condiciones en el repositorio antes de cualquier uso comercial. La fecha de creación y actualización indicada (diciembre de 2026) aparece en los metadatos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo base krea2 |
| Parametros totales | no disponible (depende del rango del LoRA y del modelo base; no declarado) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (heredada del modelo base krea2) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (términos no detallados en la model card) |
| Formato de pesos | safetensors |
| Modelo base | krea2 |
| Tamano del repositorio | 0,1 GB |
| Rango del slider | -8 a 8 (según el autor original) |
| Variantes incluidas | original (factor 1), boosted x8 (factor 8), invertida x8 (factor -8) |

## Arquitectura y entrenamiento

El artefacto es un LoRA, es decir, un conjunto de matrices de bajo rango (`lora_A` y `lora_B`) que se inyectan en las capas del modelo base krea2 para modificar su comportamiento sin reentrenar los pesos completos. La model card no detalla la arquitectura interna del modelo base, el número de tokens de entrenamiento, la composición del dataset ni si hubo técnicas de alineación como RLHF o DPO; esos datos corresponden al modelo base y no se incluyen en esta publicación.

La innovación técnica documentada es puramente de empaquetado: las copias "boosted" multiplican cada tensor `lora_B` por un factor (8 o -8) y dejan `lora_A` y el resto sin cambios. Esto permite que, en plataformas que solo aceptan intensidades de LoRA positivas entre 0 y 1, una fuerza `s` se comporte como `8 × s` sobre el original, y la copia invertida (factor -8) reproduzca el lado negativo del slider con una fuerza positiva. El archivo original corresponde a `breast_fake_real_krea2_loraholic.safetensors` (Civitai 2554586/3192618, SHA256 348108a717193a68...), el mismo que usa Sogni's Chest Firmness.

## Capacidades

- Modificación de atributos visuales en generación de imágenes: actúa como slider sobre la apariencia del pecho (positivo: más firme y artificial; negativo: más natural y caído).
- Aplicación con intensidad variable: el rango declarado por el autor original va de -8 a 8.
- Compatibilidad con plataformas de fuerza positiva limitada: las variantes boosted e invertida permiten emular el rango completo con intensidades entre 0 y 1.
- Integración como adaptador: se carga sobre el modelo base krea2 sin sustituir sus pesos.
- No dispone de capacidades de texto, razonamiento, código, matemáticas, tool calling, agentes ni multilingüismo, al ser un adaptador de imagen.
- No se documentan modos especiales (thinking, visión, audio) más allá de la función de slider.

## Casos de uso

- Ajuste fino de retratos generados: aplicar el slider en un rango moderado para variar la apariencia del pecho en imágenes de figura humana dentro de un flujo de generación con krea2, eligiendo la variante original si la plataforma admite fuerzas negativas.
- Interfaces con fuerza de LoRA limitada: usar la variante boosted x8 cuando la herramienta solo permite intensidades entre 0 y 1, de modo que una fuerza de 0,5 equivalga a 4 sobre el original.
- Acceso al lado negativo del slider: emplear la copia invertida x8 para obtener el efecto "natural/caído" en plataformas que rechazan valores negativos de fuerza.
- Pruebas A/B de estilización: comparar el original frente a las versiones escaladas para verificar que la multiplicación de `lora_B` no introduce artefactos en el rango alto.
- Investigación sobre adaptadores de bajo rango: estudiar cómo el escalado de `lora_B` afecta a la intensidad efectiva de un LoRA y a la estabilidad de la generación.
- Catalogación y archivo de sliders: conservar las tres variantes con sus factores documentados para reproducir resultados en distintas plataformas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del modelo base krea2 y de la precisión de carga, no del LoRA (0,1 GB de pesos adicionales).
- GPU recomendadas: no disponible para el adaptador; vendrá determinada por los requisitos del modelo base krea2.
- Compatibilidad con GPU de consumo: no disponible; el LoRA en sí es ligero (0,1 GB), pero la viabilidad depende del modelo base.
- Opciones de despliegue: cualquier runtime que cargue LoRA en formato safetensors sobre krea2 (por ejemplo, pipelines de difusión compatibles con adaptadores); no se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI, que no aplican a un adaptador de imagen.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Krea 2 real / fake breast slider (este) | LoRA sobre krea2 | no disponible | no disponible | other | Hugging Face, 0 descargas |
| Sogni's Chest Firmness | Slider sobre krea2 (usa el archivo original) | no disponible | no disponible | no disponible | no disponible |
| Slider original de Loraholic (Civitai 2554586/3192618) | LoRA sobre krea2 | no disponible | no disponible | no disponible | Civitai |

No se dispone de datos de rendimiento ni de especificaciones comparables para establecer una comparación cuantitativa con otras alternativas.

## Limitaciones y advertencias

- Contenido sensible: el adaptador modifica atributos corporales en imágenes generadas; su uso debe respetar las políticas de contenido de la plataforma y la legislación aplicable.
- Licencia "other" sin términos detallados: es imprescindible revisar las condiciones del repositorio y del modelo base krea2 antes de cualquier uso comercial.
- Dependencia total del modelo base: el comportamiento, la calidad y los sesgos del slider están condicionados por krea2; no se documentan por separado.
- Sin datos de entrenamiento ni evaluación: no hay información sobre el dataset, el rango de entrenamiento efectivo ni métricas de calidad, por lo que el efecto en los extremos del rango (-8 y 8) no está verificado públicamente.
- Riesgo de artefactos en las variantes boosted: multiplicar `lora_B` por 8 puede amplificar el efecto y producir resultados inestables o no deseados en intensidades altas.
- Ausencia de tracción comunitaria: 0 descargas y 0 likes, sin validación independiente de resultados.
- Sin soporte multilingüe ni de texto: al ser un adaptador de imagen, no cubre tareas de lenguaje.
- Fechas de metadatos anómalas (diciembre de 2026): conviene verificar la vigencia del repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/NathanCarter/krea2-real-fake-breast-slider-boosted
- Slider original en Civitai: https://civitai.com/models/2554586
- Slider original en Civitai (segunda referencia): https://civitai.com/models/3192618
