# davvoj/CorridorKeyDespill-ck2-1024

## Resumen

CorridorKeyDespill-ck2-1024 es un modelo de segmentacion de imagen y video-matting desarrollado por davvoj como fork comunitario de CorridorKey 2.0 (obra original de Corridor Digital, publicada por nikopueringer). El modelo realiza en una sola pasada el keying de pantalla verde o azul, el despill (neutralizacion del derrame de color del fondo) y la generacion de salidas para respill (relight del derrame con cualquier color mediante formula en espacio lineal). Trabaja sobre fotogramas redimensionados a 1024 x 1024 y esta pensado para material de hasta esa resolucion; para material mayor existe la variante ck2-2048 del mismo autor.

La relevancia practica reside en que unifica tres tareas tradicionalmente separadas en los pipelines de VFX (matte, despill y relight del spill) en una unica inferencia, devolviendo cuatro salidas: alpha (matte), A (foreground despillado), N (foreground sin la luz de la pantalla) y G (foreground con la luz de la pantalla convertida en gris neutro). Cualquier otro color de luz de pantalla se obtiene despues por formula lineal sin volver a ejecutar el modelo. Los pesos ocupan 2.7 GB en un unico archivo safetensors y la licencia es la Corridor Key Licence 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de CorridorKey 2.0 con salidas adicionales para respill (N y G); tipo concreto no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no aplica (modelo de imagen/video por fotograma) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | corridor-key-licence-2.0 (etiquetada como "other") |
| Formato de pesos | safetensors (ck2-1024.safetensors, 2.7 GB) |

## Arquitectura y entrenamiento

El modelo emplea la red de CorridorKey 2.0 ampliada con dos salidas extra para el respill (N y G), ademas de la salida alpha y del foreground despillado (A). El fine-tuning parte de los pesos de Corridor Digital CorridorKey 2.0 y se realiza a 1024 x 1024. El fork redimensiona cada fotograma a 1024 x 1024 antes de la inferencia y devuelve el resultado a su tamano original con `--fit square` (opcion por defecto); con `--fit native` se mantiene el tamano nativo del fotograma.

El procesamiento de color es scene-linear tanto en entrada como en salida, conservando valores HDR por encima de 1. El modelo funciona sin pista (hint) previa, pero acepta como entrada una clave de color automatica, un matte del usuario para el primer fotograma o un matte del usuario para todos los fotogramas. No se dispone de datos sobre numero de tokens, composicion del dataset ni uso de RLHF/DPO, al no ser un modelo de lenguaje.

## Capacidades

- Generacion de matte (alpha) por fotograma para pantalla verde y azul.
- Despill en la misma pasada: salida A con el derrame de la pantalla neutralizado.
- Respill sin segunda pasada: salidas N (sin luz de pantalla) y G (luz de pantalla en gris neutro), combinables mediante `FG(m) = N + m · (G − N)` en RGB lineal.
- Aceptacion de cualquier color de respill: `auto`, `black`, `grey`, hexadecimal con fuerza opcional (`ff8800@0.5`), luz en RGB lineal (`1,0.25,0.1`) o `hsk:hue,saturation,strength`.
- Soporte de hints: clave de color automatica (`--hint key`), matte del primer fotograma o matte por fotograma (`--hint video`).
- Conservacion de valores HDR superiores a 1.
- Estabilidad temporal del matte entre fotogramas, segun el autor.
- Capacidad de eliminar el estudio alrededor de la pantalla (paredes, techo, set iluminado en verde) y de conservar props del color de la pantalla (por ejemplo, una taza verde).
- No dispone de tool calling, agentes, capacidades multilingues ni modo de razonamiento, al no ser un modelo de lenguaje.

## Casos de uso

- Keying de planos de pantalla verde o azul en hasta 1024 x 1024: el modelo devuelve alpha y foreground despillado en una sola pasada, lo que reduce el numero de nodos y pasadas en el pipeline de composicion.
- Relight del derrame de pantalla sin reejecutar el modelo: guardando N, G y el matte con `--save_parts`, la herramienta `recolor.py` genera despues cualquier color de luz de pantalla mediante la formula lineal, util para igualar la luz del set entre planos.
- Limpieza de estudios en planos abiertos: en planos amplios con paredes, techo y set iluminado en verde, el modelo tiende a eliminar el fondo mas alla de la pantalla, mientras conserva a proposito elementos de equipo como soportes de luz y rigging.
- Preservacion de props del color de la pantalla: objetos como tazas verdes que otros modelos eliminan se mantienen como foreground, lo que evita rotoscopia manual en planos con atrezo de ese color.
- Flujos HDR: al trabajar en scene-linear y mantener valores por encima de 1, el modelo es adecuado para material HDR sin recortar luminancias antes del compositing.
- Procesado por lotes de video con ffmpeg: el fork integra la escritura de video mediante `imageio-ffmpeg`, de modo que un plano completo se procesa con `infer.py --input ... --output_dir ...` y las opciones de respill deseadas.
- Experimentacion con GreenFormer: el mismo fork incluye las variantes gf-2048 y gf-1024 para comparar mattes frente a CorridorKey 2.0 en material real y planos dificiles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo ofrece comparaciones cualitativas frente a GreenFormer: mattes mas limpios, eliminacion mas frecuente del estudio alrededor de la pantalla, conservacion de props del color de la pantalla, soporte de HDR y mayor estabilidad temporal del matte.

