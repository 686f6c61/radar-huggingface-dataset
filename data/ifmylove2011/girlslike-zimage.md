# ifmylove2011/girlslike-zimage

## Resumen

girlslike-zimage es una coleccion de adaptadores LoRA/LoKR publicada por el usuario ifmylove2011 en Hugging Face, disenada para el modelo de generacion de imagenes Z-Image de Tongyi-MAI. No se trata de un modelo fundacional, sino de un conjunto de pesos de ajuste fino que modifican el comportamiento del modelo base para reproducir la apariencia de personas reales concretas (mayoritariamente figuras publicas) mediante palabras de activacion especificas. El repositorio incluye variantes entrenadas sobre Z-Image Base (sufijo "zi") y sobre Z-Image Turbo (sufijo "zit").

El interes tecnico de esta ficha reside en que documenta un flujo de trabajo de ajuste fino sobre un modelo de difusion moderno, con decisiones de diseno poco habituales: uso de LoKR de rango completo para el modelo base, compatibilidad cruzada entre variantes y una guia detallada de parametros de muestreo (pasos, samplers, cfg, shift). El autor reconoce explicitamente que se trata de un experimento de prueba, con problemas de anatomia y compatibilidad aun sin resolver.

El repositorio tiene 8,4 GB y acumula unas 39.500 descargas y 73 "likes" en el momento de la consulta. La licencia declarada es Apache 2.0, aunque el propio autor restringe el uso a fines de prueba y prohibe su empleo para suplantacion o engano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA / LoKR (adaptadores de bajo rango) sobre un modelo de difusion text-to-image (Z-Image) |
| Parametros totales | no disponible (depende del rango y del numero de modulos adaptados; el autor indica LoKR de rango completo para la variante zi) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de imagen; no procesa contexto textual largo) |
| Tipos de cuantizacion | no disponible; los ejemplos se generan con Z-Image Turbo en BF16 |
| Idiomas soportados | no disponible; los prompts de ejemplo estan en chino |
| Licencia | Apache 2.0 (con restricciones de uso indicadas por el autor) |
| Formato de pesos | no disponible de forma explicita; repositorio diffusers, tamano 8,4 GB |
| Modelo base | Tongyi-MAI/Z-Image y Tongyi-MAI/Z-Image-Turbo |
| Pipeline | text-to-image |
| Libreria | diffusers |

## Arquitectura y entrenamiento

El repositorio contiene adaptadores de tipo LoRA y LoKR pensados para inyectarse en el modelo de difusion Z-Image de Tongyi-MAI. La variante "zi" se entrena sobre Z-Image Base y emplea, segun el autor, un esquema de LoKR de rango completo, ya que no existia un procedimiento generico satisfactorio para ajustar el modelo base. La variante "zit" se entrena sobre Z-Image Turbo. Los adaptadores zi pueden usarse tanto con el modelo base como con Turbo; los zit solo funcionan con Turbo.

El entrenamiento se orienta a capturar la identidad facial y corporal de personas concretas, usando el nombre real de la persona como palabra de activacion cuando el concepto no esta ya saturado en el modelo base; en caso contrario se define una palabra de activacion alternativa que aparece en la marca de agua de las imagenes de ejemplo (formato "girlslikezi for xxx"). No se detallan en la informacion disponible el numero de imagenes de entrenamiento, el numero de pasos, la composicion del dataset ni si se aplicaron tecnicas de regularizacion o RLHF (no aplicables a difusion en este contexto).

## Capacidades

- Generacion de imagenes text-to-image condicionada por prompt, con identidad de persona controlada mediante palabra de activacion.
- Reproduccion de rostros y figuras concretas con distintos niveles de similitud ajustables mediante el peso del adaptador (recomendado entre 0,5 y 1,5).
- Compatibilidad cruzada limitada: los adaptadores zi funcionan en Z-Image Base y en Z-Image Turbo; los zit solo en Turbo.
- Generacion en resoluciones altas (los ejemplos usan 1080x1440).
- Generacion con pocos pasos en Turbo: el autor indica que 4 pasos ya son utilizables y que mas de 10 no aportan beneficio claro.
- Control fino del muestreo: samplers er_sde + sgm_uniform o euler + flowmatch, cfg ajustable y shift configurable mediante nodos ModelSamplingAuraFlow.
- Soporte de prompts en chino en los ejemplos publicados.
- No dispone de tool calling, razonamiento multi-paso ni capacidades de agente: es exclusivamente un modelo de imagen.

## Casos de uso

