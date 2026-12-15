# a12donhf/CPathOGen

## Resumen

CPathOGen es un modelo de difusion latente condicionada para generar mosaicos (tiles) de histopatologia con tincion H&E de 512 x 512 pixeles, desarrollado por Samarth Singhal y Varang Rai y publicado por el usuario a12donhf. Se trata de un fine-tuning de Stable Diffusion 2.1 base (Manojb/stable-diffusion-2-1-base) que incorpora un codificador espacial aprendido y modulos FiLM por bloques para controlar la morfologia y la apariencia celular durante el proceso de denoising.

El objetivo del modelo es la generacion de contrafactuales controlados: el investigador mantiene fijo el ruido de difusion, modifica un control concreto (tamano nuclear, excentricidad, solidez, gradiente o apariencia RGB) y genera una imagen emparejada. Comparando las predicciones de un modelo de patologia congelado sobre el par de imagenes se obtiene una sonda post-hoc de explicabilidad para modelos de diagnostico de cancer de mama.

Es relevante porque separa la generacion de la evaluacion: el repositorio incluye solo el generador, mientras que el ranking de candidatos con CellViT++ y el analisis independiente de nucleos requieren software y checkpoints propios. El checkpoint usa concatenacion latente con un codificador espacial aprendido y no es un `ControlNetModel` estandar de Diffusers ni un `DiffusionPipeline` autonomo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion latente condicionada (fine-tuning de Stable Diffusion 2.1 base) con codificador espacial aprendido y modulos FiLM por bloques |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de generacion de imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | openrail++ |
| Formato de pesos | safetensors (libreria diffusers) |

Otros datos del repositorio: tamano aproximado de 4.2 GB, pesos del generador de unos 4.16 GB, resolucion de salida 512 x 512, creado el 2026-09-30 y actualizado el 2026-11-06, 0 descargas y 1 like.

## Arquitectura y entrenamiento

CPathOGen parte de Stable Diffusion 2.1 base y anade un codificador espacial que transforma un mapa espacial celular en caracteristicas en el espacio latente, las cuales se concatenan con el latente de la imagen ruidosa. Sobre esa representacion, modulos FiLM (Feature-wise Linear Modulation) aplicados por bloques inyectan los controles de morfologia y apariencia durante el denoising. Las entradas son un mapa espacial en formato NPZ (con categorias tumor, inmune, estroma, celulas muertas y epitelio no neoplastico, codificadas por colores) y un vector de morfologia/apariencia en JSON.

El pipeline de datos descrito en la model card indica que CellViT++ proporciona los mapas celulares y los resumenes de morfologia/apariencia a partir de etiquetas debiles. No se especifican en la informacion disponible el numero de tokens o imagenes de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables a un modelo de difusion). La innovacion tecnica destacable es el control desacoplado de ruido y condicion: fijando la semilla se pueden generar pares contrafactuales con una unica variable modificada, lo que permite medir la respuesta de un modelo de patologia congelado. La model card advierte de que los pixeles exactos pueden variar entre hardware y precision numerica.

## Capacidades

- Generacion condicionada de imagenes de histopatologia H&E de 512 x 512 pixeles a partir de un mapa espacial celular y un vector de morfologia/apariencia.
- Control de morfologia nuclear: tamano (area y perimetro conjuntamente), excentricidad, solidez y gradiente.
- Control de apariencia RGB de la tincion.
- Generacion de contrafactuales emparejados manteniendo fija la semilla de ruido para aislar el efecto de un control.
- Barrido de controles en multiples niveles (la model card muestra barridos de cinco niveles, con offsets estandarizados relativos y, en el caso historico de excentricidad, coordenadas estandarizadas absolutas con 20 pasos y fuerza espacial 1).
- Salida acompanada de metadatos JSON de condicion y procedencia.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo generativo de imagen, no un modelo de lenguaje.

## Casos de uso