## Requisitos de hardware

- GPU NVIDIA con PyTorch CUDA, requisito heredado de CorridorKey 2.0.
- Memoria de GPU: el autor indica que no requiere mas que CorridorKey 2.0; existe modo `--low_vram` con el mismo funcionamiento que en CorridorKey 2.0.
- No se especifican modelos de GPU concretos (A100, H100, RTX 4090, etc.) ni si cabe en GPU de consumo; no disponible.
- Despliegue: script `infer.py` del repositorio del fork, con descarga de pesos mediante `scripts/download_weights.py --fork_models ck2-1024`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.
- `ffmpeg` solo es necesario para la salida de video; el paquete `imageio-ffmpeg` lo proporciona.
- El archivo de pesos debe conservar su nombre (`ck2-1024.safetensors`), ya que el fork lo busca en `weights/` y lo verifica antes de cargarlo.

## Comparativa con modelos similares

| Modelo | Resolucion de trabajo | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| ck2-1024 (este modelo) | 1024 x 1024 | Key, despill y respill en una pasada | corridor-key-licence-2.0 | Hugging Face (davvoj) |
| ck2-2048 | 2048 x 2048 | Key, despill y respill en una pasada | corridor-key-licence-2.0 | Hugging Face (davvoj) |
| gf-1024 / gf-2048 | 1024 / 2048 | GreenFormer, keying | no disponible | Hugging Face (davvoj) |
| CorridorKey 2.0 original | no disponible | Keying | licencia de Corridor Digital | Hugging Face (nikopueringer) |

No se dispone de datos de parametros, contexto ni benchmarks comparativos entre estas variantes; la eleccion recomendada por el autor es ck2-1024 para material de hasta 1024 x 1024 y ck2-2048 para material con un lado superior a 1024 px.

## Limitaciones y advertencias

- En material de mayor resolucion pierde detalle fino, porque cada fotograma se ve a 1024 x 1024; el fork usa ck2-2048 por defecto en esos casos salvo que se solicite este modelo.
- Los colores de respill tienden a salir algo mas apagados de lo pedido en lugar de mas intensos: el modelo adopta un enfoque conservador para acercarse a luz realista.
- Entrenado con luces de intensidad moderada; el fork avisa cuando se supera la fuerza maxima de entrenamiento. Colores saturados como rojo puro o azul puro ya la superan con fuerza 1.
- En planos amplios de estudio el modelo intenta eliminar tambien el fondo mas alla de la pantalla (paredes, techo); el equipo como soportes de luz y rigging se conserva como foreground de forma deliberada.
- Sin pista y con clave de color automatica (`--hint key`) el matte resultante es casi identico en esos planos; un matte aproximado del sujeto (`--hint video`) indica al modelo que debe excluir.
- Es un fork comunitario no mantenido ni respaldado por Corridor Digital; los errores deben reportarse en las issues del fork y no en las de CorridorKey 2.0.
- Licencia "other" (Corridor Key Licence 2.0): las condiciones de uso comercial no se detallan en la informacion disponible y deben consultarse en el archivo LICENSE.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni limitaciones de idioma, al no ser un modelo generativo de texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davvoj/CorridorKeyDespill-ck2-1024
- Repositorio del fork: https://github.com/davvoj/CorridorKeyDespill
- Issues del fork: https://github.com/davvoj/CorridorKeyDespill/issues
- Variante 2048: https://huggingface.co/davvoj/CorridorKeyDespill-ck2-2048
- Variante GreenFormer 2048: https://huggingface.co/davvoj/CorridorKeyDespill-gf-2048
- Variante GreenFormer 1024: https://huggingface.co/davvoj/CorridorKeyDespill-gf-1024
- Modelo base original: https://huggingface.co/nikopueringer/CorridorKey2.0
- Licencia: archivo LICENSE incluido en el repositorio del modelo (sin URL directa en la informacion disponible)
