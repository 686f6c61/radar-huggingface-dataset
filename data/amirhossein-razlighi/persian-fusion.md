# AmirHossein-razlighi/persian-fusion

## Resumen

Persian Fusion es un conjunto de dos adaptadores LoRA (checkpoints A y B) para el modelo de difusion texto-a-imagen Qwen-Image-2.1, desarrollado por AmirHossein-razlighi. Su proposito es resolver un problema concreto: la generacion de texto persa correcto dentro de imagenes generadas, un escenario donde los modelos de difusion generalistas fallan con frecuencia al renderizar la grafia arabe-persa y sus formas ligadas. El checkpoint A cubre texto persa cotidiano sobre papel y en escenas (rotulos, carteles), mientras que el checkpoint B anade caligrafia Nastaliq de poesia persa con estetica de manuscrito.

El modelo base es Qwen-Image-2.1, un transformer de difusion para text-to-image; los adaptadores son LoRA de rango 32 (A) y rango 64 (B). El repositorio ocupa aproximadamente 0,6 GB e incluye ademas dos lectores CNN + BiLSTM + CTC empleados para clasificar y ordenar los intentos generados por legibilidad. La licencia es la Qwen Research License, de uso exclusivamente no comercial.

Es relevante para quienes necesitan renderizar tipografia persa fiable en pipelines de generacion de imagen, un nicho poco cubierto por los modelos generalistas. No es un modelo de lenguaje ni un sistema de razonamiento: es un adaptador de generacion de imagen especializado en escritura persa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer de difusion (Qwen-Image-2.1); checkpoints A (rango 32) y B (rango 64) |
| Parametros totales | no disponible (adaptadores LoRA; el modelo base Qwen-Image-2.1 no reporta cifra en la informacion disponible) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (text-to-image; sin ventana de contexto de tokens) |
| Tipos de cuantizacion | no disponible; inferencia en bfloat16 segun el ejemplo de la model card |
| Idiomas soportados | persa (fa); solo escritura persa |
| Licencia | Qwen Research License (uso no comercial; obligacion de mostrar "Built with Qwen") |
| Formato de pesos | safetensors (pytorch_lora_weights.safetensors); lectores en .pt |
| Modelo base | Qwen/Qwen-Image-2.1 |
| Libreria | diffusers |
| Tamano del repositorio | ~0,6 GB |
| Resoluciones recomendadas | A: 1024 x 1024; B: 1600 x 640 (hemistiquio), 1344 x 768 (verso) |
| Pasos de inferencia | 40 |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA acoplado a Qwen-Image-2.1, un pipeline de difusion texto-a-imagen. El checkpoint A (rango 32) se entreno durante unas 60.000 renderizaciones grandes y centradas de texto persa con fuentes OFL, con leyendas que incluian el texto tambien letra a letra en sus formas ligadas, muestreo de timesteps logit-normal y 8.500 pasos partiendo de una etapa previa; lleva incorporada una fuerza de 0,7 y se carga a 1,0. El checkpoint B (rango 64) se entreno sobre A ya fusionado durante 8.000 pasos y unas 47.500 lineas, combinando lineas reales de manuscrito con su texto exacto y renderizaciones sinteticas de caligrafia sobre textura de papel real.

La innovacion principal es el tratamiento explicito de la escritura persa en las leyendas de entrenamiento (texto y formas ligadas letra a letra), lo que permite al adaptador aprender la correspondencia entre la cadena de texto y su representacion grafica. Ademas, el repositorio incluye dos lectores OCR ligeros (CNN + BiLSTM + CTC) usados para ordenar los intentos generados por legibilidad; estos lectores evaluan unicamente la legibilidad, no la belleza estetica.

## Capacidades

- Generacion de texto persa correcto dentro de imagenes (checkpoint A): rotulos, carteles, texto sobre papel y en escenas.
- Caligrafia Nastaliq de poesia persa en estilo manuscrito (checkpoint B), con tinta negra sobre papel crema envejecido.
- Renderizacion de hemistiquios (una linea) y versos completos (dos lineas) segun resolucion.
- Composicion de ambos adaptadores: B se carga sobre A para combinar texto cotidiano y caligrafia.
- Clasificacion y ordenacion de intentos mediante lectores OCR integrados (legibilidad).
- Generacion por lotes con multiples semillas para seleccionar el mejor resultado.
- Interfaz de linea de comandos y aplicacion web local incluidas en el paquete del autor.
- No soporta tool calling, razonamiento multi-paso ni modalidades de audio o video.

