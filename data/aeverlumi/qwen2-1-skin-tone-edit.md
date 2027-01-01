# aeverlumi/qwen2.1-skin-tone-edit

## Resumen
Qwen2.1 Skin Tone Edit es una coleccion de adaptadores LoRA disenada para la edicion de tono de piel en imagenes de cuerpo completo de sujetos masculinos y femeninos, con enfasis en tonos mas oscuros. La publica el usuario aeverlumi en Hugging Face y se distribuye con la libreria diffusers, aunque su uso principal documentado es dentro de ComfyUI junto a un modelo base de edicion de imagen compatible con Qwen2.1.

El adaptador define cuatro niveles de tono controlados mediante palabras de activacion (skintone_fair, skintone_beige, skintone_tan y skintone_dark), ademas de un termino adicional para efecto de bronceado. El objetivo declarado es modificar el tono de piel preservando en la medida de lo posible la pose, la ropa, el rostro, el cabello, la composicion y el fondo.

No es un modelo autonomo: carece de parametros base propios y su comportamiento depende del modelo base sobre el que se aplique, de la fuerza del LoRA, de la iluminacion de entrada y de los parametros del flujo de trabajo. El repositorio ocupa 1,1 GB e incluye siete checkpoints en formato safetensors correspondientes a distintos pasos de entrenamiento, entre 3000 y 5500 pasos, mas una version final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo base de edicion de imagen compatible con Qwen2.1 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (condiciones no detalladas en la informacion disponible) |
| Formato de pesos | safetensors (LoRA) |

## Arquitectura y entrenamiento
La informacion disponible no detalla la arquitectura interna del modelo base ni la del adaptador. Se trata de pesos LoRA, es decir, matrices de bajo rango que se inyectan en las capas del modelo base de difusion o de edicion de imagen para modificar su comportamiento sin reentrenar todos los parametros. El repositorio declara compatibilidad con flujos de trabajo de Qwen2.1 para edicion de imagen y uso en ComfyUI mediante la libreria diffusers.

El entrenamiento se documenta unicamente a traves de los checkpoints publicados: las versiones 000003000, 000003500, 000004000, 000004500, 000005000 y 000005500, mas el archivo final qwen2.1-skin-tone-edit.safetensors. La model card indica que el prompt de referencia se elaboro con el checkpoint de 3000 pasos y una fuerza de LoRA de 0,9, y recomienda comparar distintas versiones sobre la misma imagen de entrada porque la fuerza y el nivel de detalle varian. No se especifican el numero de imagenes de entrenamiento, la composicion del dataset ni si se emplearon tecnicas como RLHF o DPO, que no son habituales en adaptadores LoRA de edicion de imagen.

## Capacidades
- Edicion de tono de piel en imagenes de cuerpo completo de sujetos masculinos y femeninos.
- Cuatro niveles controlados de tono mediante palabras de activacion: skintone_fair (marfil muy claro), skintone_beige (beige calido de claro a medio), skintone_tan (marron medio) y skintone_dark (marron muy oscuro).
- Palabra de activacion adicional skintone_bronze para efecto de bronceado, que no debe confundirse con el nivel 2.
- Edicion selectiva por sujeto: permite modificar solo a la mujer, solo al hombre o a ambos, indicandolo en el prompt.
- Preservacion declarada de pose, ropa, rostro, cabello, composicion y fondo.
- Plantillas de prompt listas para usar para cada combinacion de nivel y sujeto.
- Integracion con ComfyUI y flujos de trabajo de edicion de imagen compatibles con Qwen2.1.
- Convencion de nombres de archivo para el flujo de trabajo de intercambio de rostro, con codigos de dos digitos (nivel femenino x nivel masculino) y respaldo al nivel 22 cuando la inferencia de identidad queda fuera del rango 1-4.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades de audio.

