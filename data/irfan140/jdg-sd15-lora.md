# Irfan140/JDG-SD15-LoRA

## Resumen

JDG-SD15-LoRA es un adaptador LoRA de bajo rango entrenado sobre Stable Diffusion 1.5 para la generacion de conceptos de diseno de pendientes (earrings) a partir de descripciones en ingles. Lo desarrolla el usuario Irfan140 como parte del proyecto Jewellery design generation, y su funcion es especializar un modelo text-to-image generico en un dominio muy concreto: joyeria, en particular pendientes con formas, metales y elementos decorativos especificos.

El adaptador se entrena sobre los pesos congelados de Stable Diffusion 1.5 mediante actualizaciones LoRA de rango 8 en las proyecciones de atencion del U-Net, con 1.200 pasos de optimizacion sobre un subconjunto de 2.450 pares imagen-caption del dataset RingFIR. Al ser un adaptador, no es un modelo autonomo: requiere cargar la pipeline base de Stable Diffusion 1.5 y aplicar los pesos LoRA con una fuerza de adaptador recomendada de 0,8.

Su relevancia es limitada y experimental: el repositorio tiene 0 descargas y 0 likes, el tamano del repo es de 0,0 GB y la propia model card indica que el lanzamiento debe mantenerse privado a la espera de revisar los permisos del dataset y del modelo base. Es util como ejemplo de fine-tuning LoRA de dominio especifico, no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 8) sobre U-Net de Stable Diffusion 1.5 (diffusion model, text-to-image) |
| Parametros totales | No disponible (adaptador LoRA; los pesos base de SD 1.5 no se incluyen en el repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de difusion; la entrada es un prompt de texto, sin ventana de contexto declarada) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; la cuantizacion depende de la pipeline base) |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors (pytorch_lora_weights.safetensors) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Stable Diffusion 1.5, un modelo de difusion latente con un U-Net como denoiser y un codificador de texto CLIP para condicionar la generacion. Las actualizaciones LoRA de rango 8 se insertan en las proyecciones de atencion del U-Net mientras los pesos base permanecen congelados, lo que reduce drasticamente el numero de parametros entrenables y el coste de entrenamiento.

El entrenamiento se realizo sobre el dataset RingFIR, que tras deduplicacion retuvo 2.579 pares imagen-caption, divididos en 2.450 para entrenamiento y 129 para validacion. Se ejecutaron 1.200 pasos de optimizacion en Kaggle. La seleccion entre variantes se hizo con 20 prompts y tres semillas por prompt: CLIP recupero la descripcion asignada en 47 de 60 casos para este adaptador frente a 44 para la variante Trial 2, y una revision visual asistida por IA de miniaturas anonimizadas dio una media de 3,996/5 frente a 3,958/5. En comparacion por pares, el adaptador original gano 17, perdio 15 y empato 28. La preferencia humana no se ha evaluado.

## Capacidades

- Generacion text-to-image de conceptos de pendientes a partir de prompts en ingles que describen forma, metal y elemento decorativo.
- Especializacion de dominio en joyeria: pendientes tipo drop con perlas, jhumka de templo, aros con abalorios, entre otros ejemplos de la model card.
- Control de la fuerza del adaptador mediante `adapter_weights` (valor recomendado 0,8).
- Generacion reproducible con semilla fija mediante `torch.Generator`.
- Parametros de muestreo recomendados: 512 x 512, guidance 7, 25 pasos de muestreo.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un modelo de difusion, no un LLM).
- Capacidades multilingues no disponibles: solo ingles.
- No dispone de modo de pensamiento, vision ni audio.

## Casos de uso

- Exploracion temprana de diseno de pendientes: generar variaciones rapidas de conceptos (formas, metales, decoraciones) a partir de descripciones textuales para alimentar un moodboard inicial antes de pasar a modelado CAD.
- Generacion de referencias visuales para joyeros artesanales: producir imagenes de referencia de, por ejemplo, jhumkas de templo o aros con abalorios para discutir con el cliente antes de fabricar.
- Creacion de catalogos conceptuales para e-commerce: generar imagenes de concepto de colecciones de pendientes para validar lineas de producto sin coste de fotografia ni prototipado fisico.
- Estudio de estilos y tendencias: comparar variantes de un mismo prompt cambiando la fuerza del adaptador o la semilla para evaluar la consistencia del estilo de joyeria aprendido.
- Prototipado en pipelines de diseno generativo: integrar el adaptador en una pipeline Diffusers con PEFT y Safetensors para generar lotes de imagenes en cuentas de Kaggle o entornos CUDA con PyTorch.
- Investigacion sobre fine-tuning LoRA de dominio especifico: usar el adaptador y su evaluacion (CLIP retrieval, revision visual) como caso de estudio metodologico para adaptar modelos de difusion a nichos concretos.
- Generacion de material de inspiracion para disenadores: producir prompts con semilla fija y parametros documentados para reproducir resultados en estudios de estilo.

