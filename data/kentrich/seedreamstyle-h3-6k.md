# Kentrich/Seedreamstyle-H3-6K

## Resumen

Seedreamstyle-H3-6K es un adaptador LoRA de estilo fotografico para el modelo de generacion de imagen MiniMax H3 Image, desarrollado por el usuario independiente Kentrich. Su objetivo es trasladar a H3 Image la estetica cinematografica y el tratamiento de luz, contraste y grano caracteristicos de Seedream 5.5, un modelo de imagen de codigo cerrado, aplicada sobre todo a escenas humanas: retratos, conversaciones, personas de edades variadas, iluminacion practica y planos de entorno.

Se trata de un LoRA de rango 16 entrenado sobre el checkpoint base MiniMaxAI/MiniMax-H3-Image, con un dataset final de 1.134 pares imagen-caption. El repositorio incluye nueve checkpoints intermedios (de 2.000 a 6.000 pasos totales), siendo el de 6.000 pasos el recomendado por el autor. El disparador de estilo es el token `seedreamstyle.` al inicio del prompt.

Es relevante ahora porque demuestra como un adaptador ligero (1,5 GB de repositorio) puede aproximar el look de un modelo propietario sobre una base abierta, con recetas de inferencia concretas (LCM, 6 pasos, CFG 1) y una galeria comparativa de veinte escenas frente a Seedream 5.5. La licencia hereda la del modelo base, la MiniMax H3 Image Community License Agreement, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre MiniMax H3 Image; rango 16, alpha 16 |
| Parametros totales | no disponible (adaptador LoRA; el modelo base no reporta cifra en la informacion) |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible para el LoRA; el checkpoint base probado fue `minimax_h3_image_pruned_int8_convrot.safetensors` (int8) |
| Idiomas soportados | en |
| Licencia | minimax-h3-image-community-license-agreement (other) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 16 aplicado sobre MiniMax H3 Image, un modelo de difusion text-to-image. El entrenamiento se realizo en dos fases: un primer tramo de 2.000 pasos sobre un dataset original de 43 imagenes, continuado despues hasta los 6.000 pasos totales (4.000 adicionales) sobre un dataset ampliado y congelado de 1.134 pares imagen-caption que incluye las 43 originales. La resolucion objetivo fue de aproximadamente 1 megapixel, con buckets por relacion de aspecto.

Los hiperparametros documentados son optimizador Automagic3, learning rate 0,00028, EMA 0,98 y batch de 1 con acumulacion de 1. El autor agradece la cesion de imagenes a dos colaboradores (47 y alrededor de 100 imagenes respectivamente). La receta de inferencia recomendada combina LCM con 6 pasos, CFG 1 y scheduler simple, aplicando el LoRA en el cargador de ComfyUI en modo Model Only con fuerza 1,0. Las comparaciones usan el nodo `MiniMaxH3PromptWeight` en modo texto con imagen vacia, activo entre el 0 y el 25 % del recorrido.

## Capacidades

- Generacion text-to-image con estetica fotografica cinematografica inspirada en Seedream 5.5.
- Reproduccion de escenas humanas: retratos, planos de dos personas, conversaciones y personas de edades variadas.
- Tratamiento de iluminacion practica y luz ambiental (por ejemplo, luz de tormenta filtrada por ventanas frente a una lampara calida).
- Textura de piel natural, grano fotografico contenido y equilibrio de contraste.
- Planos de entorno y composiciones con profundidad (verandas, aulas, interiores).
- Control de estilo mediante el disparador `seedreamstyle.` al inicio del prompt.
- Compatible con el ecosistema ComfyUI y con el nodo de ponderacion de prompt de MiniMax H3.
- Soporte de generacion a alta resolucion sobre el modelo base (las comparaciones se generaron a 8448 × 4736, aproximadamente 40 MP).

## Casos de uso

