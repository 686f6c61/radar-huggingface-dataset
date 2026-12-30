# MelloModels/Mellos_Phone_Minimax_H3

## Resumen

Mellos_Phone_Minimax_H3 es un adaptador LoRA para el modelo de generacion de video texto-a-video MiniMax-H3, publicado por el usuario MelloModels en Hugging Face el 29 de diciembre de 2026. Se trata de un LoRA de "estilo de camara", no de un personaje: su funcion es trasladar a los videos generados la estetica de una grabacion amateur hecha con un movil, incluyendo temblor de camara, enfoque en primera persona (POV), iluminacion pobre, flash, ruido, sobrexposicion y desenfoque.

El adaptador fue entrenado sobre 68 clips de 5 a 6 segundos grabados por el autor con un Google Pixel 8 (sin estabilizacion y con flash) mas metraje amateur de terceros, durante 6.500 pasos (45 epocas) con rango 32. Su relevancia practica es acotada pero concreta: permite simular contenido tipo "video casero de movil" en flujos de generacion texto-a-video que, de otro modo, producen imagenes demasiado pulidas o cinematograficas.

El modelo base, MiniMax-H3, es un generador de video de MiniMaxAI con licencia comunitaria propia; este repositorio solo contiene los pesos del adaptador (0,4 GB), no el modelo base. El aviso "not-for-all-audiences" y la inclusion de material adulto en el dataset implican restricciones de uso que conviene revisar antes de cualquier despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre MiniMax-H3, modelo base texto-a-video |
| Parametros totales | No disponible (adaptador de rango 32; tamano del repositorio: 0,4 GB) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible; captions de entrenamiento de 125 a 235 palabras |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles; prompts en ingles segun los ejemplos de la model card |
| Licencia | minimax-h3-community-license-agreement (etiqueta `other`) |
| Formato de pesos | safetensors (espejo del adaptador) |

Datos adicionales del adaptador: modelo base MiniMaxAI/MiniMax-H3, relacion `adapter`, trigger word `p3n1s`, peso recomendado 0,85, biblioteca `minimax-h3`, pipeline `text-to-video`.

## Arquitectura y entrenamiento

No se dispone de informacion publicada en este repositorio sobre la arquitectura interna de MiniMax-H3 (tipo de difusion, backbone, encoder de texto, VAE, etc.); la model card del adaptador se limita a indicar que el modelo base es MiniMax H3 y que el adaptador se porto desde un LoRA equivalente para Wan. El adaptador es un LoRA de rango 32 entrenado durante 6.500 pasos (45 epocas) sobre 68 clips de 5 a 6 segundos, con captions detalladas de entre 125 y 235 palabras por clip.

El dataset combina grabaciones propias hechas con un Pixel 8 (objetos cotidianos, sin estabilizacion, con flash) y metraje amateur de terceros. Se introdujeron deliberadamente degradaciones como sobrexposicion, subexposicion, ruido y desenfoque para ampliar la variedad estilistica. Una parte menor del dataset (alrededor de seis videos) contiene material adulto, orientado a mejorar la generacion anatomica. Los clips se entrenaron sin audio y sin cortes de plano. La model card no documenta el metodo de entrenamiento (tipo de optimizador, tasa de aprendizaje, hardware) ni el numero total de tokens o fotogramas procesados.

## Capacidades

- Generacion de video texto-a-video con estetica de camara de movil: temblor de mano de intensidad variable, camara que sigue al sujeto en movimiento y encuadres POV.
- Control de iluminacion amateur: escenas nocturnas iluminadas solo por el movil, uso de flash, subexposicion y sobrexposicion.
- Degradaciones estilisticas: ruido, desenfoque y ligera torpeza de encuadre.
- Aplicable tanto a contenido cotidiano (paseos nocturnos, comida, mascotas, cafeterias) como a contenido adulto, aunque este ultimo esta poco representado.
- Soporte de prompts encadenados con cortes de plano: aunque el dataset no contiene cortes, la model card indica que se pueden pedir en el prompt (varias demos los incluyen).
- Trigger word opcional `p3n1s` para maximizar el efecto; peso recomendado de 0,85.
- No se ha probado el adaptador en modos distintos de texto-a-video (no hay pruebas de imagen-a-video ni de referencia-a-video).
- Sin control de audio: los clips de entrenamiento estaban silenciados, por lo que el audio (voz, musica, ruido) procede del modelo base y no del LoRA.
- No es un LoRA de personaje; es un LoRA de estilo de camara.

## Casos de uso