## Benchmarks y rendimiento

| Metrica | JDG-SD15-LoRA | Trial 2 |
|---|---|---|
| Recuperacion CLIP de la descripcion asignada (60 casos: 20 prompts x 3 semillas) | 47/60 | 44/60 |
| Revision visual asistida por IA (media sobre 5) | 3,996 | 3,958 |
| Comparacion por pares (ganados / perdidos / empatados) | 17 / 15 / 28 | — |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, FID, CLIP score global) en la informacion disponible. La preferencia humana no se ha evaluado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al ejecutarse sobre Stable Diffusion 1.5 en `float16` a 512 x 512, se situa en el rango tipico de SD 1.5 (aproximadamente 4-6 GB en GPU consumer, estimacion no confirmada en la model card).
- GPU recomendadas: el ejemplo de la model card usa un entorno CUDA con PyTorch, Diffusers, Transformers, Accelerate, PEFT y Safetensors; no se especifican modelos de GPU concretos (A100, H100, RTX 4090, etc. no disponibles).
- Cabe en GPU consumer: si, segun el rango tipico de SD 1.5, aunque el autor no lo confirma explicitamente.
- Opciones de despliegue: pipeline `StableDiffusionPipeline` de Diffusers con `load_lora_weights` y `set_adapters`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion LoRA).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| JDG-SD15-LoRA | Stable Diffusion 1.5 | LoRA rango 8 (total no disponible) | No aplica | CLIP retrieval 47/60; revision visual 3,996/5 | No disponible | Hugging Face, 0 descargas, 0 likes |
| Stable Diffusion 1.5 | — | No disponible en la informacion | No aplica | Generico text-to-image, sin especializacion en joyeria | No disponible en la informacion | Modelo base publico referenciado |
| Trial 2 (variante del mismo proyecto) | Stable Diffusion 1.5 | LoRA (rango no disponible) | No aplica | CLIP retrieval 44/60; revision visual 3,958/5 | No disponible | Referenciado en el proyecto, no como repo independiente |

No se dispone de datos de otros adaptadores LoRA de joyeria comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la model card; el dataset RingFIR y su composicion no se detallan mas alla del numero de pares.
- Riesgo de alucinacion y errores de detalle: el modelo puede omitir detalles solicitados; el autor recomienda verificar manualmente el numero de piedras, la simetria del par, los cierres y las conexiones.
- No puede establecer la viabilidad de fabricacion de las piezas generadas.
- Rendimiento en otras categorias de joyeria distinto de pendientes no evaluado.
- Limitacion de idioma: solo ingles.
- Restricciones de licencia: licencia no disponible; el autor indica que el lanzamiento debe mantenerse privado a la espera de revisar los permisos del dataset y del modelo base, por lo que el uso comercial no esta claro.
- Caveat de produccion: los resultados pueden variar segun hardware, scheduler y versiones de paquetes; la evaluacion se hizo con 20 prompts y revision visual asistida por IA, sin preferencia humana.
- Repositorio con 0 descargas y 0 likes, y tamano de 0,0 GB: el adaptador podria no estar publicado de forma efectiva en el momento de la consulta.
- Integridad del adaptador: SHA-256 `345c0ff984c715c75d4abc5a2ff1cafbec218ec8437fb7c295fb51697cd6fef2`.

## Enlaces

- Hugging Face: https://huggingface.co/Irfan140/JDG-SD15-LoRA
- Modelo base: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- Comparativa del proyecto (GitHub): https://github.com/Irfan140/Jewellery-design-generation/tree/v1.0.0/training/evaluation/finalists
- Datos de evaluacion: evaluation.json (referenciado en la model card del repositorio)
