# andrewxhill/MolmoBio-4B

## Resumen

MolmoBio-4B es un experimento de acoplamiento ("grafting") entre dos modelos abiertos: Molmo3-4B de Ai2, un modelo multimodal image-text-to-text capaz de conversar sobre fotografias y senalar objetos en ellas, y BioCLIP 2.5 (variante ViT-H/14) de Imageomics, un clasificador de especies entrenado sobre iNaturalist con un vocabulario de 258.263 nombres taxonomicos. El autor, andrewxhill, anade dos modulos pequenos entrenados —un traductor (`projector.safetensors`) que proyecta los diez mejores nombres de BioCLIP 2.5 al espacio de entrada de Molmo3, y un selector (`head.safetensors`) que elige un nombre a partir del estado interno de Molmo3— mientras ambos modelos base permanecen congelados y con sus pesos originales.

El objetivo es resolver un problema concreto: que un VLM generalista pueda identificar especies con la precision de un clasificador especializado y, ademas, razonar sobre esas identificaciones en lenguaje natural (contar individuos, distinguir plantas de animales, responder preguntas de seguimiento). El modelo se distribuye bajo licencia MIT, con un repositorio de 0,5 GB que contiene los modulos entrenados y el codigo de inferencia, no los pesos completos de los modelos base.

Es relevante como ejemplo reproducible de composicion de modelos abiertos sin reentrenamiento de los backbone, y como caso de estudio de integracion de salidas de un clasificador dentro del bucle de generacion de un VLM. El propio autor lo califica explicitamente como "toy experiment and a work in progress" y pide que no se use en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM (Molmo3-4B) acoplado a un clasificador de imagen (BioCLIP 2.5 ViT-H/14) mediante un proyector y una cabeza selectora entrenados |
| Parametros totales | 4B en el modelo base Molmo3-4B; parametros de los modulos anadidos no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo no publica pesos cuantizados) |
| Idiomas soportados | no disponible (la model card no declara idiomas) |
| Licencia | MIT |
| Formato de pesos | safetensors (`projector.safetensors`, `head.safetensors`) mas codigo Python; los pesos de los modelos base se descargan por separado |

## Arquitectura y entrenamiento

El sistema combina dos modelos congelados. Molmo3-4B detecta y delimita puntos sobre la imagen (animales con contorno, hasta dos plantas u hongos), y BioCLIP 2.5 clasifica cada punto usando dos vistas: la foto completa comprimida a un cuadrado y un recorte cuadrado alrededor del punto, promediando ambas y devolviendo los diez mejores nombres de un vocabulario de 258.263 taxones. En las ultimas 11 capas de atencion de BioCLIP 2.5 se enmascaran los parches pertenecientes a los contornos de otros puntos, de modo que cada identificacion no se contamina con los vecinos.

Los dos modulos entrenados solo actuan sobre el primer animal que Molmo3 senala: el traductor convierte los diez nombres y sus puntuaciones en embeddings dentro de la secuencia de entrada de Molmo3, y el selector lee el estado de Molmo3 y elige uno. El resto de puntos recibe directamente el nombre top de BioCLIP 2.5. Cuando la puntuacion top en un punto es 0,80 o inferior, se suman las puntuaciones medias de los recortes de los demas puntos del mismo tipo (animal o planta) antes de tomar el top; los puntos de planta solo reciben nombres de planta u hongo. Si Molmo3 no detecta nada, se usa el nombre de BioCLIP 2.5 para la foto completa.

El entrenamiento se hizo en dos fases sobre una H100. La primera entreno el traductor solo durante 100 actualizaciones con learning rate pico de 0,001 y cross-entropy de siguiente token sobre la respuesta, con un pool de 34.520 fotos de iNaturalist y 10.480 fotogramas de camara. La segunda mezclo 55.000 preguntas generales y entreno el traductor junto a un selector previo y adaptadores LoRA sobre Molmo3 durante 300 actualizaciones (learning rate pico de 0,0002, batch 128), anadiendo cross-entropy de diez clases sobre el nombre etiquetado; los adaptadores LoRA no se distribuyen. Para esta release se reentreno el traductor con un selector nuevo sobre 7.839 fotos en cache (5.576 iNaturalist, 2.263 camara), de las que se conservaron 6.700. La primera fase tardo unos 30 minutos y la segunda unas 2,5 horas.

## Capacidades

- Identificacion de especies en fotografias: nombres taxonomicos (genero y especie) con puntuacion de confianza entre 0 y 1.
- Localizacion visual: Molmo3 senala puntos y traza contornos sobre animales, plantas y hongos.
- Conversacion multimodal multi-turno sobre una misma imagen, con preguntas de seguimiento encadenadas.
- Conteo de individuos y razonamiento sobre la escena, con posibilidad de volver a senalar mientras responde.
- Salida estructurada en JSON con coordenadas en pixeles de cada punto, nombres, puntuaciones y texto intermedio entre pausas.
- Capacidad de disentir: Molmo3 lee los nombres y puntuaciones y puede escribir una respuesta que contradiga al clasificador.
- Gestion de incertidumbre: si el nombre correcto cae fuera del top-10 y la puntuacion top es baja, la respuesta objetivo apunta al genero o indica que no esta seguro.
- No soporta tool calling ni function calling de forma nativa; no hay modo thinking ni entrada de audio.

## Casos de uso

