# linenxi-ctrl/gbc-style-anima

## Resumen

GBC Style es un LoRA de estilo para el modelo de difusion texto-a-imagen Anima, desarrollado por el usuario linenxi-ctrl. Reproduce el lenguaje visual de la serie de animacion *Girls Band Cry* (Toei Animation): construccion de ojos, acabado cel-shaded con apariencia 3D-a-2D, iluminacion y gradacion de color. No es un LoRA de personaje: aprende como se dibuja la serie y lo aplica a cualquier sujeto, de modo que puede combinarse con nombres de personajes o usarse de forma generica.

El adaptador se entrena sobre `anima-base-v1.0` de CircleStone Labs con 203 imagenes extraidas de la serie, en resolucion 1024 con bucketing entre 512 y 1536, red LoRA de dimension 16 y alpha 16, durante 2000 pasos en una RTX 3090 (aproximadamente 2 horas y 40 minutos). El resultado es un fichero de 0,1 GB en formato safetensors compatible con ComfyUI y con la libreria diffusers.

Su relevancia es acotada pero clara para quien trabaja con Anima: permite fijar un estilo de animacion contemporaneo con un unico trigger word (`gbcstyle`) y un peso de 1.0, sin necesidad de reentrenar el modelo base. La licencia es "other" y el autor restringe el uso a fines personales, no comerciales, de investigacion y fan-art.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo de difusion Anima |
| Parametros totales | no disponible (rango LoRA dim 16 / alpha 16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo texto-a-imagen) |
| Tipos de cuantizacion | no disponible (pesos en bf16 durante el entrenamiento) |
| Idiomas soportados | no disponible (prompts en ingles segun los ejemplos de la model card) |
| Licencia | other (uso personal, no comercial, investigacion y fan-art) |
| Formato de pesos | safetensors (`gbcstyle_step2000_comfy.safetensors`) |

## Arquitectura y entrenamiento

Se trata de un LoRA de estilo entrenado con `kohya-ss/sd-scripts` mediante el script `anima_train_network.py` sobre el checkpoint `anima-base-v1.0`. La red tiene dimension 16 y alpha 16, learning rate de 1e-4 para el UNet y 5e-5 para el text encoder, optimizador AdamW8bit, scheduler coseno con 100 pasos de warmup, 2000 pasos totales, batch 1 con acumulacion de gradiente 2 y precision bf16. El dataset son 203 imagenes de *Girls Band Cry* a resolucion 1024 con bucketing entre 512 y 1536, etiquetadas con tags estilo WD y conservando los nombres de personaje en los caption.

La decision de mantener los nombres de personaje en las etiquetas es la innovacion tecnica relevante: desacopla el estilo de una identidad concreta. Asi, el modelo puede invocar una cara conocida (`iseri_nina`, `awa_subaru`, `ebizuka_tomo`) o prescindir de ella y aplicar solo el tratamiento visual. El autor documenta un script de conversion inversa (`convert_anima_lora_to_comfy.py --reverse`) para volver al formato sd-scripts si se quiere continuar el entrenamiento.

## Capacidades

- Generacion de imagenes texto-a-imagen con un estilo cel-shaded concreto, aplicable a cualquier sujeto mediante el trigger `gbcstyle`.
- Reproduccion de rasgos faciales especificos: iris por capas, linea de pestanas superior marcada, posicion caracteristica de los brillos, mejillas mas redondas, menton mas corto y mayor separacion entre ojos.
- Iluminacion volumetrica, luz de contorno y paletas de tarde calida o neon de escenario.
- Composicion caracteristica de la serie: encuadres de perfil a contraluz.
- Compatibilidad con nombres de personaje de la serie para obtener el parecido, o uso sin ellos para estilo puro.
- Integracion con ComfyUI (LoraLoaderModelOnly) y con diffusers (`load_lora_weights` + `fuse_lora`).
- No soporta tool calling, agentes, vision ni audio: es exclusivamente un adaptador de generacion de imagen.

## Casos de uso

