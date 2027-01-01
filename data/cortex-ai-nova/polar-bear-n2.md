# cortex-ai-nova/Polar-Bear-N2

## Resumen

Polar-Bear-N2 es un modelo multimodal any-to-any publicado por cortex-ai-nova y desarrollado por Cortex-AI para el equipo Everest. Es un ajuste fino de google/gemma-4-E4B-it especializado en el reconocimiento de animales y figuras (figurines, miniaturas de animales) a partir de una imagen, devolviendo el nombre del animal y tres datos curiosos en ruso. Segun los metadatos del Hub, los pesos completos suman 7.996.156.490 parametros (alrededor de 8.000 millones) y el repositorio ocupa 16,0 GB en formato safetensors.

La version N2 no modifica los pesos respecto a Polar-Bear-N1: el cambio principal es un nuevo prompt de sistema embebido en la plantilla de chat (chat_template) y replicado en system_prompt.txt. Ese prompt instruye al modelo a responder solo en ruso y kazajo, y a limitarse al reconocimiento de animales y figuras. Si la aplicacion no envia un mensaje system explicito, el prompt se aplica de forma automatica; si se envia uno propio, el comportamiento puede variar.

Es relevante porque muestra un caso de uso muy concreto y acotado (vision especializada en modelos de animales y miniaturas) sobre una base multimodal moderna, distribuido con licencia Apache-2.0 y con dataset y atribucion de imagenes documentados. Con 57 descargas y 0 likes en el momento de la consulta, es un experimento de investigacion poco adoptado todavia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal any-to-any basada en google/gemma-4-E4B-it (detalles internos no disponibles) |
| Parametros totales | 7.996.156.490 (metadatos Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponibles en la model card (pesos en safetensors; la base admite cuantizacion estandar) |
| Idiomas soportados | en, ru en metadatos; el prompt de sistema restringe las respuestas a ruso y kazajo |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en shards + configuracion, chat_template y archivos del procesador |

## Arquitectura y entrenamiento

El modelo parte de la base google/gemma-4-E4B-it y se afina para una tarea multimodal concreta: recibir una imagen de un animal o de una figura de animal y generar una respuesta textual con su identificacion y tres hechos curiosos. La model card no detalla la arquitectura interna, el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO; por metadatos de la base se conoce que el backbone es Gemma 4 E4B-IT y que el pipeline declarado es any-to-any.

Los datos usados segun la model card incluyen imagenes de animales de iNaturalist (CC0, CC-BY, CC-BY-SA; autores listados en credits.jsonl), Oxford-IIIT Pet, Cipher-AI/Animal-Caption y Rapidata/Other-Animals-10 (GPL-2.0); imagenes de figuras generadas con stabilityai/sdxl-turbo y fotos personales del autor; y textos de hechos basados en articulos de Wikipedia (CC BY-SA 4.0) reescritos por el modelo. Hay que tener en cuenta que el responsable del desarrollo indica que en N2 los pesos no cambiaron respecto a N1: solo se anadio el nuevo prompt de sistema en la plantilla de chat.

## Capacidades

- Identificacion de animales a partir de imagenes y generacion de tres datos curiosos en ruso.
- Reconocimiento de figuras y miniaturas de animales.
- Procesamiento multimodal any-to-any (imagen + texto como entrada).
- Instrucciones en ruso y kazajo segun el prompt de sistema; la base soporta ingles.
- No se documentan capacidades de tool calling, function calling ni razonamiento multi-paso.
- No se documentan modos de pensamiento, audio ni generacion de imagen.

## Casos de uso

- Clasificacion de imagenes de fauna en aplicaciones educativas: se envia una foto y el modelo devuelve el nombre del animal y tres curiosidades en ruso, adecuado para fichas de zoologia introductoria.
- Identificacion de figuras de coleccion (figurines): en catalogos personales o tiendas de segunda mano, el modelo puede nombrar la especie representada a partir de una foto de la pieza.
- Asistente para aplicaciones infantiles: con el prompt de sistema por defecto, el modelo mantiene respuestas en ruso y centradas en animales, reduciendo derivas de dominio.
- Prueba de concepto de pipeline any-to-any: sirve para evaluar el procesador multimodal de Gemma 4 en un entorno pequeno antes de pasar a produccion.
- Clasificacion preliminar en archivos fotograficos de naturaleza: etiquetado rapido y posterior revision humana, dado el riesgo documentado de confusion entre especies similares.
- Filtrado de contenido en herramientas de moderacion tematica: permite descartar o enrutar imagenes que contienen animales o figuras antes de un analisis mas profundo.
- Demostracion academica de ajuste fino multimodal: al documentarse dataset, atribuciones y licencia, es util como ejemplo formativo de personalizacion de un modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no incluye metricas, protocolo de evaluacion ni parametros detallados de entrenamiento de N1 o N2, y recomienda evaluar sobre un conjunto propio, incluidos ruso y kazajo.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card; con unos 8.000 millones de parametros safetensors en precision completa o bfloat16, el peso ronda los 16 GB en disco (tamano real del repositorio), lo que situa la carga en entorno de unas 16-24 GB de VRAM segun precision y overhead.
- GPU recomendadas: no disponibles por parte del autor; por tamano, encajan GPU de 24 GB o superiores (RTX 4090, A40, L40S, A100) y, con cuantizacion, GPU consumer de 12-16 GB.
- GPU consumer: no confirmado por el autor; razonablemente en RTX 3090/4090 (24 GB) o en tarjetas de 16 GB con cuantizacion, pendiente de validacion.
- Opciones de despliegue: no documentadas en la model card; requiere un runtime con soporte multimodal para Gemma 4. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Polar-Bear-N2 | 7.996.156.490 | no disponible | Apache-2.0 | Vision de animales y figuras, respuestas en ruso/kazajo | Hub, 57 descargas |
| Polar-Bear-N1 | no disponible | no disponible | Apache-2.0 segun el repositorio relacionado | Version previa, mismos pesos | Hub (referenciado en la model card) |
| google/gemma-4-E4B-it | no disponible | no disponible | no disponible en la informacion | Base multimodal generalista | Hub (modelo base) |

No hay datos de rendimiento comparativo publicados para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- Riesgo alto de confusion entre especies similares, juguetes y animales reales, y de imagenes fuera de la distribucion de entrenamiento.
- Riesgo de alucinacion en los datos curiosos: el autor advierte de que puede generar hechos incorrectos con seguridad; conviene verificar nombres y datos en fuentes independientes.
- La iluminacion, el angulo y la calidad de la foto afectan a la respuesta.
- El prompt de sistema restringe las respuestas a ruso y kazajo; los metadatos solo declaran en y ru, de modo que el kazajo no dispone de garantia de calidad.
- El prompt de sistema se inyecta solo si la aplicacion no envia un mensaje system propio; en otro caso el comportamiento cambia. Revisar la plantilla al migrar de entorno.
- No se debe usar la salida como unica base para decisiones de seguridad o cuidados animales.
- Restricciones de licencia: la distribucion se anuncia como Apache-2.0, pero los datos fuente tienen licencias propias (GPL-2.0 en Rapidata/Other-Animals-10, CC BY-SA 4.0 en textos de Wikipedia, condiciones CC various en iNaturalist); la reutilizacion comercial debe revisar las atribuciones en credits.json.
- No hay metricas publicadas ni protocolo de evaluacion reproducible; el rendimiento real debe medirse en un conjunto propio, incluido kazajo.

## Enlaces

- Hugging Face: https://huggingface.co/cortex-ai-nova/Polar-Bear-N2
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Version previa: https://huggingface.co/cortex-ai-nova/Polar-Bear-N1
- Datasets citados: https://huggingface.co/datasets/Cipher-AI/Animal-Caption y https://huggingface.co/datasets/Rapidata/Other-Animals-10
- No hay enlaces de paper, blog, repositorio de codigo ni demo en la informacion disponible.