- Retrato editorial y fotografia de personajes: el LoRA aporta textura de piel natural y grano contenido, adecuado para fichas de casting, booklets o imagenes de prensa generadas por IA.
- Storyboarding cinematografico: permite generar planos de dos personas con iluminacion motivada (lampara calida, luz de ventana) para previsualizar escenas antes de rodaje.
- Ilustracion de narrativa y ficcion: escenas de conversacion en interiores con direccion de luz coherente para portadas, capitulos o material promocional de libros.
- Maquetacion de campanas publicitarias: generacion de variantes de una misma escena manteniendo el look fotografico, util para explorar direcciones de arte.
- Contenido para moda y lifestyle: planos de personas de edades variadas en entornos reales, con estetica de fotografia practica en lugar de render 3D.
- Pruebas de concepto de estilo sobre modelo abierto: comparar el resultado del LoRA con referencias de Seedream 5.5 para decidir si se adopta un flujo abierto frente a uno propietario.
- Generacion de imagenes de alta resolucion para impresion o vallas: apoyandose en la salida a aproximadamente 40 MP del modelo base con el estilo aplicado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor aporta una galeria comparativa cualitativa de veinte escenas (sin LoRA, LoRA 2K, LoRA 6K y Seedream 5.5) con semillas y ajustes registrados, pero no metricas cuantitativas (FID, CLIP score u otras). Las imagenes de H3 se generaron a 8448 × 4736 y las referencias de Seedream 5.5 a 2736 × 1536, por lo que la comparacion evalua apariencia e interpretacion del prompt, no detalle a resolucion emparejada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; depende del checkpoint base MiniMax H3 Image, no del LoRA, que anade una carga minima (repositorio de 1,5 GB con todos los checkpoints).
- GPU recomendadas: no disponible en la informacion. El checkpoint base probado es una version int8 podada, lo que sugiere despliegue en GPU con memoria suficiente para el modelo base; no se documentan modelos concretos.
- Compatibilidad con GPU de consumo: no confirmada en la informacion. El uso de una variante int8 podada apunta a que el modelo base puede ejecutarse en hardware mas modesto, pero no se aportan cifras de VRAM.
- Opciones de despliegue: ComfyUI (cargador de LoRA en modo Model Only), con LCM, 6 pasos, CFG 1 y scheduler simple. Otras herramientas (vLLM, llama.cpp, Ollama, TGI) no aplican a un modelo de difusion de imagen.
- Latencia y throughput: no disponibles; la receta de 6 pasos con LCM esta pensada para reducir el coste de inferencia frente a muestreos mas largos.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Seedreamstyle-H3-6K | LoRA de estilo sobre MiniMax H3 Image | rango 16, alpha 16 | no disponible | comparacion cualitativa en galeria de 20 escenas | MiniMax H3 Image Community License | Hugging Face, 0 descargas |
| Seedream 5.5 | Modelo de imagen propietario (referencia de estilo) | no disponible | no disponible | referencias en la galeria a 2736 × 1536 | propietaria | servicio cerrado (Comfy Cloud en los ejemplos) |
| MiniMax H3 Image (base) | Modelo de difusion text-to-image | no disponible | no disponible | sin LoRA en la galeria | MiniMax H3 Image Community License | Hugging Face (MiniMaxAI) |

La comparacion directa con otros LoRA de estilo para H3 no esta disponible en la informacion. Frente al modelo base, el LoRA modifica la estetica (contraste, luz, grano) sin cambiar la arquitectura; frente a Seedream 5.5, la galeria sugiere una aproximacion de look, no una equivalencia de calidad ni de resolucion nativa.

## Limitaciones y advertencias

- Es un adaptador de estilo, no un modelo autonomo: requiere MiniMax H3 Image y no funciona por si solo.
- Solo documentado para prompts en ingles; el soporte multilingue no esta confirmado.
- Riesgo de sesgo: el dataset final de 1.134 imagenes y el enfoque en escenas humanas pueden introducir sesgos demograficos, de edad o de composicion no evaluados por el autor.
- Riesgo de alucinacion visual: como todo modelo de difusion, puede generar anatomias, manos o textos incoherentes; no se reportan evaluaciones especificas.
- La fuerza recomendada es 1,0; valores distintos no estan evaluados y pueden degradar el estilo o la fidelidad al prompt.
- El estilo esta calibrado para la receta LCM a 6 pasos con CFG 1; otros muestreos pueden alterar el resultado.
- Comparacion no emparejada en resolucion: H3 a aproximadamente 40 MP frente a Seedream 5.5 a 2K nativo, lo que limita las conclusiones sobre detalle fino.
- Licencia heredada de MiniMax H3 Image (Community License Agreement): el uso comercial esta sujeto a los terminos del modelo base, que deben revisarse antes de produccion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion de la comunidad ni garantias de mantenimiento.
- El autor advierte que todas las imagenes de comparacion son generadas por IA y que las semillas iguales entre modelos no implican el mismo ruido ni composicion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kentrich/Seedreamstyle-H3-6K
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image
- Galeria independiente: Gallery.html (en el repositorio)
- Descarga de la galeria: Comparison_Gallery.zip (en el repositorio)
- Manifiesto de comparacion: comparison_manifest.json (en el repositorio)
- Manifiesto de checkpoints y hashes: checkpoints/manifest.json (en el repositorio)
- Licencia: LICENSE (en el repositorio)
