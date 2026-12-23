# butcher0911/blip-flickr8k-captioner

## Resumen

butcher0911/blip-flickr8k-captioner es un ajuste fino del modelo BLIP-base de Salesforce (BlipForConditionalGeneration) especializado en generacion de descripciones de imagenes (image captioning). El autor ha congelado el codificador de imagenes y ha entrenado unicamente el decodificador de texto sobre el conjunto de datos Flickr8k durante 5 epocas en una GPU Colab T4, partiendo de Salesforce/blip-image-captioning-base.

El modelo resuelve la tarea de image-to-text: dada una imagen, produce una frase descriptiva en ingles. Su relevancia radica en que mejora de forma medible las metricas de captioning respecto al modelo base en el split de test de Flickr8k (BLEU-4 de 0,253 a 0,342; CIDEr de 0,672 a 0,973), con un coste de entrenamiento muy bajo. Cuenta con 223.971.644 parametros, un tamano de repositorio de 0,9 GB y se distribuye en formato safetensors bajo licencia BSD-3-Clause.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BLIP (encoder visual + decoder de texto tipo transformer) |
| Parametros totales | 223.971.644 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo base y el dataset Flickr8k estan en ingles) |
| Licencia | BSD-3-Clause |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Salesforce/blip-image-captioning-base, una arquitectura BLIP que combina un codificador de imagenes con un decodificador de texto. En este ajuste fino, el codificador visual se mantiene congelado y solo se entrena el decodificador de texto sobre Flickr8k durante 5 epocas, empleando una GPU Colab T4.

No se detalla en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion completa del dataset ni si se aplicaron tecnicas de RLHF o DPO. El autor indica que el ajuste busca mejorar la calidad descriptiva de los captions, anadiendo detalle como colores, conteos y objetos.

## Capacidades

- Generacion de descripciones de imagenes (image captioning) en ingles a partir de una imagen de entrada.
- Pipeline de image-to-text integrado en la libreria transformers (BlipForConditionalGeneration y BlipProcessor).
- Descripciones con mayor nivel de detalle que el modelo base en escenas cotidianas, segun la evaluacion cualitativa del autor.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni modo thinking.
- No se documentan capacidades multilingues; el entrenamiento y el dataset estan en ingles.
- No se documentan capacidades de vision mas alla del captioning, ni audio.

## Casos de uso

- Generacion automatica de texto alternativo (alt text) para imagenes en sitios web y aplicaciones de accesibilidad: el modelo puede producir una frase descriptiva en ingles a partir de cada imagen, reduciendo el trabajo manual de etiquetado.
- Indexacion y busqueda de imagenes en bases de datos: generar captions para cada imagen permite construir un indice textual que habilita busqueda por palabras clave sobre contenido visual.
- Etiquetado de conjuntos de datos para entrenamiento de otros modelos: el modelo puede preanotar imagenes con descripciones que luego se revisan y corrigen, acelerando la creacion de datasets de vision.
- Moderacion y clasificacion de contenido visual asistida: los captions generados pueden alimentar pipelines de revision que detecten objetos o escenas relevantes antes de una inspeccion humana.
- Prototipado rapido de aplicaciones de vision: al ser un modelo pequeno (224 M de parametros) y ligero (0,9 GB), es adecuado para pruebas de concepto en entornos con recursos limitados.
- Generacion de descripciones para catalogos de productos o archivos fotograficos: el modelo puede producir borradores de descripcion que despues se editan, aprovechando el mayor detalle anadido respecto al modelo base.
- Investigacion y experimentacion en captioning: sirve como punto de partida o linea base para comparar tecnicas de ajuste fino con un coste de entrenamiento bajo.

## Benchmarks y rendimiento

Resultados publicados por el autor en el split de test de Flickr8k (810 imagenes):

| Modelo | BLEU-4 | METEOR | CIDEr |
|---|---|---|---|
| BLIP preentrenado | 0,253 | 0,431 | 0,672 |
| Este modelo | 0,342 | 0,556 | 0,973 |

Ademas, el autor reporta una evaluacion cualitativa sobre 85 fotos cotidianas: el modelo ajustado produjo un caption mejor o igual que el modelo preentrenado en el 86 % de los casos, principalmente anadiendo detalle (colores, conteos, objetos). No se han publicado resultados de benchmarks adicionales (como MMLU, HumanEval o GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 224 M de parametros y pesos en safetensors (0,9 GB de repositorio), la inferencia en precision completa o media requiere aproximadamente 1-2 GB de VRAM, aunque este dato no esta confirmado en la informacion proporcionada.
- GPU recomendadas: no disponible. El entrenamiento se realizo en una Colab T4, lo que sugiere que el modelo es manejable en GPUs de gama media.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del modelo, aunque no se documentan pruebas concretas en la informacion disponible.
- Opciones de despliegue: la model card muestra uso con transformers (BlipForConditionalGeneration, BlipProcessor). No se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Flickr8k test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| butcher0911/blip-flickr8k-captioner | 223.971.644 | no disponible | BLEU-4 0,342; METEOR 0,556; CIDEr 0,973 | BSD-3-Clause | Hugging Face |
| Salesforce/blip-image-captioning-base | no disponible en la informacion | no disponible | BLEU-4 0,253; METEOR 0,431; CIDEr 0,672 | no disponible en la informacion | Hugging Face |

No se dispone de datos de otros modelos comparables (como BLIP-2, GIT o ViT-GPT2) en la informacion proporcionada, por lo que la comparativa se limita al modelo base.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible, aunque al entrenarse sobre Flickr8k hereda las caracteristicas y posibles sesgos de ese conjunto de datos.
- Riesgo de alucinacion: como todo modelo generativo de captioning, puede describir objetos o detalles no presentes en la imagen; el autor no cuantifica este riesgo.
- Limitaciones de contexto o idioma: no se documenta la longitud de contexto; el entrenamiento y el dataset estan en ingles, por lo que no se garantiza un buen rendimiento en otros idiomas.
- Restricciones de licencia: el modelo se distribuye bajo BSD-3-Clause, que permite uso comercial con atribucion y sin endoso; conviene revisar tambien las condiciones del modelo base Salesforce/blip-image-captioning-base, que no se detallan en la informacion proporcionada.
- Caveats para produccion: el modelo tiene 0 descargas y 0 likes en el Hub, y el ajuste se realizo en una Colab T4 durante 5 epocas; no se documentan pruebas de robustez, latencia ni evaluacion en dominios distintos de Flickr8k.
- La evaluacion cualitativa se basa en 85 imagenes y en juicio del autor, sin protocolo ciego detallado.

## Enlaces

- Hugging Face: https://huggingface.co/butcher0911/blip-flickr8k-captioner
- Modelo base: https://huggingface.co/Salesforce/blip-image-captioning-base
- Codigo y evaluacion completa: https://github.com/Sheersh09/Image_Captioning_Project
