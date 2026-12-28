# AmirHossein-razlighi/persian-fusion

## Resumen

Persian Fusion es un conjunto de adaptadores LoRA para el modelo de generacion de imagenes Qwen-Image-2.1, desarrollado por AmirHossein-razlighi, cuyo objetivo es renderizar texto en persa (farsi) de forma correcta dentro de imagenes generadas. El proyecto cubre dos casos diferenciados: escritura persa cotidiana en papel y escenas (checkpoint A), y caligrafia de poesia persa con estilo de manuscrito (checkpoint B).

El modelo resuelve un problema conocido de los modelos text-to-image: la representacion deficiente de alfabetos no latinos, especialmente el persa con su escritura ligada y sus formas contextuales de las letras. Para ello emplea adaptadores de bajo rango (rank 32 para A, rank 64 para B) sobre la base Qwen-Image-2.1, que se pueden apilar en inferencia (B sobre A).

Es relevante ahora porque propone una metodologia practica para el renderizado de texto en modelos de difusion: entrenamiento con subtitulos que incluyen el texto letra por letra en sus formas unidas, lectores CNN+BiLSTM+CTC para clasificar intentos y seleccionar los mejores, y un paquete de codigo abierto que automatiza la generacion y el ranking. Su uso es exclusivamente no comercial bajo licencia Qwen Research.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA sobre Qwen-Image-2.1 (modelo de difusion text-to-image) |
| Parametros totales | No disponible (peso del repo: 0.6 GB, incluye checkpoints y lectores) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no aplica a modelos de difusion; ventana de prompt no especificada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Persa (fa) |
| Licencia | Qwen Research License Agreement (uso no comercial, atribucion "Built with Qwen") |
| Formato de pesos | safetensors (LoRA) y .pt (lectores CNN+BiLSTM+CTC) |

## Arquitectura y entrenamiento

El proyecto se compone de dos adaptadores LoRA que se aplican sobre Qwen-Image-2.1 mediante `diffusers`. El checkpoint A tiene rank 32, con fuerza 0.7 incorporada en el entrenamiento (se carga a fuerza 1.0), y se entrena durante 8.500 pasos sobre aproximadamente 60.000 renders grandes y centrados de texto persa en fuentes OFL, con subtitulos que incluyen el texto tambien letra por letra en sus formas unidas y muestreo de pasos logit-normal. El checkpoint B tiene rank 64, se entrena 8.000 pasos sobre A fusionado, con aproximadamente 47.500 lineas procedentes de lineas reales de manuscritos con su texto exacto y renders sinteticos de caligrafia sobre textura real de papel.

Como innovacion tecnica, el proyecto incluye dos lectores OCR ligeros (CNN + BiLSTM + CTC) entrenados para puntuar los intentos generados y seleccionar los de mayor legibilidad. El paquete `persian-fusion` automatiza la generacion de multiples semillas, la seleccion del mejor intento y la reproduccion exacta del formato de subtitulo usado en el entrenamiento, necesario para que los LoRA funcionen correctamente con `diffusers`.

## Capacidades

- Generacion text-to-image de texto persa cotidiano sobre papel y en escenas (checkpoint A), con rank 32.
- Generacion de caligrafia persa estilo Nastaliq en negro sobre papel envejecido, con formato de manuscrito (checkpoint B), con rank 64.
- Renderizado de poesia persa en una o dos lineas (versos), con dimensiones recomendadas de 1600x640 para media linea y 1344x768 para verso.
- Seleccion automatica de intentos mediante lectores CNN+BiLSTM+CTC que puntuan legibilidad.
- Composicion de adaptadores: B se carga sobre A (A a fuerza 1.0, B a 0.5) para caligrafia.
- Soporte de CLI y aplicacion web local para generacion por lotes con multiples semillas.
- No dispone de tool calling, agentes ni razonamiento multi-paso; es un modelo de difusion, no un LLM.
- Soporte linguistico limitado a persa (fa); no hay capacidades multilingues declaradas.

## Casos de uso

