# Atonelia/Atonelia-MOSS-Image-LoRA

## Resumen

Atonelia-MOSS-Image-LoRA es un adaptador LoRA de tipo personaje (character LoRA) entrenado por el usuario Atonelia sobre el modelo base de difusion OpenMOSS-Team/MOSS-Image-Base. Su proposito es fijar la identidad visual de un personaje original llamado "Atonelia" (apodado "赎罪利亚" en la model card) y permitir su insercion coherente en escenas fotograficas realistas mediante generacion texto-a-imagen. El adaptador se distribuye en dos formatos: safetensors compatible con ComfyUI y formato LyCORIS, ambos bajo licencia Apache 2.0.

El interes practico del modelo radica en su enfoque "mixed-media": MOSS-Image destaca, segun el autor, por fusionar personajes de estetica anime 2.5D con fondos de fotografia realista manteniendo coherencia de iluminacion, sombras y reflejos. El LoRA se entreno con rango 32 y alpha 32 sobre 34 imagenes seleccionadas durante 680 pasos (20 epocas) en una NVIDIA L4 en bf16, y la model card documenta compatibilidad tanto con MOSS-Image-Base como con MOSS-Image-SFT.

Es relevante ahora porque ejemplifica el ecosistema emergente de adaptadores especializados para modelos de difusion recientes, y porque el autor incluye workflows de ComfyUI sin plugins de terceros, parametros de muestreo detallados y una comparativa con y sin LoRA bajo la misma semilla, lo que facilita su evaluacion y reproduccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion MOSS-Image; rank 32, alpha 32 |
| Parametros totales | No disponible (adaptador; el repo ocupa 3,2 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen; el codificador de texto es Qwen3.5-9B) |
| Tipos de cuantizacion | Adaptador en safetensors (bf16 durante entrenamiento); el modelo base se ofrece en int8_convrot y el codificador de texto en int8_convrot y w4a8_gptq |
| Idiomas soportados | zh, en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (ComfyUI) y safetensors en formato LyCORIS |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 32 entrenado con el framework KohakuMossTrainer (commit 78416a26) sobre el checkpoint moss_image_base_int8_convrot de OpenMOSS-Team/MOSS-Image-Base. El entrenamiento se realizo en una NVIDIA L4 en precision nativa bf16, con un conjunto de 34 imagenes cuidadosamente seleccionadas: 23 de 832x1216, 8 de 1024x1024 y 3 de 1216x832, incluyendo 7 imagenes de cuerpo completo con calzado visible. Se ejecutaron 680 pasos (20 epocas) con programacion de tasa de aprendizaje coseno, LR inicial 1.6e-4 y 45 pasos de warmup.

El export se realizo con SAVE_FUSED_QKV=False, lo que segun el autor garantiza compatibilidad tanto con los pesos fusionados de Comfy-Org como con los pesos originales de OpenMOSS. El modelo base MOSS-Image emplea Qwen3.5-9B como codificador de texto y un VAE denominado FLUX.2 Small VAE; el pipeline de inferencia documentado usa SkipLayerGuidance (SLG) en la capa 22, sampler er_sde con programacion simple, 30 pasos, CFG 2.8 y shift 5.0. No se detalla en la informacion disponible la composicion del dataset de entrenamiento del modelo base ni si hubo tecnicas de alineacion como RLHF o DPO.

## Capacidades

- Generacion texto-a-imagen de un personaje anime 2.5D consistente mediante el token disparador `atonelia`.
- Fusion mixed-media: insercion del personaje en escenas fotograficas realistas (calles de Tokio, cafes, paisajes) con integracion de iluminacion y sombras.
- Control de identidad: mantiene rasgos fijos como pelo rosa con coletas bajas, ojos azules, boina naranja y pin de rayo amarillo.
- Cambio de vestuario mediante prompts naturales en ingles, conservando los rasgos de identidad del personaje.
- Soporte de prompts en lenguaje natural (no solo etiquetas), aprovechando el codificador Qwen3.5-9B.
- Compatibilidad con ComfyUI mediante nodos nativos (UNETLoader, LoraLoaderModelOnly, SkipLayerGuidanceDiTSimple, KSampler, CLIPLoader, EmptyFlux2LatentImage).
- Compatibilidad verificada con MOSS-Image-Base y MOSS-Image-SFT (252 modulos LoRA emparejados, sin claves faltantes).
- No dispone de tool calling, capacidades de agente, vision, audio ni modo de razonamiento: es un adaptador exclusivamente de generacion de imagen.

## Casos de uso

