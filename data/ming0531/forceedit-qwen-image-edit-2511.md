# ming0531/ForceEdit-Qwen-Image-Edit-2511

## Resumen

ForceEdit-Qwen-Image-Edit-2511 es un adaptador LoRA de rango 16 (aproximadamente 90 MB) desarrollado por ming0531 para el modelo base Qwen/Qwen-Image-Edit-2511, un transformer de difusion multimodal (MMDiT) de 20B parametros con arquitectura de doble codificador. El adaptador implementa la tecnica Debiased Self-Forcing (DSF) y su objetivo es estabilizar la edicion de imagenes multi-turno, es decir, cadenas largas de ediciones sucesivas sobre una misma imagen sin que se acumule deriva visual ni degradacion progresiva.

El problema que resuelve es concreto: en ediciones iterativas, los modelos de difusion tienden a acumular artefactos y a perder consistencia respecto a la imagen original tras decenas de turnos. ForceEdit corrige esta deriva tanto en la rama semantica RGB (codificador Qwen2.5-VL) como en la rama latente VAE, lo que permite mantener coherencia hasta 200 turnos en las pruebas de estres del autor. Combinado con el LoRA Lightning de 4 pasos, alcanza 1,30 s por turno, frente a los 17,77 s de la alternativa MT-OPSD de 30 pasos.

Es relevante ahora porque demuestra que la edicion multi-turno estable es viable con un adaptador ligero y licencia Apache 2.0, sin necesidad de reentrenar el modelo base. El repositorio es pequeno (0,1 GB) y se distribuye en formato diffusers, lo que facilita su integracion en pipelines existentes de image-to-image.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 16) sobre MMDiT de doble codificador (Qwen2.5-VL + VAE) con rectified flow |
| Parametros totales | No disponible (el LoRA ocupa aproximadamente 90 MB; el modelo base es de 20B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (edicion multi-turno validada hasta 200 turnos) |
| Tipos de cuantizacion | No disponible (el autor recomienda adjuntar el LoRA sin fusionar en fp32) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (pytorch_lora_weights.safetensors), libreria diffusers |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen-Image-Edit-2511, un transformer de difusion de 20B parametros con atencion MMDiT y doble codificador: una rama semantica basada en Qwen2.5-VL que procesa la imagen como pixeles RGB y una rama latente basada en VAE. El LoRA es de rango 16 y se entrena con la tecnica Debiased Self-Forcing (DSF), disenada para corregir el sesgo acumulado en la generacion autoregresiva de ediciones sucesivas. El autor recomienda adjuntarlo sin fusionar en fp32 para evitar la truncacion ULP que introduce bf16.

El entrenamiento se apoya en el esquema de re-codificacion por pixeles (`pixel` re-encoding) con anclaje sincronizado de doble codificador (PAB), mediante las funciones `blend_dual_encoder_rgb` y `update_dual_encoder_anchors` del repositorio forceedit. El adaptador se usa junto al LoRA Lightning oficial de 4 pasos (lightx2v/Qwen-Image-Edit-2511-Lightning), que se fusiona antes de cargar ForceEdit. La escala de adaptador recomendada es 0,75. No se detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Edicion de imagenes multi-turno estable: mantiene coherencia visual a lo largo de cadenas largas de ediciones sucesivas (validado hasta 200 turnos).
- Edicion guiada por instrucciones en lenguaje natural sobre imagenes de entrada (pipeline image-to-image).
- Preservacion de identidad y contenido: mejora la similitud respecto a la imagen original (PSNR, LPIPS, DeltaE y DINO medidos en el benchmark del autor).
- Doble rama de condicionamiento: opera simultaneamente sobre la representacion semantica RGB y la latente VAE.
- Inferencia rapida: 4 pasos de difusion con Lightning, 1,30 s por turno.
- Compatibilidad con diffusers mediante `QwenImageEditPlusPipeline` y carga de LoRA.
- No se documentan capacidades de tool calling, agentes, audio ni thinking mode (no aplica a un modelo de edicion de imagen).

## Casos de uso

- Edicion iterativa de producto en e-commerce: un operador aplica cambios sucesivos (fondo, iluminacion, color, encuadre) sobre la misma foto sin que la imagen se degrade, gracias a la estabilidad multi-turno del adaptador.
- Postproduccion fotografica por lotes: cadenas de ajustes encadenados sobre retratos o paisajes manteniendo la identidad del sujeto, con PSNR y LPIPS superiores al modelo base sin adaptador.
- Creacion de variantes consistentes de assets de marca: generar multiples versiones de una imagen manteniendo coherencia de estilo y contenido a lo largo de decenas de ediciones.
- Prototipado rapido en estudios de diseno: 1,30 s por turno permite iterar en tiempo casi interactivo sobre propuestas visuales.
- Restauracion y retoque guiado: correccion progresiva de defectos en varias pasadas sin acumular artefactos, apoyandose en la re-codificacion por pixeles.
- Investigacion en edicion generativa: banco de pruebas reproducible para estudiar deriva multi-turno, con benchmarks LME-15 y T200 publicados por el autor.
- Integracion en pipelines automatizados de image-to-image con diffusers para flujos de generacion de contenido a escala.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre Qwen-Image-Edit-2511 con 4 pasos y re-codificacion por pixeles:

| Metodo | Pasos | LME-15 PSNR (mayor mejor) | LME-15 LPIPS (menor mejor) | LME-15 DeltaE (menor mejor) | T15 DINO (menor mejor) | T200 CLIP-I (mayor mejor) | Latencia |
|---|---:|---:|---:|---:|---:|---:|---:|
| Vanilla | 4 | 23,57 | 0,1835 | 7,70 | 0,4227 | 0,5581 | 1,30 s |
| MT-OPSD | 30 | 27,75 | 0,0598 | 4,85 | 0,4428 | No disponible | 17,77 s |
| ForceEdit (DSF) | 4 | 32,87 | 0,0546 | 3,32 | 0,3711 | 0,8047 | 1,30 s |

ForceEdit mejora el PSNR en 9,3 puntos respecto al modelo base y en 5,1 puntos respecto a MT-OPSD, con una latencia 13,7 veces menor que MT-OPSD. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no aplican a un modelo de edicion de imagen.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base es de 20B parametros, por lo que en bf16 requiere del orden de 40 GB o mas, y el LoRA anade unos 90 MB en fp32.
- GPU recomendadas: A100 80 GB o H100 para ejecutar el modelo base completo en bf16; configuraciones con menos VRAM requeriran cuantizacion o offloading no documentado.
- Cabe en GPU de consumo: no disponible; un modelo de 20B en bf16 no cabe en GPUs consumer de 24 GB sin cuantizacion u offloading.
- Opciones de despliegue: diffusers con `QwenImageEditPlusPipeline`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a difusion).
- Latencia y throughput: 1,30 s por turno con 4 pasos y Lightning, segun el autor; el throughput en lote no esta documentado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / turnos | Rendimiento (LME-15 PSNR) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ForceEdit-Qwen-Image-Edit-2511 | LoRA rango 16 sobre base de 20B | Hasta 200 turnos validados | 32,87 | Apache 2.0 | Hugging Face (diffusers) |
| Qwen-Image-Edit-2511 (vanilla) | 20B | No especificado | 23,57 | No disponible en la informacion | Hugging Face |
| MT-OPSD sobre Qwen-Image-Edit-2511 | No disponible | No especificado | 27,75 | No disponible en la informacion | No disponible |

