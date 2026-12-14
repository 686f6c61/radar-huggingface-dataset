# Maneesha9712/flickr8k-captioner

## Resumen

Flickr8k-captioner es un modelo de generacion de descripciones (image captioning) en ingles desarrollado por Maneesha9712 en el marco del proyecto academico IE7615. Su proposito es generar una frase corta en ingles que describa una fotografia, pensada especificamente para usuarios con discapacidad visual que emplean lectores de pantalla. El modelo combina un codificador convolucional congelado (MobileNetV3Large preentrenado en ImageNet) con un decodificador LSTM de 256 unidades dotado de atencion y busqueda por haz de anchura 3.

El modelo se entrena sobre el split oficial de Flickr8k (6.000 fotografias de entrenamiento) y alcanza un BLEU-4 de validacion de 20,12 ± 0,34 en tres semillas. El repositorio incluye tres pesos entrenados con semillas distintas (42, 43 y 44) en formato Keras, ademas de un vocabulario de 2.533 palabras. Es un modelo pequeno, de tipo investigacion, con licencia restringida a uso de investigacion.

Su relevancia es limitada fuera del ambito academico: no es un modelo de lenguaje generalista ni compite con sistemas multimodales modernos, sino un ejemplo educativo de pipeline codificador-decodificador para captioning con un caso de uso de accesibilidad claro. El tamano del repositorio es de 0,1 GB y la libreria utilizada es Keras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (MobileNetV3Large congelado) + decodificador LSTM-256 con atencion y beam search de anchura 3 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (captioning de una sola frase por imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (captioning); no se documentan otros idiomas |
| Licencia | research-only (other) |
| Formato de pesos | Keras (.keras) |

## Arquitectura y entrenamiento

La arquitectura es un pipeline clasico de captioning: un extractor de caracteristicas visuales congelado (MobileNetV3Large preentrenado en ImageNet) que produce una representacion de la imagen, seguido de un decodificador LSTM de 256 unidades que incorpora atencion sobre las caracteristicas visuales y genera la secuencia de palabras mediante busqueda por haz de anchura 3. El vocabulario consta de 2.533 palabras y las descripciones se generan en ingles.

El entrenamiento se realizo sobre el split oficial de Flickr8k, con 6.000 fotografias de entrenamiento. Se entrenaron tres semillas independientes (42, 43 y 44), de las que la aplicacion utiliza la semilla 44. La metrica reportada es BLEU-4 de validacion: 20,12 ± 0,34 entre las tres semillas. No se documenta el numero de tokens de entrenamiento, la composicion detallada del dataset ni el uso de RLHF o DPO; el codigo asociado esta disponible en el repositorio de GitHub del autor.

## Capacidades

- Generacion de descripciones cortas en ingles para imagenes (una frase por fotografia).
- Codificacion visual mediante MobileNetV3Large preentrenado en ImageNet.
- Decodificacion autoregresiva con atencion y busqueda por haz (anchura 3).
- Orientado a accesibilidad: pensado para lectores de pantalla de usuarios con discapacidad visual.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No soporta vision mas alla del captioning (no hay VQA, deteccion ni segmentacion).
- No se documentan capacidades multilingues ni modo de razonamiento explicito.

## Casos de uso

- Descripcion de imagenes para lectores de pantalla: el modelo genera una frase en ingles que un lector de pantalla puede leer en voz alta, mejorando la accesibilidad de contenido visual para usuarios ciegos o con baja vision.
- Prototipos academicos de captioning: sirve como referencia reproducible (tres semillas, BLEU-4 documentado) para comparar arquitecturas codificador-decodificador en cursos e investigacion.
- Etiquetado asistido de imagenes en catalogos pequenos: para conjuntos de fotos similares a Flickr8k, puede generar descripciones iniciales que luego se revisan manualmente.
- Educacion y demostraciones: util para explicar el funcionamiento de la atencion y la busqueda por haz en un pipeline de vision-lenguaje.
- Generacion de texto alternativo en entornos controlados: en aplicaciones donde las imagenes provienen de dominios parecidos a Flickr8k y la revision humana es posible.
- Investigacion sobre sesgos de genero en captioning: las limitaciones documentadas sobre el uso incorrecto de terminos de persona (man, woman, girl, boy) lo convierten en un caso de estudio util.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| BLEU-4 (validacion, media de 3 semillas) | 20,12 ± 0,34 |
| Semillas entrenadas | 42, 43, 44 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el repositorio ocupa 0,1 GB y el codificador es MobileNetV3Large congelado, por lo que la huella es reducida y cabe en GPU consumer.
- GPU recomendadas: cualquier GPU consumer moderna (por ejemplo, GTX 1060 o superior, RTX 2060, RTX 3060, RTX 4090) es suficiente; tambien puede ejecutarse en CPU para inferencia puntual.
- Cabe en GPU consumer: si, dado el tamano reducido del modelo.
- Opciones de despliegue: TensorFlow/Keras (carga directa de los ficheros .keras); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Flickr8k-captioner | no disponible | no aplica | BLEU-4 20,12 (Flickr8k val) | research-only | Hugging Face (Keras) |
| Show-and-Tell (Vinyals et al.) | no disponible | no aplica | BLEU-4 ~16-17 en Flickr8k (referencia historica) | codigo abierto (TF) | GitHub |
| NIC con atencion (Xu et al.) | no disponible | no aplica | BLEU-4 ~19-20 en Flickr8k (referencia historica) | codigo abierto | GitHub |

Los valores de los modelos comparables son referencias historicas de la literatura y no se han verificado en la informacion proporcionada; se incluyen solo como orientacion de categoria. No se dispone de comparativas con modelos multimodales modernos en la informacion disponible.

## Limitaciones y advertencias

- Frecuentemente usa la palabra incorrecta para personas (man, woman, girl, boy), segun la propia model card.
- Nunca se ha probado con fotografias fuera de Flickr8k; el rendimiento fuera de ese dominio es desconocido.
- Una descripcion puede ser erronea aunque el modelo se muestre seguro; no debe usarse donde un error pueda causar dano.
- Licencia research-only: restringe el uso comercial; es necesario revisar el fichero LICENSE del repositorio.
- Solo genera descripciones en ingles; no se documentan otros idiomas.
- Modelo de investigacion con 100 descargas y 0 likes; sin mantenimiento ni soporte documentado.
- No soporta tool calling, agentes ni razonamiento multi-paso.
- Riesgo de alucinacion: puede describir objetos o personas que no aparecen en la imagen.

## Enlaces

- Hugging Face: https://huggingface.co/Maneesha9712/flickr8k-captioner
- Codigo: https://github.com/Maneesha9712/Image-captioning
- Licencia: fichero LICENSE en el repositorio de Hugging Face (research-only)
