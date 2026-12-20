# GALACTUS06/omniverse-design-sd3-lora

## Resumen

OMNIVERSE Design Studio es un adaptador LoRA de estilo compartido para Stable Diffusion 3 Medium, desarrollado por OMNIVERSE Labs y publicado por el usuario GALACTUS06 en Hugging Face. Su funcion es inyectar un estilo visual concreto (diseno arquitectonico y grafico estilizado) en el modelo base de Stability AI mediante una unica palabra de activacion, `omnilab`, sin necesidad de reentrenar el modelo completo.

El adaptador se distribuye en formato PEFT/Diffusers (`transformer.*.lora_A` / `lora_B`) con rango 8 y se entreno sobre 116 imagenes de 768 x 768 durante 320 pasos en una RTX 4090 Laptop. El repositorio pesa 0,0 GB, lo que refleja que solo contiene el fichero de pesos del adaptador y no los pesos del modelo base, que debe descargarse por separado desde el repositorio gated de Stability AI.

Es relevante ahora porque permite a desarrolladores e investigadores reproducir un estilo visual especifico con requisitos de hardware modestos (16 GB de VRAM o menos si se omite el tercer text encoder), y porque ilustra el flujo actual de personalizacion ligera de modelos de difusion de tercera generacion mediante LoRA y PEFT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Stable Diffusion 3 Medium (MMDiT con tres text encoders: CLIP-L, CLIP-G y T5-XXL opcional) |
| Parametros totales | No disponible (adaptador LoRA de rango 8; el modelo base SD3 Medium tiene 2.000 millones de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (prompt de texto; 75 tokens por encoder CLIP, hasta 512 tokens T5 si se habilita) |
| Tipos de cuantizacion | No especificado por el autor; el ejemplo usa `torch.float16`. Compatible con cuantizacion del modelo base segun el runtime (no documentado) |
| Idiomas soportados | No disponible (prompts en ingles en los ejemplos) |
| Licencia | Stability AI Community License (`stabilityai-ai-community`), con restricciones para uso comercial |
| Formato de pesos | Safetensors (`omniverse-expanded-style-sd3.safetensors`), formato Diffusers/PEFT |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 8 aplicado sobre el transformer de Stable Diffusion 3 Medium, un modelo de difusion con arquitectura MMDiT (Multimodal Diffusion Transformer) que combina atencion conjunta de texto e imagen. El entrenamiento se realizo con Diffusers SD3 LoRA y PEFT sobre una RTX 4090 Laptop, con 116 imagenes de 768 x 768 y 320 pasos de entrenamiento. La fuente de pesos base fueron los pesos dual-CLIP de SD3 Medium, con SHA-256 registrado en el log de ejecucion de OMNIVERSE Labs.

El adaptador incluye un trigger word, `omnilab`, que activa el estilo aprendido. El SHA-256 del fichero de pesos es `ae60029b81b949fd01edde512c74d6b8c2766b974fb4ec37df2ed434794179b2`. La configuracion recomendada por el autor es 768 x 768 (o 512 para ahorrar VRAM), 24 pasos de inferencia, CFG 6.5 y fuerza de LoRA 0.85. Para GPUs de 16 GB se recomienda cargar el pipeline con `text_encoder_3=None` (solo CLIP dual), lo que omite el T5-XXL y reduce el consumo de VRAM.

## Capacidades

- Generacion de imagenes texto-a-imagen con el estilo visual aprendido mediante el trigger `omnilab`.
- Aplicacion de un estilo de diseno arquitectonico y grafico (fachadas, dibujos arquitectonicos, estudios geometricos) segun los ejemplos de la model card.
- Compatible con el pipeline `StableDiffusion3Pipeline` de Diffusers y con carga de pesos LoRA via `load_lora_weights`.
- Soporte de descripciones largas si se habilita el text encoder T5 (hasta 512 tokens T5), aunque el ejemplo minimo usa solo CLIP dual.
- No se documentan capacidades de tool calling, agentes, vision, audio ni razonamiento multi-paso; es un modelo exclusivamente de generacion de imagen.

## Casos de uso

- Generacion de conceptos arquitectonicos: usar `omnilab` junto con descripciones de fachadas, materiales y luz para producir bocetos de diseno arquitectonico con un estilo coherente, aprovechando el entrenamiento especifico en imagenes de arquitectura.
- Creacion de ilustraciones de estilo grafico para presentaciones: el adaptador permite generar dibujos arquitectonicos sobre papel o estudios geometricos con una estetica uniforme, util para moodboards y propuestas visuales.
- Prototipado rapido de identidad visual: generar variaciones de un mismo motivo (por ejemplo, formas geometricas o paneles) con el trigger `omnilab` para explorar direcciones de diseno antes de producir assets finales.
- Educacion y docencia en diseno generativo: el autor indica que la release cubre uso de investigacion y enseñanza; el LoRA sirve para demostrar como un adaptador de rango 8 modifica el estilo de un modelo de difusion sin reentrenarlo.
- Experimentacion en investigacion sobre LoRA y PEFT: el adaptador es un caso reproducible (116 imagenes, 320 pasos, rango 8) para estudiar el efecto del rango, los pasos y la fuerza de LoRA en el estilo generado.
- Generacion local en equipos con 16 GB de VRAM: cargando SD3 Medium con `text_encoder_3=None` y el LoRA, se puede ejecutar inferencia a 512 x 512 o 768 x 768 en GPUs consumer, sin depender de una API alojada.
- Integracion en notebooks de Colab o Kaggle: el autor proporciona un notebook `OMNIVERSE_Design_Studio.ipynb` con seleccion de GPU y modo "SD3 Medium Shared style" para probar el adaptador sin infraestructura propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el autor indica que en GPUs de 16 GB se cargue con `text_encoder_3=None` (solo CLIP dual), lo que sugiere que el pipeline completo con T5-XXL supera los 16 GB.
- GPU recomendadas: el entrenamiento se realizo en una RTX 4090 Laptop; para inferencia se puede usar cualquier GPU con al menos 16 GB si se omite el T5, o mas VRAM si se habilita el tercer encoder.
- Cabe en GPU consumer: si, en GPUs de 16 GB (por ejemplo, RTX 4080/4090 o RTX 4090 Laptop) con `text_encoder_3=None` y resolucion 512 o 768.
- Opciones de despliegue: Diffusers (`StableDiffusion3Pipeline` + `load_lora_weights`), notebook de Colab/Kaggle proporcionado por el autor, y el proyecto local `omniverse-design-studio-local` para Windows, macOS y Linux. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a difusion).
- Latencia y throughput estimados: no disponibles. La configuracion recomendada es 24 pasos y CFG 6.5, pero no se publican tiempos medidos.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OMNIVERSE Design Studio SD3 LoRA | LoRA sobre SD3 Medium | Rango 8 (base 2.000 M) | 768 x 768 recomendado; 75 tokens CLIP / 512 T5 | Stability AI Community License | Hugging Face, 108 descargas |
| Stable Diffusion 3 Medium (base) | Modelo de difusion MMDiT | 2.000 M | 1024 x 1024 nativo; 75 tokens CLIP / 512 T5 | Stability AI Community License | Hugging Face (gated) |
| OMNIVERSE Design Studio SD 1.5 LoRA | LoRA sobre SD 1.5 | No disponible | No disponible | No disponible | Hugging Face (companion del autor) |
| OMNIVERSE Design Studio SD 2.1 LoRA | LoRA sobre SD 2.1 | No disponible | No disponible | No disponible | Hugging Face (companion del autor) |