No se dispone de datos de otros adaptadores comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere el modelo base Qwen-Image-Edit-2511 y el LoRA Lightning de 4 pasos; no funciona de forma autonoma.
- El LoRA debe adjuntarse sin fusionar en fp32; fusionarlo o mantenerlo en bf16 provoca truncacion ULP y degrada los resultados.
- La escala de adaptador recomendada es 0,75; otros valores pueden alterar el equilibrio entre estabilidad y fidelidad.
- La re-codificacion por pixeles y el anclaje de doble codificador exigen usar las funciones especificas del repositorio forceedit; una integracion generica en diffusers puede no reproducir los resultados.
- Los benchmarks proceden del propio autor y no se han validado de forma independiente.
- No se documentan sesgos conocidos, riesgo de alucinacion visual ni limitaciones de idioma en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el LoRA Lightning pueden tener condiciones propias que deben verificarse por separado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/ming0531/ForceEdit-Qwen-Image-Edit-2511
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-Edit-2511
- ForceEdit Model Zoo: https://huggingface.co/ming0531/ForceEdit
- Pagina del proyecto: https://ming053l.github.io/ForceEdit/
- Codigo en GitHub: https://github.com/ming053l/ForceEdit
- LoRA Lightning de 4 pasos: https://huggingface.co/lightx2v/Qwen-Image-Edit-2511-Lightning