- Inventario biologico asistido en campo: a partir de fotos de camara trampa o de iNaturalist, el modelo localiza cada individuo, asigna un nombre taxonomico con confianza y permite preguntar despues por el numero de ejemplares o por las plantas presentes. Es adecuado porque combina deteccion y clasificacion especializada sin entrenar un detector nuevo.
- Revision de conjuntos de datos de biodiversidad: el modo `--json` devuelve coordenadas, nombres y puntuaciones por punto, lo que permite generar etiquetas candidatas y filtrar por umbral de confianza (0,80) antes de la validacion humana.
- Educacion y divulgacion: un asistente que responde "que animales hay en esta foto" y justifica cada identificacion mostrando la confianza del clasificador; util en aplicaciones de guias de naturaleza.
- Prototipado de pipelines de vision ecologica: sirve como referencia para integrar un clasificador de dominio especifico en un VLM generalista sin reentrenar los backbone, reutilizando el patron traductor + selector.
- Analisis de fotogramas de camara trampa: el entrenamiento incluyo 2.263 fotogramas de camara, por lo que el flujo esta pensado para imagenes de vigilancia de fauna, con preguntas de conteo sobre la escena.
- Verificacion de calidad de anotaciones: comparar la respuesta de Molmo3 con los nombres de BioCLIP 2.5 para detectar discrepancias y marcar imagenes ambiguas para revision manual.
- Demostracion tecnica de composicion de modelos abiertos: util en articulos y talleres sobre acoplamiento de modelos congelados y sobre evaluacion de la calibracion de clasificadores integrados en LLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta una comprobacion de regresion (`check.py`) sobre una foto de 2.688 x 1.512 pixeles en la que deben aparecer 12 puntos de animal con sus nombres, comparados con `showcase/expected.json`. No hay cifras de MMLU, HumanEval, GSM8K ni de exactitud taxonomica agregada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El autor indica que la primera ejecucion descarga ambos modelos base y requiere unos 25 GB de disco; la memoria necesaria para inferencia no se detalla.
- Entorno probado: Mac Studio con Apple M4 Max y 64 GB de memoria unificada, Python 3.12. El codigo selecciona CUDA o CPU si no hay GPU de Apple, pero solo se ha probado en Apple silicon.
- GPU recomendadas: no disponibles. El entrenamiento se realizo en una H100, pero no se publican requisitos de inferencia para GPU NVIDIA.
- Cabe en GPU de consumo: no confirmado; con 4B de parametros mas el codificador visual de BioCLIP 2.5 ViT-H/14, es previsible que requiera mas de 16 GB en precision completa, pero no hay medicion publicada.
- Opciones de despliegue: script propio `run.py` con `huggingface-hub==2.7.0` y `requirements.txt`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Los tiempos de entrenamiento reportados son 30 minutos (fase 1) y 2,5 horas (fase 2).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MolmoBio-4B | 4B (base) + modulos | no disponible | VLM + clasificador de especies acoplado | MIT | Hugging Face, repo de 0,5 GB con modulos y codigo |
| Molmo3-4B (Ai2) | 4B | no disponible | VLM generalista con pointing | no disponible en la informacion | Hugging Face |
| BioCLIP 2.5 ViT-H/14 (Imageomics) | no disponible | no disponible | Clasificador imagen-texto de especies, 258.263 taxones | no disponible en la informacion | Hugging Face |
| Modelos de identificacion de especies tipo iNaturalist | no disponible | no disponible | Clasificacion taxonomica | no disponible | no disponible |

La comparativa se limita a los dos modelos base, ya que no se han proporcionado datos de alternativas equivalentes que combinen VLM y clasificador biologico. No hay cifras de rendimiento que permitan comparar exactitud.

## Limitaciones y advertencias

- El autor declara explicitamente que es un experimento de juguete y un trabajo en curso, y pide que se mantenga fuera de produccion.
- Solo el primer animal senalado por Molmo3 pasa por el traductor y el selector; el resto de puntos recibe directamente el top de BioCLIP 2.5, con un heuristico de suma de puntuaciones cuando la confianza es de 0,80 o inferior.
- Molmo3 puede omitir animales o contarlos dos veces, segun la propia model card.
- Las identificaciones provienen de un clasificador con confianza entre 0 y 1 y pueden ser erroneas; el texto que ve Molmo3 incluye un aviso explicito en ese sentido.
- Cuando el nombre correcto queda fuera del top-10 y la puntuacion top es baja, el objetivo de entrenamiento es el genero o una expresion de duda, lo que degrada la especificidad de la respuesta.
- El codigo solo se ha probado en Apple silicon; el soporte CUDA y CPU existe pero no esta validado.
- `check.py` exige la foto a resolucion completa (2.688 x 1.512); una copia redimensionada puede cambiar los puntos detectados y hacer fallar la comprobacion.
- Los adaptadores LoRA usados en la segunda fase de entrenamiento no se distribuyen, por lo que el modelo publicado no reproduce exactamente el entrenamiento descrito.
- No hay informacion sobre sesgos, cobertura taxonomica fuera de iNaturalist, ni comportamiento con imagenes que no sean fotografias de naturaleza.
- La licencia MIT del repositorio no cubre necesariamente los pesos de los modelos base, cuyas condiciones deben consultarse en sus paginas de origen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/andrewxhill/MolmoBio-4B
- Articulo del autor sobre el acoplamiento: https://andrewxhill.com/grafting-bioclip-onto-molmo3/
- Modelo base Molmo3-4B: https://huggingface.co/allenai/Molmo3-4B
- Modelo base BioCLIP 2.5 ViT-H/14: https://huggingface.co/imageomics/bioclip-2.5-vith14