La comparativa se limita a los modelos companion del mismo autor y al modelo base, ya que no se dispone de datos de benchmarks ni de otros LoRA comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva: la Stability AI Community License cubre investigacion y uso no comercial; para uso comercial (incluido servicio alojado o API) es necesario registrarse en stability.ai/community-license, y las organizaciones con ingresos anuales superiores a 1.000.000 USD necesitan licencia Enterprise.
- El modelo base SD3 Medium es gated: hay que aceptar la licencia en Hugging Face y pasar un token para descargarlo.
- Riesgo de alucinacion y artefactos visuales propio de los modelos de difusion; no se documentan evaluaciones de calidad ni de fidelidad al prompt.
- El adaptador se entreno con solo 116 imagenes y 320 pasos, por lo que su generalizacion a estilos o dominios fuera del conjunto de entrenamiento puede ser limitada.
- El ejemplo minimo de Diffusers usa el manejo de texto por defecto (CLIP dual, 75 tokens por encoder); las descripciones largas requieren el notebook o habilitar T5, que descarga unos 9,5 GB en el primer uso.
- No se documentan sesgos conocidos ni evaluaciones multilingues; los ejemplos de prompt estan en ingles.
- El autor prohibe usar las salidas para crear o mejorar un modelo generativo fundacional fuera de los permitidos por el acuerdo, y exige seguir la Acceptable Use Policy de Stability AI.
- El repositorio no redistribuye las imagenes de entrenamiento ni ofrece una API alojada de pago.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GALACTUS06/omniverse-design-sd3-lora
- Modelo base SD3 Medium: https://huggingface.co/stabilityai/stable-diffusion-3-medium-diffusers
- Licencia del modelo base: https://huggingface.co/stabilityai/stable-diffusion-3-medium/blob/main/LICENSE.md
- Registro de licencia comunitaria: https://stability.ai/community-license
- Guia para principiantes (ingles): https://huggingface.co/GALACTUS06/omniverse-design-sd15-lora/blob/main/BEGINNER_GUIDE_EN.md
- Guia para principiantes (comparativa Windows): https://huggingface.co/GALACTUS06/omniverse-design-sd15-lora/blob/main/BEGINNER_GUIDE.md#one-word-at-token-97
- Proyecto local: https://huggingface.co/GALACTUS06/omniverse-design-studio-local
- Space de demostracion: https://huggingface.co/spaces/GALACTUS06/omniverse-design-studio
- LoRA companion SD 1.5: https://huggingface.co/GALACTUS06/omniverse-design-sd15-lora
- LoRA companion SD 2.1: https://huggingface.co/GALACTUS06/omniverse-design-sd21-lora
