# NeHe/Qwen-Image-Edit-2509-BFS-Face-int8

## Resumen

Qwen-Image-Edit-2509-BFS-Face-int8 es una conversión comunitaria no oficial del transformer de Qwen-Image-Edit-2509 (modelo de edición de imagen de la familia Qwen, unos 20.000 millones de parámetros) con el LoRA BFS "Face V1" de intercambio de caras ya fusionado y los pesos cuantizados a int8. Lo publica el usuario NeHe bajo licencia Apache-2.0 y su objetivo es puramente práctico: hacer viable el face swap sobre una única GPU de consumo.

El problema que resuelve es de memoria. El transformer completo en bf16 ocupa unos 41 GB, lo que no cabe en una tarjeta de 32 GB (RTX 5090) cuando además se carga el text encoder, obligando a hacer streaming de pesos desde RAM en cada paso de denoising (unos 4 minutos por cara). Al cuantizar a int8 el transformer baja a unos 19 GB, cabe entero en GPU y reduce el tiempo a entre 1 y 2,5 minutos por imagen con un pico de unos 20 GB de VRAM.

Solo se incluye el transformer; el text encoder, el VAE y el tokenizer se cargan desde el repositorio oficial Qwen/Qwen-Image-Edit-2509. Es un artefacto de inferencia listo para usar con diffusers, pensado para desarrolladores que construyen aplicaciones de intercambio de caras y no quieren repetir la conversión (unos 100 segundos) en cada arranque.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion para edicion de imagen (base Qwen-Image-Edit-2509), pesos cuantizados int8 weight-only con torchao |
| Parametros totales | 20.441.497.280 (unos 20,4 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 weight-only (torchao Int8WeightOnlyConfig); el original esta en bf16 |
| Idiomas soportados | no disponible (modelo de imagen; el prompt de ejemplo esta en ingles) |
| Licencia | apache-2.0 (LoRA base bajo MIT) |
| Formato de pesos | safetensors (libreria diffusers) |

## Arquitectura y entrenamiento

La arquitectura subyacente es el transformer de difusion de Qwen-Image-Edit-2509, un modelo de edicion de imagen de unos 20.000 millones de parametros. Sobre ese transformer se aplica el LoRA BFS Face V1 (fichero bfs_face_v1_qwen_image_edit_2509.safetensors) fusionado a escala 1.0, que aporta el comportamiento de intercambio de caras. El proceso de creacion documentado es: cargar el modelo base en bf16, fusionar el LoRA en el transformer y cuantizar los pesos a int8 con torchao en modo weight-only, guardando el resultado en safetensors.

No se proporcionan datos sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO) ni sobre el entrenamiento del LoRA. La innovacion tecnica destacable de esta ficha es la cuantizacion weight-only a int8 que permite mantener el transformer completo en GPU de consumo, eliminando el streaming de pesos por paso y el coste de conversion en cada arranque. No se mencionan tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Edicion de imagen image-to-image: transformacion de una imagen de entrada a partir de un prompt de texto.
- Intercambio de caras (face swap): sustituye la cara de una imagen objetivo por la de una imagen de referencia, manteniendo pose e iluminacion del objetivo segun el prompt del LoRA.
- Coincidencia de tono de piel entre la cara de referencia y la imagen destino (indicado en el prompt del LoRA).
- Preservacion de la pose y la iluminacion de la imagen objetivo.
- Control mediante prompt de texto en ingles (el prompt de ejemplo esta en ese idioma).
- Parametros de inferencia ajustables: num_inference_steps (15 en el ejemplo), true_cfg_scale (1.0 en el ejemplo) y semilla del generador.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision general, audio ni modo thinking.

## Casos de uso

- Prototipado de aplicaciones de face swap en una sola GPU: el modelo permite cargar el pipeline completo en una RTX 5090 con unos 20 GB de VRAM y generar resultados en 1-2,5 minutos, sin necesidad de infraestructura multi-GPU ni de convertir pesos en cada arranque.
- Pruebas de concepto de edicion facial para estudios de postproduccion: se usa como referencia una foto con recorte ajustado de la cara y como objetivo la imagen final, manteniendo pose e iluminacion del objetivo.
- Generacion de avatares y contenido de personajes ficticios: util para crear variaciones de un mismo personaje sobre distintos cuerpos o escenas, siempre que no se trate de personas reales sin consentimiento.
- Integracion en pipelines de generacion de contenido por lotes: al estar en formato diffusers y safetensors, se puede orquestar desde scripts Python con control de semilla para resultados reproducibles.
- Evaluacion comparativa de calidad de cuantizacion: sirve para medir la perdida de calidad de int8 frente a bf16 en tareas de edicion facial, ya que el autor reporta resultados visualmente equivalentes en una comparacion limitada.
- Demos interactivas y herramientas de edicion en local: el peso reducido (19,1 GB) permite desplegar el modelo en estaciones de trabajo con GPU de consumo sin depender de servicios en la nube.
- Investigacion sobre LoRA fusionados: permite estudiar como afecta la fusion a escala 1.0 de un LoRA de face swap sobre el modelo base en terminos de fidelidad y artefactos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta mediciones de tiempo y memoria en una unica RTX 5090 con 15 pasos y aproximadamente 1 MP:

