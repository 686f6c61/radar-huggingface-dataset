# lodestones/Kromoss

## Resumen

Kromoss es un ajuste fino completo (*full fine-tune*) del modelo de difusion MOSS-Image-Base, desarrollado por el usuario lodestones a partir del modelo base de OpenMOSS-Team. Se trata de un modelo texto-a-imagen (text-to-image) entrenado a 1024 px (version v3, actualizacion 69800 EMA) con leyendas generadas por GLM y prompts de diseno con cajas delimitadoras de MOSS. El modelo resuelve la generacion de imagenes de alta resolucion a partir de descripciones textuales en ingles, manteniendo compatibilidad total con el pipeline de inferencia de MOSS-Image.

Su relevancia actual radica en dos factores: por un lado, conserva exactamente la misma arquitectura, codificador de texto (Qwen3.5-9B) y VAE (decodificador pequeno de FLUX.2) que MOSS-Image-SFT, por lo que funciona como sustituto directo (*drop-in replacement*) en ComfyUI y Diffusers; por otro lado, incluye una LoRA turbo DMD en 8 pasos que reduce el coste de inferencia a 16 NFE con soporte de prompts negativos, lo que supone una mejora de velocidad de 6x frente a los 50 pasos a CFG 3.

El modelo se distribuye en formato safetensors con pesos bf16 e int8 convrot (W8A8), con un repositorio de 294,3 GB y licencia Apache 2.0, lo que facilita su uso comercial. Cuenta con 42.995 descargas y 479 likes en Hugging Face en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion con bloques DiT (MOSS-Image); codificador de texto Qwen3.5-9B; VAE FLUX.2 small decoder |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16; int8 convrot (W8A8, 5,4 GB) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (diffusers) |

## Arquitectura y entrenamiento

Kromoss emplea la arquitectura MOSS-Image: un transformer de difusion (DiT) que genera imagenes de 1024 x 1024 px condicionado por un codificador de texto Qwen3.5-9B y decodificado por el VAE pequeno de FLUX.2. El modelo es un ajuste fino completo del modelo base OpenMOSS-Team/MOSS-Image-Base, entrenado con captions generados por GLM y prompts de diseno con cajas delimitadoras (*bounding-box layout prompts*) de MOSS. La version publicada corresponde a la v3, actualizacion 69800 EMA.

Una innovacion destacable es el uso de una LoRA turbo basada en DMD (*8-steps-dmd-lora.safetensors*) generada mediante barridos Pareto de 29 checkpoints x 10 intensidades y 44 puntos de la combinacion (checkpoint, intensidad, CFG) sobre PartiPrompts-100. Segun la model card, la configuracion de intensidad 0,70 y CFG 1,75 iguala la puntuacion CLIP de intensidad completa (28,55 frente a 28,56) mientras reduce el microcaos de altisima frecuencia un 19 % y rehabilita el prompting negativo. La LoRA no debe fusionarse en los pesos bf16, ya que su magnitud delta esta proxima al paso de redondeo de bf16; en ComfyUI se mapea automaticamente sobre las capas qkv fusionadas. No se especifican en la informacion disponible el numero de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de imagenes texto-a-imagen a 1024 x 1024 px a partir de descripciones en ingles.
- Soporte de prompts negativos clasicos al estilo SD 1.5 / SDXL cuando se usa CFG entre 1,5 y 1,75 con la LoRA turbo.
- Generacion rapida en 8 pasos (16 NFE con CFG, o 8/4 NFE en modo de una sola pasada con CFG 1,0 e intensidad 1,0).
- Inferencia con el modelo base sin LoRA a 50 pasos y CFG 3,0.
- Modo de salto de capas opcional en la rama negativa (capa 22).
- Compatibilidad con ComfyUI (soporte nativo de MOSS-Image en ComfyUI master) y con Diffusers (pipeline `MOSSImagePipeline` / `pipeline_moss_image`).
- Prompts de layout con cajas delimitadoras de MOSS, heredados del entrenamiento.
- No se documentan capacidades de vision de entrada, audio, tool calling, agentes ni razonamiento multi-paso, al ser un modelo de generacion de imagen.

## Casos de uso