- Ilustracion de fan-art: generar retratos de personajes de *Girls Band Cry* con el estilo exacto de la serie usando el trigger y los nombres de personaje en el prompt, con encuadre de cuerpo superior o cowboy shot.
- Creacion de personajes originales con estetica anime contemporanea: omitir los nombres de personaje y aplicar solo `gbcstyle` para obtener el tratamiento visual sobre un diseno propio.
- Pruebas de concepto para produccion de animacion: generar keyframes y referencias de iluminacion y color grading antes de pasar a un pipeline de animacion real.
- Prototipado de portadas y material promocional de proyectos musicales ficticios: el LoRA maneja bien escenas de escenario con luces de neon y contraluz, utiles para maquetas visuales.
- Experimentacion con estilos en investigacion de difusion: el adaptador sirve como caso de estudio de como un LoRA de estilo con captions que conservan identidades separa estilo e identidad.
- Generacion de avatares y retratos para comunidades de fans: el encuadre de retrato y cuerpo superior es el punto fuerte documentado del modelo.
- Comparacion de tecnicas de entrenamiento: util para evaluar el efecto de dim 16, alpha 16 y 2000 pasos sobre un base concreto en tareas de transferencia de estilo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador pesa 0,1 GB; el requisito real lo marca el modelo base Anima, no el LoRA.
- Entrenamiento documentado en una RTX 3090 durante aproximadamente 2 h 40 min con 203 imagenes, lo que sugiere que el ajuste fino del adaptador es viable en GPU de consumo.
- Inferencia: al ser un LoRA sobre un modelo de difusion completo, la VRAM dependera de la resolucion y del backend; a 832x1216 o 720x1368 en bf16 se recomienda una GPU con al menos 16-24 GB para trabajar con comodidad, aunque no se dispone de cifras oficiales.
- Despliegue soportado: ComfyUI (flujo UNETLoader -> LoraLoaderModelOnly -> KSampler) y diffusers con `AnimaPipeline`.
- Ajustes recomendados por el autor: sampler `er_sde`, scheduler `simple`, 30 pasos, CFG 4.5, peso LoRA 1.0.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GBC Style (este) | LoRA de estilo | Anima (`anima-base-v1.0`) | 1024, bucketing 512-1536 | other (no comercial) | Hugging Face, CivitAI |
| LoRA de personaje tipico | LoRA de identidad | Distintos bases SDXL/Anima | Variable | Variable | CivitAI, Hugging Face |
| Modelo base Anima | Difusion completo | Propio | No disponible | Segun CircleStone Labs | Hugging Face |

No se dispone de datos de rendimiento comparativo con otros LoRAs de estilo de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La parte inferior del cuerpo es debil: el 76 % del dataset son planos de cuerpo superior, por lo que piernas, pies y calzado quedan en gran medida al modelo base.
- Las poses sentadas pueden producir artefactos en la falda.
- Las escenas de escenario deforman ocasionalmente props, especialmente microfonos.
- Los mejores resultados se obtienen en encuadres de cuerpo superior, cowboy shot o retrato.
- El peso LoRA por debajo de 0.8 diluye el estilo y por encima de 1.2 empieza a distorsionar.
- Funciona sobre otros finetunes de Anima, pero el autor indica que `anima-base` da el resultado mas limpio.
- Riesgo de alucinacion visual y de artefactos anatomicos inherente a los modelos de difusion; no se documentan sesgos especificos.
- Restriccion de licencia: uso personal, no comercial, investigacion y fan-art. Las imagenes de entrenamiento provienen de capturas publicas de la serie y los derechos de *Girls Band Cry* y sus personajes pertenecen a Toei Animation; no hay afiliacion ni respaldo.
- No hay informacion sobre idiomas de prompt mas alla de los ejemplos en ingles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/linenxi-ctrl/gbc-style-anima
- Modelo base Anima: https://huggingface.co/circlestone-labs/Anima
- Bilibili del autor: https://space.bilibili.com/1271113014
- CivitAI: https://civitai.com/models/3076766
- Framework de entrenamiento: https://github.com/kohya-ss/sd-scripts