- Pruebas de ajuste fino de identidad sobre Z-Image: el repositorio sirve como referencia practica para quien quiera entrenar LoKR/LoRA sobre el modelo base y comparar el comportamiento entre Base y Turbo.
- Generacion de retratos de referencia para proyectos creativos: con la palabra de activacion adecuada y un peso de 1,0 sobre Turbo se obtienen imagenes de una persona concreta en pocos pasos, util para maquetas visuales.
- Experimentacion con parametros de muestreo: la guia del autor (pasos, samplers, cfg, shift) permite reproducir configuraciones y estudiar su impacto en la calidad y la similitud.
- Evaluacion de compatibilidad entre adaptadores: util para investigar como se comportan adaptadores entrenados en un modelo base al aplicarse sobre una variante turbo.
- Prototipado de pipelines diffusers: al estar etiquetado como libreria diffusers, puede integrarse en scripts de generacion por lotes para pruebas controladas.
- Docencia y divulgacion sobre ajuste fino de modelos de difusion: el repositorio documenta decisiones de diseno y errores conocidos (problemas de anatomia) que sirven como caso de estudio.
- No es adecuado para produccion comercial de imagenes de personas reales sin consentimiento, dado el aviso explicito del autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no proporciona metricas cuantitativas de similitud facial, FID, CLIP score ni comparaciones numericas con otros adaptadores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio ocupa 8,4 GB, lo que sugiere que los pesos de los adaptadores (o el paquete completo con ejemplos) requieren espacio en disco considerable; la VRAM dependera del modelo base Z-Image y de la precision (los ejemplos usan BF16).
- GPU recomendadas: no disponibles en la informacion. Por el uso de BF16 y resoluciones de 1080x1440, se necesitan GPU con memoria suficiente para el modelo base completo; no se confirma que quepa en GPU de consumo.
- Cabe en GPU de consumo: no confirmado.
- Opciones de despliegue: diffusers (libreria declarada); el autor menciona flujos con nodos tipo ComfyUI (ModelSamplingAuraFlow, doble sampler) en la guia de parametros.
- Latencia y throughput: no disponibles. El autor indica que 4 pasos son suficientes en Turbo y que aumentar cfg incrementa el tiempo de generacion.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| girlslike-zimage | LoRA/LoKR sobre Z-Image | no disponible | no aplica | Apache 2.0 | Hugging Face, diffusers |
| Z-Image (Tongyi-MAI) | Modelo base text-to-image | no disponible | no aplica | no disponible en esta ficha | Hugging Face |
| Z-Image-Turbo (Tongyi-MAI) | Variante turbo del base | no disponible | no aplica | no disponible en esta ficha | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada. Otras familias de adaptadores de identidad (por ejemplo, sobre SDXL o Flux) no se detallan aqui por falta de datos verificables en la fuente.

## Limitaciones y advertencias

- El autor califica el proyecto como prueba experimental y advierte de problemas de anatomia persistentes, heredados del modelo base y agravados durante el entrenamiento.
- La compatibilidad entre variantes es dudosa: los adaptadores entrenados sobre Turbo son poco compatibles con otros modelos; los entrenados sobre Base son mas portables pero con calidad variable.
- Riesgo elevado de suplantacion de identidad: el modelo reproduce personas reales a partir de su nombre. El autor prohibe explicitamente el uso para hacerse pasar por alguien, enganar o fines inapropiados.
- La licencia Apache 2.0 no exime de las obligaciones legales sobre derechos de imagen y proteccion de datos de las personas representadas; el uso comercial requeriria consentimiento.
- Dependencia de palabras de activacion: sin el termino correcto la identidad no se reproduce; algunas palabras pueden estar ya ocupadas en el modelo base.
- Idioma: los ejemplos y la documentacion estan en chino; no se confirma el comportamiento con prompts en castellano.
- No hay informacion sobre sesgos demograficos, calidad en distintos tonos de piel ni robustez ante prompts adversarios.
- El repositorio se actualizo por ultima vez en diciembre de 2026 segun los metadatos, lo que puede indicar cambios recientes no reflejados en esta ficha.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ifmylove2011/girlslike-zimage
- Galeria de abreviaturas y nombres (Space): https://huggingface.co/spaces/ifmylove2011/girlslike_lora_gallery/blob/main/app.py
- Fuente de prompts citada por el autor (Civitai): https://civitai.com/models/2231696
- Modelo base Z-Image: https://huggingface.co/Tongyi-MAI/Z-Image
- Modelo base Z-Image-Turbo: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
