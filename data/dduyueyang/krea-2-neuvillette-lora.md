# dduyueyang/Krea-2-Neuvillette-LoRA

## Resumen

Krea-2-Neuvillette-LoRA es un adaptador LoRA de tipo personaje para el modelo de difusion de texto a imagen Krea 2 Raw, desarrollado por el usuario dduyueyang. Su funcion es incorporar el personaje Neuvillette, del videojuego Genshin Impact, al repertorio visual del modelo base, de modo que el usuario pueda generar imagenes coherentes de ese personaje mediante un prompt de activacion. Se trata de un derivado comunitario independiente, no afiliado ni respaldado por Krea.

El adaptador se entrena sobre krea/Krea-2-Raw en precision bf16 con rango y alpha de 16 (r16/a16) usando la herramienta ai-toolkit. El repositorio ocupa 0,2 GB e incluye dos checkpoints: el paso 800, recomendado, y el paso 600 como alternativa. La licencia aplicable es la Krea 2 Community License Agreement.

Es relevante para quienes ya trabajan con Krea 2 y necesitan consistencia de personaje en flujos de generacion de imagenes, especialmente en pipelines de ComfyUI orientados a ilustracion de estilo anime. No aporta capacidades nuevas al modelo base: solo especializa su distribucion visual hacia un personaje concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion texto a imagen Krea 2 Raw |
| Parametros totales | no disponible (adaptador r16/a16; el repositorio pesa 0,2 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, sin ventana de texto declarada) |
| Tipos de cuantizacion | no disponible; los pesos se distribuyen en safetensors y el entrenamiento se hizo en bf16 |
| Idiomas soportados | no disponible (los prompts se procesan con el codificador de texto del modelo base) |
| Licencia | krea-2-community-license (Krea 2 Community License Agreement) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El artefacto es un LoRA de personaje, no un modelo completo. Se entrena sobre krea/Krea-2-Raw con rango 16 y alpha 16, en bf16, mediante ai-toolkit. El resultado son dos ficheros safetensors correspondientes a los pasos 600 y 800 del entrenamiento, siendo el de 800 el recomendado por el autor.

La model card no detalla el numero de imagenes del dataset, la composicion de los datos, la resolucion de entrenamiento ni si se aplicaron tecnicas adicionales como regularizacion o captions automaticos. Tampoco se documentan innovaciones tecnicas propias: el adaptador hereda la arquitectura del modelo base y solo modifica un subconjunto de sus pesos.

## Capacidades

- Generacion de imagenes de Neuvillette (Genshin Impact) a partir de texto, mediante el trigger `Neuvillette from Genshin Impact`.
- Control de indumentaria, pose, expresion e iluminacion mediante descripcion textual posterior al trigger.
- Compatibilidad con el modelo base Krea 2 Raw y con fine-tunes de anime del mismo, probado segun el autor en krea2_anime_uwu_v2.
- Integracion en flujos de ComfyUI.
- Ajuste de intensidad del efecto mediante peso del LoRA, recomendado entre 0,8 y 1,0.
- No incluye tool calling, razonamiento multi-paso, vision ni audio: es exclusivamente un adaptador de generacion de imagen.

## Casos de uso

- Ilustracion de fan art consistente: generar multiples imagenes del personaje manteniendo rasgos faciales y paleta gracias al trigger y al peso recomendado de 0,9-1,0.
- Creacion de assets para proyectos derivados de Genshin Impact: retratos y escenas para fichas, banners o material promocional no oficial, respetando la licencia.
- Series de variaciones controladas: fijar el personaje y variar vestuario, pose o iluminacion en el prompt para producir conjuntos coherentes de imagenes.
- Prototipado rapido en ComfyUI: cargar el safetensors del paso 800 en un grafo existente de Krea 2 para validar composiciones antes de invertir en generaciones de mayor coste.
- Comparacion de checkpoints: usar el paso 600 y el paso 800 para evaluar cual conserva mejor el parecido facial segun el estilo deseado.
- Combinacion con LoRAs de estilo: aplicar el personaje con LoRAs estilisticos manteniendo estos ultimos en peso menor o igual a 0,2 para evitar deriva facial, segun indica el autor.
- Generacion de referencias para otros artistas o pipelines: producir imagenes de referencia del personaje que sirvan como base para ilustracion manual o para otros adaptadores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica; depende integramente del modelo base Krea 2 Raw, no del adaptador, que solo anade 0,2 GB de pesos.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: no disponible; el requisito lo determina el modelo base, no el LoRA.
- Opciones de despliegue: ComfyUI (mencionado explicitamente por el autor); otros entornos compatibles con safetensors y LoRA de Krea 2 no se detallan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Krea-2-Neuvillette-LoRA | LoRA de personaje | Krea 2 Raw | no aplica | krea-2-community-license | Hugging Face, 0 descargas |
| Krea 2 Raw | Modelo base texto a imagen | propio | no disponible | krea-2-community-license | Hugging Face (krea/Krea-2-Raw) |
| krea2_anime_uwu_v2 | Fine-tune de anime de Krea 2 | Krea 2 | no disponible | no disponible | citado por el autor, sin enlace en la informacion |

No se dispone de datos de rendimiento ni de otros LoRAs de personaje comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Es un adaptador de personaje, no un modelo autonomo: requiere cargar Krea 2 Raw o un fine-tune compatible.
- Riesgo de deriva facial si se combina con LoRAs de estilo con peso alto; el autor recomienda mantenerlos en 0,2 o menos.
- El peso optimo del LoRA varia entre 0,8 y 1,0; fuera de ese rango el personaje puede perder fidelidad o contaminar el estilo.
- No hay informacion sobre sesgos, calidad del dataset de entrenamiento ni cobertura de poses o expresiones.
- La licencia krea-2-community-license impone condiciones de uso comercial que deben revisarse en el acuerdo y en NOTICE.txt antes de cualquier despliegue en produccion.
- Es un derivado comunitario no afiliado a Krea; no cuenta con respaldo oficial del proveedor del modelo base.
- El personaje pertenece a Genshin Impact; el uso comercial puede requerir ademas permisos sobre la propiedad intelectual correspondiente, extremo no cubierto por la licencia del modelo.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion de la comunidad.
- No se documentan idiomas soportados ni comportamiento del codificador de texto con prompts en castellano.

## Enlaces

- Hugging Face: https://huggingface.co/dduyueyang/Krea-2-Neuvillette-LoRA
- Modelo base: https://huggingface.co/krea/Krea-2-Raw
- Coleccion de LoRAs de personaje: https://huggingface.co/dduyueyang/Krea-2-Character-LoRAs
- Licencia Krea 2: https://krea.ai/krea-2-licensing
- Ficheros de licencia y aviso en el repositorio: LICENSE y NOTICE.txt
