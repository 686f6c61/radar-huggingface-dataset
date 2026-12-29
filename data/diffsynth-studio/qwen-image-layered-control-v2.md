# DiffSynth-Studio/Qwen-Image-Layered-Control-V2

## Resumen

Qwen-Image-Layered-Control-V2 es un adaptador LoRA desarrollado por DiffSynth-Studio que se aplica sobre el modelo base Qwen/Qwen-Image-Layered para realizar descomposicion de capas (layer decomposition) de imagenes mediante control por texto y por pincel. Es la version evolucionada de DiffSynth-Studio/Qwen-Image-Layered-Control, reentrenada sobre el dataset artplus/PrismLayersPro para incorporar control por pincel, lo que permite indicar de forma explicita que regiones de la imagen deben extraerse como capa y que regiones deben eliminarse.

El modelo resuelve un problema concreto de edicion grafica: separar una imagen plana en sus capas constituyentes (por ejemplo, extraer un texto de un poster o recuperar un elemento ocluido por otro). A diferencia de un modelo de segmentacion clasico, aqui la salida es una imagen de capa generada, no una mascara, lo que permite reconstruir contenido oculto. La relevancia actual radica en que combina dos modalidades de control (texto y pincel) en un unico adaptador ligero (0,9 GB de repo) sobre un pipeline de difusion ya existente.

Arquitectura y tamano exactos no estan disponibles en la informacion proporcionada; se trata de un LoRA sobre un transformer de difusion, no de un modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer de difusion (modelo base Qwen/Qwen-Image-Layered) |
| Parametros totales | no disponible (repo de 0,9 GB; recuento de parametros sin verificar) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (el control por prompt se ejemplifica en ingles: "Text 'APRIL'") |
| Licencia | other |
| Formato de pesos | safetensors (model.safetensors, cargado como LoRA con pipe.load_lora) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA que se carga sobre el transformer del pipeline QwenImagePipeline de DiffSynth-Studio. El pipeline completo requiere tres componentes del modelo base: el transformer de DiffSynth-Studio/Qwen-Image-Layered-Control, el text encoder de Qwen/Qwen-Image y el VAE de Qwen/Qwen-Image-Layered. El adaptador V2 se entrena sobre el dataset artplus/PrismLayersPro, partiendo de la capacidad de control por texto de la version V1 y anadiendo control por pincel.

El mecanismo de control por pincel usa dos colores sobre una imagen de contexto: el rojo marca la region de la capa objetivo y el verde marca la region de la capa que se desea eliminar; la superposicion de ambos produce amarillo, lo que permite recuperar capas ocluidas. El modelo se ejecuta con 10 pasos de inferencia recomendados (aumentables cuando la capa esta muy ocluida) y, cuando se activa el control por pincel, admite cfg_scale=1 para acelerar la inferencia. No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO.

## Capacidades

- Descomposicion de capas de imagenes: extrae una capa concreta de una imagen de entrada y la genera como imagen RGBA independiente.
- Control por texto: el parametro prompt describe que contenido se quiere separar y negative_prompt que contenido se quiere excluir.
- Control por pincel: mascara de contexto con regiones rojas (objetivo) y verdes (a eliminar) para guiar la extraccion.
- Recuperacion de contenido ocluido: combinando rojo y verde se puede eliminar un objeto que tapa a otro y reconstruir la capa intermedia.
- Generacion de imagenes de 1024x1024 en el ejemplo de la model card (height=1024, width=1024).
- Seleccion de capa mediante el parametro layer_num del pipeline.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multimodalidad de texto generativo; es un modelo de difusion de imagen.

## Casos de uso