| Metrica | Valor reportado |
|---|---|
| Tiempo por imagen (int8, RTX 5090, 15 pasos, ~1 MP) | 1 a 2,5 minutos |
| Tiempo por imagen (bf16 con streaming de pesos) | unos 4 minutos |
| Pico de VRAM (int8, con offload) | unos 20 GB |
| Tamano del transformer int8 | 19,1 GB |
| Tamano del transformer bf16 | unos 41 GB |
| Coste de cuantizacion en cada arranque | unos 100 segundos |

La comparacion de calidad con el modelo sin cuantizar se limito a una imagen en pruebas lado a lado; el propio autor indica que no es un benchmark.

## Requisitos de hardware

- VRAM estimada: unos 20 GB de pico en inferencia con offload del modelo, segun el autor.
- GPU recomendadas: RTX 5090 (32 GB) es la plataforma medida. El autor no ha probado tarjetas de 24 GB, pero estima que deberia quedar cerca del limite.
- Cabe en GPU de consumo: si, en tarjetas con 24-32 GB de VRAM. Por debajo de 24 GB no hay datos.
- Opciones de despliegue: diffusers con torch, transformers, accelerate, safetensors y torchao; el repositorio incluye load_pipeline.py. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion de imagen).
- Latencia y throughput: 1 a 2,5 minutos por imagen en RTX 5090 con 15 pasos y ~1 MP. No se reporta throughput en lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen-Image-Edit-2509-BFS-Face-int8 | 20,4 mil millones | no disponible | safetensors int8 | apache-2.0 | Hugging Face (comunidad) |
| Qwen/Qwen-Image-Edit-2509 (base) | 20,4 mil millones | no disponible | bf16 | apache-2.0 | Hugging Face (oficial) |
| Alissonerdx/BFS-Best-Face-Swap (LoRA) | no disponible | no disponible | safetensors (LoRA) | MIT | Hugging Face |

La diferencia principal frente al base es el formato: int8 (19,1 GB) frente a bf16 (unos 41 GB), con la ventaja de caber en GPU de consumo. Frente al LoRA original, esta version ya lo lleva fusionado. No se dispone de datos de benchmarks para comparar calidad entre las tres variantes.

## Limitaciones y advertencias

- Riesgo de uso indebido: el propio autor del LoRA exige no usar ni compartir resultados que impliquen a figuras publicas o a personas que no hayan dado su consentimiento. Esta restriccion es critica para cualquier despliegue en produccion.
- Calidad de cuantizacion no validada a fondo: la equivalencia visual con bf16 se comprobo en una sola imagen y el autor lo califica explicitamente como no benchmark.
- Dependencia del orden de imagenes: la imagen de referencia (cara) debe ir primero y la objetivo despues; invertir el orden o usar una foto amplia con mucho fondo como referencia hace que el modelo conserve la imagen de referencia en lugar del objetivo.
- Necesidad de recorte ajustado: el autor indica que funciona mejor un recorte ceñido de la cara (cara y algo de pelo, poco fondo); no se documenta el comportamiento con recortes amplios.
- Sin datos de sesgos: no se han publicado evaluaciones de sesgo demografico, de genero o etnicos para este modelo ni para el LoRA.
- Riesgo de alucinacion visual: no se documenta; como modelo de difusion puede generar artefactos o detalles inconsistentes en la cara o el cuerpo, aunque no se cuantifica.
- Idiomas: no disponible; el prompt de ejemplo esta en ingles y no se confirma soporte multilingue.
- VRAM ajustada: con unos 20 GB de pico, tarjetas de 24 GB pueden quedar al limite y no hay pruebas publicadas.
- Conversion no oficial: no esta afiliada a Qwen ni al autor del LoRA; los cambios de pesos (fusion y cuantizacion) no cuentan con validacion del equipo original.
- Licencia: apache-2.0 para el modelo y MIT para el LoRA; conviene revisar ambas antes de uso comercial y respetar la restriccion de consentimiento del autor del LoRA.

## Enlaces

- Repositorio del modelo: https://huggingface.co/NeHe/Qwen-Image-Edit-2509-BFS-Face-int8
- Modelo base oficial: https://huggingface.co/Qwen/Qwen-Image-Edit-2509
- LoRA BFS Best Face Swap: https://huggingface.co/Alissonerdx/BFS-Best-Face-Swap
