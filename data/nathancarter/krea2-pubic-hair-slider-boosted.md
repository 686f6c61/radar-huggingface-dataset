# NathanCarter/krea2-pubic-hair-slider-boosted

## Resumen

krea2-pubic-hair-slider-boosted es un adaptador LoRA para el modelo base krea2, publicado por el usuario NathanCarter en Hugging Face. No se trata de un modelo de lenguaje ni de un modelo fundacional, sino de un ajuste fino de bajo rango (LoRA) que actua como control deslizante o slider sobre un atributo visual concreto en la generacion de imagenes con krea2. El autor del slider original es Loraholic, y esta publicacion redistribuye y modifica ese adaptador.

La innovacion tecnica del repositorio no esta en el entrenamiento, sino en una manipulacion de pesos: las copias "boosted" multiplican cada tensor `lora_B` por un factor constante y dejan `lora_A` y el resto sin tocar. Esto permite que plataformas que solo aceptan una fuerza de LoRA entre 0 y 1 reproduzcan el efecto de intensidades mayores del slider original. Una copia con factor negativo permite ademas acceder al lado negativo del slider manteniendo una fuerza positiva.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, un tamano de 0.0 GB y fue creado el 1 de diciembre de 2026. La model card es muy escueta: no documenta arquitectura del modelo base, datos de entrenamiento, resolucion de imagen, idiomas ni resultados de evaluacion. Toda la informacion tecnica disponible se limita al mecanismo de escalado de pesos y a la tabla de ficheros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo base krea2; arquitectura del base no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de generacion de imagenes) |
| Tipos de cuantizacion | no disponible; se distribuyen pesos en safetensors |
| Idiomas soportados | no disponible |
| Licencia | other (sin terminos detallados en la model card) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA, es decir, un par de matrices de bajo rango (`lora_A` y `lora_B`) que se suman a las proyecciones del modelo base krea2 durante la inferencia. La model card no especifica el rango del adaptador, las capas objetivo ni la arquitectura interna de krea2. El slider original fue entrenado por Loraholic y se distribuye en Civitai con los identificadores 2617090 y 3136749, con un rango de fuerza declarado por el autor de 1 a 4.

La unica innovacion documentada es el reescalado de pesos: en las copias "boosted" se multiplica cada tensor `lora_B` por un factor (5 en el fichero `pubic_hair_krea2_x5.safetensors`), dejando `lora_A` intacto. Como la contribucion del LoRA es proporcional al producto `lora_A · lora_B`, multiplicar `lora_B` por 5 equivale a aplicar una fuerza 5 veces mayor sobre el original. El autor indica que una copia con factor negativo permite aplicar el lado negativo del slider con una fuerza positiva. No se documentan datos de entrenamiento, numero de pasos, dataset ni uso de RLHF o DPO.

## Capacidades

- Control de un atributo visual concreto (slider) sobre las imagenes generadas con el modelo base krea2.
- Ajuste fino de intensidad mediante la fuerza del LoRA, con equivalencia 5× en la version boosted.
- Acceso al lado negativo del slider mediante una copia con factor negativo, para plataformas limitadas a fuerzas entre 0 y 1.
- Compatibilidad con el ecosistema de inferencia que carga LoRA en safetensors sobre krea2.
- No ofrece generacion de texto, razonamiento, codigo, matematicas, vision por comprension, tool calling ni capacidades de agente.
- No se documentan capacidades multilingues.

## Casos de uso

- Generacion de imagenes con control de atributo: el adaptador se carga sobre krea2 y se ajusta la fuerza del LoRA para graduar la intensidad del atributo que modela el slider, lo que permite obtener variaciones controladas sin reentrenar.
- Reproduccion de intensidades altas en plataformas restrictivas: con el fichero x5, un frontend que solo acepta fuerza entre 0 y 1 puede alcanzar el equivalente a una fuerza de 5 sobre el original, util para interfaces cerradas tipo web UI.
- Exploracion del lado negativo del slider: mediante una copia con factor negativo se puede recorrer el rango opuesto del atributo manteniendo la fuerza positiva, lo que simplifica la integracion en herramientas que no admiten valores negativos.
- Prototipado artistico: estudio de variaciones de un atributo visual en una serie de imagenes manteniendo el resto de la composicion, gracias a la naturaleza aditiva del LoRA sobre el base.
- Comparacion de fuerzas del slider: el repositorio incluye el original y la version boosted, lo que permite validar en un mismo pipeline que el escalado de `lora_B` reproduce el comportamiento esperado.
- Integracion en flujos de generacion por lotes: al ser un fichero safetensors pequeno, se puede cargar y descargar dinamicamente en pipelines que alternan entre el LoRA original y el boosted segun la fuerza objetivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas objetivas, comparaciones cuantitativas ni evaluaciones de calidad de imagen.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende enteramente del modelo base krea2, cuyos requisitos no se documentan en la informacion proporcionada.
- GPU recomendadas: no disponible por la misma razon; el adaptador LoRA en si anade una sobrecarga de memoria minima frente al base.
- Cabe en GPU de consumo: no disponible; depende del modelo base y de la resolucion de generacion.
- Opciones de despliegue: cualquier runtime que cargue LoRA en safetensors sobre krea2 (por ejemplo, ComfyUI, Automatic1111 u otros frontends compatibles con el base); no se especifican en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| krea2-pubic-hair-slider-boosted | LoRA slider sobre krea2 | no disponible | no disponible | other | Hugging Face, 0 descargas |
| Slider original de Loraholic (pubes_krea2_loraholic.safetensors) | LoRA slider sobre krea2 | no disponible | no disponible | no disponible | Civitai 2617090 / 3136749 |
| Modelo base krea2 | Modelo generativo de imagenes | no disponible | no disponible | no disponible | no disponible en la informacion |

No se dispone de datos de rendimiento ni de otros adaptadores comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no detalla la licencia "other": no se especifican condiciones de uso comercial, redistribucion ni atribucion, por lo que es necesario contactar con el autor antes de usarlo en produccion.
- El repositorio no documenta el proceso de entrenamiento del slider original ni del reescalado, lo que impide verificar la equivalencia exacta entre la fuerza boosted y la original mas alla de la relacion matematica declarada.
- El contenido del slider es de naturaleza sexual explicita; puede no ser apto para todos los publicos y puede incumplir las politicas de uso de determinadas plataformas.
- Al ser un LoRA, su comportamiento depende de la version concreta de krea2 y de la implementacion de carga; cambios en el base pueden alterar el efecto.
- No hay garantia de que el factor 5 reproduzca exactamente la fuerza 5 del original en todos los runtimes, ya que la normalizacion de la fuerza del LoRA varia entre implementaciones.
- No se documentan sesgos, tasas de alucinacion ni limitaciones de idioma porque el artefacto no es un modelo de lenguaje.
- El repositorio tiene 0 descargas y 0 likes, sin senales de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/NathanCarter/krea2-pubic-hair-slider-boosted
- Civitai del slider original: https://civitai.com/models/2617090
- Civitai (referencia secundaria): https://civitai.com/models/3136749