- Ilustracion de marca o personaje virtual: generar imagenes consistentes de un personaje original en escenarios fotograficos realistas para redes sociales, portadas o material promocional, usando el token `atonelia` y prompts descriptivos en ingles.
- Diseno de fondos y escenas para narrativa visual: producir ilustraciones de un personaje en localizaciones reconocibles (Kioto, Shinjuku, Kamakura) para novelas ligeras, guiones o storyboards.
- Prototipado rapido de conceptos de vestuario: evaluar variantes de ropa sobre el mismo personaje escribiendo instrucciones de vestuario en lenguaje natural, sin reentrenar el LoRA.
- Creacion de material para comunidades de fans o merchandising digital: el autor distribuye un paquete con imagenes de ejemplo y workflows que sirven como plantilla reproducible para otros creadores.
- Integracion en pipelines de ComfyUI para produccion por lotes: los workflows JSON incluidos permiten automatizar la generacion de variaciones con parametros fijos (30 pasos, CFG 2.8, shift 5.0, SLG capa 22) y semillas controladas.
- Investigacion sobre adaptadores LoRA en modelos de difusion recientes: el repositorio documenta hiperparametros, tamano de dataset y comparativa con y sin LoRA bajo la misma semilla, lo que lo convierte en un caso de estudio reproducible.
- Generacion de referencias visuales para animacion o modelado 3D: las imagenes de cuerpo completo con calzado visible (7 en el dataset) permiten obtener vistas de referencia coherentes del personaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una comparativa cualitativa con y sin LoRA bajo la misma semilla (88301) y los mismos parametros de muestreo, pero no reporta metricas cuantitativas como FID, CLIP score o evaluaciones humanas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; depende del modelo base MOSS-Image y del codificador de texto Qwen3.5-9B. El autor menciona una variante de codificador de texto de menor consumo (w4a8_gptq, 7,3 GB) para equipos con poca VRAM.
- Pesos del modelo base: 5,41 GB (moss_image_base_int8_convrot.safetensors); codificador de texto 9,75 GB (int8_convrot) o 7,3 GB (w4a8_gptq); VAE 0,25 GB (flux2-vae_small.safetensors).
- GPU recomendadas: no se indica una lista concreta; el entrenamiento se realizo en NVIDIA L4. No hay datos sobre rendimiento en A100, H100 o RTX 4090.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; la existencia de una variante cuantizada del codificador de texto sugiere soporte para equipos con VRAM limitada, pero no se especifica el minimo.
- Opciones de despliegue: ComfyUI (verificado con el commit 54b3ffae y nodos nativos), con workflows JSON incluidos. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Atonelia-MOSS-Image-LoRA | LoRA de personaje sobre MOSS-Image | No disponible (rank 32) | No aplica | Apache 2.0 | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| Atonelia-Anima-LoRA | LoRA de personaje sobre Anima | No disponible | No aplica | No disponible | Hugging Face (referenciado por el autor) |
| MOSS-Image-Base | Modelo base de difusion texto-a-imagen | No disponible | No disponible | No disponible | Comfy-Org/MOSS-Image en Hugging Face |

No se dispone de datos cuantitativos de rendimiento para establecer una comparativa numerica con alternativas. La unica comparacion documentada es la del propio autor entre el LoRA activado (intensidad 0.95) y desactivado bajo la misma semilla.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; al tratarse de un personaje anime con estetica concreta, el modelo tiende a reproducir ese estilo y paleta de color.
- Riesgo de alucinacion: como modelo generativo de imagen, puede producir artefactos, incoherencias anatomicas o mezclas no deseadas entre el estilo anime y el fotografico si no se ajustan los prompts negativos (el autor recomienda anadir `realistic photo face, cosplay`).
- Limitaciones de contexto o idioma: los prompts deben escribirse en ingles y en lenguaje natural; el autor advierte que en escenas fotograficas intensas conviene usar `the anime girl atonelia` para evitar que el token se renderice como texto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base MOSS-Image y el codificador Qwen3.5-9B tienen sus propias licencias que deben verificarse por separado antes de un uso comercial.
- Caveats para produccion: el repositorio tiene 0 descargas y 0 likes, por lo que no existe validacion comunitaria; la calidad depende del modelo base y de parametros de muestreo concretos (30 pasos, CFG 2.8, shift 5.0, SLG capa 22); la intensidad recomendada del LoRA es 0.85-1.0 (0.95 por defecto) y valores fuera de ese rango pueden degradar la identidad del personaje.
- El LoRA esta entrenado con solo 34 imagenes, lo que puede limitar la generalizacion a poses, angulos o expresiones no vistas durante el entrenamiento.
- La fecha de creacion indicada (diciembre de 2026) es posterior a la fecha actual; debe tratarse como metadato del repositorio y no como dato verificado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Atonelia/Atonelia-MOSS-Image-LoRA
- LoRA ComfyUI (safetensors): https://huggingface.co/Atonelia/Atonelia-MOSS-Image-LoRA/resolve/main/Atonelia_MOSS_v1.safetensors
- LoRA formato LyCORIS: https://huggingface.co/Atonelia/Atonelia-MOSS-Image-LoRA/resolve/main/Atonelia_MOSS_v1_lycoris.safetensors
- Paquete completo (ZIP): https://huggingface.co/Atonelia/Atonelia-MOSS-Image-LoRA/resolve/main/Atonelia_MOSS_v1.zip
- Workflow de ejemplo: https://huggingface.co/Atonelia/Atonelia-MOSS-Image-LoRA/resolve/main/workflows/tokyo_rain.json
- Parametros de ejemplo: https://huggingface.co/Atonelia/Atonelia-MOSS-Image-LoRA/blob/main/examples.json
- LoRA Anima del mismo autor: https://huggingface.co/Atonelia/Atonelia-Anima-LoRA
- Framework de entrenamiento KohakuMossTrainer: https://github.com/KohakuBlueleaf/KohakuMossTrainer
- ComfyUI: https://github.com/Comfy-Org/ComfyUI
- Modelo base MOSS-Image-Base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Pesos del modelo base en Comfy-Org: https://huggingface.co/Comfy-Org/MOSS-Image