- Generacion de carteles y rotulos comerciales con texto persa: usar el checkpoint A con escenas como `shop_sign` para crear letreros legibles en comercios, con 4-8 intentos y seleccion del mejor.
- Diseno de material editorial y portadas con texto persa: A permite renderizar frases cotidianas a 1024x1024 con aproximadamente 83% de frases exactas en single attempts, adecuado para mockups y borradores.
- Ilustracion de manuscritos y libros de poesia: B permite generar media linea caligrafica Nastaliq a 1600x640 con aproximadamente 55% de piezas aceptables entre los mejores candidatos.
- Creacion de tarjetas y felicitaciones personalizadas en persa: combinacion de A con texto corto y multiples semillas para obtener legibilidad consistente.
- Prototipado de identidad visual con tipografia persa: generacion de muestras de marca con fuentes OFL y clasificacion automatica con los lectores incluidos.
- Generacion de datos sinteticos para entrenamiento de OCR persa: los lectores y el pipeline producen pares imagen-texto con etiquetas alineadas, utiles para ampliar datasets de reconocimiento de texto.
- Integracion en pipelines educativos de demonstracion de LoRA y difusion para investigacion sobre renderizado de escrituras no latinas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible, salvo las metricas internas del autor descritas a continuacion.

| Metrica | Resultado | Notas |
|---|---|---|
| Checkpoint A, exactitud por palabra (single attempt, lector estricto) | ~75 % | Textos no vistos en entrenamiento |
| Checkpoint A, exactitud por frase (single attempt) | ~83 % | Textos no vistos en entrenamiento |
| Checkpoint A, en escenas (2 mejores de 8 intentos) | 119 de 160 leidos exactamente | Por dos lectores de IA independientes |
| Checkpoint B, media linea aceptable (mejor de 8) | 55 % | Juez humano, legible y bello |
| Checkpoint B, verso aceptable (mejor 2 de 12) | 33 % | Juez humano, legible y bello |

No se dispone de comparaciones frente a MMLU, HumanEval, GSM8K ni frente a otros modelos de generacion de texto en imagen (no disponible).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repo de adaptadores ocupa 0.6 GB y requiere cargar la base Qwen-Image-2.1 en bfloat16, lo que implica GPU con memoria suficiente para un modelo text-to-image grande (el autor no publica cifras de VRAM).
- GPU recomendadas: no disponible en la informacion; el ejemplo del autor usa CUDA con bfloat16.
- Compatibilidad con consumer GPU: no disponible.
- Opciones de despliegue: `diffusers` con `DiffusionPipeline` y carga de LoRA; el paquete `persian-fusion` (instalable via `uv` o `pip`) con CLI y app web local.
- Latencia y throughput: no disponibles; el pipeline requiere multiples intentos (4-8 para A, 8-12 para B) por prompt, con 40 pasos de inferencia.

## Comparativa con modelos similares

No disponible en la informacion proporcionada. El proyecto es un adaptador LoRA especifico para Qwen-Image-2.1 orientado a renderizado de persa, y no se aportan comparativas con otras alternativas como modelos text-to-image multilingues o adaptadores para otros alfabetos.

## Limitaciones y advertencias

- No todos los intentos son correctos: el autor recomienda generar varias semillas y quedarse con la mejor.
- Los lectores puntuan unicamente legibilidad, no belleza estetica.
- El checkpoint B esta pensado para poesia en mano de manuscrito; para texto cotidiano debe usarse A.
- Los estilos Shekasteh y otras escrituras persas son debiles segun el autor.
- Soporte limitado a escritura persa (fa); no hay capacidades multilingues.
- Licencia Qwen Research: uso exclusivamente no comercial; los productos derivados y la documentacion deben mostrar "Built with Qwen".
- Parte de los datos de entrenamiento de B es no comercial, con implicaciones para la redistribucion.
- La model card pide no presentar la caligrafia generada como obra de un caligrafo real ni como manuscrito historico.
- La reproduccion exacta del formato de subtitulo del entrenamiento es necesaria para usar los LoRA directamente con `diffusers`; el paquete `persian-fusion` automatiza esa tarea.
- La model card advierte que las muestras destacadas son la mejor de 6-12 intentos, por lo que el resultado medio puede ser inferior al mostrado.

## Enlaces

- Hugging Face: https://huggingface.co/AmirHossein-razlighi/persian-fusion
- Repositorio GitHub: https://github.com/amirhossein-razlighi/Persian_Fusion
- Dataset de entrenamiento: https://huggingface.co/datasets/AmirHossein-razlighi/persian-fusion-data
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