- Generacion de imagenes de producto para comercio electronico: el modelo produce imagenes a 1024 px a partir de descripciones textuales en ingles, y con la LoRA turbo se pueden lanzar lotes en 8 pasos con 16 NFE, reduciendo el coste por imagen en pipelines de catalogacion.
- Iteracion rapida de conceptos creativos: gracias a los 8 pasos con CFG 1,75 y prompts negativos se puede refinar una idea en segundos, descartando resultados borrosos o con textura caotica mediante el prompt negativo, algo que las LoRA turbo a CFG 1,0 no permiten.
- Integracion en ComfyUI para estudios de diseno: el flujo `kromoss_simple_workflow.json` permite cargar los pesos bf16 o int8 convrot y generar imagenes sin escribir codigo, apto para artistas tecnicos.
- Sustitucion directa en pipelines existentes de MOSS-Image: al compartir codificador de texto, VAE y pipeline de inferencia con MOSS-Image-SFT, cualquier proyecto ya montado puede sustituir los pesos sin modificar el codigo.
- Investigacion sobre destilacion de modelos de difusion: el paquete incluye los barridos Pareto y scripts de utilidad, utiles para estudiar el equilibrio entre calidad CLIP, pasos de inferencia y artefactos de alta frecuencia.
- Prototipado con precision reducida en entornos con VRAM limitada: la variante int8 convrot de 5,4 GB permite desplegar el transformer en tarjetas de gama media-consumo, manteniendo la compatibilidad con la LoRA en ComfyUI.
- Generacion de ilustraciones con diseno por cajas: los prompts de layout con bounding boxes heredados del entrenamiento permiten composiciones guiadas por regiones, utiles en maquetacion y storyboards.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| CLIP, LoRA 8 pasos, intensidad 0,70, CFG 1,75 | 28,55 |
| CLIP, LoRA 8 pasos, intensidad 1,0, CFG 1,0 | 28,56 |
| Reduccion de microcaos de altisima frecuencia (0,70 frente a 1,0) | -19 % |
| Velocidad relativa (16 NFE frente a 50 pasos CFG 3) | 6x |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que se trata de un modelo de generacion de imagen y no de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el transformer en bf16 y el codificador de texto Qwen3.5-9B en bf16 requieren un espacio significativo, mientras que la variante int8 convrot del transformer ocupa 5,4 GB.
- GPU recomendadas: no disponibles en la informacion; por el tamano del codificador de texto (9B) y del transformer en bf16, se espera que las tarjetas con 24 GB o mas (RTX 4090, A100, H100) sean las adecuadas, aunque este dato no esta confirmado por el autor.
- Cabe en GPU de consumo: la variante int8 convrot (5,4 GB) sugiere compatibilidad con tarjetas de gama media-consumo, pero el total con codificador de texto y VAE puede superar los 16 GB.
- Opciones de despliegue: ComfyUI (soporte nativo en master), Diffusers (pipeline `pipeline_moss_image`, `diffusers>=0.38`), y las dependencias `transformers>=5.3`, `accelerate>=1.10`, `safetensors>=0.6`, `Pillow>=10`. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se proporcionan cifras absolutas; se indica una mejora de 6x frente a 50 pasos a CFG 3 usando la LoRA turbo a 8 pasos (16 NFE).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kromoss (lodestones) | no disponible | no disponible | CLIP 28,55 (LoRA 8 pasos, CFG 1,75) | Apache 2.0 | Hugging Face, ComfyUI, Diffusers |
| MOSS-Image-Base (OpenMOSS-Team) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| MOSS-Image-SFT (OpenMOSS-Team) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

Kromoss es un ajuste fino de MOSS-Image-Base y comparte arquitectura, codificador de texto y VAE con MOSS-Image-SFT, por lo que la comparativa se limita a estas variantes de la misma familia. No se dispone de datos de benchmarks de los modelos base o SFT en la informacion proporcionada, ni se han identificado en ella otros modelos comparables de la misma categoria.

## Limitaciones y advertencias

- Solo soporta el idioma ingles; los prompts en otros idiomas no estan garantizados.
- Riesgo de alucinacion visual y de artefactos: la propia model card documenta que la LoRA a intensidad 1,0 y CFG 1,0 produce texturas granulosas y caoticas de alta frecuencia en las capas 28-41 del DiT.
- La LoRA turbo no debe fusionarse en los pesos bf16 por la magnitud de su delta; fusionarla puede degradar la calidad.
- El modelo base requiere 50 pasos y CFG 3,0 para funcionar correctamente; usar ajustes de la LoRA sin cargarla reduce la calidad.
- El repositorio ocupa 294,3 GB, lo que exige planificar el almacenamiento antes de la descarga.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- El soporte de prompts negativos solo esta activo con CFG entre 1,5 y 1,75 en el modo LoRA; en el modo de una sola pasada (CFG 1,0) no funciona.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base OpenMOSS-Team/MOSS-Image-Base, de las que no se dispone detalle en la informacion.
- No se documentan sesgos conocidos en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/lodestones/Kromoss
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Modelo SFT de referencia: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- Flujo de ComfyUI incluido en el repo: kromoss_simple_workflow.json
- Scripts de investigacion y barridos Pareto: carpeta `experimental/sweeps/` del repositorio
