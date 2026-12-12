# ausboss/Qwen-Image-2.1-Outfit-Swap-Consistency-LoRA

## Resumen

Qwen-Image-2.1-Outfit-Swap-Consistency-LoRA es un adaptador LoRA de bajo rango desarrollado por ausboss sobre el modelo de difusion Qwen/Qwen-Image-2.1, orientado a edicion de imagen de tipo image-to-image. Su funcion concreta es el intercambio de ropa (outfit swap) o probador virtual: recibe una imagen de una persona y una imagen de una prenda, y viste a la persona con esa prenda manteniendo inalterados el encuadre, el rostro, el cuerpo, la pose y el fondo. El modelo base ya puede realizar esta tarea, pero introduce deriva geometrica y redibuja zonas no deseadas; este LoRA corrige ese comportamiento.

La relevancia del adaptador es practica y medible: segun la model card, sobre 16 intercambios no vistos en entrenamiento reduce la desviacion respecto a la imagen original de 3,6 px a 0,1 px, el porcentaje de pixeles faciales que cambian de forma perceptible de 14,1 % a 1,7 %, y la fraccion de fondo repintado de 10,8 % a 0,9 %. No incorpora palabra de activacion y se carga a fuerza 1.0 sobre los pesos de Comfy-Org de Qwen Image 2.1, con rango 32 y formato de claves de ComfyUI.

El repositorio ocupa aproximadamente 0,5 GB e incluye tres checkpoints (pasos 1.000, 1.250 y 1.500). La licencia declarada es qwen-research-license, lo que condiciona su uso comercial. No se dispone de informacion sobre idiomas soportados ni sobre el tamano del modelo base en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion Qwen/Qwen-Image-2.1 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | qwen-research-license (declarada como "other") |
| Formato de pesos | safetensors (formato de claves ComfyUI) |

## Arquitectura y entrenamiento

Se trata de un LoRA de rango 32 entrenado con ai-toolkit sobre el modelo base Qwen/Qwen-Image-2.1, un modelo de difusion para generacion y edicion de imagen. El adaptador se aplica en formato de claves compatible con ComfyUI y se distribuye en tres checkpoints correspondientes a los pasos 1.000, 1.250 y 1.500 de un mismo entrenamiento. No se detalla en la informacion disponible el numero de imagenes de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de refuerzo o preferencias.

La innovacion tecnica del adaptador no reside en la arquitectura, sino en el objetivo de consistencia: preservar la identidad de la imagen de entrada (encuadre, rostro, cuerpo, pose y fondo) mientras se sustituye unicamente la prenda. Segun la model card, el autor analizo previamente 47 intercambios con el modelo base y marco 23 como defectuosos, con problemas como alejamiento de camara, insercion de pantalones en encuadres sin piernas, redibujado del cuerpo o desplazamiento de pocos pixeles; el entrenamiento busca eliminar esos patrones. El autor indica que el LoRA no mejora el dibujo de la prenda en si (botones, cinturones y patrones se generan como en el modelo base).

## Capacidades

- Intercambio de ropa entre dos imagenes: viste a la persona de la imagen 1 con la prenda de la imagen 2.
- Preservacion de identidad: mantiene rostro, pelo, manos y pose practicamente intactos (1,7 % de pixeles faciales alterados en la evaluacion del autor).
- Preservacion de fondo y encuadre: solo el 0,9 % del fondo se repinta y la desviacion mediana es de 0,1 px.
- Eliminacion de la prenda anterior: segun la model card, limpia la ropa previa en 2 de 3 semillas, frente a 0 de 3 sin el LoRA.
- Funcionamiento sin palabra de activacion: se activa cargando el LoRA a fuerza 1.0.
- Integracion en flujos image-to-image de ComfyUI con los pesos oficiales de Comfy-Org.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades de audio o video; es un adaptador exclusivamente de edicion de imagen.
- Capacidades multilingues: no disponible (no aplica a la generacion de imagen).

## Casos de uso

- Probador virtual en comercio electronico: el modelo permite al cliente subir una foto propia y una imagen de la prenda del catalogo para obtener una previsualizacion fiel, manteniendo su rostro y su fondo, lo que reduce devoluciones por tallaje o expectativa visual.
- Catalogos de moda a escala: un estudio puede generar variantes de una misma prenda sobre distintos modelos manteniendo el encuadre original de cada sesion fotografica, ya que la deriva de 0,1 px evita reencuadres manuales posteriores.
- Edicion fotografica profesional: cambiar el vestuario de una sesion sin alterar la iluminacion, el fondo ni la expresion del sujeto, aprovechando que el 99,1 % de los pixeles de fondo se conservan.
- Creacion de contenido para redes sociales: influencers y creadores pueden mostrar una prenda concreta sobre su propia imagen sin repetir sesion de fotos, con la garantia de que la cara y la pose no se modifican.
- Previsualizacion en diseno de vestuario: equipos de cine, teatro o publicidad pueden probar rapidamente opciones de vestuario sobre una fotografia de referencia del actor manteniendo la composicion del plano.
- Automatizacion de pipelines de edicion en ComfyUI: el LoRA se integra como nodo en flujos existentes de image-to-image con los pesos de Comfy-Org, permitiendo procesar lotes de pares persona-prenda con parametros fijos (25 pasos, CFG 1, euler/simple, ~2 MP).
- Prototipado de e-commerce de segunda mano: vendedores pueden mostrar una prenda usada sobre un modelo de referencia sin sesion fotografica adicional, conservando el fondo original de la imagen de la persona.

