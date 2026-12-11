# ASJDAK/Qwen-Image-2.1-Outfit-Swap-Consistency-LoRA

## Resumen

Qwen Image 2.1 Outfit Swap Consistency LoRA es un adaptador de bajo rango (LoRA) desarrollado por ASJDAK (ausboss) que se aplica sobre el modelo de difusion Qwen/Qwen-Image-2.1 para realizar cambios de ropa (outfit swap) sobre una fotografia de una persona manteniendo intactos el encuadre, el rostro y el fondo. El problema que resuelve es concreto: aunque el modelo base ya es capaz de vestir a una persona con una prenda de referencia, sus resultados se desvian varios pixeles respecto a la imagen original, suavizan el rostro y repintan partes del fondo, lo que rompe la consistencia necesaria en flujos de edicion de imagen y probador virtual.

La innovacion del adaptador es cuantificable: en 16 swaps no vistos durante el entrenamiento, el desplazamiento respecto a la imagen original baja de 3,6 px a 0,1 px, el porcentaje de pixeles del rostro que cambian de forma apreciable cae del 14,1 % al 1,7 % y el fondo repintado pasa del 10,8 % al 0,9 %. Se distribuye como un safetensors de rango 32 en formato de claves de ComfyUI, con un tamano de repositorio de 0,5 GB y tres checkpoints (pasos 1.000, 1.250 y 1.500).

Es relevante ahora porque el probador virtual y la edicion de ropa con IA son casos de uso en produccion para comercio electronico y creacion de contenido, y la consistencia de identidad y encuadre es precisamente el punto donde los modelos de difusion genericos fallan. El LoRA no requiere palabra de activacion y se carga a fuerza 1.0 sobre el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo de difusion Qwen Image 2.1 |
| Parametros totales | no disponible (rango 32; tamano del repo 0,5 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el prompt del ejemplo esta en ingles) |
| Licencia | qwen-research-license (etiquetada como "other") |
| Formato de pesos | safetensors (formato de claves de ComfyUI) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 entrenado con ai-toolkit sobre los pesos de Qwen Image 2.1 en el formato de claves de ComfyUI, de modo que se carga directamente sobre los pesos Comfy-Org del modelo base. El entrenamiento se realizo en tres checkpoints (pasos 1.000, 1.250 y 1.500) y el autor recomienda empezar por el de 1.000, que es el que con mas frecuencia elimina por completo la ropa antigua en lugar de dejar restos. El conjunto de entrenamiento no se detalla en la informacion disponible, aunque el autor indica que las 16 pruebas de evaluacion incluyen cuatro pares reservados del conjunto y doce pares de personas y prendas que no aparecen en el entrenamiento.

La innovacion tecnica no reside en la arquitectura del adaptador sino en el objetivo de entrenamiento: preservar la consistencia espacial y de identidad de la imagen de entrada. El autor documento que, antes de entrenar, ejecuto 47 swaps con el modelo base y solo 24 le parecieron aceptables; los fallos tipicos eran que la camara se alejaba para encuadrar la prenda completa, que se anadian pantalones a planos sin piernas, que se redibujaba el cuerpo o la pose para sostener la ropa nueva, o que todo se desplazaba unos pixeles. El LoRA se entreno para corregir esos cuatro modos de fallo. No se mencionan datos sobre numero de tokens, composicion del dataset ni uso de RLHF/DPO, que no aplican a un modelo de difusion en este contexto.

## Capacidades

- Cambio de ropa (outfit swap) sobre una imagen de persona usando una segunda imagen como referencia de la prenda.
- Preservacion del encuadre: la salida se mantiene alineada con la imagen original (0,1 px de desviacion mediana en la evaluacion del autor).
- Preservacion de identidad facial: solo el 1,7 % de los pixeles del rostro cambian de forma apreciable.
- Preservacion del fondo: solo el 0,9 % del fondo se repinta.
- Eliminacion de la ropa antigua: segun el autor, limpia botas o vaqueros previos en 2 de 3 semillas, frente a 0 de 3 sin el LoRA.
- Edicion de imagen guiada por prompt en ingles, con instruccion explicita de mantener rostro, pelo, manos, pose y fondo.
- Integracion en flujos de image-to-image en ComfyUI mediante el workflow publicado por el autor.
- No mejora el dibujo de la prenda: botones, cinturones y patrones se generan igual que con el modelo base.

## Casos de uso

- Probador virtual para comercio electronico: el cliente sube una foto suya y la imagen de una prenda del catalogo, y el LoRA genera una previsualizacion fiel con el mismo encuadre y rostro, lo que permite mostrar el producto sin que el usuario perciba una manipulacion de su identidad.
- Edicion de fotografia de moda en produccion: un estudio puede cambiar la prenda de una sesion ya fotografiada sin reencuadrar ni reiluminar, manteniendo el fondo y la pose originales y reduciendo el coste de repetir la sesion.
- Generacion de variantes de catalogo: a partir de una unica foto de modelo se generan multiples combinaciones de prendas sobre el mismo encuadre y fondo, utiles para fichas de producto y campanas.
- Creacion de contenido para redes sociales: creadores que ya tienen una foto buena pueden probar outfits distintos sin perder la composicion ni la expresion, con un flujo de ComfyUI reproducible.
- Pruebas de vestuario en preproduccion audiovisual: vestir digitalmente a un actor con opciones de vestuario antes de confeccionarlas, conservando el plano y la continuidad entre tomas.
- Automatizacion de pruebas A/B de moda: comparar el atractivo de distintas prendas sobre la misma persona e imagen para analitica de marketing, gracias a que el resto de la imagen permanece constante y las diferencias son atribuibles solo a la ropa.
- Integracion en pipelines de edicion por lotes: al ser un LoRA de 0,5 GB en safetensors compatible con ComfyUI, se puede encadenar en flujos automatizados de image-to-image con seeds y prompts fijos.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 16 swaps no vistos en entrenamiento (misma semilla, 25 pasos, CFG 1, euler/simple, aproximadamente 2 MP, LoRA a 1.0):