- Simulacion de grabacion POV para prototipos de contenido en redes sociales: el adaptador aporta temblor de camara y encuadre de movil sin necesidad de grabar material real, util para generar variantes de una misma escena en poco tiempo.
- Escenas nocturnas iluminadas solo por la pantalla o el flash del telefono: el modelo base genera video estilizado y el LoRA introduce la iluminacion pobre caracteristica de capturas caseras, relevante para narrativas de "encontrado en un movil".
- Documentales de ficcion o mockumentary de bajo presupuesto: se puede pedir una toma continua de una cafeteria, una tienda de discos o una calle con estetica amateur para insertarla como supuesto metraje real grabado.
- Generacion de clips para pruebas de sistemas de deteccion o analisis de video: el ruido, el desenfoque y la mala exposicion producen material de prueba mas cercano a camaras de vigilancia o grabaciones domesticas.
- Publicidad con estetica UGC (contenido generado por usuarios): marcas que quieren anuncios que parezcan grabados por clientes pueden generar tomas POV con temblor y flash, con la ventana de control que da el peso 0,85 del LoRA.
- Experimentacion creativa con degradaciones controladas: sobrexposicion, subexposicion y ruido pueden pedirse explicitamente para construir una firma visual concreta en series de clips.
- Generacion de contenido adulto con aspecto de video casero: la model card lo contempla, aunque el propio autor advierte que la representacion de contenido maduro es limitada (unos seis videos en el dataset).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas (FVD, CLIP score, evaluaciones humanas, etc.) ni comparativas numericas con otros adaptadores.

## Requisitos de hardware

- No hay datos de VRAM publicados para este adaptador. El repositorio ocupa 0,4 GB, pero la inferencia requiere cargar el modelo base MiniMax-H3 completo, cuyo tamano no consta en la informacion disponible.
- No se especifican GPU recomendadas (A100, H100, RTX 4090, etc.) en la model card.
- No se indica si el flujo cabe en GPU de consumo; el autor menciona que ofrece una interfaz web alojada para quienes "no tienen potencia local", lo que sugiere que la ejecucion local exige recursos considerables.
- Opciones de despliegue conocidas: la biblioteca `minimax-h3` y la interfaz web del autor (`https://app.melloai.art/`). No se documentan vLLM, llama.cpp, Ollama, TGI ni ComfyUI en la informacion proporcionada.
- No se publican datos de latencia ni de throughput.

## Comparativa con modelos similares

No disponible. En la informacion proporcionada solo se menciona que el adaptador fue portado desde un LoRA equivalente para el modelo Wan y que el autor tiene otro LoRA de estilo GoPro para MiniMax H3; no se incluyen datos comparativos de parametros, contexto, rendimiento ni licencia de esas alternativas.

## Limitaciones y advertencias

- La licencia `minimax-h3-community-license-agreement` impone terminos propios que deben revisarse; ademas, la etiqueta `not-for-all-audiences` indica que el repositorio incluye contenido para adultos, lo que puede restringir su redistribucion y su uso comercial.
- El adaptador no funciona de forma aislada: depende del modelo base MiniMax-H3 y hereda sus sesgos y limitaciones, que no estan documentados en este repositorio.
- Riesgo de alucinacion o artefactos propios de la generacion de video (deformacion de manos, objetos y anatomia) no cuantificado en la model card.
- Sesgos de estilo: el dataset procede de un unico telefono (Pixel 8), un autor y un entorno domestico, y solo una parte es material externo; el sesgo de camara y de escena es, por tanto, elevado.
- Entrenado sin audio y sin cortes: el LoRA no controla el sonido y las transiciones de plano pueden degradar el resultado; el autor recomienda empezar con un plano continuo.
- No probado con imagen-a-video ni con referencia-a-video.
- El trigger word `p3n1s` y la inclusion de contenido adulto hacen desaconsejable su uso en productos comerciales o entornos no moderados sin revision legal y de contenido.
- No hay informacion sobre idiomas de los prompts; los ejemplos y las captions estan en ingles.
- Sin datos de benchmarks ni de calidad comparativa, la evaluacion debe apoyarse en las demos publicadas y en pruebas propias.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MelloModels/Mellos_Phone_Minimax_H3
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Licencia: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
- Espejo directo del adaptador: https://www.melloai.art/renders/models/phone_minimax/Mello_Phone_V2_Public_Release.safetensors
- Espejo en Civitai: https://civitai.red/models/3098055/
- Aplicacion web de demos del autor: https://app.melloai.art/