## Casos de uso

- Rotulacion de comercios y senaletica: generar carteles con nombres de establecimientos en persa correcto (por ejemplo, "کافه بهار") usando el checkpoint A con escena `shop_sign`, adecuado porque el adaptador fue entrenado sobre texto persa cotidiano.
- Diseno de portadas y material editorial: producir cubiertas con titulos persos legibles, generando varias semillas y seleccionando la mejor mediante los lectores OCR incluidos.
- Ilustracion de poesia: crear laminas con versos de poetas persas en caligrafia Nastaliq manuscrita mediante el checkpoint B, apropiado para proyectos artisticos no comerciales.
- Prototipado de packaging: previsualizar etiquetas y envases con texto persa antes de la produccion tipografica real.
- Material didactico: generar ejercicios visuales con palabras persas para aprendizaje de lectoescritura, apoyandose en la alta tasa de acierto por palabra del checkpoint A.
- Maquetacion de libros y fanzines: componer paginas con versos caligraficos como elemento decorativo, combinando A y B en el mismo pipeline.
- Investigacion en generacion de texto en imagenes para escrituras no latinas: usar los lectores y el dataset redistribuible como base de evaluacion.

## Benchmarks y rendimiento

Datos de calidad reportados por el autor sobre textos no vistos en entrenamiento:

| Metrica | Checkpoint A | Checkpoint B |
|---|---|---|
| Palabras exactas (intento unico, lector estricto) | ~75 % | no disponible |
| Frases exactas (intento unico) | ~83 % | no disponible |
| Mejores 2 de 8 intentos en escena, leidos exactos por dos lectores IA independientes | 119 de 160 | no disponible |
| Hemistiquios aceptables (mejor 1 de 8, juez humano) | no aplica | 55 % |
| Versos aceptables (mejor 2 de 12, juez humano) | no aplica | 33 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; al ejecutarse sobre Qwen-Image-2.1 en bfloat16, requiere una GPU con memoria suficiente para el modelo base completo (no cuantificado en la informacion proporcionada).
- GPU recomendadas: no especificadas por el autor; el ejemplo usa `torch.Generator("cuda")` y `torch_dtype=torch.bfloat16`.
- GPU de consumo: no confirmado; depende del modelo base Qwen-Image-2.1, cuyo requisito de VRAM no se detalla.
- Despliegue: diffusers (`DiffusionPipeline`), paquete `persian-fusion` (CLI y app web local) instalable via `uv tool install` o `pip`.
- Latencia y throughput: no disponibles; se recomienda generar 4-8 intentos (A) u 8-12 (B) y seleccionar el mejor, lo que multiplica el coste de inferencia por prompt.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (adaptadores LoRA para renderizado de texto persa sobre modelos de difusion). Como referencia, el modelo base Qwen-Image-2.1 es el unico punto de comparacion mencionado, pero no se aportan sus especificaciones ni metricas.

## Limitaciones y advertencias

- No todos los intentos son correctos: es necesario generar varias semillas y seleccionar; los porcentajes de acierto son aproximados y dependen del texto.
- Los lectores OCR ordenan por legibilidad, no por belleza estetica; la seleccion final requiere revision humana.
- B esta pensado para poesia en mano manuscrita; para texto cotidiano debe usarse A.
- La escritura Shekasteh y otras variantes caligraficas tienen rendimiento debil.
- Solo soporta escritura persa; no es multilingue.
- Licencia Qwen Research: uso exclusivamente no comercial y obligacion de mostrar "Built with Qwen" en productos y documentacion derivados.
- Parte de los datos de entrenamiento de B es no comercial, lo que refuerza la restriccion de uso.
- Advertencia etica del autor: no presentar la caligrafia generada como obra de un caligrafo real ni como manuscrito historico.
- Riesgo de alucinacion tipografica: el modelo puede producir glifos plausibles pero incorrectos, especialmente en intentos unicos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AmirHossein-razlighi/persian-fusion
- Modelo base Qwen-Image-2.1: https://huggingface.co/Qwen/Qwen-Image-2.1
- Repositorio GitHub (codigo, CLI, app web, plantillas): https://github.com/amirhossein-razlighi/Persian_Fusion
- Dataset Persian Fusion: https://huggingface.co/datasets/AmirHossein-razlighi/persian-fusion-data
