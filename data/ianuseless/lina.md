# ianuseless/lina

## Resumen

`ianuseless/lina` es un adaptador LoRA de tipo DreamBooth para el modelo de difusion de texto a imagen Krea 2, desarrollado por el usuario ianuseless y entrenado sobre el checkpoint base `krea/Krea-2-Raw`. Su proposito es ensenar al modelo un concepto o sujeto concreto, invocado mediante el token `lina`, de forma que las generaciones incluyan ese concepto cuando aparece en el prompt. No es un modelo de lenguaje ni un modelo fundacional: es un delta de pesos que se carga sobre el pipeline `Krea2Pipeline` de diffusers.

El repositorio ocupa 1,0 GB, lo que corresponde a los pesos del adaptador LoRA en formato diffusers junto con las imagenes de muestra. La model card indica que se entreno sobre Krea 2 RAW y que las muestras publicadas se generaron con Krea 2 Turbo en 8 pasos de inferencia, lo que sugiere que el adaptador es compatible tanto con la variante RAW como con la variante Turbo destilada.

Su relevancia es limitada pero practica: muestra el flujo estandar de personalizacion de un modelo de difusion moderno con LoRA, con un ejemplo reproducible en diffusers, y sirve como plantilla para quien quiera entrenar adaptadores de concepto sobre Krea 2 sin reentrenar el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion Krea 2 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo text-to-image, no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (los prompts de la model card estan en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | diffusers (adaptador LoRA cargable con `load_lora_weights`) |

Datos adicionales del repositorio: tamano de 1,0 GB, 14 descargas, 0 likes, creado el 18 de diciembre de 2026 y actualizado el mismo dia. Modelo base declarado: `krea/Krea-2-Raw`. Etiquetas: `diffusers`, `text-to-image`, `lora`, `krea2`, `template:sd-lora`.

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA, es decir, un conjunto de matrices de bajo rango insertadas en las capas del modelo base de difusion Krea 2. La model card lo describe como un "DreamBooth-LoRA for Krea 2", entrenado sobre Krea 2 RAW. DreamBooth es una tecnica de personalizacion que ajusta el modelo para asociar un token raro (aqui `lina`) con un concepto o instancia visual concreta, de modo que el token actua como disparador en el prompt.

No se publican en la informacion disponible el rango del LoRA, el numero de pasos de entrenamiento, el tamano del dataset de imagenes, la resolucion de entrenamiento, la tasa de aprendizaje ni si se aplicaron tecnicas adicionales como regularizacion con imagenes de clase o aumento de datos. Tampoco se detalla la composicion del dataset ni si hubo etapas de refinamiento. La unica referencia al procedimiento de inferencia es que las muestras se generaron con Krea 2 Turbo a 8 pasos y `guidance_scale=0.0`, lo que es coherente con un modelo destilado que no requiere classifier-free guidance.

## Capacidades

- Generacion de imagenes de texto a imagen condicionada por el token `lina`, que activa el concepto aprendido.
- Personalizacion de concepto o instancia sobre el modelo base Krea 2 mediante LoRA, sin modificar los pesos originales.
- Compatibilidad con el pipeline `Krea2Pipeline` de diffusers y carga mediante `load_lora_weights`.
- Funcionamiento con la variante Turbo del modelo base a 8 pasos de inferencia y `guidance_scale=0.0`.
- No se documentan capacidades de edicion de imagen, inpainting, outpainting, control por pose o profundidad, ni soporte de tool calling, agentes o razonamiento multi-paso, al no ser un modelo de lenguaje.
- No se documenta soporte multilingue explicito; los prompts de ejemplo estan en ingles.

## Casos de uso

- Generacion de retratos o imagenes de un sujeto concreto en distintos escenarios: usando el prompt "A photo of lina on a wooden table indoors" o variantes, el adaptador inserta el concepto aprendido en escenas nuevas, lo que sirve para prototipar material visual de un personaje o producto.
- Creacion de variaciones de fondo manteniendo la identidad del concepto: la model card incluye ejemplos con fondo interior, exterior con hierba y fondo plano, lo que demuestra que el LoRA permite recolocar el sujeto sin reentrenar.
- Pruebas de concepto en pipelines de generacion con diffusers: el codigo de ejemplo permite integrar el adaptador en un script de Python con `Krea2Pipeline` y `load_lora_weights`, util para validar el flujo antes de escalar a produccion.
- Evaluacion comparativa de adaptadores LoRA sobre Krea 2: al ser un repositorio pequeno y con muestras publicadas, sirve como referencia para comparar calidad de personalizacion entre distintos LoRAs entrenados sobre el mismo base.
- Generacion rapida de imagenes de muestra para documentacion o demos: con Krea 2 Turbo a 8 pasos y `guidance_scale=0.0`, el coste de inferencia es bajo, adecuado para iterar prompts en un notebook.
- Base para entrenar adaptadores propios: la estructura del repositorio y el `instance_prompt` documentado (`lina`) sirven de plantilla para quien quiera replicar el proceso de DreamBooth-LoRA sobre Krea 2 con su propio concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye tres imagenes de muestra generadas con Krea 2 Turbo a 8 pasos, sin metricas cuantitativas como FID, CLIP score, similitud de identidad ni comparaciones numericas con otros adaptadores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Depende del modelo base Krea 2 cargado en `bfloat16` y del pipeline completo; el adaptador LoRA en si anade una sobrecarga pequena respecto al base.
- GPU recomendadas: no disponible. El ejemplo de la model card usa `torch_dtype=torch.bfloat16` y `.to("cuda")`, lo que requiere una GPU con soporte de bfloat16 (serie Ampere o posterior, como RTX 30/40, A100 o H100).
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; depende de los requisitos del modelo base Krea 2, no del LoRA.
- Opciones de despliegue: diffusers con `Krea2Pipeline` y `load_lora_weights`, segun el ejemplo oficial de la model card. No se documentan opciones para llama.cpp, Ollama, vLLM ni TGI, que no aplican a modelos de difusion de este tipo en el material disponible.
- Latencia y throughput: no disponibles. La unica referencia es que las muestras se generaron con 8 pasos de inferencia sobre Krea 2 Turbo, sin tiempos medidos.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de otros adaptadores LoRA comparables sobre Krea 2 ni metricas que permitan una comparacion cuantitativa. Como referencia estructural, cualquier LoRA de DreamBooth sobre el mismo base `krea/Krea-2-Raw` seria la categoria comparable, pero no se dispone de cifras de parametros, contexto ni rendimiento de alternativas en el material consultado.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card. Al ser un LoRA de concepto entrenado con un dataset no descrito, puede heredar sesgos del modelo base Krea 2 y del conjunto de imagenes usado en el entrenamiento.
- Riesgo de alucinacion: no aplica en el sentido de modelos de lenguaje, pero si existe riesgo de que el concepto `lina` se represente de forma inconsistente o se mezcle con el prompt cuando este es ambiguo.
- Limitaciones de contexto o idioma: no se documenta soporte multilingue; los ejemplos estan en ingles y no hay informacion sobre el comportamiento con prompts en castellano.
- Restricciones de licencia: el adaptador se publica bajo Apache 2.0, pero el uso comercial esta condicionado por la licencia del modelo base `krea/Krea-2-Raw`, que no se detalla en la informacion disponible y debe verificarse antes de un uso productivo.
- Caveats para produccion: el repositorio tiene 14 descargas y 0 likes, sin evidencia de validacion por parte de la comunidad; no se publican hiperparametros de entrenamiento ni metricas de calidad, por lo que la reproducibilidad y la robustez del adaptador no estan garantizadas.
- El token `lina` es el unico disparador documentado; usar el adaptador sin ese token puede no activar el concepto o degradar la generacion.
- El tamano del repositorio (1,0 GB) incluye pesos e imagenes de muestra; no se desglosa cuanto corresponde al adaptador frente a los ficheros auxiliares.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ianuseless/lina
- Modelo base: https://huggingface.co/krea/Krea-2-Raw
- Variante Turbo mencionada en la model card: `krea/Krea-2-Turbo` (sin URL explicita en la informacion proporcionada)
- Documentacion de diffusers: no se incluye enlace en la informacion disponible
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
