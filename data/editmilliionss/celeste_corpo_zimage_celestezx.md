# editmilliionss/celeste_corpo_zimage_celestezx

## Resumen

Celeste — Corpo (Z-Image Turbo) es un adaptador LoRA de tipo text-to-image desarrollado por el usuario editmilliionss. Se trata de un ajuste fino ligero sobre el modelo base Tongyi-MAI/Z-Image-Turbo, orientado a la generación de un personaje ficticio concreto: Celeste, una influenciadora digital generada íntegramente por IA. El adaptador se centra en la representación del cuerpo del personaje, mientras que el rostro se cubre con un LoRA complementario del mismo autor.

El modelo resuelve un problema de consistencia de personaje en flujos de generación de imágenes: permite reproducir de forma estable los rasgos físicos definidos de un personaje (cuerpo, cabello rizado con mechas color caramelo y un colgante de cruz dorada) mediante una palabra gatillo. Está pensado para integrarse en pipelines de difusión que ya utilicen Z-Image-Turbo como modelo base.

La relevancia del adaptador es acotada: se publica bajo licencia Apache 2.0, con un tamaño de repositorio de 0,2 GB y sin descargas ni valoraciones registradas en el momento de la consulta. No se dispone de información sobre idiomas soportados ni sobre evaluación cuantitativa del rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo de difusion Z-Image-Turbo |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo text-to-image) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`celeste_corpo_zimage_celestezx.safetensors`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA entrenado sobre Tongyi-MAI/Z-Image-Turbo, un modelo de difusion para generacion de imagenes a partir de texto. El ajuste se realizo con 40 imagenes del cuerpo del personaje durante 1500 pasos, segun la model card del autor. La configuracion de inferencia recomendada es de 1224x1536 pixeles, 8 pasos de muestreo y CFG 1, coherente con el caracter "turbo" del modelo base, que prioriza pocos pasos de denoising.

La model card no detalla la composicion del dataset de entrenamiento, la tecnica de regularizacion empleada ni si se aplicaron tecnicas adicionales como captions automaticos o enmascaramiento. La fuerza recomendada del adaptador es 0.5, y se indica que debe combinarse con el LoRA de rostro `editmilliionss/celeste_rosto_zimage_v2` (palabra gatillo `celesteface`, fuerza 0.8) para obtener la representacion completa del personaje.

## Capacidades

- Generacion de imagenes de cuerpo completo o parcial de un personaje ficticio concreto a partir de texto.
- Consistencia de personaje mediante la palabra gatillo `celestezx`.
- Reproduccion de rasgos definidos: cuerpo, cabello rizado con mechas color caramelo y colgante de cruz dorada.
- Composicion con un LoRA de rostro del mismo personaje para generar la figura completa.
- Integracion en pipelines text-to-image basados en Z-Image-Turbo.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision ni audio, por tratarse de un modelo de generacion de imagenes.

## Casos de uso

- Creacion de contenido para redes sociales de un personaje digital: el LoRA permite generar imagenes coherentes de Celeste en distintas poses y escenarios manteniendo los rasgos fisicos definidos.
- Ilustracion de ficcion y narrativa serializada: al fijar la apariencia del personaje, se pueden producir ilustraciones consistentes a lo largo de una historia o comic.
- Prototipado de personajes para videojuegos o animacion: sirve como referencia visual rapida de un diseno de personaje antes de pasar a modelado 3D.
- Generacion de material promocional de una marca ficticia o real asociada al personaje: banners, posts y piezas graficas con identidad visual estable.
- Pruebas de concepto de pipelines de difusion: util para evaluar la combinacion de LoRA de cuerpo y rostro sobre Z-Image-Turbo en configuraciones de pocos pasos.
- Creacion de datasets sinteticos de personaje: permite generar variaciones controladas de un mismo sujeto para entrenar otros modelos o adaptadores.
- Experimentacion artistica: exploracion de estilos y composiciones manteniendo la identidad del personaje como ancla visual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica; depende del modelo base Z-Image-Turbo y de la resolucion de salida (1224x1536 recomendada).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; el adaptador en si ocupa 0,2 GB, pero el requisito real lo determina el modelo base.
- Opciones de despliegue: no se documentan en la model card; al ser un LoRA en safetensors, es compatible con los runners que soporten Z-Image-Turbo y carga de adaptadores LoRA.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Celeste — Corpo (Z-Image Turbo) | LoRA sobre Z-Image-Turbo | no disponible | no aplica | Apache 2.0 | Hugging Face |
| Tongyi-MAI/Z-Image-Turbo | Modelo base text-to-image | no disponible | no aplica | no disponible en la informacion | Hugging Face |
| editmilliionss/celeste_rosto_zimage_v2 | LoRA de rostro del mismo personaje | no disponible | no aplica | no disponible en la informacion | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de nicho: representa un unico personaje ficticio y no esta pensado como generador de imagenes de proposito general.
- Dependencia del modelo base: requiere Z-Image-Turbo y, para resultados completos, el LoRA de rostro complementario del mismo autor.
- Fuerza recomendada de 0.5: valores superiores pueden degradar la calidad o sobreajustar el estilo; no se documenta el comportamiento fuera de ese rango.
- Sesgos conocidos: no documentados; al entrenarse con 40 imagenes de un personaje concreto, puede reproducir sesgos esteticos del dataset.
- Riesgo de alucinacion visual: como todo modelo de difusion, puede generar detalles anatomicos incorrectos, especialmente en cuerpos completos y manos.
- Idiomas soportados: no disponibles; las palabras gatillo estan en portugues (`celestezx`, `celesteface`), lo que puede condicionar el prompting.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Z-Image-Turbo, no confirmada en la informacion disponible.
- Sin validacion externa: cero descargas y cero valoraciones en el momento de la consulta; no hay evidencia de calidad en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/editmilliionss/celeste_corpo_zimage_celestezx
- LoRA de rostro complementario: https://huggingface.co/editmilliionss/celeste_rosto_zimage_v2
- Modelo base: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