- Sonda de explicabilidad post-hoc en modelos de patologia: fijar la semilla, modificar un unico control morfologico y comparar las predicciones de un clasificador congelado sobre las imagenes emparejadas para medir la sensibilidad del modelo a esa caracteristica.
- Analisis de sensibilidad a caracteristicas nucleares: barrer el tamano nuclear o la excentricidad en varios niveles y cuantificar como cambia la probabilidad predicha de malignidad en cancer de mama.
- Aumento de datos controlado para investigacion: generar tiles sinteticos con distribuciones morfologicas especificas para estudiar el comportamiento de clasificadores bajo condiciones balanceadas.
- Estudio de sesgos de tincion: variar el vector de apariencia RGB manteniendo el mapa espacial para evaluar si un modelo depende de artefactos de tincion en lugar de la morfologia.
- Validacion de pipelines de segmentacion celular: usar los mapas espaciales de entrada y las imagenes generadas para comprobar la coherencia entre la segmentacion de entrada y la morfologia sintetizada.
- Docencia y comunicacion cientifica: ilustrar el efecto de cambios morfologicos sobre la apariencia histologica con imagenes controladas y reproducibles.
- Pruebas de software de inferencia: el modo `--synthetic-example` genera un diseno artificial para validar la instalacion, aunque no reproduce la evaluacion del paper.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; los pesos del generador ocupan aproximadamente 4.16 GB, a los que se suman el text encoder, tokenizer y scheduler del modelo base de Stable Diffusion 2.1, por lo que se requiere una GPU NVIDIA con CUDA y memoria suficiente para cargar el pipeline completo (el autor no publica cifras exactas).
- GPU recomendadas: no disponible; la model card solo indica una GPU NVIDIA con CUDA-enabled PyTorch y Python 3.10/3.11.
- Cabe en GPU de consumo: no disponible; el ejemplo oficial se ejecuta en un entorno Colab con runtime de GPU.
- Opciones de despliegue: inferencia mediante el codigo del proyecto (`inference/generate.py` del repositorio GitHub PathOGen), con descarga de pesos desde Hugging Face Hub; no es compatible como `DiffusionPipeline` estandar de Diffusers ni como `ControlNetModel`, por lo que no se indica soporte para vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponible; el ejemplo de la model card usa 30 pasos de denoising y fuerza espacial 2, y no ejecuta seleccion entre ocho semillas ni sondeo downstream.

## Comparativa con modelos similares

| Modelo | Tipo | Resolucion | Condicionamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CPathOGen | Difusion latente (fine-tuning de SD 2.1 base) | 512 x 512 | Mapa espacial celular + vector de morfologia/apariencia via FiLM | openrail++ | Hugging Face (a12donhf/CPathOGen) y GitHub |
| Stable Diffusion 2.1 base (Manojb/stable-diffusion-2-1-base) | Difusion latente texto-a-imagen | 512 x 512 | Texto | no disponible en la informacion | Hugging Face |
| CellViT++ | Segmentacion y clasificacion de nucleos | no disponible | Imagen H&E | no disponible en la informacion | Requiere software y checkpoints propios |

No se dispone de datos comparativos de rendimiento entre CPathOGen y alternativas de generacion histopatologica controlada en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio contiene solo el generador: el ranking de candidatos con CellViT++ y el analisis independiente de nucleos requieren software y checkpoints adicionales.
- No es un `ControlNetModel` ni un `DiffusionPipeline` autonomo de Diffusers; la integracion requiere el codigo del proyecto PathOGen.
- Los pixeles exactos pueden diferir entre hardware y precision numerica, lo que afecta a comparaciones pixel a pixel.
- La model card no documenta sesgos conocidos, tasas de alucinacion ni evaluacion clinica; se trata de una herramienta de investigacion para explicabilidad, no de un dispositivo medico.
- El modelo esta orientado a investigacion en histopatologia de cancer de mama con tincion H&E; su uso fuera de ese dominio no esta validado.
- Idioma declarado: solo ingles (etiqueta `en`), aunque al ser un modelo de imagen la relevancia es limitada.
- Licencia openrail++: existen restricciones de uso comercial y obligaciones de atribucion segun los terminos de OpenRAIL++; conviene revisar el texto completo antes de un uso en produccion.
- El ejemplo sintetico (`--synthetic-example`) es solo para pruebas de software y no reproduce la evaluacion del paper.
- No se especifican requisitos minimos de VRAM ni datos de entrenamiento (tamano del dataset, numero de imagenes), lo que dificulta evaluar la cobertura de dominios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/a12donhf/CPathOGen
- Codigo e instrucciones completas: https://github.com/a12dongithub/PathOGen
- Seccion de controles personalizados del README: https://github.com/a12dongithub/PathOGen#custom-spatial-and-morphology-controls
- Modelo base: Manojb/stable-diffusion-2-1-base (referenciado en la model card)