- Descomposicion de posters y material grafico: extraer el texto, el logotipo o un elemento decorativo como capa independiente para reutilizarlo en nuevas composiciones. El modelo esta explicitamente optimizado para posters, segun la model card.
- Edicion no destructiva en herramientas de diseno: integrar el LoRA en un pipeline de edicion por capas donde el usuario pinta con el pincel rojo la zona a separar y el modelo genera la capa resultante, permitiendo reordenar, mover o recolorear elementos sin volver a generar la imagen completa.
- Recuperacion de elementos ocluidos: cuando un objeto tapa parcialmente a otro, marcar en verde el objeto que tapa y en rojo la zona del objeto oculto para reconstruir la capa intermedia, util en restauracion de carteles o ilustraciones.
- Automatizacion de flujos de produccion grafica: generar capas separadas de forma programatica (via QwenImagePipeline) para alimentar sistemas de composicion o plantillas con capas editables.
- Prototipado rapido de variantes: extraer una capa y regenerarla con un prompt distinto para explorar variaciones de un elemento sin tocar el resto de la imagen.
- Limpieza de imagenes con control fino: usar el pincel verde para indicar exactamente que parte debe desaparecer, con mayor precision que un prompt de texto solo, en tareas de retoque sobre ilustraciones y posters.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El ejemplo oficial usa torch_dtype=torch.bfloat16 y device="cuda" con imagenes de 1024x1024; el adaptador LoRA ocupa 0,9 GB, pero el pipeline completo requiere cargar el transformer, el text encoder y el VAE del modelo base, cuyo peso no se detalla en la informacion proporcionada.
- GPU recomendadas: no disponible; el ejemplo asume una GPU CUDA con soporte de bfloat16.
- Cabe en GPU de consumo: no disponible (depende del modelo base, no del adaptador).
- Opciones de despliegue: DiffSynth-Studio (QwenImagePipeline con pipe.load_lora); no se documentan vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles. La model card indica que con control por pincel se puede usar cfg_scale=1 para "mejorar notablemente la velocidad de inferencia", y recomienda 10 pasos de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Control | Licencia | Disponibilidad |
|---|---|---|---|---|
| DiffSynth-Studio/Qwen-Image-Layered-Control-V2 | LoRA sobre Qwen-Image-Layered | Texto + pincel | other | Hugging Face / ModelScope |
| DiffSynth-Studio/Qwen-Image-Layered-Control (V1) | LoRA sobre Qwen-Image-Layered | Solo texto | no disponible | ModelScope |
| Qwen/Qwen-Image-Layered | Modelo base | no disponible | no disponible | Hugging Face |

No se dispone de datos de parametros, contexto ni rendimiento comparado para el resto de alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- La model card indica que el modelo es bueno separando capas de posters pero no es bueno separando imagenes fotograficas, especialmente aquellas con iluminacion y sombras.
- La precision del recorte depende de lo cerca que el trazo del pincel se ajuste al contorno real del objeto.
- Si la capa a separar esta muy ocluida, puede ser necesario aumentar el numero de pasos de inferencia por encima de los 10 recomendados.
- La licencia es "other": no se detallan en la informacion proporcionada las condiciones exactas para uso comercial, por lo que debe revisarse el texto de licencia del repositorio antes de usarlo en produccion.
- Riesgo de alucinacion en la reconstruccion de contenido ocluido: al generar la capa, el modelo puede inventar detalles no presentes en la imagen original.
- No se documentan sesgos conocidos ni limitaciones de idioma; el unico ejemplo de prompt esta en ingles.
- El adaptador depende de una combinacion concreta de modelos base (Qwen-Image-Layered-Control, Qwen-Image y Qwen-Image-Layered); cambiar esos componentes puede afectar al resultado.

## Enlaces

- Hugging Face: https://huggingface.co/DiffSynth-Studio/Qwen-Image-Layered-Control-V2
- Modelo V1 (referencia): https://modelscope.cn/models/DiffSynth-Studio/Qwen-Image-Layered-Control
- Dataset de entrenamiento: https://modelscope.cn/datasets/artplus/PrismLayersPro
- Repositorio DiffSynth-Studio: https://github.com/modelscope/DiffSynth-Studio
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-Layered
- Dataset de ejemplos: DiffSynth-Studio/example_image_dataset (referenciado en la model card)