| Metrica | Sin LoRA | Paso 1.000 | Paso 1.250 | Paso 1.500 |
|---|---|---|---|---|
| Distancia a la imagen de la persona (peor esquina, mediana) | 3,6 px | 0,1 px | 0,1 px | 0,1 px |
| La misma distancia, peor de los dieciseis | 7,0 px | 0,2 px | 0,2 px | 0,2 px |
| Pixeles del rostro que cambian de forma apreciable | 14,1 % | 1,7 % | 1,8 % | no disponible |
| Fondo repintado | 10,8 % | 0,9 % | no disponible | no disponible |

El autor indica ademas que a fuerza 0.5 reaparece aproximadamente la mitad de la deriva (1,8 px en la misma prueba) y que en los cuatro ejemplos cualitativos la desviacion sin LoRA fue de 4,8, 7,1, 5,2 y 7,2 px, frente a 0,1, 0,0, 0,0 y 0,1 px con el LoRA. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) porque no aplican a un modelo de imagen.

## Requisitos de hardware

- El LoRA pesa 0,5 GB, pero requiere cargar el modelo base Qwen Image 2.1 completo para la inferencia; la VRAM necesaria depende de la cuantizacion y del backend del modelo base, dato no disponible en la informacion proporcionada.
- GPU recomendadas: no disponible de forma especifica para este adaptador; al tratarse de un modelo de difusion de imagen de aproximadamente 2 MP por generacion, se requiere una GPU con VRAM suficiente para el modelo base (no confirmado en la informacion).
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; depende del modelo base y de la cuantizacion elegida.
- Opciones de despliegue: ComfyUI con los pesos Comfy-Org de Qwen Image 2.1 y el workflow publicado por el autor; tambien Civitai con el workflow de outfit swap. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusion de imagen.
- Latencia y throughput: no disponibles; la unica referencia es 25 pasos por generacion con euler/simple y CFG 1 en las pruebas del autor.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento en outfit swap | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen Image 2.1 Outfit Swap Consistency LoRA (este) | LoRA sobre Qwen Image 2.1 | rango 32, 0,5 GB | no aplica | 0,1 px de deriva, 1,7 % de cambio facial, 0,9 % de fondo repintado | qwen-research-license | Hugging Face y Civitai |
| Qwen Image 2.1 (modelo base, sin LoRA) | Modelo de difusion | no disponible | no aplica | 3,6 px de deriva, 14,1 % de cambio facial, 10,8 % de fondo repintado | qwen-research-license | Hugging Face |
| FLUX 3 Klein | Modelo de difusion | no disponible | no aplica | no disponible (citado por el autor en un video comparativo, sin metricas publicadas) | no disponible | no disponible |
| FIBO 2 | Modelo de difusion | no disponible | no aplica | no disponible (citado por el autor en un video comparativo, sin metricas publicadas) | no disponible | no disponible |

## Limitaciones y advertencias

- No mejora la calidad del dibujo de la prenda: botones, cinturones y patrones se generan como con el modelo base, y en algunos casos el modelo base copia mas fielmente la prenda que el LoRA.
- Puede conservar ropa antigua: segun el autor, en el checkpoint de 1.000 limpia la ropa previa en 2 de 3 semillas, no en todas; los checkpoints 1.250 y 1.500 conservan aun mas lo que la persona ya lleva puesto (botas, vaqueros bajo falda).
- El checkpoint de 1.500 introduce algo mas de cambio en rostro y fondo que los otros dos.
- A fuerza 0.5 reaparece aproximadamente la mitad de la deriva espacial (1,8 px), por lo que la fuerza recomendada es 1.0.
- El prompt de ejemplo esta en ingles y no se documenta soporte multilingue del adaptador.
- Licencia qwen-research-license: restricciones para uso comercial no detalladas en la informacion disponible; conviene revisar los terminos de la licencia del modelo base antes de desplegarlo en produccion.
- Riesgo de alucinacion visual: como todo modelo de difusion, puede generar detalles inexistentes en la prenda o en la anatomia; el autor no reporta evaluaciones especificas de este riesgo.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion independiente de las metricas del autor.
- Requiere ComfyUI y el formato de claves especifico; no es un modelo autonomo y no funciona sin Qwen Image 2.1.

## Enlaces

- Hugging Face: https://huggingface.co/ASJDAK/Qwen-Image-2.1-Outfit-Swap-Consistency-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Pagina del LoRA en Civitai: https://civitai.com/models/2983159
- Workflow de outfit swap en Civitai: https://civitai.com/models/2983126
- Video comparativo en YouTube: https://youtu.be/GociGWQQDSs
- Canal de YouTube del autor: https://www.youtube.com/@ausbossdev