## Casos de uso
- Produccion de catalogos de moda con diversidad de tonos de piel: aplicar el LoRA sobre una imagen de estudio y generar variantes con los cuatro niveles para una misma prenda, manteniendo pose y fondo, lo que reduce el coste de repetir sesiones fotograficas.
- Pruebas de concepto de personajes para videojuegos y animacion: generar variantes de tono de piel de un personaje de cuerpo completo en segundos y comparar los checkpoints publicados para elegir el que mejor preserve el detalle facial.
- Prototipado de campanas publicitarias: obtener versiones de una misma pieza con distinto tono de piel para evaluar encaje visual antes de encargar arte final a un estudio.
- Edicion selectiva en escenas con dos sujetos: las plantillas con "only the woman", "only the man" o "both" permiten modificar un unico personaje sin alterar el tono del acompanante, util en flujos de retoque.
- Investigacion sobre sesgos en modelos de edicion de imagen: el LoRA proporciona un control reproducible de cuatro niveles de tono con palabras de activacion fijas, lo que facilita experimentos comparativos de consistencia, iluminacion y fidelidad de identidad.
- Integracion en pipelines automatizados de ComfyUI: la convencion de nombres de archivo (identificador, nivel femenino y nivel masculino) permite procesar lotes por lotes y organizar los resultados en carpetas input/ai_mod_photo_skin/<id>/.
- Ajuste fino del resultado en retoque fotografico: la model card recomienda partir de fuerzas de LoRA bajas y subirlas segun la iluminacion y el modelo base, adecuado para un operador que busque un cambio sutil y natural.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- El repositorio ocupa 1,1 GB e incluye siete checkpoints safetensors; cada checkpoint individual pesa bastante menos que el total, aunque el peso exacto por archivo no esta publicado.
- El consumo de VRAM lo determina el modelo base de edicion de imagen sobre el que se aplica el LoRA, no el adaptador, y la informacion disponible no especifica que modelo base concreto se requiere mas alla de la referencia a Qwen2.1.
- No se dispone de datos sobre GPU recomendadas (A100, H100, RTX 4090) ni sobre si el conjunto cabe en GPU de consumo; en cualquier caso, el adaptador LoRA es la parte ligera del despliegue y el cuello de botella sera el modelo base.
- Opciones de despliegue documentadas: ComfyUI, con los archivos en ComfyUI/models/loras/ y un flujo de trabajo compatible con Qwen2.1 para edicion de imagen. No se documenta despliegue en vLLM, llama.cpp, Ollama ni TGI, herramientas orientadas a modelos de texto.
- No se publican datos de latencia ni throughput.
- Ajuste recomendado: comenzar con una fuerza de LoRA baja y subirla progresivamente; la model card cita 0,9 con el checkpoint de 3000 pasos como referencia.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen2.1 Skin Tone Edit (aeverlumi) | LoRA de edicion de imagen | no disponible | no aplica | sin benchmarks publicados | other (no detallada) | Hugging Face, 0 descargas, 0 likes |
| Alternativas LoRA de edicion de imagen | LoRA | no disponible | no aplica | no disponible | variable segun autor | no disponible |
| Modelo base Qwen2.1 de edicion de imagen | Modelo generativo de imagen | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables concretos en la documentacion proporcionada.

## Limitaciones y advertencias
- Es un LoRA, no un modelo autonomo: sin modelo base compatible no produce resultados, y la calidad final depende del modelo base, la fuerza del LoRA, la iluminacion, la gestion del color y los parametros del flujo de trabajo.
- La licencia figura como "other" sin detalle de condiciones, por lo que deben revisarse los terminos del repositorio antes de un uso comercial.
- Uso declarado como sensible: el autor pide evitar aplicaciones discriminatorias, de suplantacion de identidad o de enganio.
- La model card advierte de que los niveles 1 y 2 tambien modifican el tono respecto a la imagen original; no funcionan como "dejar la imagen igual".
- El termino skintone_bronze representa un efecto de bronceado y no debe emplearse como nivel 2.
- La preservacion de la identidad se declara como "en la medida de lo posible": sesgos de identidad, cambios de rostro o artefactos en las manos no quedan descartados por la documentacion.
- El repositorio no registra descargas ni likes, lo que indica ausencia de validacion comunitaria publicada.
- No hay datos sobre idiomas, composicion del dataset de entrenamiento, sesgos conocidos ni tasas de alucinacion o artefactos.
- La convencion de nombres del flujo de trabajo para el intercambio de rostro solo esta documentada de forma parcial: no se detalla el significado del codigo 0 en el segundo digito ni los casos fuera del rango 1-4, salvo el respaldo al nivel 22.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/aeverlumi/qwen2.1-skin-tone-edit
