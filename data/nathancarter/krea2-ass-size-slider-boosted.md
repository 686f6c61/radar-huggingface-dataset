# NathanCarter/krea2-ass-size-slider-boosted

## Resumen

krea2-ass-size-slider-boosted es un LoRA de tipo slider (control continuo de un atributo) creado por el usuario NathanCarter para el modelo base krea2. No es un modelo de lenguaje ni un modelo fundacional: es un adaptador de bajo rango que modifica un unico atributo visual (el tamano de los gluteos) en las imagenes generadas por krea2, dejando el resto de la composicion practicamente intacta. El autor original del slider es martindieter, y este repositorio redistribuye y amplifica ese trabajo.

El repositorio contiene el fichero original (MS_ass_size_slider_KR2_V7.safetensors) junto con una version "boosted" (ms_ass_size_krea2_x8.safetensors) en la que todos los tensores `lora_B` se multiplican por un factor de 8, mientras que `lora_A` y el resto de parametros quedan sin cambios. El objetivo es que plataformas que solo aceptan fuerzas de LoRA en el rango (0, 1] puedan alcanzar el extremo negativo del slider usando una copia invertida (factor negativo) a fuerza positiva.

La relevancia es acotada: se trata de un adaptador de nicho para generacion de imagenes, publicado el 1 de diciembre de 2026, con cero descargas y cero likes en el momento de la consulta, sin pipeline declarado y con un tamano de repositorio de 0.0 GB (los pesos no parecen estar subidos o el calculo no los refleja). No hay informacion sobre arquitectura del modelo base, numero de parametros ni contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo base krea2; arquitectura del base no disponible |
| Parametros totales | no disponible (adaptador LoRA; tamano del repo 0.0 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de generacion de imagenes) |
| Licencia | other (sin terminos detallados en la model card) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El adaptador sigue el esquema estandar de LoRA: dos matrices de bajo rango (`lora_A` y `lora_B`) que se suman a las proyecciones del modelo base. La modificacion introducida en este repositorio es puramente aritmetica en tiempo de publicacion: cada tensor `lora_B` se multiplica por un factor (8 en la version boosted), lo que escala linealmente el efecto del adaptador. No se describe ningun reentrenamiento, ajuste fino adicional ni cambio en los datos de entrenamiento originales de martindieter.

El slider original (V7) fue entrenado por martindieter para controlar el tamano de los gluteos en un rango declarado de -5 a 5, con el objetivo de minimizar cambios en el resto de la imagen. No se dispone de informacion sobre el dataset, el numero de pasos, la tasa de aprendizaje ni la composicion de las imagenes de entrenamiento. El SHA256 del fichero original citado en la model card es f825d7cf9ccec354... (truncado en la informacion disponible).

## Capacidades

- Control continuo de un atributo visual concreto (tamano de los gluteos) en imagenes generadas por krea2.
- Rango de control declarado por el autor original: -5 a 5.
- Version boosted: permite simular fuerzas de hasta 8x la original en plataformas limitadas a fuerza (0, 1].
- Version invertida (factor negativo): expone el lado negativo del slider a fuerza positiva.
- Preservacion del resto de la composicion, segun la descripcion del autor original.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No dispone de capacidades multilingues, vision, audio ni modo thinking.

## Casos de uso

- Ajuste fino de composicion en flujos de generacion de personajes: aplicar el slider en un rango pequeno (-1 a 1) para variaciones sutiles de silueta sin reescribir el prompt.
- Iteracion de diseno de personajes en produccion de ilustracion: usar la version boosted en plataformas con limite de fuerza para explorar rapidamente los extremos del rango.
- Pruebas A/B de atributos en pipelines de generacion por lotes: comparar el fichero original y el boosted sobre el mismo seed para medir la sensibilidad del modelo base.
- Integracion en herramientas de edicion tipo inpaint: combinar el slider con mascaras locales para limitar el efecto a la region deseada.
- Investigacion sobre controlabilidad de LoRAs: estudiar como el escalado de `lora_B` afecta a la fidelidad y a los artefactos en el resto de la imagen.
- Despliegue en plataformas de inferencia con restricciones de fuerza (0, 1]: usar la copia invertida para acceder al lado negativo sin modificar la interfaz de la plataforma.
- Prototipado en estudios de personajes para videojuegos o animacion: generar variantes consistentes de un mismo diseno base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende enteramente del modelo base krea2, cuyos requisitos no se detallan.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el LoRA es ligero, pero el modelo base condiciona el requisito real.
- Opciones de despliegue: cualquier runtime que cargue LoRA en safetensors sobre krea2 (por ejemplo, ComfyUI, Automatic1111 o Diffusers, si soportan el base); no confirmado en la informacion.
- Latencia y throughput: no disponibles.
- Nota: el repositorio reporta 0.0 GB de tamano, por lo que conviene verificar que los ficheros de pesos esten realmente disponibles antes de planificar el despliegue.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| krea2-ass-size-slider-boosted | LoRA slider sobre krea2 | no disponible | no aplica | other | Hugging Face (0 descargas) |
| MS_ass_size_slider_KR2_V7 (original de martindieter) | LoRA slider sobre krea2 | no disponible | no aplica | no disponible | Civitai (IDs 2916318 / 3299267) |
| Otros sliders de atributos para krea2 | LoRA slider | no disponible | no aplica | variable | no disponible |

No se dispone de datos de rendimiento comparativo entre estas variantes.

## Limitaciones y advertencias

- Contenido de nicho y potencialmente sensible: el atributo controlado es de naturaleza corporal; conviene revisar las politicas de uso y moderacion de la plataforma de destino.
- Licencia "other" sin terminos explicitos: no se aclaran las condiciones de uso comercial ni la redistribucion; hay que contactar con el autor o consultar la ficha original en Civitai.
- Dependencia total del modelo base krea2: sin acceso a ese base, el adaptador no es utilizable; sus requisitos y licencia no se detallan aqui.
- Sin garantias de preservacion del resto de la imagen: la afirmacion del autor original no esta respaldada por metricas publicadas.
- Riesgo de artefactos al usar la version boosted: multiplicar `lora_B` por 8 puede saturar el efecto y degradar la coherencia visual; no hay evaluacion publicada.
- Cero descargas y cero likes: no hay evidencia de validacion por la comunidad.
- Repositorio de 0.0 GB: posible ausencia de pesos subidos; verificar antes de usarlo.
- Sin informacion sobre sesgos, idiomas ni alucinacion (no aplica como modelo de texto, pero el sesgo visual del base puede propagarse).

## Enlaces

- Hugging Face: https://huggingface.co/NathanCarter/krea2-ass-size-slider-boosted
- Modelo original en Civitai (referencia del autor): https://civitai.com/models/2916318
- Modelo original en Civitai (referencia alternativa): https://civitai.com/models/3299267
- Modelo base krea2: no disponible en la informacion proporcionada.
