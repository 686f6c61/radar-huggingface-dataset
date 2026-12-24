# Archemimi/sabine

## Resumen

Archemimi/sabine es un LoRA de tipo DreamBooth para el modelo de generacion de imagenes Krea 2, publicado por el usuario Archemimi el 23 de diciembre de 2026. El adaptador se ha entrenado sobre la variante Krea 2 RAW (krea/Krea-2-Raw) y las muestras publicadas se han generado con la variante Krea 2 Turbo. Su proposito es incorporar un concepto visual concreto, activado mediante el token "sabine", a las generaciones del modelo base.

No se trata de un modelo completo, sino de un adaptador de bajo rango (LoRA) que se carga sobre el pipeline Krea2Pipeline de la libreria diffusers. El repositorio ocupa 0,8 GB, lo que corresponde a los pesos del adaptador y las imagenes de ejemplo, no a un modelo fundacional. Se distribuye bajo licencia Apache 2.0.

Su relevancia actual es limitada pero representativa del ecosistema: muestra el flujo habitual de personalizacion de modelos text-to-image de nueva generacion mediante LoRA, con una integracion directa en diffusers y un unico token de activacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion text-to-image Krea 2 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria diffusers) |

Datos adicionales: modelo base krea/Krea-2-Raw, pipeline text-to-image, tamano del repositorio 0,8 GB, token de activacion "sabine".

## Arquitectura y entrenamiento

El adaptador es un LoRA de bajo rango entrenado con la tecnica DreamBooth sobre Krea 2 RAW, segun indica el autor en la model card. El LoRA se inyecta sobre las capas del modelo base de difusion Krea 2, de modo que la generacion combina el conocimiento previo del modelo fundacional con el concepto aprendido del token "sabine".

El autor no detalla el numero de imagenes de entrenamiento, el numero de pasos, la tasa de aprendizaje ni los hiperparametros del LoRA. Tampoco especifica si el entrenamiento se realizo con regularizacion por captions o con repeticion. Las muestras publicadas (tres imagenes en sample_0.png, sample_1.png y sample_2.png) se generaron sobre Krea 2 Turbo con 8 pasos de inferencia y guidance_scale de 0.0, segun el ejemplo de codigo de la model card.

## Capacidades

- Generacion de imagenes text-to-image mediante el token de activacion "sabine" aplicado sobre el modelo base Krea 2.
- Composicion con el modelo base: el LoRA se carga con `pipe.load_lora_weights("Archemimi/sabine")` sobre Krea2Pipeline.
- Funciona tanto con Krea 2 Turbo (muestras oficiales a 8 pasos) como con el modelo base Krea 2 RAW sobre el que fue entrenado.
- No dispone de capacidades de texto, razonamiento, codigo, tool calling, agentes ni vision, al ser un adaptador de un modelo de difusion.
- Soporte multilingue: no disponible; las instrucciones de la model card estan en ingles.

## Casos de uso

- Personalizacion de retratos o conceptos visuales recurrentes: el token "sabine" permite generar el concepto en escenas nuevas (mesa de madera, exterior, fondo neutro) manteniendo coherencia visual, segun las tres muestras publicadas.
- Prototipado rapido en diffusers: los desarrolladores pueden cargar el LoRA sobre Krea2Pipeline con unas pocas lineas de codigo y evaluar resultados en 8 pasos con Krea 2 Turbo.
- Generacion de imagenes de producto o personajes en fondos variados: la model card demuestra consistencia en interiores, exteriores y fondos neutros.
- Integracion en pipelines de generacion por lotes: el adaptador puede combinarse con el modelo base en scripts automatizados de produccion de imagenes.
- Investigacion sobre personalizacion con LoRA y DreamBooth: sirve como ejemplo practico de adaptador de bajo rango sobre un modelo de difusion reciente.
- Comparacion de tecnicas de entrenamiento: al ser un LoRA aislado de 0,8 GB, permite estudiar los efectos de la personalizacion sin modificar los pesos del modelo fundacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma especifica. Al cargarse sobre el modelo base Krea 2, los requisitos son los del modelo fundacional mas la sobrecarga minima del adaptador LoRA.
- GPU recomendadas: no disponibles. El ejemplo oficial de la model card emplea `torch.bfloat16` y `.to("cuda")`, lo que requiere una GPU compatible con bfloat16.
- Cabe en GPU de consumo: no disponible; depende del modelo base Krea 2.
- Opciones de despliegue: diffusers con Krea2Pipeline (unico metodo documentado en la model card). No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: las muestras se generaron con Krea 2 Turbo en 8 pasos de inferencia; no se publican tiempos concretos.

## Comparativa con modelos similares

| Modelo | Tipo | Modelo base | Licencia | Disponibilidad | Contexto / tarea |
|---|---|---|---|---|---|
| Archemimi/sabine | LoRA DreamBooth | krea/Krea-2-Raw | Apache 2.0 | Hugging Face, diffusers | Text-to-image personalizado |
| krea/Krea-2-Raw | Modelo base de difusion | no aplica | no disponible en la informacion | Hugging Face | Text-to-image generico |
| krea/Krea-2-Turbo | Modelo base de difusion | no disponible en la informacion | no disponible en la informacion | Hugging Face | Text-to-image en pocos pasos |

No se dispone de datos comparativos de parametros, contexto ni rendimiento en benchmarks para ninguno de estos modelos en la informacion proporcionada. El LoRA solo es comparable en funcion del modelo base sobre el que se monta.

## Limitaciones y advertencias

- Se trata de un adaptador, no de un modelo autonomo: sin el modelo base Krea 2 no puede utilizarse.
- No se documentan sesgos conocidos ni la composicion del dataset de entrenamiento; no es posible evaluar riesgos de representacion.
- Riesgo de alucinacion: no aplica en el sentido textual, pero la fidelidad del concepto generado depende del entrenamiento y no se detalla su calidad ni sus limites.
- Restricciones de licencia: el LoRA se publica como Apache 2.0, pero el uso comercial puede quedar condicionado por la licencia del modelo base krea/Krea-2-Raw, que no se especifica en la informacion.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion externa ni reportes de fallos.
- Idiomas: no disponibles; las instrucciones de la model card estan en ingles.
- Solo hay un token de activacion ("sabine"); no se documentan parametros recomendados de fuerza del LoRA ni de CFG mas alla de guidance_scale 0.0 en el ejemplo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Archemimi/sabine
- Modelo base: https://huggingface.co/krea/Krea-2-Raw
- Variante Turbo: https://huggingface.co/krea/Krea-2-Turbo
- Muestras: sample_0.png, sample_1.png y sample_2.png (archivos del repositorio de Hugging Face)
