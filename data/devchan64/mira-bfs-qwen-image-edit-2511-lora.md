# devchan64/mira-bfs-qwen-image-edit-2511-lora

## Resumen

Mira BFS es un adaptador LoRA para el modelo de edicion de imagen Qwen-Image-Edit-2511, desarrollado por el usuario devchan64 como material educativo para su manuscrito AiBook (leccion P7-5.10). Su proposito es inyectar consistencia de personaje: convierte la cara y el pelo de una persona de entrada en la identidad de un personaje ficticio llamado Mira, incluyendo un corte bob de color verde azulado, y renderiza toda la imagen en un estilo de ilustracion concreto, preservando expresion, pose, ropa, encuadre y composicion de la escena original.

No es un modelo autonomo: es un adaptador de rango 16 y alpha 16 que se carga sobre Qwen-Image-Edit-2511 mediante Diffusers. El repositorio ocupa 1,3 GB y el peso publicado (mira_bfs.safetensors) pesa 590 MB. Se entreno sobre 366 pares sinteticos de edicion imagen-a-imagen, con 347 pares de entrenamiento y 19 de validacion.

Su relevancia es acotada pero practica: demuestra un flujo completo de entrenamiento LoRA para consistencia de personaje en un modelo de edicion de imagen moderno, con dataset pareado, evaluacion retenida y publicacion de pesos, ajustes y checksum. La recomendacion experimental del autor es usar 3200 pasos acumulados con fuerza 0.75, aunque los pesos descargables corresponden al checkpoint de 1600 pasos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo de difusion Qwen-Image-Edit-2511 |
| Parametros totales | No disponible (adaptador de rango 16, alpha 16; peso de 590.153.704 bytes) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; el entrenamiento uso procesamiento FP8 en base y escalado |
| Idiomas soportados | en, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (mira_bfs.safetensors), cargable con Diffusers |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen-Image-Edit-2511, un modelo de edicion de imagen condicionado por texto. El LoRA tiene rango 16 y alpha 16, y se entreno con Musubi Tuner (commit e0cbd8f3dfe38365b10f8bc790b980f8894e8ba1) a resolucion y resolucion de control de 512, batch size 1, tasa de aprendizaje 1e-4, 1600 pasos totales, semilla 62294, procesamiento FP8 y 55 bloques intercambiados. Un paso consume un par, de modo que 1600 pasos equivalen a aproximadamente 4,6 pasadas sobre los 347 pares de entrenamiento, no a 1600 pasos por imagen.

Los datos son pares sinteticos de edicion: 366 pares aceptados, divididos en 347 de entrenamiento y 19 de validacion retenida. Hay 42 objetivos unicos de entrenamiento y 4 de validacion (46 en total), y las variantes de un mismo objetivo permanecen en el mismo split para evitar fuga de informacion. Los 193 pares originales se ampliaron con 173 entradas de proporcion aceptadas; los objetivos de torso reutilizan imagenes de direccion de la seccion 5.2. El concepto se inspira en BFS Head V5, pero los pesos de BFS no se usaron como inicializacion: el adaptador se entreno desde cero sobre Qwen-Image-Edit-2511.

La innovacion tecnica destacable no esta en la arquitectura del adaptador, sino en el procedimiento: generacion sintetica de pares, construccion de dataset pareado con splits por identidad, evaluacion en 19 pares retenidos y generacion adicional sobre 45 entradas sinteticas independientes (15 por cada uno de hombre, mujer y nino pequeno). El ejemplo de Diffusers requiere sobrescribir VAE_IMAGE_SIZE a 512^2 (API interna, verificar antes de cambiar de version de Diffusers) mientras la condicion vision-lenguaje mantiene su tamano por defecto de 384.

## Capacidades

- Edicion de imagen imagen-a-imagen: transforma la identidad facial y el peinado de la persona de entrada en la identidad de Mira, con bob verde azulado.
- Transferencia de estilo de ilustracion: renderiza toda la imagen en el estilo objetivo aprendido.
- Preservacion de atributos de entrada: expresion facial, direccion de la cabeza, pose, diseno de ropa, punto de vista de camara, perspectiva, encuadre, posicion del sujeto, escala corporal aparente, objetos de fondo y disposicion de la escena.
- Consistencia de personaje entre entradas distintas: el mismo adaptador se aplica a personas diferentes y escenas diferentes.
- Condicionamiento por prompt de texto: la instruccion de edicion se controla con un prompt descriptivo en ingles.
- Ajuste de fuerza del adaptador: permite interpolar entre 0,5, 0,75 y 1,0, con distintos compromisos entre identidad y preservacion de la estructura.
- No soporta tool calling, agentes, razonamiento multi-paso, vision general ni audio: es exclusivamente un adaptador de edicion de imagen.

## Casos de uso