## Benchmarks y rendimiento

Los datos publicados por el autor proceden de 16 intercambios no vistos en entrenamiento (cuatro pares reservados y doce pares de personas y prendas ausentes del dataset), con la misma semilla, 25 pasos, CFG 1, euler/simple, aproximadamente 2 MP y LoRA a 1.0.

| Metrica | Sin LoRA | Paso 1.000 | Paso 1.250 | Paso 1.500 |
|---|---|---|---|---|
| Desviacion respecto a la imagen de la persona (peor esquina, mediana) | 3,6 px | 0,1 px | 0,1 px | 0,1 px |
| La misma metrica, peor de los dieciséis | 7,0 px | 0,2 px | 0,2 px | 0,2 px |
| Pixeles faciales alterados de forma perceptible | 14,1 % | 1,7 % | 1,8 % | no disponible en el extracto |
| Fondo repintado | 10,8 % | 0,9 % | no disponible en el extracto | no disponible en el extracto |
| Limpieza de la prenda anterior (semillas resueltas) | 0 de 3 | 2 de 3 | no disponible | no disponible |

En cuatro ejemplos adicionales, la desviacion sin LoRA fue de 4,8, 7,1, 5,2 y 7,2 px, y con el LoRA de 0,1, 0,0, 0,0 y 0,1 px. A fuerza 0.5 el adaptador recupera aproximadamente la mitad de la deriva (1,8 px en la misma prueba). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, al tratarse de un modelo de imagen.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; depende del modelo base Qwen/Qwen-Image-2.1 y de la precision de carga, no del LoRA, que ocupa aproximadamente 0,5 GB en disco.
- GPU recomendadas: no disponible en la informacion proporcionada; al ser un modelo de difusion de imagen, se requiere una GPU con VRAM suficiente para el modelo base completo.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible.
- Opciones de despliegue: ComfyUI con los pesos de Comfy-Org de Qwen Image 2.1; el adaptador esta en formato de claves ComfyUI. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a difusion de imagen en este contexto).
- Latencia y throughput: no disponibles; la model card solo especifica la configuracion de muestreo (25 pasos, CFG 1, euler/simple, ~2 MP).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen-Image-2.1-Outfit-Swap-Consistency-LoRA (este) | LoRA sobre Qwen Image 2.1 | no disponible (rango 32) | no disponible | Deriva 0,1 px; 1,7 % pixeles faciales; 0,9 % fondo | qwen-research-license | Hugging Face y Civitai |
| Qwen/Qwen-Image-2.1 sin LoRA | Modelo base de difusion | no disponible | no disponible | Deriva 3,6 px; 14,1 % pixeles faciales; 10,8 % fondo | qwen-research-license | Hugging Face |
| FLUX 3 Klein | Modelo de difusion (mencionado en el video del autor) | no disponible | no disponible | no disponible | no disponible | no disponible |
| FIBO 2 | Modelo de difusion (mencionado en el video del autor) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion cuantitativa solo es posible frente al modelo base, ya que la informacion disponible no incluye metricas de FLUX 3 Klein ni de FIBO 2, que el autor menciona unicamente como alternativas evaluadas en su video.

## Limitaciones y advertencias

- No mejora el dibujo de la prenda: botones, cinturones y patrones se generan igual que con el modelo base, y en algunos casos el modelo base copia mas fielmente la prenda (por ejemplo, cambia tambien los pantalones o cierra y ajusta el abrigo, mientras el LoRA mantiene la prenda original).
- La limpieza de la prenda anterior es parcial: en la evaluacion del autor se resolvio en 2 de 3 semillas, por lo que pueden quedar restos de botas o vaqueros bajo la prenda nueva.
- A fuerza 0.5 reaparece aproximadamente la mitad de la deriva (1,8 px), por lo que se recomienda cargarlo a 1.0.
- Riesgo de alucinacion visual: como modelo de difusion, puede redibujar detalles no solicitados, aunque el adaptador reduce drasticamente la alteracion de rostro y fondo.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al entrenarse sobre un conjunto no documentado, puede heredar sesgos del dataset del modelo base y del propio entrenamiento.
- Limitaciones de idioma: no disponible; la model card esta en ingles y el prompt de ejemplo tambien.
- Restricciones de licencia: la qwen-research-license condiciona el uso comercial; es imprescindible revisar sus terminos antes de desplegar en produccion.
- El repositorio registra 0 descargas en el momento de la consulta, aunque acumula 166 likes, lo que sugiere difusion via Civitai mas que via Hugging Face.
- No se dispone de informacion sobre resolucion maxima, numero de pasos optimo fuera de la configuracion probada ni comportamiento con prendas complejas mas alla de los ejemplos publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ausboss/Qwen-Image-2.1-Outfit-Swap-Consistency-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Pagina del LoRA en Civitai: https://civitai.com/models/2983159
- Workflow de Outfit Swap en Civitai: https://civitai.com/models/2983126
- Video del autor en YouTube: https://youtu.be/GociGWQQDSs
- Canal de YouTube del autor: https://www.youtube.com/@ausbossdev
- Demo en video: https://huggingface.co/ausboss/Qwen-Image-2.1-Outfit-Swap-Consistency-LoRA/resolve/main/outfit_swap_demo.mp4