- Consistencia de personaje en ilustracion editorial: dado un retrato o foto de una persona, el adaptador genera una version del personaje Mira manteniendo pose y encuadre, util para producir paneles coherentes de un mismo personaje a partir de material de referencia heterogeneo.
- Prototipado de personajes para narrativa visual: permite convertir fotos de modelos o actores en el estilo de ilustracion del proyecto sin reentrenar, usando fuerza 0,75 para reducir errores de orientacion de la cabeza.
- Generacion de variantes controladas en un pipeline de diseno: con entradas cuadradas de 512x512 y 20 pasos de inferencia, se pueden producir variantes de una escena preservando composicion y utileria, lo que facilita la revision por lotes.
- Material docente sobre entrenamiento LoRA: el repositorio incluye dataset, ajustes de entrenamiento, checksum y ejemplo reproducible, lo que lo hace util como caso de estudio de construccion de datasets pareados y evaluacion retenida.
- Pruebas de preservacion de estructura en edicion de imagen: sirve para evaluar cuanto de la pose, ropa y fondo sobrevive a un cambio de identidad, con pares de validacion reservados.
- Investigacion sobre sesgo de identidad en adaptadores: al haberse probado sobre hombre, mujer y nino pequeno con entradas sinteticas, permite estudiar como se comporta la transferencia de identidad segun el sujeto de entrada.
- Integracion en flujos Diffusers existentes: se carga con load_lora_weights y set_adapters sobre QwenImageEditPlusPipeline, por lo que encaja en entornos que ya usan la version 0.37.0 del pipeline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks cuantitativos en la informacion disponible. La model card describe una revision cualitativa que compara 1600 y 3200 pasos acumulados con fuerzas 0,5, 0,75 y 1,0, y senala que a 3200 pasos las diferencias en distancia entre iris y rasgos faciales casi desaparecen, y que con fuerza 0,75 hay menos errores de direccion de la cabeza que con 1,0. No se aportan metricas numericas (FID, CLIP, similitud facial) ni resultados de MMLU, HumanEval o GSM8K, que no aplican a este tipo de modelo.

## Requisitos de hardware

- El adaptador solo pesa 590 MB, pero requiere el modelo base Qwen-Image-Edit-2511 completo y un entorno de inferencia con GPU; descargar el adaptador no aporta sus dependencias.
- VRAM estimada: no disponible de forma explicita. El ejemplo oficial usa bfloat16, enable_sequential_cpu_offload y vae.enable_slicing, lo que indica que el modelo base completo no cabe comodamente en GPUs de consumo sin offloading.
- GPU recomendadas: no disponibles en la informacion proporcionada; por el uso de offload secuencial y FP8 en entrenamiento, se orienta a GPUs de datacenter (A100, H100) o a consumer de gama alta con offloading.
- Cabe en GPU de consumo: no confirmado; el flujo probado depende de offload secuencial a CPU, lo que reduce los requisitos de VRAM a costa de latencia.
- Opciones de despliegue: Diffusers 0.37.0 con QwenImageEditPlusPipeline; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un pipeline de difusion de este tipo.
- Latencia y throughput: no disponibles. La configuracion de referencia usa 20 pasos de inferencia, true_cfg_scale 4.0, guidance_scale 1.0, resolucion 512x512 y semilla 62294.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mira BFS (este adaptador) | LoRA sobre Qwen-Image-Edit-2511 | Rango 16, alpha 16; peso de 590 MB | No aplica | Apache 2.0 | Hugging Face, 64 descargas |
| Qwen-Image-Edit-2511 | Modelo base de edicion de imagen | No disponible | No disponible | No disponible en la informacion | Hugging Face (Qwen) |
| BFS Head V5 | Referencia conceptual de consistencia de personaje | No disponible | No aplica | No disponible en la informacion | Hugging Face (mr2along/BFS) |

No se dispone de datos de rendimiento comparativo entre estas opciones en la informacion proporcionada. La comparacion se limita a proposito, formato y licencia; el adaptador no es intercambiable con el modelo base ni con BFS, ya que BFS no se uso como inicializacion.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere Qwen-Image-Edit-2511 y un entorno GPU con Diffusers; el adaptador por si solo no genera imagenes.
- Los pesos publicados corresponden a 1600 pasos, mientras que la recomendacion experimental del autor es 3200 pasos con fuerza 0,75; esa brecha puede producir resultados por debajo de lo esperado si se sigue la recomendacion con los pesos descargados.
- El ejemplo oficial reproduce la evaluacion de 1600 pasos y fuerza 1,0; cambiar solo la fuerza no cambia el checkpoint de entrenamiento.
- El ejemplo sobrescribe VAE_IMAGE_SIZE mediante una API interna de Diffusers; es fragil ante actualizaciones de version y debe verificarse.
- Requiere entradas cuadradas de 512x512 en la configuracion probada; otras resoluciones o relaciones de aspecto no estan validadas.
- Solo se pasa la imagen de entrada al modelo; anadir el retrato objetivo como referencia adicional invalida la reproduccion de la evaluacion publicada.
- Los objetivos de preservacion (expresion, pose, ropa, encuadre, fondo) son metas de entrenamiento, no garantias; el autor documenta errores de direccion de la cabeza, especialmente con fuerza 1,0.
- Dataset pequeno y sintetico (366 pares, 46 objetivos unicos), con posible sesgo hacia el estilo de ilustracion y los sujetos sinteticos empleados; no hay evaluacion de sesgos demograficos publicada.
- Riesgo de alucinacion visual: el modelo puede alterar elementos de la escena no solicitados, aunque el adaptador se orienta a preservarlos.
- Idiomas declarados en y ko; los prompts de ejemplo estan en ingles y no se documenta soporte de castellano.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen-Image-Edit-2511 tiene su propia licencia, no detallada en la informacion, que debe revisarse por separado.
- Uso educativo declarado por el autor; no hay evidencia de validacion en produccion ni de robustez fuera del dominio de prueba.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/devchan64/mira-bfs-qwen-image-edit-2511-lora
- Descarga directa de pesos (mira_bfs.safetensors): https://huggingface.co/devchan64/mira-bfs-qwen-image-edit-2511-lora/resolve/main/mira_bfs.safetensors?download=true
- Leccion P7-5.10 del manuscrito AiBook (en coreano): https://devchan64.github.io/AiBook/parts/part-07/chapter-05/section-10
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-Edit-2511
- Referencia conceptual BFS Head V5: https://huggingface.co/mr2along/BFS
